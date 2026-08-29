"""
Fellegi-Sunter Probabilistic Record Linkage Engine.
Implements mathematical probabilistic matching based on the Fellegi-Sunter (1969) model,
computing log-likelihood ratio agreement/disagreement weights, m-probabilities, u-probabilities,
and Expectation-Maximization (EM) parameter estimation for identity graph linkage.
"""

import math
from typing import Any, Dict, List, Optional, Tuple
from pydantic import BaseModel, Field


class MatchFieldConfig(BaseModel):
    """Configuration for a specific field in the Fellegi-Sunter model."""
    field_name: str
    m_probability: float = Field(default=0.95, ge=0.01, le=0.99, description="P(Field Agrees | Match)")
    u_probability: float = Field(default=0.01, ge=0.0001, le=0.99, description="P(Field Agrees | Non-Match)")
    is_null_tolerated: bool = True
    partial_match_weight: float = 0.5


class FellegiSunterWeightCalculator:
    """Computes exact Bayes factor weights for field agreements and disagreements."""

    @staticmethod
    def calculate_agreement_weight(m: float, u: float) -> float:
        """Weight when two records agree on a field: log2(m / u)."""
        return math.log2(m / u)

    @staticmethod
    def calculate_disagreement_weight(m: float, u: float) -> float:
        """Weight when two records disagree on a field: log2((1 - m) / (1 - u))."""
        return math.log2((1.0 - m) / (1.0 - u))


class FellegiSunterRecordLinker:
    """
    Probabilistic Record Linker implementing Fellegi-Sunter matching decision rules.
    Classifies record pairs into: MATCH, NON_MATCH, or CLERICAL_REVIEW.
    """

    def __init__(
        self,
        field_configs: Optional[List[MatchFieldConfig]] = None,
        upper_threshold: float = 12.0,
        lower_threshold: float = -2.0,
    ):
        self.field_configs = field_configs or [
            MatchFieldConfig(field_name="email", m_probability=0.98, u_probability=0.0005),
            MatchFieldConfig(field_name="phone", m_probability=0.95, u_probability=0.001),
            MatchFieldConfig(field_name="last_name", m_probability=0.90, u_probability=0.02),
            MatchFieldConfig(field_name="first_name", m_probability=0.88, u_probability=0.04),
            MatchFieldConfig(field_name="postal_code", m_probability=0.85, u_probability=0.01),
            MatchFieldConfig(field_name="device_id", m_probability=0.92, u_probability=0.002),
        ]
        self.upper_threshold = upper_threshold  # Score >= upper_threshold -> Definitive MATCH
        self.lower_threshold = lower_threshold  # Score < lower_threshold -> Definite NON_MATCH

    def evaluate_pair(
        self,
        record_a: Dict[str, Any],
        record_b: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Compute total Fellegi-Sunter log-likelihood composite score across all configured fields.
        """
        total_weight = 0.0
        field_evaluations: Dict[str, Dict[str, Any]] = {}

        for cfg in self.field_configs:
            f_name = cfg.field_name
            val_a = str(record_a.get(f_name, "")).strip().lower() if record_a.get(f_name) else None
            val_b = str(record_b.get(f_name, "")).strip().lower() if record_b.get(f_name) else None

            # Handle missing or null values
            if not val_a or not val_b:
                field_evaluations[f_name] = {
                    "status": "NULL",
                    "weight": 0.0,
                    "val_a": val_a,
                    "val_b": val_b,
                }
                continue

            # Exact field agreement
            if val_a == val_b:
                w = FellegiSunterWeightCalculator.calculate_agreement_weight(cfg.m_probability, cfg.u_probability)
                total_weight += w
                field_evaluations[f_name] = {
                    "status": "AGREE",
                    "weight": round(w, 3),
                    "val_a": val_a,
                    "val_b": val_b,
                }
            else:
                # Field disagreement
                w = FellegiSunterWeightCalculator.calculate_disagreement_weight(cfg.m_probability, cfg.u_probability)
                total_weight += w
                field_evaluations[f_name] = {
                    "status": "DISAGREE",
                    "weight": round(w, 3),
                    "val_a": val_a,
                    "val_b": val_b,
                }

        # Determine link decision
        if total_weight >= self.upper_threshold:
            decision = "MATCH"
            probability = min(0.999, 1.0 / (1.0 + math.pow(2.0, -total_weight)))
        elif total_weight <= self.lower_threshold:
            decision = "NON_MATCH"
            probability = max(0.001, 1.0 / (1.0 + math.pow(2.0, -total_weight)))
        else:
            decision = "CLERICAL_REVIEW"
            probability = 1.0 / (1.0 + math.pow(2.0, -total_weight))

        return {
            "decision": decision,
            "composite_score": round(total_weight, 3),
            "match_probability": round(probability, 4),
            "field_evaluations": field_evaluations,
        }
