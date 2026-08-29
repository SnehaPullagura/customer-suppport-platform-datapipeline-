"""
Unit Tests for GDPR / CCPA Consent Management and Right-to-be-Forgotten (RTBF) Article 17 Erasure.
"""

import pytest
from backend.common.types import ConsentPurpose, ConsentStatus
from backend.services.consent.consent_service import ConsentService
from backend.services.profiles.profile_service import ProfileService


@pytest.mark.asyncio
async def test_consent_preferences_and_gdpr_erasure(db_session):
    # 1. Create customer profile
    profile = await ProfileService.get_or_create_profile(
        session=db_session,
        unified_customer_id="cust_gdpr_test_01",
        initial_attributes={"first_name": "Grace", "last_name": "Hopper", "primary_email": "grace.hopper@navy.mil"},
    )
    assert profile.unified_customer_id == "cust_gdpr_test_01"

    # 2. Record consent opt-ins
    consent_record = await ConsentService.update_consent(
        session=db_session,
        unified_customer_id="cust_gdpr_test_01",
        purpose_code="EMAIL_MARKETING",
        status=ConsentStatus.OPTED_IN,
        collected_via="WEB_FORM",
        ip_address="192.168.1.100",
    )
    assert consent_record.status == ConsentStatus.OPTED_IN.value

    # 3. Check active consent status
    is_granted = await ConsentService.verify_consent(
        session=db_session,
        unified_customer_id="cust_gdpr_test_01",
        purpose_code="EMAIL_MARKETING",
    )
    assert is_granted is True

    # 4. Execute GDPR Article 17 Right to be Forgotten (RTBF) erasure
    erasure_request = await ConsentService.process_right_to_be_forgotten(
        session=db_session,
        unified_customer_id="cust_gdpr_test_01",
        requester_email="grace.hopper@navy.mil",
    )
    assert erasure_request.status == "COMPLETED"
    assert erasure_request.unified_customer_id == "cust_gdpr_test_01"
