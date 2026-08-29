"""
SQLAlchemy ORM Models for Canonical Unified Customer Profiles, Identifiers, Attributes, and Devices.
"""

import uuid
from datetime import datetime, date
from typing import Any, Dict, List, Optional
from sqlalchemy import (
    Boolean,
    Date,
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


class CustomerProfile(Base, TimestampMixin):
    """Canonical Unified Customer Profile (Golden Record)."""
    __tablename__ = "customer_profiles"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    unified_customer_id: Mapped[str] = mapped_column(String(36), unique=True, index=True, nullable=False)
    primary_email: Mapped[Optional[str]] = mapped_column(String(255), index=True, nullable=True)
    primary_phone: Mapped[Optional[str]] = mapped_column(String(50), index=True, nullable=True)
    first_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    last_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    full_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    date_of_birth: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    gender: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)

    # Core Behavioral & Commercial Aggregates
    lifetime_value: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    total_orders_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    average_order_value: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    first_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    last_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    last_purchase_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    engagement_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)  # 0 to 100
    churn_risk_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)  # 0 to 1.0
    status: Mapped[str] = mapped_column(String(50), default="ACTIVE", nullable=False)

    # Dynamic schema-agnostic attributes and metadata
    custom_attributes: Mapped[Dict[str, Any]] = mapped_column(JSON, default=dict, nullable=False)

    # Relationships
    identifiers: Mapped[List["CustomerIdentifier"]] = relationship("CustomerIdentifier", back_populates="profile", cascade="all, delete-orphan")
    devices: Mapped[List["CustomerDevice"]] = relationship("CustomerDevice", back_populates="profile", cascade="all, delete-orphan")
    locations: Mapped[List["CustomerLocation"]] = relationship("CustomerLocation", back_populates="profile", cascade="all, delete-orphan")
    attributes: Mapped[List["CustomerAttribute"]] = relationship("CustomerAttribute", back_populates="profile", cascade="all, delete-orphan")
    preferences: Mapped[Optional["CustomerPreference"]] = relationship("CustomerPreference", back_populates="profile", uselist=False, cascade="all, delete-orphan")


class CustomerIdentifier(Base, TimestampMixin):
    """External and cross-system identifiers linked to a customer."""
    __tablename__ = "customer_identifiers"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    customer_profile_id: Mapped[str] = mapped_column(String(36), ForeignKey("customer_profiles.id", ondelete="CASCADE"), index=True, nullable=False)
    identifier_type: Mapped[str] = mapped_column(String(50), index=True, nullable=False)  # EMAIL, PHONE, CRM_ID, SHOPIFY_ID, COOKIE_ID
    identifier_value: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    source_system: Mapped[str] = mapped_column(String(100), nullable=False)
    is_primary: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    confidence: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)

    profile: Mapped["CustomerProfile"] = relationship("CustomerProfile", back_populates="identifiers")


class CustomerDevice(Base, TimestampMixin):
    """Devices registered or used by the customer."""
    __tablename__ = "customer_devices"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    customer_profile_id: Mapped[str] = mapped_column(String(36), ForeignKey("customer_profiles.id", ondelete="CASCADE"), index=True, nullable=False)
    device_id: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    device_type: Mapped[str] = mapped_column(String(50), default="desktop", nullable=False)  # mobile, desktop, tablet, tv
    os: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    browser: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    last_active_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    profile: Mapped["CustomerProfile"] = relationship("CustomerProfile", back_populates="devices")


class CustomerLocation(Base, TimestampMixin):
    """Geographic locations linked to customer profile."""
    __tablename__ = "customer_locations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    customer_profile_id: Mapped[str] = mapped_column(String(36), ForeignKey("customer_profiles.id", ondelete="CASCADE"), index=True, nullable=False)
    country: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    region: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    postal_code: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    street_address: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    is_primary: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    profile: Mapped["CustomerProfile"] = relationship("CustomerProfile", back_populates="locations")


class CustomerAttribute(Base, TimestampMixin):
    """Granular attribute key-value pairs with source attribution and confidence."""
    __tablename__ = "customer_attributes"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    customer_profile_id: Mapped[str] = mapped_column(String(36), ForeignKey("customer_profiles.id", ondelete="CASCADE"), index=True, nullable=False)
    attribute_name: Mapped[str] = mapped_column(String(150), index=True, nullable=False)
    attribute_value: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    value_type: Mapped[str] = mapped_column(String(50), default="string", nullable=False)
    source_system: Mapped[str] = mapped_column(String(100), nullable=False)
    confidence: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)

    profile: Mapped["CustomerProfile"] = relationship("CustomerProfile", back_populates="attributes")


class CustomerPreference(Base, TimestampMixin):
    """Customer preferences, notification channels, and language/currency settings."""
    __tablename__ = "customer_preferences"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    customer_profile_id: Mapped[str] = mapped_column(String(36), ForeignKey("customer_profiles.id", ondelete="CASCADE"), unique=True, nullable=False)
    preferred_language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    preferred_currency: Mapped[str] = mapped_column(String(10), default="USD", nullable=False)
    email_subscription: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    sms_subscription: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    push_subscription: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    interest_categories: Mapped[List[str]] = mapped_column(JSON, default=list, nullable=False)

    profile: Mapped["CustomerProfile"] = relationship("CustomerProfile", back_populates="preferences")
