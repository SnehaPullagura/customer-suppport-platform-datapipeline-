"""
SQLAlchemy ORM Models for Ingested Customer Events, Event Schemas, Logs, and Dead-Letter Queue.
"""

import uuid
from datetime import datetime, timezone
from typing import Any, Dict, Optional
from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.common.database import Base, TimestampMixin
from backend.common.types import EventType


class CustomerEvent(Base, TimestampMixin):
    """Canonical Ingested Customer Behavior / Lifecycle Event."""
    __tablename__ = "customer_events"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    event_id: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    event_type: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    customer_id: Mapped[Optional[str]] = mapped_column(String(100), index=True, nullable=True)  # Unified or external ID
    anonymous_id: Mapped[Optional[str]] = mapped_column(String(100), index=True, nullable=True)
    session_id: Mapped[Optional[str]] = mapped_column(String(100), index=True, nullable=True)
    source_name: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    event_timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True, nullable=False)
    properties: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    user_context: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)  # IP, User-Agent, Device
    event_metadata: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
    is_processed: Mapped[bool] = mapped_column(Boolean, default=False, index=True, nullable=False)
    processing_error: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    __table_args__ = (
        Index("ix_customer_events_cust_ts", "customer_id", "event_timestamp"),
        Index("ix_customer_events_type_ts", "event_type", "event_timestamp"),
    )


class EventSchemaDefinition(Base, TimestampMixin):
    """Schema contracts and validation rules for event types."""
    __tablename__ = "event_schema_definitions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    event_type: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    json_schema: Mapped[Dict[str, Any]] = mapped_column(JSON, nullable=False)
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    is_strict: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class EventIngestionLog(Base, TimestampMixin):
    """Audit log for ingestion batch and stream statistics."""
    __tablename__ = "event_ingestion_logs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    batch_id: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    source_name: Mapped[str] = mapped_column(String(100), nullable=False)
    mode: Mapped[str] = mapped_column(String(50), nullable=False)  # BATCH or STREAMING
    records_received: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_validated: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_rejected: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    duration_ms: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    error_summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)


class DeadLetterRecord(Base, TimestampMixin):
    """Quarantined invalid payloads, unparsable events, or processing failure records."""
    __tablename__ = "dead_letter_records"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    source_name: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    raw_payload: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, nullable=True)
    raw_string: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    failure_stage: Mapped[str] = mapped_column(String(100), nullable=False)  # INGESTION, VALIDATION, TRANSFORMATION, IDENTITY
    error_code: Mapped[str] = mapped_column(String(100), nullable=False)
    error_message: Mapped[str] = mapped_column(Text, nullable=False)
    retry_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    is_resolved: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    resolution_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
