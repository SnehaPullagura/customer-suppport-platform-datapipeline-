"""
Enterprise Customer 360 Aggregation and Customer Journey Timeline Service.
Constructs a 360-degree unified view combining Identifiers, Profiles, Commerce Aggregates,
Behavioral Metrics, RFM Scores, Segments, Consents, and a multi-filtered Chronological Journey Timeline.
"""

from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException
from backend.models.consent import CustomerConsent
from backend.models.events import CustomerEvent
from backend.models.identities import IdentityNode
from backend.models.profiles import CustomerProfile
from backend.models.segmentation import Segment, SegmentMembership
from backend.services.identity_graph.identity_graph_service import IdentityGraphService
from backend.services.profiles.profile_service import ProfileService


class Customer360Service:
    """Service layer delivering aggregated Customer 360 views and chronological journeys."""

    @staticmethod
    async def get_customer_360(
        session: AsyncSession,
        unified_customer_id: str,
    ) -> Dict[str, Any]:
        """Aggregate all customer domains into a unified 360 view."""
        profile = await ProfileService.get_profile_by_id(session, unified_customer_id)

        # 1. Identifiers from Identity Graph
        nodes_res = await session.execute(
            select(IdentityNode).where(IdentityNode.unified_customer_id == unified_customer_id)
        )
        nodes = list(nodes_res.scalars().all())

        # 2. Segments
        seg_res = await session.execute(
            select(Segment.id, Segment.name, Segment.segment_type)
            .join(SegmentMembership, SegmentMembership.segment_id == Segment.id)
            .where(
                SegmentMembership.unified_customer_id == unified_customer_id,
                SegmentMembership.is_active == True,
            )
        )
        segments = [{"id": r[0], "name": r[1], "type": r[2]} for r in seg_res.all()]

        # 3. Consents
        consent_res = await session.execute(
            select(CustomerConsent).where(CustomerConsent.unified_customer_id == unified_customer_id)
        )
        consents = [
            {
                "purpose": c.purpose_code,
                "status": c.status,
                "collected_via": c.collected_via,
                "updated_at": c.updated_at.isoformat(),
            }
            for c in consent_res.scalars().all()
        ]

        # 4. Recent Events Summary
        events_res = await session.execute(
            select(CustomerEvent)
            .where(CustomerEvent.customer_id == unified_customer_id)
            .order_by(CustomerEvent.event_timestamp.desc())
            .limit(10)
        )
        recent_events = [
            {
                "event_id": e.event_id,
                "event_type": e.event_type,
                "source": e.source_name,
                "timestamp": e.event_timestamp.isoformat(),
                "properties": e.properties,
            }
            for e in events_res.scalars().all()
        ]

        return {
            "customer_id": unified_customer_id,
            "profile": {
                "id": profile.id,
                "primary_email": profile.primary_email,
                "primary_phone": profile.primary_phone,
                "first_name": profile.first_name,
                "last_name": profile.last_name,
                "full_name": profile.full_name,
                "status": profile.status,
                "first_seen_at": profile.first_seen_at.isoformat(),
                "last_seen_at": profile.last_seen_at.isoformat(),
                "custom_attributes": profile.custom_attributes,
            },
            "commercial": {
                "lifetime_value": profile.lifetime_value,
                "total_orders_count": profile.total_orders_count,
                "average_order_value": profile.average_order_value,
                "last_purchase_at": profile.last_purchase_at.isoformat() if profile.last_purchase_at else None,
            },
            "intelligence": {
                "engagement_score": profile.engagement_score,
                "churn_risk_score": profile.churn_risk_score,
            },
            "identifiers": [
                {
                    "type": n.identifier_type,
                    "value": n.identifier_value,
                    "source": n.source_system,
                    "confidence": n.confidence_score,
                    "last_seen": n.last_seen_at.isoformat(),
                }
                for n in nodes
            ],
            "segments": segments,
            "consents": consents,
            "recent_activity": recent_events,
        }

    @staticmethod
    async def get_customer_timeline(
        session: AsyncSession,
        unified_customer_id: str,
        event_types: Optional[List[str]] = None,
        sources: Optional[List[str]] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        skip: int = 0,
        limit: int = 100,
    ) -> Tuple[List[Dict[str, Any]], int]:
        """
        Retrieve chronological journey timeline for a customer with multi-dimensional filtering
        (event_type, source, date range, campaign, product).
        """
        query = select(CustomerEvent).where(CustomerEvent.customer_id == unified_customer_id)
        count_query = select(func.count(CustomerEvent.id)).where(CustomerEvent.customer_id == unified_customer_id)

        if event_types:
            query = query.where(CustomerEvent.event_type.in_(event_types))
            count_query = count_query.where(CustomerEvent.event_type.in_(event_types))
        if sources:
            query = query.where(CustomerEvent.source_name.in_(sources))
            count_query = count_query.where(CustomerEvent.source_name.in_(sources))
        if start_date:
            query = query.where(CustomerEvent.event_timestamp >= start_date)
            count_query = count_query.where(CustomerEvent.event_timestamp >= start_date)
        if end_date:
            query = query.where(CustomerEvent.event_timestamp <= end_date)
            count_query = count_query.where(CustomerEvent.event_timestamp <= end_date)

        total_res = await session.execute(count_query)
        total = total_res.scalar() or 0

        events_res = await session.execute(
            query.order_by(CustomerEvent.event_timestamp.desc()).offset(skip).limit(limit)
        )
        timeline_items = [
            {
                "event_id": e.event_id,
                "event_type": e.event_type,
                "source": e.source_name,
                "timestamp": e.event_timestamp.isoformat(),
                "properties": e.properties,
                "context": e.user_context,
            }
            for e in events_res.scalars().all()
        ]

        return timeline_items, total
