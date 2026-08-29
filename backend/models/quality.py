"""
SQLAlchemy ORM Models for Data Quality Rules, 6-Dimensional Quality Scores, and Anomaly Detection.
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
from backend.common.types import QualityDimension


class QualityRule(Base, TimestampMixin):
    """Data quality expectation rule evaluated on datasets and tables."""
    __tablename__ = "quality_rules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    target_dataset: Mapped[str] = mapped_column(String(100), index=True, nullable=False)  # e.g., 'customer_profiles', 'customer_events'
    target_field: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)
    dimension: Mapped[str] = mapped_column(String(50), default=QualityDimension.COMPLETENESS.value, nullable=False)
    rule_logic: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    min_acceptable_score: Mapped[float] = mapped_column(Float, default=0.90, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class DatasetQualityScore(Base, TimestampMixin):
    """Aggregate quality evaluation snapshot for a dataset."""
    __tablename__ = "dataset_quality_scores"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    dataset_name: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    evaluated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    overall_score: Mapped[float] = mapped_column(Float, nullable=False)  # 0.0 to 100.0
    total_records_evaluated: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    passed_rules_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    failed_rules_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="PASSED", nullable=False)  # PASSED, WARNING, FAILED

    dimension_scores: Mapped[List["DimensionScore"]] = relationship("DimensionScore", back_populates="dataset_score", cascade="all, delete-orphan")
    anomalies: Mapped[List["QualityAnomaly"]] = relationship("QualityAnomaly", back_populates="dataset_score", cascade="all, delete-orphan")


class DimensionScore(Base, TimestampMixin):
    """Score breakdown for one of the 6 Data Quality dimensions (Completeness, Accuracy, Validity, Consistency, Uniqueness, Freshness)."""
    __tablename__ = "dimension_scores"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    dataset_score_id: Mapped[str] = mapped_column(String(36), ForeignKey("dataset_quality_scores.id", ondelete="CASCADE"), index=True, nullable=False)
    dimension: Mapped[str] = mapped_column(String(50), nullable=False)
    score: Mapped[float] = mapped_column(Float, nullable=False)  # 0.0 to 100.0
    evaluated_fields_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    failing_fields: Mapped[Optional[List[str]]] = mapped_column(JSON, default=list, nullable=True)
    metrics_detail: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)

    dataset_score: Mapped["DatasetQualityScore"] = relationship("DatasetQualityScore", back_populates="dimension_scores")


class QualityAnomaly(Base, TimestampMixin):
    """Detected anomaly or sudden degradation in dataset quality metrics."""
    __tablename__ = "quality_anomalies"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    dataset_score_id: Mapped[str] = mapped_column(String(36), ForeignKey("dataset_quality_scores.id", ondelete="CASCADE"), index=True, nullable=False)
    dataset_name: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    field_name: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)
    dimension: Mapped[str] = mapped_column(String(50), nullable=False)
    metric_name: Mapped[str] = mapped_column(String(100), nullable=False)
    expected_value: Mapped[float] = mapped_column(Float, nullable=False)
    actual_value: Mapped[float] = mapped_column(Float, nullable=False)
    deviation_percent: Mapped[float] = mapped_column(Float, nullable=False)
    severity: Mapped[str] = mapped_column(String(50), default="HIGH", nullable=False)  # CRITICAL, HIGH, MEDIUM, LOW
    is_acknowledged: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    dataset_score: Mapped["DatasetQualityScore"] = relationship("DatasetQualityScore", back_populates="anomalies")
