"""
User Management and RBAC REST API Router (/api/v1/users).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, EmailStr
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_perm, require_roles
from backend.models.auth import User
from backend.services.users.user_service import UserService

router = APIRouter(prefix="/users", tags=["Users & RBAC Administration"])


class CreateServiceAccountRequest(BaseModel):
    name: str
    description: Optional[str] = None
    role: Optional[UserRole] = UserRole.DATA_ENGINEER


class GenerateAPIKeyRequest(BaseModel):
    name: str
    user_id: Optional[str] = None
    service_account_id: Optional[str] = None
    expires_in_days: int = 365


@router.get("", response_model=Dict[str, Any])
async def list_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    role: Optional[str] = None,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """List platform users."""
    users, total = await UserService.list_users(db, skip=skip, limit=limit, role=role)
    return {
        "total": total,
        "items": [
            {
                "id": u.id,
                "email": u.email,
                "full_name": u.full_name,
                "role": u.primary_role,
                "is_active": u.is_active,
                "created_at": u.created_at.isoformat(),
            }
            for u in users
        ],
    }


@router.get("/roles", response_model=List[Dict[str, Any]])
async def list_roles(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all available platform RBAC roles."""
    roles = await UserService.list_roles(db)
    return [{"id": r.id, "name": r.name, "description": r.description} for r in roles]


@router.post("/service-accounts", response_model=Dict[str, Any])
async def create_service_account(
    req: CreateServiceAccountRequest,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN)),
    db: AsyncSession = Depends(get_db),
):
    """Create a new service account for pipeline workers."""
    sa = await UserService.create_service_account(
        session=db,
        name=req.name,
        description=req.description,
        role=req.role or UserRole.DATA_ENGINEER,
        created_by_user_id=current_user.id,
    )
    return {"id": sa.id, "name": sa.name, "role": sa.role}


@router.post("/api-keys", response_model=Dict[str, Any])
async def generate_api_key(
    req: GenerateAPIKeyRequest,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN)),
    db: AsyncSession = Depends(get_db),
):
    """Generate and return a new API key."""
    api_key_obj, raw_key = await UserService.generate_api_key_for_entity(
        session=db,
        name=req.name,
        user_id=req.user_id,
        service_account_id=req.service_account_id,
        expires_in_days=req.expires_in_days,
    )
    return {
        "id": api_key_obj.id,
        "name": api_key_obj.name,
        "api_key": raw_key,  # Returned only on creation
        "key_prefix": api_key_obj.key_prefix,
        "expires_at": api_key_obj.expires_at.isoformat() if api_key_obj.expires_at else None,
    }
