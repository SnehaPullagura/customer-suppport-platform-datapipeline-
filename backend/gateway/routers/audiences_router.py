"""
Audience Management REST API Router (/api/v1/audiences).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.activation import Audience
from backend.models.auth import User
from backend.services.audience.audience_service import AudienceService

router = APIRouter(prefix="/audiences", tags=["Audience Management"])


class CreateAudienceDTO(BaseModel):
    name: str = Field(min_length=2)
    segment_id: str
    destination_id: str
    sync_frequency: Optional[str] = "HOURLY"
    cron_expression: Optional[str] = None
    description: Optional[str] = None


@router.get("", response_model=List[Dict[str, Any]])
async def list_audiences(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all configured audience cohorts."""
    res = await db.execute(select(Audience).order_by(Audience.created_at.desc()))
    audiences = list(res.scalars().all())
    return [
        {
            "id": a.id,
            "name": a.name,
            "segment_id": a.segment_id,
            "destination_id": a.destination_id,
            "sync_frequency": a.sync_frequency,
            "current_size": a.current_size,
            "is_active": a.is_active,
            "last_synced_at": a.last_synced_at.isoformat() if a.last_synced_at else None,
        }
        for a in audiences
    ]


@router.post("", response_model=Dict[str, Any])
async def create_audience(
    req: CreateAudienceDTO,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.MARKETING_USER)),
    db: AsyncSession = Depends(get_db),
):
    """Create a new Audience linking a segment to a destination."""
    audience = await AudienceService.create_audience(
        session=db,
        name=req.name,
        segment_id=req.segment_id,
        destination_id=req.destination_id,
        sync_frequency=req.sync_frequency or "HOURLY",
        cron_expression=req.cron_expression,
        description=req.description,
    )
    return {"id": audience.id, "name": audience.name, "segment_id": audience.segment_id}
