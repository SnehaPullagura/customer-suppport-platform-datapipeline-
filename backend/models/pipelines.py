"""
SQLAlchemy ORM Models for Pipelines, Pipeline Steps, Runs, Step Execution Logs, and Schedules.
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
from backend.common.types import PipelineRunStatus, PipelineStatus


class Pipeline(Base, TimestampMixin):
    """Data processing DAG pipeline definition."""
    __tablename__ = "pipelines"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(50), default=PipelineStatus.ACTIVE.value, nullable=False)
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    dag_configuration: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)  # Nodes, Edges, Parameters
    timeout_seconds: Mapped[int] = mapped_column(Integer, default=3600, nullable=False)
    max_retries: Mapped[int] = mapped_column(Integer, default=3, nullable=False)
    created_by: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    # Relationships
    steps: Mapped[List["PipelineStep"]] = relationship("PipelineStep", back_populates="pipeline", cascade="all, delete-orphan", order_by="PipelineStep.step_order")
    runs: Mapped[List["PipelineRun"]] = relationship("PipelineRun", back_populates="pipeline", cascade="all, delete-orphan")
    schedule: Mapped[Optional["PipelineSchedule"]] = relationship("PipelineSchedule", back_populates="pipeline", uselist=False, cascade="all, delete-orphan")


class PipelineStep(Base, TimestampMixin):
    """An individual execution node in the pipeline DAG."""
    __tablename__ = "pipeline_steps"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pipeline_id: Mapped[str] = mapped_column(String(36), ForeignKey("pipelines.id", ondelete="CASCADE"), index=True, nullable=False)
    step_name: Mapped[str] = mapped_column(String(150), nullable=False)
    step_type: Mapped[str] = mapped_column(String(100), nullable=False)  # EXTRACT, VALIDATE, TRANSFORM, ENRICH, IDENTITY_RESOLVE, PROFILE_UPDATE, ACTIVATE
    step_order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    depends_on_steps: Mapped[Optional[List[str]]] = mapped_column(JSON, default=list, nullable=True)  # List of prerequisite step names
    configuration: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    is_enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    pipeline: Mapped["Pipeline"] = relationship("Pipeline", back_populates="steps")


class PipelineRun(Base, TimestampMixin):
    """An instance of a pipeline DAG execution."""
    __tablename__ = "pipeline_runs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pipeline_id: Mapped[str] = mapped_column(String(36), ForeignKey("pipelines.id", ondelete="CASCADE"), index=True, nullable=False)
    run_status: Mapped[str] = mapped_column(String(50), default=PipelineRunStatus.QUEUED.value, index=True, nullable=False)
    trigger_type: Mapped[str] = mapped_column(String(50), default="MANUAL", nullable=False)  # MANUAL, SCHEDULED, EVENT_TRIGGERED
    started_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    duration_seconds: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    records_read: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_processed: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_rejected: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_written: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    error_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    execution_metrics: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)

    pipeline: Mapped["Pipeline"] = relationship("Pipeline", back_populates="runs")
    step_logs: Mapped[List["PipelineStepLog"]] = relationship("PipelineStepLog", back_populates="pipeline_run", cascade="all, delete-orphan")


class PipelineStepLog(Base, TimestampMixin):
    """Execution metrics and log output for a specific pipeline step run."""
    __tablename__ = "pipeline_step_logs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pipeline_run_id: Mapped[str] = mapped_column(String(36), ForeignKey("pipeline_runs.id", ondelete="CASCADE"), index=True, nullable=False)
    step_name: Mapped[str] = mapped_column(String(150), nullable=False)
    step_type: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    duration_ms: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_in: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_out: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    log_output: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    pipeline_run: Mapped["PipelineRun"] = relationship("PipelineRun", back_populates="step_logs")


class PipelineSchedule(Base, TimestampMixin):
    """Cron-based scheduler for automated recurring pipeline executions."""
    __tablename__ = "pipeline_schedules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pipeline_id: Mapped[str] = mapped_column(String(36), ForeignKey("pipelines.id", ondelete="CASCADE"), unique=True, nullable=False)
    cron_expression: Mapped[str] = mapped_column(String(100), nullable=False)  # e.g., '0 2 * * *'
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    next_execution_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    last_executed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    pipeline: Mapped["Pipeline"] = relationship("Pipeline", back_populates="schedule")
