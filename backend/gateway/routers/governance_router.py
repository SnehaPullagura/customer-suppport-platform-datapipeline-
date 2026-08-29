"""
Data Governance, Masking, and Access Audit REST API Router (/api/v1/governance).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.auth import User
from backend.models.governance import AccessAuditLog, DataPolicy, MaskingRule, RetentionPolicy

router = APIRouter(prefix="/governance", tags=["Data Governance & Compliance"])


@router.get("/policies", response_model=List[Dict[str, Any]])
async def list_policies(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List data governance compliance policies (GDPR, CCPA, Retention)."""
    res = await db.execute(select(DataPolicy))
    policies = list(res.scalars().all())
    return [
        {
            "id": p.id,
            "name": p.name,
            "type": p.policy_type,
            "classification_level": p.classification_level,
            "enforcement_action": p.enforcement_action,
            "is_active": p.is_active,
        }
        for p in policies
    ]


@router.get("/masking-rules", response_model=List[Dict[str, Any]])
async def list_masking_rules(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List dynamic PII masking rules."""
    res = await db.execute(select(MaskingRule))
    rules = list(res.scalars().all())
    return [
        {
            "id": r.id,
            "field_name": r.field_name,
            "technique": r.masking_technique,
            "is_active": r.is_active,
        }
        for r in rules
    ]


@router.get("/audit-logs", response_model=Dict[str, Any])
async def list_access_audit_logs(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN)),
    db: AsyncSession = Depends(get_db),
):
    """List sensitive data access audit records."""
    res = await db.execute(select(AccessAuditLog).order_by(AccessAuditLog.created_at.desc()).offset(skip).limit(limit))
    logs = list(res.scalars().all())
    return {
        "count": len(logs),
        "items": [
            {
                "id": l.id,
                "actor": l.actor_name,
                "role": l.actor_role,
                "action": l.action,
                "resource_type": l.resource_type,
                "resource_id": l.resource_id,
                "timestamp": l.created_at.isoformat(),
            }
            for l in logs
        ],
    }
