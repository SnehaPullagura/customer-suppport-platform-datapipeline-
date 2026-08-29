"""
SQLAlchemy ORM Models for Enterprise Data Catalog, Schemas, Data Dictionary, and Sensitivity Classifications.
"""

import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional
from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.common.database import Base, TimestampMixin
from backend.common.types import DataClassification


class CatalogAsset(Base, TimestampMixin):
    """A registered dataset, table, stream, or feature entity in the enterprise Data Catalog."""
    __tablename__ = "catalog_assets"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    display_name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    asset_type: Mapped[str] = mapped_column(String(50), default="TABLE", nullable=False)  # TABLE, STREAM, VIEW, FEATURE_SET
    source_system: Mapped[str] = mapped_column(String(100), nullable=False)
    owner_team: Mapped[str] = mapped_column(String(100), default="data-engineering", nullable=False)
    steward_user_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    classification: Mapped[str] = mapped_column(String(50), default=DataClassification.INTERNAL.value, nullable=False)
    refresh_frequency: Mapped[str] = mapped_column(String(50), default="HOURLY", nullable=False)
    quality_score: Mapped[float] = mapped_column(Float, default=100.0, nullable=False)
    record_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    size_bytes: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    last_profiled_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    tags: Mapped[Optional[List[str]]] = mapped_column(JSON, default=list, nullable=True)

    fields: Mapped[List["CatalogField"]] = relationship("CatalogField", back_populates="asset", cascade="all, delete-orphan")


class CatalogField(Base, TimestampMixin):
    """Field-level metadata within a Catalog Asset."""
    __tablename__ = "catalog_fields"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    asset_id: Mapped[str] = mapped_column(String(36), ForeignKey("catalog_assets.id", ondelete="CASCADE"), index=True, nullable=False)
    field_name: Mapped[str] = mapped_column(String(150), nullable=False)
    data_type: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_primary_key: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_nullable: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_pii: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    classification: Mapped[str] = mapped_column(String(50), default=DataClassification.INTERNAL.value, nullable=False)
    sample_values: Mapped[Optional[List[str]]] = mapped_column(JSON, default=list, nullable=True)
    distinct_count: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    null_percentage: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    asset: Mapped["CatalogAsset"] = relationship("CatalogAsset", back_populates="fields")


class DataDictionaryEntry(Base, TimestampMixin):
    """Standardized business glossary entry and definitions for enterprise customer metrics and terms."""
    __tablename__ = "data_dictionary_entries"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    term: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    business_definition: Mapped[str] = mapped_column(Text, nullable=False)
    technical_calculation: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    domain: Mapped[str] = mapped_column(String(100), default="CUSTOMER_360", nullable=False)
    synonyms: Mapped[Optional[List[str]]] = mapped_column(JSON, default=list, nullable=True)
    steward: Mapped[str] = mapped_column(String(100), default="analytics-team", nullable=False)


class ClassificationTag(Base, TimestampMixin):
    """Taxonomy tag used to label datasets, pipelines, and fields."""
    __tablename__ = "classification_tags"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    color_hex: Mapped[str] = mapped_column(String(7), default="#3B82F6", nullable=False)
    category: Mapped[str] = mapped_column(String(50), default="DOMAIN", nullable=False)  # DOMAIN, SECURITY, REGULATORY, LIFECYCLE
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
