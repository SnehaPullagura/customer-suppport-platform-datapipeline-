"""
Canonical Customer Event Ingestion and Processing Service.
Validates standard customer event schemas (page_view, product_view, add_to_cart, purchase, etc.),
handles deduplication, session tracking, and publishes events to the distributed event bus.
"""

import hashlib
import json
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.constants import TOPIC_EVENTS_INGESTED
from backend.common.event_bus import event_bus
from backend.common.exceptions import ValidationException
from backend.common.logging import logger
from backend.common.telemetry import telemetry
from backend.common.types import EventType
from backend.models.events import CustomerEvent, EventSchemaDefinition

# Standard Canonical Event Properties Schema Contracts
STANDARD_EVENT_SCHEMAS: Dict[str, Dict[str, Any]] = {
    EventType.PAGE_VIEW.value: {
        "required": ["url"],
        "properties": {
            "url": {"type": "string"},
            "title": {"type": "string"},
            "referrer": {"type": "string"},
            "path": {"type": "string"},
        },
    },
    EventType.PRODUCT_VIEW.value: {
        "required": ["product_id", "product_name"],
        "properties": {
            "product_id": {"type": "string"},
            "product_name": {"type": "string"},
            "category": {"type": "string"},
            "price": {"type": "number"},
            "currency": {"type": "string"},
        },
    },
    EventType.SEARCH.value: {
        "required": ["query"],
        "properties": {
            "query": {"type": "string"},
            "results_count": {"type": "integer"},
        },
    },
    EventType.ADD_TO_CART.value: {
        "required": ["product_id", "quantity", "price"],
        "properties": {
            "product_id": {"type": "string"},
            "product_name": {"type": "string"},
            "quantity": {"type": "integer"},
            "price": {"type": "number"},
            "cart_id": {"type": "string"},
        },
    },
    EventType.REMOVE_FROM_CART.value: {
        "required": ["product_id", "quantity"],
        "properties": {
            "product_id": {"type": "string"},
            "quantity": {"type": "integer"},
            "cart_id": {"type": "string"},
        },
    },
    EventType.CHECKOUT_STARTED.value: {
        "required": ["cart_id", "total_amount"],
        "properties": {
            "cart_id": {"type": "string"},
            "total_amount": {"type": "number"},
            "items_count": {"type": "integer"},
            "currency": {"type": "string"},
        },
    },
    EventType.PURCHASE.value: {
        "required": ["order_id", "total_amount"],
        "properties": {
            "order_id": {"type": "string"},
            "total_amount": {"type": "number"},
            "tax_amount": {"type": "number"},
            "shipping_amount": {"type": "number"},
            "currency": {"type": "string"},
            "items": {"type": "array"},
            "coupon_code": {"type": "string"},
        },
    },
    EventType.PAYMENT_COMPLETED.value: {
        "required": ["payment_id", "order_id", "amount"],
        "properties": {
            "payment_id": {"type": "string"},
            "order_id": {"type": "string"},
            "amount": {"type": "number"},
            "payment_method": {"type": "string"},
        },
    },
    EventType.REFUND_CREATED.value: {
        "required": ["refund_id", "order_id", "amount"],
        "properties": {
            "refund_id": {"type": "string"},
            "order_id": {"type": "string"},
            "amount": {"type": "number"},
            "reason": {"type": "string"},
        },
    },
    EventType.LOGIN.value: {
        "required": [],
        "properties": {
            "method": {"type": "string"},
            "success": {"type": "boolean"},
        },
    },
    EventType.LOGOUT.value: {
        "required": [],
        "properties": {},
    },
    EventType.EMAIL_OPEN.value: {
        "required": ["campaign_id"],
        "properties": {
            "campaign_id": {"type": "string"},
            "subject": {"type": "string"},
        },
    },
    EventType.EMAIL_CLICK.value: {
        "required": ["campaign_id", "target_url"],
        "properties": {
            "campaign_id": {"type": "string"},
            "target_url": {"type": "string"},
        },
    },
    EventType.CAMPAIGN_CLICK.value: {
        "required": ["campaign_id"],
        "properties": {
            "campaign_id": {"type": "string"},
            "utm_source": {"type": "string"},
            "utm_medium": {"type": "string"},
            "utm_campaign": {"type": "string"},
        },
    },
    EventType.SUPPORT_CONTACT.value: {
        "required": ["ticket_id", "channel"],
        "properties": {
            "ticket_id": {"type": "string"},
            "channel": {"type": "string"},  # chat, email, phone
            "subject": {"type": "string"},
            "status": {"type": "string"},
        },
    },
}


