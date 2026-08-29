"""
SQLAlchemy ORM Models for Data Transformations, Field Mappings, and Derived Rules.
"""

import uuid
from typing import Any, Dict, List, Optional
from sqlalchemy import (
    Boolean,
    ForeignKey,
    Integer,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.common.database import Base, TimestampMixin
from backend.common.types import TransformationType


class TransformationPipeline(Base, TimestampMixin):
    """A configured pipeline of transformations applied to convert raw source data to canonical schema."""
    __tablename__ = "transformation_pipelines"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    source_entity: Mapped[str] = mapped_column(String(100), nullable=False)  # e.g. 'crm_leads', 'shopify_orders'
    target_entity: Mapped[str] = mapped_column(String(100), nullable=False)  # e.g. 'customer_profile', 'customer_event'
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    mappings: Mapped[List["FieldMappingRule"]] = relationship("FieldMappingRule", back_populates="pipeline", cascade="all, delete-orphan", order_by="FieldMappingRule.execution_order")
    derived_fields: Mapped[List["DerivedFieldRule"]] = relationship("DerivedFieldRule", back_populates="pipeline", cascade="all, delete-orphan")


class FieldMappingRule(Base, TimestampMixin):
    """Mapping from source field to target canonical field with optional normalization functions."""
    __tablename__ = "field_mapping_rules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pipeline_id: Mapped[str] = mapped_column(String(36), ForeignKey("transformation_pipelines.id", ondelete="CASCADE"), index=True, nullable=False)
    source_field: Mapped[str] = mapped_column(String(150), nullable=False)
    target_field: Mapped[str] = mapped_column(String(150), nullable=False)
    transform_type: Mapped[str] = mapped_column(String(50), default=TransformationType.FIELD_MAPPING.value, nullable=False)
    # Available normalization functions: trim, lower, upper, title, email_normalize, phone_e164, date_iso8601, to_int, to_float, to_bool
    normalization_function: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    default_value: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    execution_order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    pipeline: Mapped["TransformationPipeline"] = relationship("TransformationPipeline", back_populates="mappings")


class DerivedFieldRule(Base, TimestampMixin):
    """Calculated / synthesized field derived from arithmetic, concatenations, or conditional expressions."""
    __tablename__ = "derived_field_rules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pipeline_id: Mapped[str] = mapped_column(String(36), ForeignKey("transformation_pipelines.id", ondelete="CASCADE"), index=True, nullable=False)
    output_field_name: Mapped[str] = mapped_column(String(150), nullable=False)
    output_field_type: Mapped[str] = mapped_column(String(50), default="string", nullable=False)
    expression_dsl: Mapped[str] = mapped_column(Text, nullable=False)  # e.g. "CONCAT(first_name, ' ', last_name)" or "orders_count * avg_order_val"
    parameters: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    pipeline: Mapped["TransformationPipeline"] = relationship("TransformationPipeline", back_populates="derived_fields")
