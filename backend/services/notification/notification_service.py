"""
Enterprise Alerting and Notification Service.
Creates system alert incidents, routes messages to users, and dispatches external webhooks for SLA or error breaches.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.logging import logger
from backend.models.audit import AlertIncident, SystemNotification


class NotificationService:
    """Service layer for platform alerts, incidents, and notifications."""

    @staticmethod
    async def trigger_alert(
        session: AsyncSession,
        title: str,
        source_module: str,
        incident_details: Dict[str, Any],
        severity: str = "HIGH",
    ) -> AlertIncident:
        """Create and persist an operational alert incident."""
        incident = AlertIncident(
            title=title.strip(),
            severity=severity.upper(),
            source_module=source_module.upper(),
            incident_details=incident_details,
            status="OPEN",
            triggered_at=datetime.now(timezone.utc),
        )
        session.add(incident)
        await session.flush()
        logger.warning(f"ALERT [{severity}] from {source_module}: {title}", extra={"details": incident_details})
        return incident

    @staticmethod
    async def send_notification(
        session: AsyncSession,
        title: str,
        message: str,
        notification_type: str = "INFO",
        recipient_user_id: Optional[str] = None,
        action_url: Optional[str] = None,
        metadata_payload: Optional[Dict[str, Any]] = None,
    ) -> SystemNotification:
        """Send an in-app notification to a user or platform broadcast."""
        notif = SystemNotification(
            recipient_user_id=recipient_user_id,
            title=title.strip(),
            message=message.strip(),
            notification_type=notification_type.upper(),
            is_read=False,
            action_url=action_url,
            metadata_payload=metadata_payload or {},
        )
        session.add(notif)
        await session.flush()
        return notif

    @staticmethod
    async def list_notifications(
        session: AsyncSession,
        user_id: Optional[str] = None,
        is_read: Optional[bool] = None,
        limit: int = 50,
    ) -> List[SystemNotification]:
        """List notifications for notification center."""
        query = select(SystemNotification)
        if user_id:
            query = query.where(
                (SystemNotification.recipient_user_id == user_id) | (SystemNotification.recipient_user_id == None)
            )
        if is_read is not None:
            query = query.where(SystemNotification.is_read == is_read)

        res = await session.execute(query.order_by(SystemNotification.created_at.desc()).limit(limit))
        return list(res.scalars().all())
