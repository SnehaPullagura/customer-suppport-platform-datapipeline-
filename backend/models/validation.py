"""
SQLAlchemy ORM Models for Data Validation Rules, Validation Rule Sets, and Execution Logs.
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
from backend.common.types import ValidationRuleType, ValidationSeverity


class ValidationRuleSet(Base, TimestampMixin):
    """A collection of validation rules applied to a specific dataset or entity schema."""
    __tablename__ = "validation_rule_sets"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    target_entity: Mapped[str] = mapped_column(String(100), index=True, nullable=False)  # e.g., 'customer', 'event', 'order'
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)

    rules: Mapped[List["ValidationRule"]] = relationship("ValidationRule", back_populates="rule_set", cascade="all, delete-orphan")


class ValidationRule(Base, TimestampMixin):
    """An individual field-level or multi-field validation rule."""
    __tablename__ = "validation_rules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    rule_set_id: Mapped[str] = mapped_column(String(36), ForeignKey("validation_rule_sets.id", ondelete="CASCADE"), index=True, nullable=False)
    rule_name: Mapped[str] = mapped_column(String(150), nullable=False)
    rule_type: Mapped[str] = mapped_column(String(50), default=ValidationRuleType.REQUIRED_FIELD.value, nullable=False)
    target_field: Mapped[str] = mapped_column(String(150), nullable=False)
    parameters: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)  # e.g., regex pattern, min/max range, allowed values
    severity: Mapped[str] = mapped_column(String(50), default=ValidationSeverity.ERROR.value, nullable=False)
    error_message_template: Mapped[str] = mapped_column(String(500), default="Validation failed for field {field}", nullable=False)
    is_enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    rule_set: Mapped["ValidationRuleSet"] = relationship("ValidationRuleSet", back_populates="rules")


class ValidationRunLog(Base, TimestampMixin):
    """Audit log of validation executions over incoming batches or streaming payloads."""
    __tablename__ = "validation_run_logs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    rule_set_id: Mapped[str] = mapped_column(String(36), ForeignKey("validation_rule_sets.id", ondelete="CASCADE"), index=True, nullable=False)
    source_name: Mapped[str] = mapped_column(String(100), nullable=False)
    total_records: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    valid_records: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    invalid_records: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    warning_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    error_summary: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)
