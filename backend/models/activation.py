"""
SQLAlchemy ORM Models for Audience Management, Activation Destinations, Executions, and Delivery Logs.
"""

import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional
from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.common.database import Base, TimestampMixin
from backend.common.types import ActivationDestinationType


class ActivationDestination(Base, TimestampMixin):
    """External destination configured to receive customer cohorts or event triggers."""
    __tablename__ = "activation_destinations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    destination_type: Mapped[str] = mapped_column(String(50), default=ActivationDestinationType.WEBHOOK.value, nullable=False)
    target_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    http_method: Mapped[str] = mapped_column(String(10), default="POST", nullable=False)
    auth_config: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)  # Headers, API Keys, Tokens
    payload_template: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)  # JSON template for transformation
    batch_size: Mapped[int] = mapped_column(Integer, default=500, nullable=False)
    rate_limit_per_second: Mapped[int] = mapped_column(Integer, default=50, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    audiences: Mapped[List["Audience"]] = relationship("Audience", back_populates="destination")
    executions: Mapped[List["ActivationExecution"]] = relationship("ActivationExecution", back_populates="destination", cascade="all, delete-orphan")


class Audience(Base, TimestampMixin):
    """Audience cohort linked to a segment and targeted for export to a destination."""
    __tablename__ = "audiences"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    segment_id: Mapped[str] = mapped_column(String(36), ForeignKey("segments.id", ondelete="CASCADE"), index=True, nullable=False)
    destination_id: Mapped[str] = mapped_column(String(36), ForeignKey("activation_destinations.id", ondelete="CASCADE"), index=True, nullable=False)
    sync_frequency: Mapped[str] = mapped_column(String(50), default="HOURLY", nullable=False)  # REALTIME, HOURLY, DAILY, MANUAL
    cron_expression: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    last_synced_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    current_size: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    destination: Mapped["ActivationDestination"] = relationship("ActivationDestination", back_populates="audiences")
    members: Mapped[List["AudienceMember"]] = relationship("AudienceMember", back_populates="audience", cascade="all, delete-orphan")
    executions: Mapped[List["ActivationExecution"]] = relationship("ActivationExecution", back_populates="audience", cascade="all, delete-orphan")


class AudienceMember(Base, TimestampMixin):
    """Member snapshot within an audience export."""
    __tablename__ = "audience_members"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    audience_id: Mapped[str] = mapped_column(String(36), ForeignKey("audiences.id", ondelete="CASCADE"), index=True, nullable=False)
    unified_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    sync_status: Mapped[str] = mapped_column(String(50), default="SYNCED", nullable=False)  # SYNCED, PENDING, FAILED
    last_exported_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    audience: Mapped["Audience"] = relationship("Audience", back_populates="members")

    __table_args__ = (
        Index("ix_aud_member_aud_cust", "audience_id", "unified_customer_id", unique=True),
    )


class ActivationExecution(Base, TimestampMixin):
    """An execution run of an audience activation job."""
    __tablename__ = "activation_executions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    audience_id: Mapped[str] = mapped_column(String(36), ForeignKey("audiences.id", ondelete="CASCADE"), index=True, nullable=False)
    destination_id: Mapped[str] = mapped_column(String(36), ForeignKey("activation_destinations.id", ondelete="CASCADE"), index=True, nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="RUNNING", nullable=False)  # RUNNING, COMPLETED, FAILED, RETRYING
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    duration_ms: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_total: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_sent: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_failed: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    audience: Mapped["Audience"] = relationship("Audience", back_populates="executions")
    destination: Mapped["ActivationDestination"] = relationship("ActivationDestination", back_populates="executions")
    delivery_logs: Mapped[List["DeliveryLog"]] = relationship("DeliveryLog", back_populates="execution", cascade="all, delete-orphan")


class DeliveryLog(Base, TimestampMixin):
    """Granular delivery log for each batch or single customer delivery payload."""
    __tablename__ = "delivery_logs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    execution_id: Mapped[str] = mapped_column(String(36), ForeignKey("activation_executions.id", ondelete="CASCADE"), index=True, nullable=False)
    batch_index: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    record_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    http_status_code: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    latency_ms: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    response_body: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    error_detail: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    execution: Mapped["ActivationExecution"] = relationship("ActivationExecution", back_populates="delivery_logs")
