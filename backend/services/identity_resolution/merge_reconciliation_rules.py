"""
Attribute Survivorship and Merge Conflict Reconciliation Rules Engine.
Defines deterministic and priority-based business logic for selecting winning attributes
when two customer profiles or identity clusters merge into a Golden Record.
"""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional


class SurvivorshipStrategy(str, Enum):
    """Strategies for resolving conflicting customer profile attributes upon merge."""
    MOST_RECENT = "MOST_RECENT"
    HIGHEST_CONFIDENCE_SOURCE = "HIGHEST_CONFIDENCE_SOURCE"
    SOURCE_PRIORITY_ORDER = "SOURCE_PRIORITY_ORDER"
    LONGEST_NON_EMPTY = "LONGEST_NON_EMPTY"
    MOST_FREQUENT_VALUE = "MOST_FREQUENT_VALUE"
    NUMERIC_MAX = "NUMERIC_MAX"
    NUMERIC_SUM = "NUMERIC_SUM"
    UNION_ARRAY = "UNION_ARRAY"


class AttributeReconciler:
    """Evaluates conflicting attribute fields across multiple customer profiles during merge."""

    DEFAULT_SOURCE_PRIORITY = [
        "CRM_HUBSPOT",
        "SALESFORCE",
        "SHOPIFY_STORE",
        "STRIPE_BILLING",
        "WEB_CHECKOUT",
        "MOBILE_APP",
        "ANALYTICS_SDK",
    ]

    @classmethod
    def reconcile_field(
        cls,
        field_name: str,
        candidates: List[Dict[str, Any]],
        strategy: SurvivorshipStrategy = SurvivorshipStrategy.MOST_RECENT,
    ) -> Any:
        """
        Candidates list contains: [{"value": ..., "source": ..., "timestamp": ..., "confidence": ...}]
        """
        valid_candidates = [c for c in candidates if c.get("value") is not None and str(c.get("value")).strip() != ""]
        if not valid_candidates:
            return None

        if len(valid_candidates) == 1:
            return valid_candidates[0]["value"]

        if strategy == SurvivorshipStrategy.MOST_RECENT:
            sorted_c = sorted(valid_candidates, key=lambda x: str(x.get("timestamp", "")), reverse=True)
            return sorted_c[0]["value"]

        elif strategy == SurvivorshipStrategy.HIGHEST_CONFIDENCE_SOURCE:
            sorted_c = sorted(valid_candidates, key=lambda x: float(x.get("confidence", 1.0)), reverse=True)
            return sorted_c[0]["value"]

        elif strategy == SurvivorshipStrategy.SOURCE_PRIORITY_ORDER:
            def get_source_rank(cand: Dict[str, Any]) -> int:
                src = str(cand.get("source", "")).upper()
                for idx, prioritized_src in enumerate(cls.DEFAULT_SOURCE_PRIORITY):
                    if prioritized_src in src:
                        return idx
                return 999  # Lowest priority for unrecognized sources

            sorted_c = sorted(valid_candidates, key=get_source_rank)
            return sorted_c[0]["value"]

        elif strategy == SurvivorshipStrategy.LONGEST_NON_EMPTY:
            sorted_c = sorted(valid_candidates, key=lambda x: len(str(x.get("value", ""))), reverse=True)
            return sorted_c[0]["value"]

        elif strategy == SurvivorshipStrategy.NUMERIC_MAX:
            nums = [float(c["value"]) for c in valid_candidates if str(c["value"]).replace(".", "", 1).isdigit()]
            return max(nums) if nums else None

        elif strategy == SurvivorshipStrategy.NUMERIC_SUM:
            nums = [float(c["value"]) for c in valid_candidates if str(c["value"]).replace(".", "", 1).isdigit()]
            return sum(nums) if nums else 0.0

        elif strategy == SurvivorshipStrategy.UNION_ARRAY:
            combined = set()
            for c in valid_candidates:
                val = c["value"]
                if isinstance(val, list):
                    combined.update(val)
                elif val:
                    combined.add(val)
            return list(combined)

        return valid_candidates[0]["value"]

    @classmethod
    def reconcile_full_profile(
        cls,
        profile_a: Dict[str, Any],
        profile_b: Dict[str, Any],
        source_a: str = "primary",
        source_b: str = "secondary",
    ) -> Dict[str, Any]:
        """
        Merge two complete customer profile dictionaries into a single Golden Record.
        """
        all_keys = set(profile_a.keys()).union(set(profile_b.keys()))
        merged: Dict[str, Any] = {}

        for k in all_keys:
            cand = [
                {"value": profile_a.get(k), "source": source_a, "timestamp": profile_a.get("updated_at")},
                {"value": profile_b.get(k), "source": source_b, "timestamp": profile_b.get("updated_at")},
            ]

            if k in ["lifetime_value", "total_orders_count"]:
                merged[k] = cls.reconcile_field(k, cand, SurvivorshipStrategy.NUMERIC_SUM)
            elif k in ["interest_categories", "tags"]:
                merged[k] = cls.reconcile_field(k, cand, SurvivorshipStrategy.UNION_ARRAY)
            elif k in ["first_name", "last_name", "full_name"]:
                merged[k] = cls.reconcile_field(k, cand, SurvivorshipStrategy.LONGEST_NON_EMPTY)
            elif k in ["primary_email", "primary_phone"]:
                merged[k] = cls.reconcile_field(k, cand, SurvivorshipStrategy.SOURCE_PRIORITY_ORDER)
            else:
                merged[k] = cls.reconcile_field(k, cand, SurvivorshipStrategy.MOST_RECENT)

        return merged
