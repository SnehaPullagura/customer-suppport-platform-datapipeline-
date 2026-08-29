"""
Unit Tests for Data Transformation Engine, Normalizers, and Derived Fields DSL.
"""

import pytest
from backend.models.transformations import DerivedFieldRule, FieldMappingRule
from backend.services.transformation.transformation_service import (
    Normalizers,
    SafeExpressionEvaluator,
    TransformationService,
)


def test_normalizers():
    """Verify built-in normalizers (email, phone, dates, strings)."""
    assert Normalizers.email_normalize("  SARAH.Connor@Example.COM  ") == "sarah.connor@example.com"
    assert Normalizers.phone_e164("(415) 555-0199") == "+14155550199"
    assert Normalizers.phone_e164("+44 20 7946 0912") == "+442079460912"
    assert Normalizers.to_int("42") == 42
    assert Normalizers.to_float("3.14159") == 3.14159
    assert Normalizers.to_bool("true") is True
    assert Normalizers.to_bool("0") is False


def test_safe_expression_evaluator_math():
    """Verify arithmetic AST DSL expressions."""
    ctx = {"orders_count": 5, "avg_order_value": 120.0, "discount": 50.0}
    expr = "(orders_count * avg_order_value) - discount"
    val = SafeExpressionEvaluator.evaluate(expr, ctx)
    assert val == 550.0


def test_safe_expression_evaluator_string_concat():
    """Verify CONCAT and string formatting functions in DSL."""
    ctx = {"first_name": "Sarah", "last_name": "Connor"}
    expr = "CONCAT(first_name, ' ', last_name)"
    val = SafeExpressionEvaluator.evaluate(expr, ctx)
    assert val == "Sarah Connor"


def test_transformation_pipeline_execution():
    """Verify end-to-end transformation mapping raw source payload to canonical schema."""
    mappings = [
        FieldMappingRule(
            source_field="cust_email",
            target_field="email",
            normalization_function="email_normalize",
            execution_order=1,
            is_active=True,
        ),
        FieldMappingRule(
            source_field="mobile_num",
            target_field="phone",
            normalization_function="phone_e164",
            execution_order=2,
            is_active=True,
        ),
    ]

    derived = [
        DerivedFieldRule(
            output_field_name="full_name",
            expression_dsl="CONCAT(fname, ' ', lname)",
            is_active=True,
        )
    ]

    raw_data = {
        "cust_email": " JOHN.WICK@HOTEL.COM ",
        "mobile_num": "212-555-0144",
        "fname": "John",
        "lname": "Wick",
    }

    canonical = TransformationService.transform_record(mappings, derived, raw_data)

    assert canonical["email"] == "john.wick@hotel.com"
    assert canonical["phone"] == "+12125550144"
    assert canonical["full_name"] == "John Wick"
