"""
System Notifications & Alert Incidents REST API Router (/api/v1/notifications).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.gateway.dependencies import get_current_user, get_db
from backend.models.audit import AlertIncident, SystemNotification
from backend.models.auth import User
from backend.services.notification.notification_service import NotificationService

router = APIRouter(prefix="/notifications", tags=["Notifications & Alerts"])


@router.get("", response_model=List[Dict[str, Any]])
async def list_notifications(
    is_read: Optional[bool] = None,
    limit: int = Query(50, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List in-app notifications for user."""
    notifs = await NotificationService.list_notifications(
        session=db,
        user_id=current_user.id,
        is_read=is_read,
        limit=limit,
    )
    return [
        {
            "id": n.id,
            "title": n.title,
            "message": n.message,
            "type": n.notification_type,
            "is_read": n.is_read,
            "action_url": n.action_url,
            "created_at": n.created_at.isoformat(),
        }
        for n in notifs
    ]


@router.get("/alerts", response_model=List[Dict[str, Any]])
async def list_alert_incidents(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List active operational system alert incidents."""
    res = await db.execute(select(AlertIncident).order_by(AlertIncident.triggered_at.desc()).limit(50))
    alerts = list(res.scalars().all())
    return [
        {
            "id": a.id,
            "title": a.title,
            "severity": a.severity,
            "source": a.source_module,
            "status": a.status,
            "details": a.incident_details,
            "triggered_at": a.triggered_at.isoformat(),
        }
        for a in alerts
    ]
