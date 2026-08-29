"""
Enterprise Customer Segmentation Engine with AST Rule Evaluator and Real-Time Event Triggers.
Evaluates complex boolean rule trees (AND / OR / NOT) across profile attributes, commercial statistics, and event behavior.
"""

import re
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Set, Tuple
from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException, ValidationException
from backend.common.logging import logger
from backend.common.telemetry import telemetry
from backend.common.types import SegmentOperator, SegmentType
from backend.models.events import CustomerEvent
from backend.models.profiles import CustomerProfile
from backend.models.segmentation import (
    RealtimeTrigger,
    Segment,
    SegmentHistory,
    SegmentMembership,
    SegmentRule,
)


class SegmentRuleEvaluator:
    """Evaluates individual rule conditions and composite AST rule trees against customer data."""

    @staticmethod
    def evaluate_condition(
        customer_data: Dict[str, Any],
        field_name: str,
        operator_str: str,
        target_value: Any,
    ) -> bool:
        """Evaluate a single predicate condition."""
        val = customer_data.get(field_name)

        # 1. NULL CHECKS
        if operator_str in [SegmentOperator.IS_NULL.value, "IS_NULL"]:
            return val is None or val == ""
        if operator_str in [SegmentOperator.IS_NOT_NULL.value, "IS_NOT_NULL"]:
            return val is not None and val != ""

        if val is None:
            return False

        # 2. EQUALITY
        if operator_str in [SegmentOperator.EQUALS.value, "EQUALS", "=="]:
            return str(val).strip().lower() == str(target_value).strip().lower()
        if operator_str in [SegmentOperator.NOT_EQUALS.value, "NOT_EQUALS", "!="]:
            return str(val).strip().lower() != str(target_value).strip().lower()

        # 3. NUMERIC COMPARISONS
        try:
            num_val = float(val)
            num_target = float(target_value)
            if operator_str in [SegmentOperator.GREATER_THAN.value, "GREATER_THAN", ">"]:
                return num_val > num_target
            if operator_str in [SegmentOperator.GREATER_THAN_OR_EQUAL.value, "GREATER_THAN_OR_EQUAL", ">="]:
                return num_val >= num_target
            if operator_str in [SegmentOperator.LESS_THAN.value, "LESS_THAN", "<"]:
                return num_val < num_target
            if operator_str in [SegmentOperator.LESS_THAN_OR_EQUAL.value, "LESS_THAN_OR_EQUAL", "<="]:
                return num_val <= num_target
        except (ValueError, TypeError):
            pass

        # 4. STRING PREDICATES
        s_val = str(val).lower()
        s_target = str(target_value).lower()
        if operator_str in [SegmentOperator.CONTAINS.value, "CONTAINS"]:
            return s_target in s_val
        if operator_str in [SegmentOperator.NOT_CONTAINS.value, "NOT_CONTAINS"]:
            return s_target not in s_val
        if operator_str in [SegmentOperator.STARTS_WITH.value, "STARTS_WITH"]:
            return s_val.startswith(s_target)
        if operator_str in [SegmentOperator.ENDS_WITH.value, "ENDS_WITH"]:
            return s_val.endswith(s_target)

        # 5. IN / NOT IN LISTS
        if operator_str in [SegmentOperator.IN.value, "IN"]:
            allowed = [str(x).strip().lower() for x in (target_value if isinstance(target_value, list) else str(target_value).split(","))]
            return s_val in allowed
        if operator_str in [SegmentOperator.NOT_IN.value, "NOT_IN"]:
            disallowed = [str(x).strip().lower() for x in (target_value if isinstance(target_value, list) else str(target_value).split(","))]
            return s_val not in disallowed

        # 6. REGEX MATCH
        if operator_str in [SegmentOperator.MATCHES_REGEX.value, "MATCHES_REGEX"]:
            return bool(re.search(str(target_value), str(val)))

        # 7. TEMPORAL (WITHIN_PAST_DAYS)
        if operator_str in [SegmentOperator.WITHIN_PAST_DAYS.value, "WITHIN_PAST_DAYS"]:
            try:
                days = int(target_value)
                if isinstance(val, str):
                    from dateutil import parser
                    dt_val = parser.parse(val)
                elif isinstance(val, datetime):
                    dt_val = val
                else:
                    return False
                cutoff = datetime.now(timezone.utc) - timedelta(days=days)
                if dt_val.tzinfo is None:
                    dt_val = dt_val.replace(tzinfo=timezone.utc)
                return dt_val >= cutoff
            except Exception:
                return False

        return False

    @staticmethod
    def evaluate_ast_tree(node: Dict[str, Any], context: Dict[str, Any]) -> bool:
        """
        Recursively evaluate JSON-based boolean AST tree.
        Format:
        {
          "combinator": "AND" | "OR",
          "rules": [
             {"field": "lifetime_value", "operator": "GREATER_THAN", "value": 50000},
             {"field": "total_orders_count", "operator": "GREATER_THAN", "value": 5},
             {"combinator": "OR", "rules": [...]}
          ]
        }
        """
        if not node:
            return True

        # Leaf predicate
        if "field" in node and "operator" in node:
            return SegmentRuleEvaluator.evaluate_condition(
                customer_data=context,
                field_name=node["field"],
                operator_str=node["operator"],
                target_value=node.get("value"),
            )

        combinator = node.get("combinator", "AND").upper()
        rules = node.get("rules", [])
        if not rules:
            return True

        if combinator == "AND":
            return all(SegmentRuleEvaluator.evaluate_ast_tree(r, context) for r in rules)
        elif combinator == "OR":
            return any(SegmentRuleEvaluator.evaluate_ast_tree(r, context) for r in rules)
        elif combinator == "NOT":
            return not SegmentRuleEvaluator.evaluate_ast_tree(rules[0], context) if rules else True

        return True


