"""
SQLAlchemy ORM Models for Identity Resolution, Identity Graph Nodes & Edges, Matching Rules, Merges, Splits, and Explainability.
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
from backend.common.types import IdentityType, MatchStrategy, RelationshipStatus


class MatchingRule(Base, TimestampMixin):
    """Configurable matching policy rule for deterministic or probabilistic identity resolution."""
    __tablename__ = "matching_rules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    strategy: Mapped[str] = mapped_column(String(50), default=MatchStrategy.DETERMINISTIC_EXACT.value, nullable=False)
    primary_identifier_type: Mapped[str] = mapped_column(String(50), nullable=False)
    secondary_identifier_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    confidence_weight: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)
    similarity_threshold: Mapped[float] = mapped_column(Float, default=0.85, nullable=False)
    priority: Mapped[int] = mapped_column(Integer, default=1, nullable=False)  # Lower is evaluated first
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class IdentityNode(Base, TimestampMixin):
    """An individual identifier node in the global Identity Graph."""
    __tablename__ = "identity_nodes"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    unified_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)  # Pointer to current resolved cluster
    identifier_type: Mapped[str] = mapped_column(String(50), index=True, nullable=False)
    identifier_value: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    normalized_value: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    source_system: Mapped[str] = mapped_column(String(100), nullable=False)
    confidence_score: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)
    first_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    last_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default=RelationshipStatus.ACTIVE.value, nullable=False)
    metadata_attributes: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)

    __table_args__ = (
        Index("ix_id_node_type_val", "identifier_type", "normalized_value"),
    )


class IdentityEdge(Base, TimestampMixin):
    """A weighted relationship link connecting two identifier nodes in the Identity Graph."""
    __tablename__ = "identity_edges"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    source_node_id: Mapped[str] = mapped_column(String(36), ForeignKey("identity_nodes.id", ondelete="CASCADE"), index=True, nullable=False)
    target_node_id: Mapped[str] = mapped_column(String(36), ForeignKey("identity_nodes.id", ondelete="CASCADE"), index=True, nullable=False)
    match_strategy: Mapped[str] = mapped_column(String(50), nullable=False)
    confidence_score: Mapped[float] = mapped_column(Float, nullable=False)  # 0.0 to 1.0
    matched_rule_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("matching_rules.id", ondelete="SET NULL"), nullable=True)
    evidence: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)  # Explainability evidence payload
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class IdentityMergeHistory(Base, TimestampMixin):
    """Audit log of customer identity profile merge events."""
    __tablename__ = "identity_merge_history"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    surviving_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    absorbed_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    merge_reason: Mapped[str] = mapped_column(String(255), nullable=False)
    confidence_score: Mapped[float] = mapped_column(Float, nullable=False)
    triggering_event_id: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    merged_by: Mapped[str] = mapped_column(String(100), default="SYSTEM_AUTO_MERGE", nullable=False)
    snapshot_before_merge: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, nullable=True)


class IdentitySplitHistory(Base, TimestampMixin):
    """Audit log of customer identity profile split / unmerge events."""
    __tablename__ = "identity_split_history"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    original_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    new_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    split_reason: Mapped[str] = mapped_column(String(255), nullable=False)
    split_identifiers: Mapped[List[str]] = mapped_column(JSON, default=list, nullable=False)
    performed_by: Mapped[str] = mapped_column(String(100), nullable=False)


class ExplainabilityRecord(Base, TimestampMixin):
    """Detailed explainable record showing why two identities were merged or resolved."""
    __tablename__ = "explainability_records"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    unified_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    identifier_a: Mapped[str] = mapped_column(String(255), nullable=False)
    identifier_b: Mapped[str] = mapped_column(String(255), nullable=False)
    identifier_type: Mapped[str] = mapped_column(String(50), nullable=False)
    strategy_applied: Mapped[str] = mapped_column(String(50), nullable=False)
    calculated_score: Mapped[float] = mapped_column(Float, nullable=False)
    threshold_applied: Mapped[float] = mapped_column(Float, nullable=False)
    explanation_summary: Mapped[str] = mapped_column(Text, nullable=False)
    matching_breakdown: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
