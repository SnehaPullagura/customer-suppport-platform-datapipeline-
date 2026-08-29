"""
Unit Tests for Dynamic Segmentation AST Rule Engine.
"""

import pytest
from backend.services.segmentation.segmentation_engine import SegmentRuleEvaluator


def test_segment_predicate_evaluation():
    """Verify single predicate operator evaluations."""
    cust = {"lifetime_value": 75000.0, "total_orders": 12, "country": "United States", "status": "ACTIVE"}

    assert SegmentRuleEvaluator.evaluate_condition(cust, "lifetime_value", "GREATER_THAN", 50000) is True
    assert SegmentRuleEvaluator.evaluate_condition(cust, "total_orders", "LESS_THAN", 5) is False
    assert SegmentRuleEvaluator.evaluate_condition(cust, "country", "EQUALS", "United States") is True
    assert SegmentRuleEvaluator.evaluate_condition(cust, "country", "IN", ["United States", "Canada"]) is True
    assert SegmentRuleEvaluator.evaluate_condition(cust, "country", "NOT_IN", ["United Kingdom"]) is True


def test_nested_ast_boolean_tree():
    """Verify composite boolean logic: (spend > 50k AND orders >= 5) OR vip == True."""
    tree = {
        "combinator": "OR",
        "rules": [
            {
                "combinator": "AND",
                "rules": [
                    {"field": "lifetime_value", "operator": "GREATER_THAN", "value": 50000},
                    {"field": "total_orders", "operator": "GREATER_THAN_OR_EQUAL", "value": 5},
                ],
            },
            {"field": "is_vip", "operator": "EQUALS", "value": "true"},
        ],
    }

    # Matches branch 1
    cust1 = {"lifetime_value": 60000, "total_orders": 8, "is_vip": "false"}
    assert SegmentRuleEvaluator.evaluate_ast_tree(tree, cust1) is True

    # Matches branch 2
    cust2 = {"lifetime_value": 500, "total_orders": 1, "is_vip": "true"}
    assert SegmentRuleEvaluator.evaluate_ast_tree(tree, cust2) is True

    # Fails both
    cust3 = {"lifetime_value": 1000, "total_orders": 2, "is_vip": "false"}
    assert SegmentRuleEvaluator.evaluate_ast_tree(tree, cust3) is False
