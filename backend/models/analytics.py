"""
SQLAlchemy ORM Models for Analytics Cohorts, Funnel Definitions, Platform Metric Aggregates, and Lifetime Metrics.
"""

import uuid
from datetime import datetime, date
from typing import Any, Dict, List, Optional
from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.common.database import Base, TimestampMixin


class AnalyticsCohort(Base, TimestampMixin):
    """Customer retention and behavior cohort tracking."""
    __tablename__ = "analytics_cohorts"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    cohort_period_type: Mapped[str] = mapped_column(String(20), default="MONTHLY", nullable=False)  # DAILY, WEEKLY, MONTHLY
    initial_event: Mapped[str] = mapped_column(String(100), default="signup", nullable=False)
    returning_event: Mapped[str] = mapped_column(String(100), default="purchase", nullable=False)
    cohort_data: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)  # Retention matrix values
    last_computed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class FunnelDefinition(Base, TimestampMixin):
    """Multi-step customer conversion funnel definition."""
    __tablename__ = "funnel_definitions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    steps: Mapped[List[Dict[str, Any]]] = mapped_column(JSON, default=list, nullable=False)  # List of ordered steps with event_type and filters
    window_hours: Mapped[int] = mapped_column(Integer, default=24, nullable=False)
    latest_results: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
    last_analyzed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class MetricAggregate(Base, TimestampMixin):
    """Daily or hourly pre-aggregated system metrics (throughput, error rates, latencies)."""
    __tablename__ = "metric_aggregates"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    metric_name: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    dimension_key: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    dimension_value: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    time_bucket: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True, nullable=False)
    metric_value: Mapped[float] = mapped_column(Float, nullable=False)
    sample_count: Mapped[int] = mapped_column(Integer, default=1, nullable=False)

    __table_args__ = (
        Index("ix_metric_agg_lookup", "metric_name", "dimension_key", "dimension_value", "time_bucket", unique=True),
    )


class CustomerLifetimeMetric(Base, TimestampMixin):
    """Pre-calculated customer RFM scores, lifetime orders, days active, and predicted CLV."""
    __tablename__ = "customer_lifetime_metrics"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    unified_customer_id: Mapped[str] = mapped_column(String(36), unique=True, index=True, nullable=False)
    recency_days: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    frequency_order_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    monetary_total_spend: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    rfm_score: Mapped[str] = mapped_column(String(10), default="111", nullable=False)  # e.g., '555' (Champions)
    rfm_segment_label: Mapped[str] = mapped_column(String(50), default="New Customer", nullable=False)
    churn_probability: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    predicted_next_order_days: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    calculated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
