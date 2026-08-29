"""
Unit Tests for 6-Dimensional Data Quality Scoring Engine.
"""

import pytest
from backend.services.quality.quality_service import DataQualityEngine


def test_completeness_and_uniqueness_scoring():
    """Verify Completeness and Uniqueness percentage formulas."""
    records = [
        {"customer_id": "C1", "email": "a@cdp.io", "phone": "+1234"},
        {"customer_id": "C2", "email": None, "phone": "+5678"},
        {"customer_id": "C3", "email": "c@cdp.io", "phone": None},
        {"customer_id": "C1", "email": "a@cdp.io", "phone": "+1234"},  # Duplicate C1
    ]

    expected_fields = ["customer_id", "email", "phone"]
    # Total cells: 4 * 3 = 12. Non-null populated: 3 + 2 + 2 + 3 = 10. 10/12 = 83.33%
    comp = DataQualityEngine.evaluate_completeness(records, expected_fields)
    assert comp == 83.33

    # Uniqueness: 3 unique keys out of 4 records = 75.0%
    uniq = DataQualityEngine.evaluate_uniqueness(records, "customer_id")
    assert uniq == 75.0


def test_overall_weighted_score():
    """Verify 6-dimension weighted overall calculation."""
    overall = DataQualityEngine.calculate_overall_score(
        completeness=100.0,
        accuracy=100.0,
        validity=100.0,
        consistency=100.0,
        uniqueness=100.0,
        freshness=100.0,
    )
    assert overall == 100.0


def test_field_null_ratios_and_outliers():
    """Verify field-level null ratio calculation and Z-score outlier detection."""
    records = [
        {"customer_id": "C1", "email": "a@cdp.io", "amount": 10.0},
        {"customer_id": "C2", "email": None, "amount": 12.0},
        {"customer_id": "C3", "email": "c@cdp.io", "amount": 11.0},
        {"customer_id": "C4", "email": None, "amount": 11.5},
        {"customer_id": "C5", "email": "e@cdp.io", "amount": 500.0},  # Extreme outlier
    ]

    ratios = DataQualityEngine.evaluate_field_null_ratios(records, ["customer_id", "email", "amount"])
    assert ratios["customer_id"] == 0.0
    assert ratios["email"] == 0.4  # 2 of 5 are null
    assert ratios["amount"] == 0.0

    outliers = DataQualityEngine.detect_numerical_outliers(records, "amount", z_threshold=1.5)
    assert len(outliers) == 1
    assert outliers[0]["record_index"] == 4
    assert outliers[0]["value"] == 500.0