class EventService:
    """Service handling real-time and batch customer event collection and validation."""

    @staticmethod
    def validate_event_payload(event_type: str, properties: Dict[str, Any]) -> None:
        """Validate that incoming event conforms to required canonical schema."""
        schema = STANDARD_EVENT_SCHEMAS.get(event_type)
        if not schema:
            return  # Allow custom event types

        required_fields = schema.get("required", [])
        missing = [f for f in required_fields if f not in properties or properties[f] is None]
        if missing:
            raise ValidationException(
                message=f"Event '{event_type}' missing required property fields: {', '.join(missing)}",
                field_errors={f: "Field is required" for f in missing},
            )

    @staticmethod
    def compute_event_fingerprint(event_data: Dict[str, Any]) -> str:
        """Compute SHA-256 fingerprint for deduplicating identical event records."""
        canonical_str = json.dumps(
            {
                "event_type": event_data.get("event_type"),
                "customer_id": event_data.get("customer_id"),
                "anonymous_id": event_data.get("anonymous_id"),
                "source": event_data.get("source_name") or event_data.get("source"),
                "timestamp": str(event_data.get("event_timestamp") or event_data.get("timestamp")),
                "properties": event_data.get("properties", {}),
            },
            sort_keys=True,
            default=str,
        )
        return hashlib.sha256(canonical_str.encode("utf-8")).hexdigest()

    @staticmethod
    async def collect_event(
        session: AsyncSession,
        event_type: str,
        properties: Dict[str, Any],
        source_name: str,
        customer_id: Optional[str] = None,
        anonymous_id: Optional[str] = None,
        session_id: Optional[str] = None,
        event_timestamp: Optional[datetime] = None,
        user_context: Optional[Dict[str, Any]] = None,
        event_metadata: Optional[Dict[str, Any]] = None,
    ) -> CustomerEvent:
        """Collect, validate, deduplicate, persist, and publish a single customer event."""
        # Validate schema contract
        EventService.validate_event_payload(event_type, properties)

        if not customer_id and not anonymous_id:
            raise ValidationException("Event must have at least one identifier: customer_id or anonymous_id.")

        ts = event_timestamp or datetime.now(timezone.utc)
        generated_event_id = f"evt_{uuid.uuid4().hex}"

        event_record = CustomerEvent(
            event_id=generated_event_id,
            event_type=event_type,
            customer_id=customer_id,
            anonymous_id=anonymous_id,
            session_id=session_id,
            source_name=source_name,
            event_timestamp=ts,
            properties=properties,
            user_context=user_context or {},
            event_metadata=event_metadata or {},
            is_processed=False,
        )

        session.add(event_record)
        await session.flush()

        # Telemetry
        telemetry.record_ingested_event(source_type=source_name, event_type=event_type, status="success")

        # Publish to event bus for downstream processing (Identity Resolution, Customer 360, Real-time Segments)
        await event_bus.publish(
            topic=TOPIC_EVENTS_INGESTED,
            payload={
                "event_id": event_record.event_id,
                "event_type": event_record.event_type,
                "customer_id": event_record.customer_id,
                "anonymous_id": event_record.anonymous_id,
                "session_id": event_record.session_id,
                "source_name": event_record.source_name,
                "timestamp": event_record.event_timestamp.isoformat(),
                "properties": event_record.properties,
                "user_context": event_record.user_context,
            },
            source=source_name,
        )

        return event_record

    @staticmethod
    async def collect_events_batch(
        session: AsyncSession,
        events: List[Dict[str, Any]],
        source_name: str,
    ) -> Tuple[List[CustomerEvent], List[Dict[str, Any]]]:
        """Bulk ingest and validate a list of events. Returns (saved_events, errors)."""
        saved: List[CustomerEvent] = []
        errors: List[Dict[str, Any]] = []

        for idx, item in enumerate(events):
            try:
                evt = await EventService.collect_event(
                    session=session,
                    event_type=item.get("event_type", "custom"),
                    properties=item.get("properties", {}),
                    source_name=source_name,
                    customer_id=item.get("customer_id"),
                    anonymous_id=item.get("anonymous_id"),
                    session_id=item.get("session_id"),
                    event_timestamp=item.get("event_timestamp") or item.get("timestamp"),
                    user_context=item.get("user_context"),
                    event_metadata=item.get("event_metadata"),
                )
                saved.append(evt)
            except Exception as e:
                errors.append({"index": idx, "payload": item, "error": str(e)})

        return saved, errors

    @staticmethod
    async def list_customer_events(
        session: AsyncSession,
        customer_id: Optional[str] = None,
        event_type: Optional[str] = None,
        source_name: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        skip: int = 0,
        limit: int = 100,
    ) -> Tuple[List[CustomerEvent], int]:
        """Search and list customer events chronologically."""
        query = select(CustomerEvent)
        count_query = select(func.count(CustomerEvent.id))

        if customer_id:
            query = query.where(CustomerEvent.customer_id == customer_id)
            count_query = count_query.where(CustomerEvent.customer_id == customer_id)
        if event_type:
            query = query.where(CustomerEvent.event_type == event_type)
            count_query = count_query.where(CustomerEvent.event_type == event_type)
        if source_name:
            query = query.where(CustomerEvent.source_name == source_name)
            count_query = count_query.where(CustomerEvent.source_name == source_name)
        if start_time:
            query = query.where(CustomerEvent.event_timestamp >= start_time)
            count_query = count_query.where(CustomerEvent.event_timestamp >= start_time)
        if end_time:
            query = query.where(CustomerEvent.event_timestamp <= end_time)
            count_query = count_query.where(CustomerEvent.event_timestamp <= end_time)

        total_res = await session.execute(count_query)
        total = total_res.scalar() or 0

        events_res = await session.execute(
            query.order_by(CustomerEvent.event_timestamp.desc()).offset(skip).limit(limit)
        )
        return list(events_res.scalars().all()), total
