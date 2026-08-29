"""
SQLAlchemy ORM Models for Data Lineage Tracking, DAG Graph Edges, and Field-Level Lineage.
"""

import uuid
from datetime import datetime
from typing import Any, Dict, Optional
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


class LineageNode(Base, TimestampMixin):
    """Node representing a data source, transformation step, dataset, model, or activation sink."""
    __tablename__ = "lineage_nodes"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    node_key: Mapped[str] = mapped_column(String(200), unique=True, index=True, nullable=False)  # e.g., 'source:crm_leads', 'pipeline:daily_sync'
    node_name: Mapped[str] = mapped_column(String(150), nullable=False)
    node_type: Mapped[str] = mapped_column(String(50), nullable=False)  # SOURCE, CONNECTOR, INGESTION, PIPELINE, DATASET, PROFILE, SEGMENT, ACTIVATION, MODEL
    entity_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    metadata_attributes: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)


class LineageEdge(Base, TimestampMixin):
    """Directed relationship link showing data flow from upstream node to downstream node."""
    __tablename__ = "lineage_edges"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    upstream_node_id: Mapped[str] = mapped_column(String(36), ForeignKey("lineage_nodes.id", ondelete="CASCADE"), index=True, nullable=False)
    downstream_node_id: Mapped[str] = mapped_column(String(36), ForeignKey("lineage_nodes.id", ondelete="CASCADE"), index=True, nullable=False)
    edge_type: Mapped[str] = mapped_column(String(50), default="TRANSFORMS_INTO", nullable=False)  # EXTRACTS_FROM, TRANSFORMS_INTO, ENRICHES, MERGES_TO, FEEDS_SEGMENT, ACTIVATES_TO
    transformation_logic: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class FieldLineageMapping(Base, TimestampMixin):
    """Granular field-level lineage mapping (e.g., customer.lifetime_value <= orders.amount + refunds.amount)."""
    __tablename__ = "field_lineage_mappings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    target_entity: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    target_field: Mapped[str] = mapped_column(String(150), index=True, nullable=False)
    source_entity: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    source_field: Mapped[str] = mapped_column(String(150), index=True, nullable=False)
    derivation_expression: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    pipeline_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)
    confidence: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)

    __table_args__ = (
        Index("ix_field_lineage_target", "target_entity", "target_field"),
        Index("ix_field_lineage_source", "source_entity", "source_field"),
    )


class LineageRunTrace(Base, TimestampMixin):
    """Execution trace snapshot recording exact record counts and batch movement across lineage graph."""
    __tablename__ = "lineage_run_traces"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pipeline_run_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    edge_id: Mapped[str] = mapped_column(String(36), ForeignKey("lineage_edges.id", ondelete="CASCADE"), nullable=False)
    records_transmitted: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    bytes_transmitted: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    executed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
