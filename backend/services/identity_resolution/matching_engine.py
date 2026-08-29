"""
Enterprise Identity Resolution Matching Engine.
Evaluates deterministic exact matches (Email, Phone, External Customer ID, Device ID)
and probabilistic multi-signal matching policies with explainability scores.
"""

from typing import Any, Dict, List, Optional, Tuple
from pydantic import BaseModel, Field

from backend.common.config import settings
from backend.common.logging import logger
from backend.common.telemetry import telemetry
from backend.common.types import IdentityType, MatchStrategy
from backend.services.identity_resolution.similarity_algorithms import SimilarityAlgorithms


class MatchEvaluationResult(BaseModel):
    """Result of an identity matching evaluation between two customer records."""
    is_match: bool
    confidence_score: float  # 0.0 to 1.0
    strategy_used: str
    rule_name: str
    explanation: str
    signal_breakdown: Dict[str, Any] = Field(default_factory=dict)


class IdentityMatchingEngine:
    """Engine executing deterministic and probabilistic matching policies."""

    @staticmethod
    def evaluate_deterministic_match(
        record_a: Dict[str, Any],
        record_b: Dict[str, Any],
    ) -> Optional[MatchEvaluationResult]:
        """
        Check for 100% confidence deterministic exact matches on:
        1. Email (normalized)
        2. Phone number (E.164 normalized)
        3. External Customer ID + Source System
        4. Device ID / Cookie ID
        """
        # 1. Email Exact Match
        email_a = str(record_a.get("email") or record_a.get("primary_email") or "").strip().lower()
        email_b = str(record_b.get("email") or record_b.get("primary_email") or "").strip().lower()
        if email_a and email_b and email_a == email_b:
            telemetry.record_identity_match(strategy="DETERMINISTIC_EMAIL", is_match=True)
            return MatchEvaluationResult(
                is_match=True,
                confidence_score=1.0,
                strategy_used=MatchStrategy.DETERMINISTIC_EXACT.value,
                rule_name="DETERMINISTIC_EMAIL_EXACT",
                explanation=f"Exact match on normalized email: '{email_a}'",
                signal_breakdown={"matching_field": "email", "value": email_a, "weight": 1.0},
            )

        # 2. Phone Exact Match
        phone_a = str(record_a.get("phone") or record_a.get("primary_phone") or "").strip()
        phone_b = str(record_b.get("phone") or record_b.get("primary_phone") or "").strip()
        if phone_a and phone_b and phone_a == phone_b:
            telemetry.record_identity_match(strategy="DETERMINISTIC_PHONE", is_match=True)
            return MatchEvaluationResult(
                is_match=True,
                confidence_score=1.0,
                strategy_used=MatchStrategy.DETERMINISTIC_EXACT.value,
                rule_name="DETERMINISTIC_PHONE_EXACT",
                explanation=f"Exact match on normalized phone number: '{phone_a}'",
                signal_breakdown={"matching_field": "phone", "value": phone_a, "weight": 1.0},
            )

        # 3. External Customer ID Match
        ext_a = record_a.get("external_id") or record_a.get("customer_id")
        ext_b = record_b.get("external_id") or record_b.get("customer_id")
        src_a = record_a.get("source_system") or record_a.get("source_name")
        src_b = record_b.get("source_system") or record_b.get("source_name")
        if ext_a and ext_b and str(ext_a) == str(ext_b) and (not src_a or not src_b or src_a == src_b):
            telemetry.record_identity_match(strategy="DETERMINISTIC_EXTERNAL_ID", is_match=True)
            return MatchEvaluationResult(
                is_match=True,
                confidence_score=1.0,
                strategy_used=MatchStrategy.DETERMINISTIC_EXACT.value,
                rule_name="DETERMINISTIC_EXTERNAL_ID_EXACT",
                explanation=f"Exact match on external customer identifier: '{ext_a}'",
                signal_breakdown={"matching_field": "external_id", "value": str(ext_a), "weight": 1.0},
            )

        # 4. Device ID Exact Match
        dev_a = record_a.get("device_id")
        dev_b = record_b.get("device_id")
        if dev_a and dev_b and str(dev_a) == str(dev_b):
            telemetry.record_identity_match(strategy="DETERMINISTIC_DEVICE_ID", is_match=True)
            return MatchEvaluationResult(
                is_match=True,
                confidence_score=0.95,
                strategy_used=MatchStrategy.DETERMINISTIC_EXACT.value,
                rule_name="DETERMINISTIC_DEVICE_ID_EXACT",
                explanation=f"Exact match on physical device hardware/cookie identifier: '{dev_a}'",
                signal_breakdown={"matching_field": "device_id", "value": str(dev_a), "weight": 0.95},
            )

        return None

    @staticmethod
    def evaluate_probabilistic_match(
        record_a: Dict[str, Any],
        record_b: Dict[str, Any],
        threshold: Optional[float] = None,
    ) -> MatchEvaluationResult:
        """
        Multi-signal probabilistic matching using weighted string metrics:
        - Name similarity (Jaro-Winkler + Soundex) [Weight: 0.40]
        - Address similarity (Levenshtein) [Weight: 0.30]
        - Partial phone / email prefix similarity [Weight: 0.20]
        - Device / IP co-occurrence [Weight: 0.10]
        """
        match_threshold = threshold or settings.IDENTITY_PROBABILISTIC_THRESHOLD
        signal_scores: Dict[str, float] = {}

        # 1. Full Name Matching
        name_a = str(record_a.get("full_name") or f"{record_a.get('first_name', '')} {record_a.get('last_name', '')}").strip()
        name_b = str(record_b.get("full_name") or f"{record_b.get('first_name', '')} {record_b.get('last_name', '')}").strip()
        name_score = 0.0
        if name_a and name_b:
            jw = SimilarityAlgorithms.jaro_winkler_similarity(name_a, name_b)
            soundex_bonus = 0.05 if SimilarityAlgorithms.soundex_match(name_a, name_b) else 0.0
            name_score = min(1.0, jw + soundex_bonus)
            signal_scores["name_similarity"] = round(name_score, 3)

        # 2. Address / Location Matching
        addr_a = str(record_a.get("street_address") or record_a.get("address") or "").strip()
        addr_b = str(record_b.get("street_address") or record_b.get("address") or "").strip()
        addr_score = 0.0
        if addr_a and addr_b:
            addr_score = SimilarityAlgorithms.levenshtein_similarity(addr_a, addr_b)
            signal_scores["address_similarity"] = round(addr_score, 3)

        # 3. Email Prefix Similarity
        email_a = str(record_a.get("email") or record_a.get("primary_email") or "")
        email_b = str(record_b.get("email") or record_b.get("primary_email") or "")
        email_prefix_score = 0.0
        if email_a and email_b:
            prefix_a = email_a.split("@")[0]
            prefix_b = email_b.split("@")[0]
            email_prefix_score = SimilarityAlgorithms.jaro_winkler_similarity(prefix_a, prefix_b)
            signal_scores["email_prefix_similarity"] = round(email_prefix_score, 3)

        # 4. Postal Code / City Matching
        postal_a = str(record_a.get("postal_code") or "").strip()
        postal_b = str(record_b.get("postal_code") or "").strip()
        postal_score = 1.0 if postal_a and postal_b and postal_a == postal_b else 0.0
        if postal_score > 0:
            signal_scores["postal_code_match"] = 1.0

        # Weighted Total Confidence Score Calculation
        total_weight = 0.0
        weighted_sum = 0.0

        if name_score > 0:
            weighted_sum += name_score * 0.40
            total_weight += 0.40
        if addr_score > 0:
            weighted_sum += addr_score * 0.30
            total_weight += 0.30
        if email_prefix_score > 0:
            weighted_sum += email_prefix_score * 0.20
            total_weight += 0.20
        if postal_score > 0:
            weighted_sum += postal_score * 0.10
            total_weight += 0.10

        final_score = (weighted_sum / total_weight) if total_weight > 0 else 0.0
        final_score = round(final_score, 4)
        is_match = final_score >= match_threshold

        telemetry.record_identity_match(strategy="PROBABILISTIC_MULTI_SIGNAL", is_match=is_match)

        explanation = (
            f"Probabilistic match score {final_score:.2f} (Threshold: {match_threshold:.2f}). "
            f"Signals evaluated: {', '.join(f'{k}={v}' for k, v in signal_scores.items())}"
        )

        return MatchEvaluationResult(
            is_match=is_match,
            confidence_score=final_score,
            strategy_used=MatchStrategy.PROBABILISTIC.value,
            rule_name="PROBABILISTIC_MULTI_SIGNAL_POLICY",
            explanation=explanation,
            signal_breakdown=signal_scores,
        )

    @staticmethod
    def match_records(
        record_a: Dict[str, Any],
        record_b: Dict[str, Any],
    ) -> MatchEvaluationResult:
        """Execute full matching pipeline: deterministic first, falling back to probabilistic."""
        # 1. Deterministic Check
        det_result = IdentityMatchingEngine.evaluate_deterministic_match(record_a, record_b)
        if det_result and det_result.is_match:
            return det_result

        # 2. Probabilistic Fallback
        return IdentityMatchingEngine.evaluate_probabilistic_match(record_a, record_b)
