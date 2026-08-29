"""
SQLAlchemy ORM Models for GDPR/CCPA Consent Management, Purposes, Auditable History, and Right-to-be-Forgotten.
"""

import uuid
from datetime import datetime
from typing import Any, Dict, Optional
from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.common.database import Base, TimestampMixin
from backend.common.types import ConsentPurpose, ConsentStatus


class ConsentPurposeRegistry(Base, TimestampMixin):
    """Standardized legal processing purposes for which customer consent may be required or tracked."""
    __tablename__ = "consent_purpose_registries"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    code: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    legal_basis: Mapped[str] = mapped_column(String(50), default="CONSENT", nullable=False)  # CONSENT, LEGITIMATE_INTEREST, CONTRACT, LEGAL_OBLIGATION
    is_required_by_default: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    policy_version: Mapped[str] = mapped_column(String(20), default="1.0", nullable=False)


class CustomerConsent(Base, TimestampMixin):
    """Active customer consent state for a specific processing purpose."""
    __tablename__ = "customer_consents"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    unified_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    purpose_code: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    status: Mapped[str] = mapped_column(String(50), default=ConsentStatus.OPTED_IN.value, nullable=False)
    collected_via: Mapped[str] = mapped_column(String(100), default="WEB_FORM", nullable=False)  # WEB_FORM, COOKIE_BANNER, MOBILE_APP, EMAIL_LINK
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    user_agent: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    policy_version: Mapped[str] = mapped_column(String(20), default="1.0", nullable=False)
    valid_until: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        Index("ix_cust_consent_cust_purpose", "unified_customer_id", "purpose_code", unique=True),
    )


class ConsentAuditRecord(Base, TimestampMixin):
    """Immutable audit trail for any consent grant, modification, or revocation."""
    __tablename__ = "consent_audit_records"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    unified_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    purpose_code: Mapped[str] = mapped_column(String(100), nullable=False)
    previous_status: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    new_status: Mapped[str] = mapped_column(String(50), nullable=False)
    changed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    change_source: Mapped[str] = mapped_column(String(100), nullable=False)
    reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    proof_payload: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=dict, nullable=True)


class RightToBeForgottenRequest(Base, TimestampMixin):
    """GDPR Article 17 Erasure Request / Right to be Forgotten workflow ticket."""
    __tablename__ = "right_to_be_forgotten_requests"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    unified_customer_id: Mapped[str] = mapped_column(String(36), index=True, nullable=False)
    requester_email: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="PENDING", nullable=False)  # PENDING, IN_PROGRESS, COMPLETED, REJECTED
    requested_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    processed_by: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    records_deleted_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    records_anonymized_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    downstream_notified: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
