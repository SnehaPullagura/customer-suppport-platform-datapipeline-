"""
Unit Tests for AI/ML Inference Scoring (Churn, CLV, Recommendations).
"""

import pytest
from backend.models.profiles import CustomerPreference, CustomerProfile
from backend.services.ml.ml_service import MLService


def test_churn_risk_prediction():
    """Verify churn risk score calculation on high and low risk profiles."""
    # Active high-value customer
    active_features = {
        "lifetime_value": 25000.0,
        "total_orders_count": 15.0,
        "average_order_value": 1666.0,
        "days_since_active": 2.0,
        "engagement_score": 90.0,
    }
    pred_active = MLService.predict_churn_risk(active_features)
    assert pred_active["churn_probability"] < 0.20
    assert pred_active["risk_tier"] == "LOW"

    # Inactive customer
    inactive_features = {
        "lifetime_value": 100.0,
        "total_orders_count": 1.0,
        "average_order_value": 100.0,
        "days_since_active": 180.0,
        "engagement_score": 5.0,
    }
    pred_inactive = MLService.predict_churn_risk(inactive_features)
    assert pred_inactive["churn_probability"] > 0.70
    assert pred_inactive["risk_tier"] == "HIGH"


def test_product_recommendations():
    """Verify personalized product recommendation rankings."""
    profile = CustomerProfile(
        unified_customer_id="cust_test_1",
        primary_email="rec.user@cdp.io",
        lifetime_value=500.0,
        total_orders_count=3,
        status="ACTIVE",
    )
    profile.preferences = CustomerPreference(
        customer_profile_id=profile.id,
        interest_categories=["Electronics"],
    )

    recs = MLService.generate_recommendations(profile, limit=3)
    assert len(recs) == 3
    # Top recommended items should match interest category
    assert recs[0]["category"] == "Electronics"
