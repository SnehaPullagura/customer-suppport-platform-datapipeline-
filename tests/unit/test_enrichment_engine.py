"""
Unit Tests for Customer Data Enrichment Engine.
"""

import pytest
from backend.services.enrichment.enrichment_service import EnrichmentService


def test_geoip_location_inference():
    """Verify IP location enrichment."""
    loc = EnrichmentService.enrich_ip_location("73.189.44.12")
    assert loc["country_code"] == "GB" or loc["country"] is not None

    loc_local = EnrichmentService.enrich_ip_location("127.0.0.1")
    assert loc_local["country"] == "United States"
    assert loc_local["city"] == "San Francisco"


def test_user_agent_parsing():
    """Verify device form factor and browser extraction."""
    ua_mobile = "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148"
    dev_mobile = EnrichmentService.enrich_user_agent(ua_mobile)
    assert dev_mobile["device_type"] == "mobile"
    assert dev_mobile["os"] == "iOS"

    ua_desktop = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/122.0.0.0 Safari/537.36"
    dev_desktop = EnrichmentService.enrich_user_agent(ua_desktop)
    assert dev_desktop["device_type"] == "desktop"
    assert dev_desktop["os"] == "Windows"
    assert dev_desktop["browser"] == "Chrome"


def test_rfm_calculation_and_segment_assignment():
    """Verify standard RFM score quintiles and segment labels."""
    # Champion customer (purchased 5 days ago, 12 orders, $2500 spend)
    rfm_champ = EnrichmentService.calculate_rfm(
        days_since_last_purchase=5,
        total_orders_count=12,
        total_spend=2500.0,
    )
    assert rfm_champ["rfm_score"] == "555"
    assert rfm_champ["rfm_segment_label"] == "Champions"

    # Lost customer (purchased 200 days ago, 1 order, $30 spend)
    rfm_lost = EnrichmentService.calculate_rfm(
        days_since_last_purchase=200,
        total_orders_count=1,
        total_spend=30.0,
    )
    assert rfm_lost["rfm_score"] == "111"
    assert rfm_lost["rfm_segment_label"] == "Hibernating / Lost"
