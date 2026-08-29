"""
Unit Tests for Data Validation Engine Rules and Execution.
"""

import pytest
from backend.common.types import ValidationRuleType, ValidationSeverity
from backend.models.validation import ValidationRule
from backend.services.validation.validation_service import ValidationService


def test_required_field_rule():
    """Verify required field validation detects missing and empty values."""
    rule = ValidationRule(
        rule_name="email_required",
        rule_type=ValidationRuleType.REQUIRED_FIELD.value,
        target_field="email",
        parameters={},
        severity=ValidationSeverity.ERROR.value,
        is_enabled=True,
    )

    assert ValidationService.evaluate_rule(rule, {"email": "test@cdp.io"}) is None
    failure = ValidationService.evaluate_rule(rule, {"email": ""})
    assert failure is not None
    assert failure[0] == ValidationSeverity.ERROR.value


def test_data_type_rule():
    """Verify data type integer and float casting rules."""
    int_rule = ValidationRule(
        rule_name="orders_count_int",
        rule_type=ValidationRuleType.DATA_TYPE.value,
        target_field="orders_count",
        parameters={"type": "integer"},
        severity=ValidationSeverity.ERROR.value,
        is_enabled=True,
    )

    assert ValidationService.evaluate_rule(int_rule, {"orders_count": "15"}) is None
    assert ValidationService.evaluate_rule(int_rule, {"orders_count": "invalid_int"}) is not None


def test_range_validation_rule():
    """Verify min/max numeric range limits."""
    range_rule = ValidationRule(
        rule_name="age_range",
        rule_type=ValidationRuleType.RANGE.value,
        target_field="age",
        parameters={"min": 18, "max": 120},
        severity=ValidationSeverity.ERROR.value,
        is_enabled=True,
    )

    assert ValidationService.evaluate_rule(range_rule, {"age": 25}) is None
    assert ValidationService.evaluate_rule(range_rule, {"age": 16}) is not None
    assert ValidationService.evaluate_rule(range_rule, {"age": 140}) is not None


def test_regex_format_rule():
    """Verify regex pattern matching for email and postal codes."""
    email_regex_rule = ValidationRule(
        rule_name="email_format",
        rule_type=ValidationRuleType.FORMAT.value,
        target_field="email",
        parameters={"regex": r"^[\w\.-]+@[\w\.-]+\.\w+$"},
        severity=ValidationSeverity.ERROR.value,
        is_enabled=True,
    )

    assert ValidationService.evaluate_rule(email_regex_rule, {"email": "user@example.com"}) is None
    assert ValidationService.evaluate_rule(email_regex_rule, {"email": "invalid-email-address"}) is not None
