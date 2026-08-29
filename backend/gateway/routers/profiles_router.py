"""
Customer Profiles & Customer 360 REST API Router (/api/v1/profiles).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import UserRole
from backend.gateway.dependencies import get_current_user, get_db
from backend.models.auth import User
from backend.services.customer360.customer360_service import Customer360Service
from backend.services.governance.governance_service import GovernanceService
from backend.services.profiles.profile_service import ProfileService

router = APIRouter(prefix="/profiles", tags=["Customer 360 & Profiles"])


class UpdateProfileDTO(BaseModel):
    attributes: Dict[str, Any]


@router.get("", response_model=Dict[str, Any])
async def search_customer_profiles(
    q: Optional[str] = None,
    min_ltv: Optional[float] = None,
    status: Optional[str] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Search unified customer profiles with PII role-based masking."""
    profiles, total = await ProfileService.search_profiles(
        session=db,
        query_str=q,
        min_ltv=min_ltv,
        status=status,
        skip=skip,
        limit=limit,
    )
    user_role_enum = UserRole(current_user.primary_role)

    items = []
    for p in profiles:
        raw_dict = {
            "customer_id": p.unified_customer_id,
            "email": p.primary_email,
            "phone": p.primary_phone,
            "first_name": p.first_name,
            "last_name": p.last_name,
            "full_name": p.full_name,
            "lifetime_value": p.lifetime_value,
            "total_orders_count": p.total_orders_count,
            "status": p.status,
            "last_seen_at": p.last_seen_at.isoformat(),
        }
        masked = GovernanceService.apply_pii_masking_to_record(raw_dict, user_role_enum)
        items.append(masked)

    return {"total": total, "items": items}


@router.get("/{customer_id}", response_model=Dict[str, Any])
async def get_customer_360_view(
    customer_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve full Customer 360 unified view."""
    c360 = await Customer360Service.get_customer_360(db, customer_id)
    # Log access for governance audit
    await GovernanceService.log_access(
        session=db,
        actor_name=current_user.full_name,
        actor_role=current_user.primary_role,
        action="VIEW_CUSTOMER_360",
        resource_type="CUSTOMER_PROFILE",
        user_id=current_user.id,
        resource_id=customer_id,
    )
    return c360


@router.get("/{customer_id}/timeline", response_model=Dict[str, Any])
async def get_customer_journey_timeline(
    customer_id: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve chronological journey timeline for a customer."""
    timeline, total = await Customer360Service.get_customer_timeline(
        session=db,
        unified_customer_id=customer_id,
        skip=skip,
        limit=limit,
    )
    return {"customer_id": customer_id, "total_events": total, "timeline": timeline}


@router.patch("/{customer_id}", response_model=Dict[str, Any])
async def update_customer_attributes(
    customer_id: str,
    req: UpdateProfileDTO,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Update profile attributes."""
    profile = await ProfileService.update_profile_attributes(db, customer_id, req.attributes)
    return {"status": "success", "customer_id": profile.unified_customer_id}
