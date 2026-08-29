"""
SQLAlchemy ORM Models for Data Governance, Classification Policies, PII Masking, and Retention Rules.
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
from sqlalchemy.orm import Mapped, mapped_column

from backend.common.database import Base, TimestampMixin
from backend.common.types import DataClassification


class DataPolicy(Base, TimestampMixin):
    """High-level governance policy governing data handling, regional access, and compliance standards."""
    __tablename__ = "data_policies"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    policy_type: Mapped[str] = mapped_column(String(50), nullable=False)  # GDPR, CCPA, HIPAA, INTERNAL_SECURITY
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    classification_level: Mapped[str] = mapped_column(String(50), default=DataClassification.CONFIDENTIAL.value, nullable=False)
    enforcement_action: Mapped[str] = mapped_column(String(50), default="BLOCK_AND_ALERT", nullable=False)  # BLOCK_AND_ALERT, MASK, LOG_ONLY
    policy_rules: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class MaskingRule(Base, TimestampMixin):
    """Dynamic field masking rule applied when sensitive fields are queried or exported."""
    __tablename__ = "masking_rules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    field_name: Mapped[str] = mapped_column(String(150), index=True, nullable=False)
    masking_technique: Mapped[str] = mapped_column(String(50), default="PARTIAL_MASK", nullable=False)  # REDACT_FULL, PARTIAL_MASK, HASH_SHA256, TOKENIZE, NULLIFY
    masking_pattern: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # e.g., 'AB***YZ'
    exempted_roles: Mapped[Optional[List[str]]] = mapped_column(JSON, default=list, nullable=True)  # Roles that can see clear text (e.g. PLATFORM_ADMIN)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class RetentionPolicy(Base, TimestampMixin):
    """Automated data retention and lifecycle policy."""
    __tablename__ = "retention_policies"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    target_entity: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)  # e.g., 'customer_events', 'dead_letter_records'
    retention_period_days: Mapped[int] = mapped_column(Integer, default=730, nullable=False)
    action_on_expiry: Mapped[str] = mapped_column(String(50), default="PURGE", nullable=False)  # PURGE, ANONYMIZE, ARCHIVE_TO_COLD_STORAGE
    archive_location: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class AccessAuditLog(Base, TimestampMixin):
    """Audit log tracking who accessed or exported sensitive customer profiles and datasets."""
    __tablename__ = "access_audit_logs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id: Mapped[Optional[str]] = mapped_column(String(36), index=True, nullable=True)
    actor_name: Mapped[str] = mapped_column(String(150), nullable=False)
    actor_role: Mapped[str] = mapped_column(String(50), nullable=False)
    action: Mapped[str] = mapped_column(String(100), nullable=False)  # VIEW_PROFILE, EXPORT_AUDIENCE, SEARCH_CUSTOMER, BULK_QUERY
    resource_type: Mapped[str] = mapped_column(String(100), nullable=False)
    resource_id: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    access_granted: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
