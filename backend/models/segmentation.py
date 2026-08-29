"""
SQLAlchemy ORM Models for Customer Segmentation, Dynamic Rules, Memberships, and Real-time Triggers.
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
from backend.common.types import SegmentType


class Segment(Base, TimestampMixin):
    """Customer Segment definition supporting Static, Dynamic AST rules, and Real-time triggers."""
    __tablename__ = "segments"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    segment_type: Mapped[str] = mapped_column(String(50), default=SegmentType.DYNAMIC.value, nullable=False)
    # AST Rule Expression in structured JSON format
    rule_expression: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    member_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    last_recalculated_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    created_by: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    tags: Mapped[Optional[List[str]]] = mapped_column(JSON, default=list, nullable=True)

    # Relationships
    rules: Mapped[List["SegmentRule"]] = relationship("SegmentRule", back_populates="segment", cascade="all, delete-orphan")
    memberships: Mapped[List["SegmentMembership"]] = relationship("SegmentMembership", back_populates="segment", cascade="all, delete-orphan")
    triggers: Mapped[List["RealtimeTrigger"]] = relationship("RealtimeTrigger", back_populates="segment", cascade="all, delete-orphan")


class SegmentRule(Base, TimestampMixin):
    """Individual condition within a segment rule group."""
    __tablename__ = "segment_rules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    segment_id: Mapped[str] = mapped_column(String(36), ForeignKey("segments.id", ondelete="CASCADE"), index=True, nullable=False)
    field_name: Mapped[str] = mapped_column(String(150), nullable=False)  # e.g., 'lifetime_value', 'total_orders_count', 'country'
    operator: Mapped[str] = mapped_column(String(50), nullable=False)  # GREATER_THAN, EQUALS, IN, WITHIN_PAST_DAYS
    comparison_value: Mapped[str] = mapped_column(Text, nullable=False)
    value_type: Mapped[str] = mapped_column(String(50), default="string", nullable=False)  # string, number, boolean, date
    logical_operator: Mapped[str] = mapped_column(String(10), default="AND", nullable=False)  # AND, OR
    rule_group: Mapped[int] = mapped_column(Integer, default=1, nullable=False)

    segment: Mapped["Segment"] = relationship("Segment", back_populates="rules")


class SegmentMembership(Base, TimestampMixin):
    """Customer membership in a segment."""
    __tablename__ = "segment_memberships"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    segment_id: Mapped[str] = mapped_column(String(36), ForeignKey("segments.id", ondelete="CASCADE"), index=True, nullable=False)
    unified_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    joined_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    score: Mapped[Optional[float]] = mapped_column(Float, default=1.0, nullable=True)

    segment: Mapped["Segment"] = relationship("Segment", back_populates="memberships")

    __table_args__ = (
        Index("ix_seg_member_seg_cust", "segment_id", "unified_customer_id", unique=True),
    )


class RealtimeTrigger(Base, TimestampMixin):
    """Real-time event trigger condition that dynamically mutates segment membership."""
    __tablename__ = "realtime_triggers"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    segment_id: Mapped[str] = mapped_column(String(36), ForeignKey("segments.id", ondelete="CASCADE"), index=True, nullable=False)
    event_type: Mapped[str] = mapped_column(String(100), nullable=False)  # e.g., 'cart_abandoned', 'purchase'
    filter_condition: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    action: Mapped[str] = mapped_column(String(50), default="ADD", nullable=False)  # ADD, REMOVE
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    segment: Mapped["Segment"] = relationship("Segment", back_populates="triggers")


class SegmentHistory(Base, TimestampMixin):
    """Historical record of segment size trends and membership modifications."""
    __tablename__ = "segment_history"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    segment_id: Mapped[str] = mapped_column(String(36), ForeignKey("segments.id", ondelete="CASCADE"), index=True, nullable=False)
    recorded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    total_members: Mapped[int] = mapped_column(Integer, nullable=False)
    added_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    removed_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
