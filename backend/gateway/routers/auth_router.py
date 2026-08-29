"""
Authentication & Session REST API Router (/api/v1/auth).
"""

from typing import Any, Dict, Optional
from fastapi import APIRouter, Depends, Header, Request
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import UserRole
from backend.gateway.dependencies import get_current_user, get_db
from backend.models.auth import User
from backend.services.identity.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Identity & Access Management"])


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    full_name: str
    role: Optional[UserRole] = UserRole.BUSINESS_USER


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


class AuthTokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user_id: str
    email: str
    role: str
    full_name: str


@router.post("/register", response_model=Dict[str, Any])
async def register(req: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """Register a new platform user."""
    user = await AuthService.register_user(
        session=db,
        email=req.email,
        password=req.password,
        full_name=req.full_name,
        role=req.role or UserRole.BUSINESS_USER,
    )
    return {
        "status": "success",
        "message": "User registered successfully",
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.primary_role,
        },
    }


@router.post("/login", response_model=AuthTokenResponse)
async def login(
    req: LoginRequest,
    request: Request,
    db: AsyncSession = Depends(get_db),
):
    """Authenticate with email and password and receive JWT tokens."""
    client_ip = request.client.host if request.client else None
    user_agent = request.headers.get("user-agent")

    user, access_token, refresh_token = await AuthService.authenticate_user(
        session=db,
        email=req.email,
        password=req.password,
        ip_address=client_ip,
        user_agent=user_agent,
    )
    return AuthTokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        user_id=user.id,
        email=user.email,
        role=user.primary_role,
        full_name=user.full_name,
    )


@router.post("/refresh", response_model=Dict[str, str])
async def refresh_tokens(req: RefreshRequest, db: AsyncSession = Depends(get_db)):
    """Rotate and refresh access token."""
    new_access, new_refresh = await AuthService.refresh_access_token(db, req.refresh_token)
    return {
        "access_token": new_access,
        "refresh_token": new_refresh,
        "token_type": "bearer",
    }


@router.get("/me", response_model=Dict[str, Any])
async def get_current_user_profile(current_user: User = Depends(get_current_user)):
    """Get profile and permissions of authenticated caller."""
    perms = [p.code for r in current_user.roles for p in r.permissions] if hasattr(current_user, "roles") else []
    return {
        "id": current_user.id,
        "email": current_user.email,
        "full_name": current_user.full_name,
        "role": current_user.primary_role,
        "is_superuser": current_user.is_superuser,
        "permissions": perms,
    }


@router.post("/logout", response_model=Dict[str, str])
async def logout(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    """Revoke all active sessions for current user."""
    await AuthService.revoke_user_sessions(db, current_user.id)
    return {"status": "success", "message": "Logged out successfully."}
