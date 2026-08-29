"""
SQLAlchemy ORM Models for Data Sources, Connector Configurations, Schemas, and Sync Schedules.
"""

import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional
from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.common.database import Base, TimestampMixin
from backend.common.types import SourceHealthStatus, SourceType, SyncFrequency


class DataSource(Base, TimestampMixin):
    """Registered external customer data source."""
    __tablename__ = "data_sources"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    source_type: Mapped[str] = mapped_column(String(50), nullable=False)
    owner: Mapped[str] = mapped_column(String(100), default="data-engineering", nullable=False)
    is_enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    health_status: Mapped[str] = mapped_column(String(50), default=SourceHealthStatus.UNKNOWN.value, nullable=False)
    last_synced_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    last_health_check_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    health_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    tags: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)

    # Relationships
    connector_config: Mapped[Optional["ConnectorConfig"]] = relationship("ConnectorConfig", back_populates="data_source", uselist=False, cascade="all, delete-orphan")
    schemas: Mapped[List["SourceSchema"]] = relationship("SourceSchema", back_populates="data_source", cascade="all, delete-orphan")
    sync_schedule: Mapped[Optional["SyncSchedule"]] = relationship("SyncSchedule", back_populates="data_source", uselist=False, cascade="all, delete-orphan")


class ConnectorConfig(Base, TimestampMixin):
    """Connection credentials and configuration properties for a data source."""
    __tablename__ = "connector_configs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    data_source_id: Mapped[str] = mapped_column(String(36), ForeignKey("data_sources.id", ondelete="CASCADE"), unique=True, nullable=False)
    connector_type: Mapped[str] = mapped_column(String(50), nullable=False)
    host: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    port: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    database_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    username: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    encrypted_secret: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # Password / API Key
    base_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    endpoint_path: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    auth_type: Mapped[str] = mapped_column(String(50), default="NONE", nullable=False)  # NONE, BASIC, BEARER, API_KEY, OAUTH2
    connection_params: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
    retry_limit: Mapped[int] = mapped_column(Integer, default=3, nullable=False)
    timeout_seconds: Mapped[int] = mapped_column(Integer, default=30, nullable=False)

    data_source: Mapped["DataSource"] = relationship("DataSource", back_populates="connector_config")


class SourceSchema(Base, TimestampMixin):
    """Discovered or manually specified schema for a data source table/stream/endpoint."""
    __tablename__ = "source_schemas"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    data_source_id: Mapped[str] = mapped_column(String(36), ForeignKey("data_sources.id", ondelete="CASCADE"), index=True, nullable=False)
    schema_name: Mapped[str] = mapped_column(String(150), nullable=False)
    entity_name: Mapped[str] = mapped_column(String(150), nullable=False)  # e.g., 'customers', 'orders'
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    raw_schema_definition: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    data_source: Mapped["DataSource"] = relationship("DataSource", back_populates="schemas")
    fields: Mapped[List["SourceField"]] = relationship("SourceField", back_populates="schema", cascade="all, delete-orphan")


class SourceField(Base, TimestampMixin):
    """Field definition within a discovered schema."""
    __tablename__ = "source_fields"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    schema_id: Mapped[str] = mapped_column(String(36), ForeignKey("source_schemas.id", ondelete="CASCADE"), index=True, nullable=False)
    field_name: Mapped[str] = mapped_column(String(150), nullable=False)
    field_type: Mapped[str] = mapped_column(String(50), nullable=False)  # string, integer, float, boolean, datetime, json
    is_nullable: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_primary_key: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_pii: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    canonical_mapping: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)  # e.g., 'email', 'phone'
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    schema: Mapped["SourceSchema"] = relationship("SourceSchema", back_populates="fields")


class SyncSchedule(Base, TimestampMixin):
    """Synchronization recurrence schedule for automated source ingestion."""
    __tablename__ = "sync_schedules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    data_source_id: Mapped[str] = mapped_column(String(36), ForeignKey("data_sources.id", ondelete="CASCADE"), unique=True, nullable=False)
    frequency: Mapped[str] = mapped_column(String(50), default=SyncFrequency.DAILY.value, nullable=False)
    cron_expression: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    next_run_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    last_run_status: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    batch_size: Mapped[int] = mapped_column(Integer, default=1000, nullable=False)

    data_source: Mapped["DataSource"] = relationship("DataSource", back_populates="sync_schedule")
