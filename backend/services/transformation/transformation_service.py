"""
Enterprise Data Transformation Engine.
Standardizes source-specific schemas into canonical CDP models via Field Mapping, Type Conversions,
Regex Normalizations, and a Domain-Specific Language (DSL) for Derived Fields.
"""

import ast
import operator
import re
from datetime import datetime, timezone
from typing import Any, Callable, Dict, List, Optional
from dateutil import parser as date_parser

from backend.common.exceptions import TransformationException
from backend.common.logging import logger
from backend.models.transformations import DerivedFieldRule, FieldMappingRule, TransformationPipeline


# Safe AST Expression Evaluator for Derived Fields DSL
class SafeExpressionEvaluator:
    """Safely evaluates arithmetic and string concatenation expressions without using insecure eval()."""

    ALLOWED_OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
    }

    @classmethod
    def evaluate(cls, expression: str, context: Dict[str, Any]) -> Any:
        """Evaluate mathematical or string expression against record context."""
        try:
            tree = ast.parse(expression, mode="eval")
            return cls._eval_node(tree.body, context)
        except Exception as e:
            logger.warning(f"DSL evaluation failed for expression '{expression}': {e}")
            return None

    @classmethod
    def _eval_node(cls, node: ast.AST, context: Dict[str, Any]) -> Any:
        if isinstance(node, ast.Constant):
            return node.value
        elif isinstance(node, ast.Name):
            return context.get(node.id)
        elif isinstance(node, ast.BinOp):
            left = cls._eval_node(node.left, context)
            right = cls._eval_node(node.right, context)
            op_type = type(node.op)
            if op_type in cls.ALLOWED_OPERATORS:
                return cls.ALLOWED_OPERATORS[op_type](left, right)
            raise ValueError(f"Unsupported operator: {op_type}")
        elif isinstance(node, ast.UnaryOp):
            operand = cls._eval_node(node.operand, context)
            op_type = type(node.op)
            if op_type in cls.ALLOWED_OPERATORS:
                return cls.ALLOWED_OPERATORS[op_type](operand)
            raise ValueError(f"Unsupported unary operator: {op_type}")
        elif isinstance(node, ast.Call):
            # Built-in functions: CONCAT, UPPER, LOWER, COALESCE, ROUND
            func_name = node.func.id.upper() if isinstance(node.func, ast.Name) else ""
            args = [cls._eval_node(arg, context) for arg in node.args]
            if func_name == "CONCAT":
                return "".join(str(a) for a in args if a is not None)
            elif func_name == "UPPER":
                return str(args[0]).upper() if args and args[0] is not None else None
            elif func_name == "LOWER":
                return str(args[0]).lower() if args and args[0] is not None else None
            elif func_name == "COALESCE":
                for a in args:
                    if a is not None and a != "":
                        return a
                return None
            elif func_name == "ROUND":
                return round(float(args[0]), int(args[1])) if len(args) > 1 else round(float(args[0]))
            raise ValueError(f"Unsupported function: {func_name}")
        else:
            raise ValueError(f"Unsupported AST node: {type(node)}")


class Normalizers:
    """Standard field normalization functions."""

    @staticmethod
    def email_normalize(val: Any) -> Optional[str]:
        """Normalize email: strip whitespace and lowercase."""
        if not val:
            return None
        s = str(val).strip().lower()
        return s if "@" in s else None

    @staticmethod
    def phone_e164(val: Any) -> Optional[str]:
        """Normalize phone number to international E.164-style digits with leading +."""
        if not val:
            return None
        digits = re.sub(r"[^\d+]", "", str(val))
        if not digits:
            return None
        if not digits.startswith("+"):
            # Default prefix +1 if 10 digits, or just attach +
            if len(digits) == 10:
                digits = "+1" + digits
            else:
                digits = "+" + digits
        return digits

    @staticmethod
    def date_iso8601(val: Any) -> Optional[str]:
        """Parse various date formats into ISO-8601 string."""
        if not val:
            return None
        if isinstance(val, datetime):
            return val.isoformat()
        try:
            dt = date_parser.parse(str(val))
            return dt.isoformat()
        except Exception:
            return str(val)

    @staticmethod
    def trim(val: Any) -> Optional[str]:
        """Strip leading/trailing whitespace."""
        return str(val).strip() if val is not None else None

    @staticmethod
    def lower(val: Any) -> Optional[str]:
        """Convert string to lowercase."""
        return str(val).lower() if val is not None else None

    @staticmethod
    def upper(val: Any) -> Optional[str]:
        """Convert string to uppercase."""
        return str(val).upper() if val is not None else None

    @staticmethod
    def to_int(val: Any) -> Optional[int]:
        """Cast to integer."""
        if val is None or val == "":
            return None
        try:
            return int(float(val))
        except (ValueError, TypeError):
            return None

    @staticmethod
    def to_float(val: Any) -> Optional[float]:
        """Cast to float."""
        if val is None or val == "":
            return None
        try:
            return float(val)
        except (ValueError, TypeError):
            return None

    @staticmethod
    def to_bool(val: Any) -> bool:
        """Cast to boolean."""
        if val is None:
            return False
        return str(val).lower() in ["true", "1", "yes", "y", "t"]


NORMALIZER_REGISTRY: Dict[str, Callable[[Any], Any]] = {
    "email_normalize": Normalizers.email_normalize,
    "phone_e164": Normalizers.phone_e164,
    "date_iso8601": Normalizers.date_iso8601,
    "trim": Normalizers.trim,
    "lower": Normalizers.lower,
    "upper": Normalizers.upper,
    "to_int": Normalizers.to_int,
    "to_float": Normalizers.to_float,
    "to_bool": Normalizers.to_bool,
}


class TransformationService:
    """Service executing field mappings, type conversions, and derived attributes."""

    @staticmethod
    def transform_record(
        mappings: List[FieldMappingRule],
        derived_rules: List[DerivedFieldRule],
        source_record: Dict[str, Any],
        preserve_unmapped: bool = False,
    ) -> Dict[str, Any]:
        """
        Transform a raw source dictionary into a standardized canonical dictionary.
        Applies field mapping rules and evaluates derived field expressions.
        """
        canonical: Dict[str, Any] = {}
        if preserve_unmapped:
            canonical.update(source_record)

        # 1. Field Mapping Rules
        for m in sorted(mappings, key=lambda x: x.execution_order):
            if not m.is_active:
                continue

            raw_val = source_record.get(m.source_field)
            if raw_val is None and m.default_value is not None:
                raw_val = m.default_value

            if raw_val is not None and m.normalization_function:
                norm_fn = NORMALIZER_REGISTRY.get(m.normalization_function)
                if norm_fn:
                    transformed_val = norm_fn(raw_val)
                else:
                    transformed_val = raw_val
            else:
                transformed_val = raw_val

            canonical[m.target_field] = transformed_val

        # 2. Derived Field Rules
        combined_context = {**source_record, **canonical}
        for d in derived_rules:
            if not d.is_active:
                continue
            derived_val = SafeExpressionEvaluator.evaluate(d.expression_dsl, combined_context)
            canonical[d.output_field_name] = derived_val
            combined_context[d.output_field_name] = derived_val

        return canonical

    @staticmethod
    def transform_batch(
        mappings: List[FieldMappingRule],
        derived_rules: List[DerivedFieldRule],
        records: List[Dict[str, Any]],
        preserve_unmapped: bool = False,
    ) -> List[Dict[str, Any]]:
        """Transform a collection of records in bulk."""
        return [
            TransformationService.transform_record(
                mappings, derived_rules, rec, preserve_unmapped=preserve_unmapped
            )
            for rec in records
        ]
