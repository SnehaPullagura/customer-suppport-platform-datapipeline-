"""
Enterprise Data Validation Engine.
Executes multi-rule validation over incoming records: Schema, Required Fields, Data Types, Regex/Formats, Range limits, Null checks, and Custom Business Rules.
"""

import re
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import ValidationException
from backend.common.logging import logger
from backend.common.types import ValidationRuleType, ValidationSeverity
from backend.models.validation import ValidationRule, ValidationRuleSet, ValidationRunLog


class ValidationResult:
    """Result of evaluating a record against a set of validation rules."""

    def __init__(self, record: Dict[str, Any]):
        self.record = record
        self.is_valid = True
        self.errors: List[Dict[str, Any]] = []
        self.warnings: List[Dict[str, Any]] = []

    def add_error(self, field: str, rule_name: str, message: str) -> None:
        """Record a critical validation error."""
        self.is_valid = False
        self.errors.append({"field": field, "rule": rule_name, "message": message, "severity": "ERROR"})

    def add_warning(self, field: str, rule_name: str, message: str) -> None:
        """Record a validation warning."""
        self.warnings.append({"field": field, "rule": rule_name, "message": message, "severity": "WARNING"})


class ValidationService:
    """Enterprise Data Validation Engine and RuleSet Manager."""

    @staticmethod
    def evaluate_rule(rule: ValidationRule, record: Dict[str, Any]) -> Optional[Tuple[str, str]]:
        """
        Evaluate a single rule against a record.
        Returns None if rule passes, or (severity, error_message) if it fails.
        """
        if not rule.is_enabled:
            return None

        field_name = rule.target_field
        val = record.get(field_name)
        params = rule.parameters or {}
        rtype = rule.rule_type

        # 1. REQUIRED FIELD
        if rtype == ValidationRuleType.REQUIRED_FIELD.value:
            if val is None or val == "":
                tmpl = rule.error_message_template or "Field '{field}' is required."
                return (rule.severity, tmpl.format(field=field_name))

        # 2. NULL CHECK
        elif rtype == ValidationRuleType.NULL.value:
            disallow_null = params.get("disallow_null", True)
            if disallow_null and val is None:
                return (rule.severity, f"Field '{field_name}' must not be null.")

        # If value is absent and not required, skip type/range checks
        if val is None or val == "":
            return None

        # 3. DATA TYPE
        if rtype == ValidationRuleType.DATA_TYPE.value:
            expected_type = params.get("type", "string").lower()
            if expected_type in ["int", "integer"]:
                try:
                    int(val)
                except (ValueError, TypeError):
                    return (rule.severity, f"Field '{field_name}' must be an integer (got {val}).")
            elif expected_type in ["float", "number"]:
                try:
                    float(val)
                except (ValueError, TypeError):
                    return (rule.severity, f"Field '{field_name}' must be a float (got {val}).")
            elif expected_type in ["bool", "boolean"]:
                if str(val).lower() not in ["true", "false", "1", "0"]:
                    return (rule.severity, f"Field '{field_name}' must be a boolean.")

        # 4. FORMAT / REGEX
        elif rtype == ValidationRuleType.FORMAT.value:
            regex_pattern = params.get("regex")
            if regex_pattern and not re.match(regex_pattern, str(val)):
                return (rule.severity, params.get("custom_message", f"Field '{field_name}' failed regex format match."))

        # 5. RANGE LIMITS
        elif rtype == ValidationRuleType.RANGE.value:
            try:
                num_val = float(val)
                min_val = params.get("min")
                max_val = params.get("max")
                if min_val is not None and num_val < float(min_val):
                    return (rule.severity, f"Field '{field_name}' value {num_val} is below minimum {min_val}.")
                if max_val is not None and num_val > float(max_val):
                    return (rule.severity, f"Field '{field_name}' value {num_val} exceeds maximum {max_val}.")
            except (ValueError, TypeError):
                return (rule.severity, f"Field '{field_name}' could not be parsed for range validation.")

        # 6. BUSINESS RULE / ALLOWED VALUES
        elif rtype == ValidationRuleType.BUSINESS_RULE.value:
            allowed_values = params.get("allowed_values")
            if allowed_values and str(val) not in [str(x) for x in allowed_values]:
                return (rule.severity, f"Field '{field_name}' value '{val}' is not in allowed list: {allowed_values}")

        return None

    @staticmethod
    def validate_record(rules: List[ValidationRule], record: Dict[str, Any]) -> ValidationResult:
        """Execute all rules in rule set against a single record."""
        result = ValidationResult(record)
        for rule in rules:
            failure = ValidationService.evaluate_rule(rule, record)
            if failure:
                severity, msg = failure
                if severity == ValidationSeverity.ERROR.value:
                    result.add_error(rule.target_field, rule.rule_name, msg)
                else:
                    result.add_warning(rule.target_field, rule.rule_name, msg)
        return result

    @staticmethod
    def validate_batch(
        rules: List[ValidationRule],
        records: List[Dict[str, Any]],
    ) -> Tuple[List[Dict[str, Any]], List[ValidationResult]]:
        """Validate a list of records. Returns (valid_records, invalid_results)."""
        valid_records: List[Dict[str, Any]] = []
        invalid_results: List[ValidationResult] = []

        for r in records:
            res = ValidationService.validate_record(rules, r)
            if res.is_valid:
                valid_records.append(r)
            else:
                invalid_results.append(res)

        return valid_records, invalid_results

    # -------------------------------------------------------------------------
    # Rule Set Database Management
    # -------------------------------------------------------------------------
    @staticmethod
    async def create_rule_set(
        session: AsyncSession,
        name: str,
        target_entity: str,
        description: Optional[str] = None,
    ) -> ValidationRuleSet:
        """Create a new Validation Rule Set."""
        existing = await session.execute(select(ValidationRuleSet).where(ValidationRuleSet.name == name.strip()))
        if existing.scalar_one_or_none():
            raise ValidationException(f"ValidationRuleSet '{name}' already exists.")

        rule_set = ValidationRuleSet(
            name=name.strip(),
            target_entity=target_entity.strip(),
            description=description,
            is_active=True,
            version=1,
        )
        session.add(rule_set)
        await session.flush()
        return rule_set

    @staticmethod
    async def add_rule_to_set(
        session: AsyncSession,
        rule_set_id: str,
        rule_name: str,
        rule_type: ValidationRuleType,
        target_field: str,
        parameters: Dict[str, Any],
        severity: ValidationSeverity = ValidationSeverity.ERROR,
        error_message_template: Optional[str] = None,
    ) -> ValidationRule:
        """Add an individual validation rule to an existing rule set."""
        rtype_val = rule_type.value if isinstance(rule_type, ValidationRuleType) else str(rule_type)
        sev_val = severity.value if isinstance(severity, ValidationSeverity) else str(severity)

        rule = ValidationRule(
            rule_set_id=rule_set_id,
            rule_name=rule_name.strip(),
            rule_type=rtype_val,
            target_field=target_field.strip(),
            parameters=parameters,
            severity=sev_val,
            error_message_template=error_message_template or f"Validation failed for field {target_field}",
            is_enabled=True,
        )
        session.add(rule)
        await session.flush()
        return rule

    @staticmethod
    async def get_active_rules_for_entity(
        session: AsyncSession,
        target_entity: str,
    ) -> List[ValidationRule]:
        """Fetch all enabled validation rules across active rule sets for an entity type."""
        result = await session.execute(
            select(ValidationRule)
            .join(ValidationRuleSet)
            .where(
                ValidationRuleSet.target_entity == target_entity,
                ValidationRuleSet.is_active == True,
                ValidationRule.is_enabled == True,
            )
        )
        return list(result.scalars().all())
