"""
Consent Management & Right to be Forgotten REST API Router (/api/v1/consent).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, EmailStr
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import ConsentPurpose, ConsentStatus, UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.auth import User
from backend.services.consent.consent_service import ConsentService

router = APIRouter(prefix="/consent", tags=["Consent Management (GDPR/CCPA)"])


class UpdateConsentDTO(BaseModel):
    customer_id: str
    purpose_code: str
    status: ConsentStatus
    collected_via: Optional[str] = "WEB_PORTAL"
    reason: Optional[str] = None


class RightToBeForgottenDTO(BaseModel):
    customer_id: str
    requester_email: EmailStr


@router.post("", response_model=Dict[str, Any])
async def update_consent(
    req: UpdateConsentDTO,
    request: Request,
    db: AsyncSession = Depends(get_db),
):
    """Update or record customer consent preference with audit history."""
    client_ip = request.client.host if request.client else None
    user_agent = request.headers.get("user-agent")

    consent = await ConsentService.update_consent(
        session=db,
        unified_customer_id=req.customer_id,
        purpose_code=req.purpose_code,
        status=req.status,
        collected_via=req.collected_via or "WEB_PORTAL",
        reason=req.reason,
        ip_address=client_ip,
        user_agent=user_agent,
    )
    return {
        "status": "success",
        "customer_id": consent.unified_customer_id,
        "purpose": consent.purpose_code,
        "consent_status": consent.status,
    }


@router.get("/verify", response_model=Dict[str, Any])
async def verify_consent(
    customer_id: str,
    purpose: str,
    db: AsyncSession = Depends(get_db),
):
    """Verify if a customer has opted in for a specific purpose."""
    is_opted_in = await ConsentService.verify_consent(db, customer_id, purpose)
    return {"customer_id": customer_id, "purpose": purpose, "has_consent": is_opted_in}


@router.post("/right-to-be-forgotten", response_model=Dict[str, Any])
async def right_to_be_forgotten(
    req: RightToBeForgottenDTO,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN)),
    db: AsyncSession = Depends(get_db),
):
    """Execute GDPR Article 17 Erasure request."""
    ticket = await ConsentService.process_right_to_be_forgotten(
        session=db,
        unified_customer_id=req.customer_id,
        requester_email=req.requester_email,
        performed_by=current_user.email,
    )
    return {
        "ticket_id": ticket.id,
        "status": ticket.status,
        "customer_id": ticket.unified_customer_id,
        "completed_at": ticket.completed_at.isoformat() if ticket.completed_at else None,
    }
