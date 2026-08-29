"""
Unit Tests for Data Governance, PII Masking, and Role-Based Redaction Engine.
"""

import pytest
from backend.common.types import UserRole
from backend.services.governance.governance_service import GovernanceService


def test_dynamic_pii_masking_by_role():
    raw_customer_record = {
        "customer_id": "cust_999",
        "email": "sarah.connor@cyberdyne.com",
        "phone": "+1-415-555-0199",
        "lifetime_value": 4500.00,
        "first_name": "Sarah",
    }

    # 1. Platform Admin receives unmasked data
    admin_view = GovernanceService.apply_pii_masking_to_record(
        record=raw_customer_record,
        user_role=UserRole.PLATFORM_ADMIN,
    )
    assert admin_view["email"] == "sarah.connor@cyberdyne.com"
    assert admin_view["phone"] == "+1-415-555-0199"

    # 2. Marketing User receives partially masked PII
    marketing_view = GovernanceService.apply_pii_masking_to_record(
        record=raw_customer_record,
        user_role=UserRole.MARKETING_USER,
    )
    assert marketing_view["email"] != "sarah.connor@cyberdyne.com"
    assert marketing_view["email"].startswith("s")
    assert marketing_view["email"].endswith("@cyberdyne.com")
    assert "***" in marketing_view["phone"]
    assert marketing_view["lifetime_value"] == 4500.00  # Non-PII retained
