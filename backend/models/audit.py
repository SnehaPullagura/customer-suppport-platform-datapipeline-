"""
SQLAlchemy ORM Models for System Audit Trails, Alert Incidents, and Notifications.
"""

import uuid
from datetime import datetime
from typing import Any, Dict, Optional
from sqlalchemy import (
    Boolean,
    DateTime,
    Index,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.common.database import Base, TimestampMixin
from backend.common.types import AuditAction


class AuditEventLog(Base, TimestampMixin):
    """Immutable audit trail for all platform governance, pipeline, identity, and security operations."""
    __tablename__ = "audit_event_logs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    actor_id: Mapped[Optional[str]] = mapped_column(String(36), index=True, nullable=True)
    actor_name: Mapped[str] = mapped_column(String(150), default="SYSTEM", nullable=False)
    actor_role: Mapped[str] = mapped_column(String(50), default="SYSTEM", nullable=False)
    action: Mapped[str] = mapped_column(String(100), index=True, nullable=False)  # AuditAction enum value
    resource_type: Mapped[str] = mapped_column(String(100), index=True, nullable=False)  # SOURCE, PIPELINE, PROFILE, IDENTITY, SEGMENT
    resource_id: Mapped[Optional[str]] = mapped_column(String(100), index=True, nullable=True)
    occurred_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True, nullable=False)
    previous_state: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
    new_state: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    correlation_id: Mapped[Optional[str]] = mapped_column(String(100), index=True, nullable=True)
    details: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)


class AlertIncident(Base, TimestampMixin):
    """Triggered operational alerts, pipeline failures, or data quality breaches."""
    __tablename__ = "alert_incidents"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    severity: Mapped[str] = mapped_column(String(50), default="HIGH", nullable=False)  # CRITICAL, HIGH, MEDIUM, LOW
    source_module: Mapped[str] = mapped_column(String(100), nullable=False)  # INGESTION, PIPELINE, QUALITY, IDENTITY
    incident_details: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="OPEN", nullable=False)  # OPEN, ACKNOWLEDGED, RESOLVED
    triggered_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    resolved_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    resolved_by: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)


class SystemNotification(Base, TimestampMixin):
    """User notifications delivered to UI notification center or dispatched via webhook/email."""
    __tablename__ = "system_notifications"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    recipient_user_id: Mapped[Optional[str]] = mapped_column(String(36), index=True, nullable=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    message: Mapped[str] = mapped_column(Text, nullable=False)
    notification_type: Mapped[str] = mapped_column(String(50), default="INFO", nullable=False)  # INFO, SUCCESS, WARNING, ERROR
    is_read: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    action_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    metadata_payload: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