class SegmentationEngine:
    """Service for managing customer segments, membership recalculations, and real-time triggers."""

    @staticmethod
    async def create_segment(
        session: AsyncSession,
        name: str,
        rule_expression: Dict[str, Any],
        segment_type: SegmentType = SegmentType.DYNAMIC,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
        created_by: Optional[str] = None,
    ) -> Segment:
        """Create a new customer segment with AST rule expression."""
        clean_name = name.strip()
        existing = await session.execute(select(Segment).where(Segment.name == clean_name))
        if existing.scalar_one_or_none():
            raise ValidationException(f"Segment '{clean_name}' already exists.")

        stype_val = segment_type.value if isinstance(segment_type, SegmentType) else str(segment_type)
        segment = Segment(
            name=clean_name,
            description=description,
            segment_type=stype_val,
            rule_expression=rule_expression,
            is_active=True,
            member_count=0,
            tags=tags or [],
            created_by=created_by,
        )
        session.add(segment)
        await session.flush()

        logger.info(f"Segment created: '{segment.name}' ({segment.segment_type})")
        return segment

    @staticmethod
    async def recalculate_segment_memberships(
        session: AsyncSession,
        segment_id: str,
    ) -> int:
        """Evaluate segment rules against all active customer profiles and update membership table."""
        result = await session.execute(select(Segment).where(Segment.id == segment_id))
        segment = result.scalar_one_or_none()
        if not segment:
            raise EntityNotFoundException("Segment", segment_id)

        # Clear existing memberships
        await session.execute(
            delete(SegmentMembership).where(SegmentMembership.segment_id == segment.id)
        )

        # Load all customer profiles
        profiles_res = await session.execute(select(CustomerProfile))
        profiles = list(profiles_res.scalars().all())

        qualifying_customer_ids: List[str] = []

        for p in profiles:
            context = {
                "customer_id": p.unified_customer_id,
                "email": p.primary_email,
                "phone": p.primary_phone,
                "first_name": p.first_name,
                "last_name": p.last_name,
                "full_name": p.full_name,
                "lifetime_value": p.lifetime_value,
                "total_orders_count": p.total_orders_count,
                "average_order_value": p.average_order_value,
                "engagement_score": p.engagement_score,
                "churn_risk_score": p.churn_risk_score,
                "status": p.status,
                "first_seen_at": p.first_seen_at,
                "last_seen_at": p.last_seen_at,
                "last_purchase_at": p.last_purchase_at,
                **(p.custom_attributes or {}),
            }

            if SegmentRuleEvaluator.evaluate_ast_tree(segment.rule_expression, context):
                qualifying_customer_ids.append(p.unified_customer_id)

        # Bulk insert memberships
        now = datetime.now(timezone.utc)
        for cust_id in qualifying_customer_ids:
            mem = SegmentMembership(
                segment_id=segment.id,
                unified_customer_id=cust_id,
                joined_at=now,
                is_active=True,
            )
            session.add(mem)

        segment.member_count = len(qualifying_customer_ids)
        segment.last_recalculated_at = now

        # Add history point
        history = SegmentHistory(
            segment_id=segment.id,
            recorded_at=now,
            total_members=len(qualifying_customer_ids),
            added_count=len(qualifying_customer_ids),
            removed_count=0,
        )
        session.add(history)

        await session.flush()
        telemetry.record_ingested_event(source_type="segment_engine", event_type="recalculate")
        logger.info(f"Segment '{segment.name}' recalculated: {len(qualifying_customer_ids)} members.")
        return len(qualifying_customer_ids)

    @staticmethod
    async def evaluate_realtime_event_trigger(
        session: AsyncSession,
        event_payload: Dict[str, Any],
    ) -> List[str]:
        """Evaluate real-time event triggers to dynamically add or remove customer from segments."""
        event_type = event_payload.get("event_type")
        customer_id = event_payload.get("customer_id")
        if not event_type or not customer_id:
            return []

        triggers_res = await session.execute(
            select(RealtimeTrigger).where(
                RealtimeTrigger.event_type == event_type,
                RealtimeTrigger.is_active == True,
            )
        )
        triggers = list(triggers_res.scalars().all())
        affected_segments: List[str] = []

        for trig in triggers:
            # Check filter condition
            if SegmentRuleEvaluator.evaluate_ast_tree(trig.filter_condition, event_payload):
                if trig.action == "ADD":
                    # Add membership if not present
                    mem_res = await session.execute(
                        select(SegmentMembership).where(
                            SegmentMembership.segment_id == trig.segment_id,
                            SegmentMembership.unified_customer_id == customer_id,
                        )
                    )
                    if not mem_res.scalar_one_or_none():
                        new_mem = SegmentMembership(
                            segment_id=trig.segment_id,
                            unified_customer_id=customer_id,
                            is_active=True,
                        )
                        session.add(new_mem)
                        affected_segments.append(trig.segment_id)
                elif trig.action == "REMOVE":
                    await session.execute(
                        delete(SegmentMembership).where(
                            SegmentMembership.segment_id == trig.segment_id,
                            SegmentMembership.unified_customer_id == customer_id,
                        )
                    )
                    affected_segments.append(trig.segment_id)

        if affected_segments:
            await session.flush()

        return affected_segments
