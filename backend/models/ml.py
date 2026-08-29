"""
SQLAlchemy ORM Models for Machine Learning Feature Store, Model Registry, Training Metadata, and Predictions.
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


class FeatureDefinition(Base, TimestampMixin):
    """Cataloged machine learning feature definition in the enterprise Feature Store."""
    __tablename__ = "feature_definitions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    entity_type: Mapped[str] = mapped_column(String(50), default="CUSTOMER", nullable=False)
    data_type: Mapped[str] = mapped_column(String(50), default="float", nullable=False)  # float, int, string, vector
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    transformation_expression: Mapped[str] = mapped_column(Text, nullable=False)
    aggregation_window_days: Mapped[int] = mapped_column(Integer, default=30, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class CustomerFeatureVector(Base, TimestampMixin):
    """Materialized feature values for an individual customer in the Feature Store."""
    __tablename__ = "customer_feature_vectors"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    unified_customer_id: Mapped[str] = mapped_column(String(36), unique=True, index=True, nullable=False)
    features: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    as_of_timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class MLModelRegistry(Base, TimestampMixin):
    """Registered and versioned machine learning model artifacts (Churn, CLV, Propensity, Recommender)."""
    __tablename__ = "ml_model_registries"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    model_name: Mapped[str] = mapped_column(String(150), index=True, nullable=False)
    model_type: Mapped[str] = mapped_column(String(50), nullable=False)  # CHURN, CLV, PROPENSITY, RECOMMENDATION
    version: Mapped[str] = mapped_column(String(50), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="STAGING", nullable=False)  # TRAINING, STAGING, PRODUCTION, ARCHIVED
    algorithm: Mapped[str] = mapped_column(String(100), nullable=False)  # RandomForest, GradientBoosting, LogisticRegression
    metrics: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)  # accuracy, f1_score, roc_auc, mae, rmse
    hyperparameters: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
    artifact_path: Mapped[str] = mapped_column(String(500), nullable=False)
    trained_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    deployed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    predictions: Mapped[List["MLPredictionRecord"]] = relationship("MLPredictionRecord", back_populates="model", cascade="all, delete-orphan")


class MLPredictionRecord(Base, TimestampMixin):
    """Inference score prediction history for a customer."""
    __tablename__ = "ml_prediction_records"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    model_id: Mapped[str] = mapped_column(String(36), ForeignKey("ml_model_registries.id", ondelete="CASCADE"), index=True, nullable=False)
    unified_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    prediction_target: Mapped[str] = mapped_column(String(100), nullable=False)  # e.g., 'churn_probability', 'predicted_clv_90d'
    predicted_score: Mapped[float] = mapped_column(Float, nullable=False)
    prediction_label: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # e.g., 'HIGH_RISK', 'VIP'
    explanation_features: Mapped[Optional[Dict[str, float]]] = mapped_column(JSON, default=dict, nullable=True)  # SHAP/feature contributions
    predicted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    model: Mapped["MLModelRegistry"] = relationship("MLModelRegistry", back_populates="predictions")

    __table_args__ = (
        Index("ix_ml_pred_cust_target", "unified_customer_id", "prediction_target"),
    )
