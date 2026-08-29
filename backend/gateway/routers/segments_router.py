"""
Segmentation & Dynamic Rule Engine REST API Router (/api/v1/segments).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import SegmentType, UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.auth import User
from backend.models.segmentation import Segment, SegmentMembership
from backend.services.audience.audience_service import AudienceService
from backend.services.segmentation.segmentation_engine import SegmentationEngine

router = APIRouter(prefix="/segments", tags=["Segmentation & Rules"])


class CreateSegmentDTO(BaseModel):
    name: str = Field(min_length=2)
    rule_expression: Dict[str, Any] = Field(
        ...,
        examples=[
            {
                "combinator": "AND",
                "rules": [
                    {"field": "lifetime_value", "operator": "GREATER_THAN", "value": 50000},
                    {"field": "total_orders_count", "operator": "GREATER_THAN", "value": 5},
                ],
            }
        ],
    )
    segment_type: Optional[SegmentType] = SegmentType.DYNAMIC
    description: Optional[str] = None
    tags: Optional[List[str]] = None


@router.get("", response_model=List[Dict[str, Any]])
async def list_segments(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all dynamic and static customer segments."""
    result = await db.execute(select(Segment).order_by(Segment.created_at.desc()))
    segments = list(result.scalars().all())
    return [
        {
            "id": s.id,
            "name": s.name,
            "description": s.description,
            "segment_type": s.segment_type,
            "member_count": s.member_count,
            "rule_expression": s.rule_expression,
            "last_recalculated_at": s.last_recalculated_at.isoformat() if s.last_recalculated_at else None,
            "created_at": s.created_at.isoformat(),
        }
        for s in segments
    ]


@router.post("", response_model=Dict[str, Any])
async def create_segment(
    req: CreateSegmentDTO,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.MARKETING_USER, UserRole.DATA_ANALYST)),
    db: AsyncSession = Depends(get_db),
):
    """Create a new segment definition."""
    segment = await SegmentationEngine.create_segment(
        session=db,
        name=req.name,
        rule_expression=req.rule_expression,
        segment_type=req.segment_type or SegmentType.DYNAMIC,
        description=req.description,
        tags=req.tags,
        created_by=current_user.email,
    )
    return {"id": segment.id, "name": segment.name, "member_count": segment.member_count}


@router.post("/{segment_id}/recalculate", response_model=Dict[str, Any])
async def recalculate_segment(
    segment_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Recalculate customer segment membership against profile dataset."""
    count = await SegmentationEngine.recalculate_segment_memberships(db, segment_id)
    return {"segment_id": segment_id, "updated_members_count": count}


@router.get("/{segment_id}/members", response_model=Dict[str, Any])
async def list_segment_members(
    segment_id: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List customer IDs belonging to a segment."""
    res = await db.execute(
        select(SegmentMembership)
        .where(SegmentMembership.segment_id == segment_id, SegmentMembership.is_active == True)
        .offset(skip)
        .limit(limit)
    )
    members = list(res.scalars().all())
    return {
        "segment_id": segment_id,
        "count": len(members),
        "customer_ids": [m.unified_customer_id for m in members],
    }


@router.get("/overlap", response_model=Dict[str, Any])
async def get_segment_overlap(
    segment_a_id: str = Query(...),
    segment_b_id: str = Query(...),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Calculate overlap intersection and Jaccard similarity index between two segments."""
    overlap = await AudienceService.calculate_audience_overlap(db, segment_a_id, segment_b_id)
    return overlap
