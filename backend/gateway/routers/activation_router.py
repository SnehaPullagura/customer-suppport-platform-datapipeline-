"""
Activation & Destination Dispatcher REST API Router (/api/v1/activation).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import ActivationDestinationType, UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.activation import ActivationDestination, ActivationExecution
from backend.models.auth import User
from backend.services.activation.activation_service import ActivationService

router = APIRouter(prefix="/activation", tags=["Activation & Destinations"])


class CreateDestinationDTO(BaseModel):
    name: str = Field(min_length=2)
    destination_type: ActivationDestinationType
    target_url: Optional[str] = None
    http_method: Optional[str] = "POST"
    auth_config: Optional[Dict[str, Any]] = None
    batch_size: Optional[int] = 500
    description: Optional[str] = None


@router.get("/destinations", response_model=List[Dict[str, Any]])
async def list_destinations(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all configured activation destinations."""
    res = await db.execute(select(ActivationDestination).order_by(ActivationDestination.created_at.desc()))
    dests = list(res.scalars().all())
    return [
        {
            "id": d.id,
            "name": d.name,
            "type": d.destination_type,
            "target_url": d.target_url,
            "http_method": d.http_method,
            "batch_size": d.batch_size,
            "is_active": d.is_active,
        }
        for d in dests
    ]


@router.post("/destinations", response_model=Dict[str, Any])
async def create_destination(
    req: CreateDestinationDTO,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER, UserRole.MARKETING_USER)),
    db: AsyncSession = Depends(get_db),
):
    """Register a new downstream activation endpoint."""
    dest = await ActivationService.create_destination(
        session=db,
        name=req.name,
        destination_type=req.destination_type,
        target_url=req.target_url,
        http_method=req.http_method or "POST",
        auth_config=req.auth_config,
        batch_size=req.batch_size or 500,
        description=req.description,
    )
    return {"id": dest.id, "name": dest.name, "type": dest.destination_type}


@router.post("/audiences/{audience_id}/trigger", response_model=Dict[str, Any])
async def trigger_activation(
    audience_id: str,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.MARKETING_USER)),
    db: AsyncSession = Depends(get_db),
):
    """Trigger audience cohort delivery to downstream destination."""
    execution = await ActivationService.execute_audience_activation(db, audience_id)
    return {
        "execution_id": execution.id,
        "status": execution.status,
        "records_total": execution.records_total,
        "records_sent": execution.records_sent,
        "records_failed": execution.records_failed,
        "duration_ms": execution.duration_ms,
    }
