"""
Customer Events REST API Router (/api/v1/events).
"""

from datetime import datetime
from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import EventType
from backend.gateway.dependencies import get_current_user, get_db
from backend.models.auth import User
from backend.services.events.event_service import EventService, STANDARD_EVENT_SCHEMAS

router = APIRouter(prefix="/events", tags=["Event Collection"])


class IngestEventRequest(BaseModel):
    event_type: str
    properties: Dict[str, Any] = Field(default_factory=dict)
    source_name: Optional[str] = "web_sdk"
    customer_id: Optional[str] = None
    anonymous_id: Optional[str] = None
    session_id: Optional[str] = None
    timestamp: Optional[datetime] = None
    user_context: Optional[Dict[str, Any]] = None


class BatchEventsRequest(BaseModel):
    source_name: str
    events: List[Dict[str, Any]]


@router.post("", response_model=Dict[str, Any])
async def ingest_single_event(
    req: IngestEventRequest,
    db: AsyncSession = Depends(get_db),
):
    """Ingest a single customer event in real-time."""
    event = await EventService.collect_event(
        session=db,
        event_type=req.event_type,
        properties=req.properties,
        source_name=req.source_name or "api",
        customer_id=req.customer_id,
        anonymous_id=req.anonymous_id,
        session_id=req.session_id,
        event_timestamp=req.timestamp,
        user_context=req.user_context,
    )
    return {
        "status": "success",
        "event_id": event.event_id,
        "event_type": event.event_type,
        "timestamp": event.event_timestamp.isoformat(),
    }


@router.post("/batch", response_model=Dict[str, Any])
async def ingest_batch_events(
    req: BatchEventsRequest,
    db: AsyncSession = Depends(get_db),
):
    """Bulk ingest a batch of events."""
    saved, errors = await EventService.collect_events_batch(
        session=db,
        events=req.events,
        source_name=req.source_name,
    )
    return {
        "total_submitted": len(req.events),
        "total_saved": len(saved),
        "total_errors": len(errors),
        "errors": errors[:20],
    }


@router.get("", response_model=Dict[str, Any])
async def list_events(
    customer_id: Optional[str] = None,
    event_type: Optional[str] = None,
    source_name: Optional[str] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Query ingested customer events."""
    events, total = await EventService.list_customer_events(
        session=db,
        customer_id=customer_id,
        event_type=event_type,
        source_name=source_name,
        skip=skip,
        limit=limit,
    )
    return {
        "total": total,
        "items": [
            {
                "event_id": e.event_id,
                "event_type": e.event_type,
                "customer_id": e.customer_id,
                "source": e.source_name,
                "timestamp": e.event_timestamp.isoformat(),
                "properties": e.properties,
            }
            for e in events
        ],
    }


@router.get("/schemas", response_model=Dict[str, Any])
async def get_event_schemas():
    """Retrieve canonical schema definitions for standard customer events."""
    return {"schemas": STANDARD_EVENT_SCHEMAS}
