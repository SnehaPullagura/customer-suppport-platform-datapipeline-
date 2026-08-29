"""
Canonical Unified Customer Profile (Golden Record) Service.
Manages customer master records, identifiers, devices, locations, attributes, and preferences.
"""

import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import func, or_, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException, ValidationException
from backend.common.logging import logger
from backend.models.profiles import (
    CustomerAttribute,
    CustomerDevice,
    CustomerIdentifier,
    CustomerLocation,
    CustomerPreference,
    CustomerProfile,
)


class ProfileService:
    """Service for managing Golden Customer Profiles."""

    @staticmethod
    async def get_or_create_profile(
        session: AsyncSession,
        unified_customer_id: str,
        initial_attributes: Optional[Dict[str, Any]] = None,
    ) -> CustomerProfile:
        """Fetch existing Golden Record by unified ID or initialize a new profile."""
        result = await session.execute(
            select(CustomerProfile).where(CustomerProfile.unified_customer_id == unified_customer_id)
        )
        profile = result.scalar_one_or_none()

        now = datetime.now(timezone.utc)
        if profile:
            profile.last_seen_at = now
            if initial_attributes:
                profile.custom_attributes.update(initial_attributes)
                if "lifetime_value" in initial_attributes:
                    profile.lifetime_value = float(initial_attributes["lifetime_value"])
                if "total_orders_count" in initial_attributes:
                    profile.total_orders_count = int(initial_attributes["total_orders_count"])
            await session.flush()
            return profile

        attrs = initial_attributes or {}
        profile = CustomerProfile(
            unified_customer_id=unified_customer_id,
            primary_email=attrs.get("email") or attrs.get("primary_email"),
            primary_phone=attrs.get("phone") or attrs.get("primary_phone"),
            first_name=attrs.get("first_name"),
            last_name=attrs.get("last_name"),
            full_name=attrs.get("full_name") or f"{attrs.get('first_name', '')} {attrs.get('last_name', '')}".strip() or None,
            lifetime_value=float(attrs.get("lifetime_value", 0.0)),
            total_orders_count=int(attrs.get("total_orders_count", 0)),
            average_order_value=float(attrs.get("average_order_value", 0.0)),
            engagement_score=float(attrs.get("engagement_score", 50.0)),
            first_seen_at=now,
            last_seen_at=now,
            custom_attributes=attrs,
        )
        session.add(profile)

        # Default preferences
        pref = CustomerPreference(
            customer_profile_id=profile.id,
            preferred_language="en",
            preferred_currency="USD",
            email_subscription=True,
            sms_subscription=False,
            push_subscription=True,
            interest_categories=[],
        )
        profile.preferences = pref

        await session.flush()
        logger.info(f"Created new Customer Profile: {unified_customer_id}")
        return profile

    @staticmethod
    async def get_profile_by_id(session: AsyncSession, unified_customer_id: str) -> CustomerProfile:
        """Retrieve unified profile with all associated identifiers, devices, locations, and preferences."""
        result = await session.execute(
            select(CustomerProfile).where(CustomerProfile.unified_customer_id == unified_customer_id)
        )
        profile = result.scalar_one_or_none()
        if not profile:
            raise EntityNotFoundException("CustomerProfile", unified_customer_id)
        return profile

    @staticmethod
    async def update_profile_attributes(
        session: AsyncSession,
        unified_customer_id: str,
        attributes: Dict[str, Any],
        source_system: str = "cdp_pipeline",
    ) -> CustomerProfile:
        """Update top-level and custom attributes on customer profile."""
        profile = await ProfileService.get_profile_by_id(session, unified_customer_id)

        # Update primary fields if provided
        if "email" in attributes or "primary_email" in attributes:
            profile.primary_email = attributes.get("email") or attributes.get("primary_email")
        if "phone" in attributes or "primary_phone" in attributes:
            profile.primary_phone = attributes.get("phone") or attributes.get("primary_phone")
        if "first_name" in attributes:
            profile.first_name = attributes["first_name"]
        if "last_name" in attributes:
            profile.last_name = attributes["last_name"]
        if profile.first_name or profile.last_name:
            profile.full_name = f"{profile.first_name or ''} {profile.last_name or ''}".strip()

        # Update commercial stats if provided
        if "lifetime_value" in attributes:
            profile.lifetime_value = float(attributes["lifetime_value"])
        if "total_orders_count" in attributes:
            profile.total_orders_count = int(attributes["total_orders_count"])
        if "average_order_value" in attributes:
            profile.average_order_value = float(attributes["average_order_value"])
        if "engagement_score" in attributes:
            profile.engagement_score = float(attributes["engagement_score"])
        if "churn_risk_score" in attributes:
            profile.churn_risk_score = float(attributes["churn_risk_score"])

        profile.custom_attributes.update(attributes)
        profile.last_seen_at = datetime.now(timezone.utc)
        await session.flush()
        return profile

    @staticmethod
    async def search_profiles(
        session: AsyncSession,
        query_str: Optional[str] = None,
        min_ltv: Optional[float] = None,
        status: Optional[str] = None,
        skip: int = 0,
        limit: int = 50,
    ) -> Tuple[List[CustomerProfile], int]:
        """Search profiles by email, phone, name, customer ID, or lifetime value."""
        query = select(CustomerProfile)
        count_query = select(func.count(CustomerProfile.id))

        if query_str:
            term = f"%{query_str.strip()}%"
            filter_clause = or_(
                CustomerProfile.unified_customer_id.ilike(term),
                CustomerProfile.primary_email.ilike(term),
                CustomerProfile.primary_phone.ilike(term),
                CustomerProfile.full_name.ilike(term),
                CustomerProfile.first_name.ilike(term),
                CustomerProfile.last_name.ilike(term),
            )
            query = query.where(filter_clause)
            count_query = count_query.where(filter_clause)

        if min_ltv is not None:
            query = query.where(CustomerProfile.lifetime_value >= min_ltv)
            count_query = count_query.where(CustomerProfile.lifetime_value >= min_ltv)

        if status:
            query = query.where(CustomerProfile.status == status)
            count_query = count_query.where(CustomerProfile.status == status)

        total_res = await session.execute(count_query)
        total = total_res.scalar() or 0

        profiles_res = await session.execute(
            query.order_by(CustomerProfile.last_seen_at.desc()).offset(skip).limit(limit)
        )
        return list(profiles_res.scalars().all()), total
