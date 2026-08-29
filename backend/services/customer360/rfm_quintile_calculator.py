"""
Recency, Frequency, Monetary (RFM) Quintile Engine.
Calculates dynamic customer quintile scores (1 to 5) across Recency, Frequency, and Monetary dimensions,
and classifies customers into 11 authoritative enterprise marketing persona segments.
"""

from typing import Any, Dict, List, Tuple


class RFMSegmentDefinitions:
    """Standard 11 RFM Customer Persona Classifications and Marketing Strategies."""

    SEGMENT_RULES: Dict[str, Dict[str, Any]] = {
        "Champions": {
            "r_scores": [4, 5],
            "f_scores": [4, 5],
            "m_scores": [4, 5],
            "description": "Best customers who bought recently, buy often, and spend the most.",
            "recommended_action": "Reward with early access, exclusive VIP benefits, and referral incentives.",
        },
        "Loyal Customers": {
            "r_scores": [3, 4, 5],
            "f_scores": [3, 4, 5],
            "m_scores": [3, 4, 5],
            "description": "Consistent buyers with strong lifetime value and responsive engagement.",
            "recommended_action": "Upsell higher-tier products, ask for product reviews and testimonials.",
        },
        "Potential Loyalists": {
            "r_scores": [4, 5],
            "f_scores": [2, 3],
            "m_scores": [2, 3],
            "description": "Recent customers with moderate spend and repeat potential.",
            "recommended_action": "Offer membership programs and personalized product recommendations.",
        },
        "Recent Customers": {
            "r_scores": [4, 5],
            "f_scores": [1],
            "m_scores": [1, 2, 3, 4, 5],
            "description": "Bought very recently for the first time.",
            "recommended_action": "Provide educational onboarding and post-purchase follow-up offers.",
        },
        "Promising": {
            "r_scores": [3, 4],
            "f_scores": [1],
            "m_scores": [1, 2, 3],
            "description": "Recent shoppers with low-to-medium spend.",
            "recommended_action": "Create brand awareness and offer targeted discounts.",
        },
        "Customers Needing Attention": {
            "r_scores": [2, 3],
            "f_scores": [2, 3],
            "m_scores": [2, 3],
            "description": "Above average recency, frequency, and monetary values.",
            "recommended_action": "Send limited-time win-back offers and re-engagement campaigns.",
        },
        "About to Sleep": {
            "r_scores": [2, 3],
            "f_scores": [1, 2],
            "m_scores": [1, 2],
            "description": "Below average recency and frequency; high risk of lapsing.",
            "recommended_action": "Share popular products and discount incentives before they churn.",
        },
        "At Risk": {
            "r_scores": [1, 2],
            "f_scores": [3, 4, 5],
            "m_scores": [3, 4, 5],
            "description": "Purchased often and spent big in the past, but haven't returned recently.",
            "recommended_action": "Aggressive personalized retention outreach and dedicated support check-in.",
        },
        "Can't Lose Them": {
            "r_scores": [1],
            "f_scores": [4, 5],
            "m_scores": [4, 5],
            "description": "High-value power users who have stopped buying completely.",
            "recommended_action": "Direct executive outreach, renewal consultations, and major win-back incentives.",
        },
        "Hibernating": {
            "r_scores": [1, 2],
            "f_scores": [1, 2],
            "m_scores": [1, 2],
            "description": "Low spenders who have not purchased in a long time.",
            "recommended_action": "Automated reactivation campaign; purge if unengaged to protect sender reputation.",
        },
        "Lost": {
            "r_scores": [1],
            "f_scores": [1],
            "m_scores": [1],
            "description": "Lowest recency, frequency, and monetary scores.",
            "recommended_action": "Do not allocate high-cost marketing spend.",
        },
    }


class RFMQuintileCalculator:
    """Calculates quintile boundary splits (1-5) and assigns persona segments."""

    @classmethod
    def calculate_rfm_score(
        cls,
        recency_days: int,
        frequency_count: int,
        monetary_value: float,
        population_benchmarks: Optional[Dict[str, List[float]]] = None,
    ) -> Dict[str, Any]:
        """
        Compute R, F, and M scores (1-5) based on benchmark boundaries.
        """
        # Default enterprise retail quintile thresholds
        benchmarks = population_benchmarks or {
            "recency_cutoffs": [30, 60, 90, 180],     # <=30d: 5, <=60d: 4, <=90d: 3, <=180d: 2, >180d: 1
            "frequency_cutoffs": [2, 4, 7, 12],       # >=12: 5, >=7: 4, >=4: 3, >=2: 2, 1: 1
            "monetary_cutoffs": [100.0, 300.0, 750.0, 2000.0], # >=2000: 5, >=750: 4, >=300: 3, >=100: 2, <100: 1
        }

        # 1. Recency Score (Lower days = Higher score)
        r_cuts = benchmarks["recency_cutoffs"]
        if recency_days <= r_cuts[0]:
            r_score = 5
        elif recency_days <= r_cuts[1]:
            r_score = 4
        elif recency_days <= r_cuts[2]:
            r_score = 3
        elif recency_days <= r_cuts[3]:
            r_score = 2
        else:
            r_score = 1

        # 2. Frequency Score (Higher count = Higher score)
        f_cuts = benchmarks["frequency_cutoffs"]
        if frequency_count >= f_cuts[3]:
            f_score = 5
        elif frequency_count >= f_cuts[2]:
            f_score = 4
        elif frequency_count >= f_cuts[1]:
            f_score = 3
        elif frequency_count >= f_cuts[0]:
            f_score = 2
        else:
            f_score = 1

        # 3. Monetary Score (Higher spend = Higher score)
        m_cuts = benchmarks["monetary_cutoffs"]
        if monetary_value >= m_cuts[3]:
            m_score = 5
        elif monetary_value >= m_cuts[2]:
            m_score = 4
        elif monetary_value >= m_cuts[1]:
            m_score = 3
        elif monetary_value >= m_cuts[0]:
            m_score = 2
        else:
            m_score = 1

        composite_str = f"{r_score}{f_score}{m_score}"
        segment_name, seg_details = cls._classify_persona(r_score, f_score, m_score)

        return {
            "recency_score": r_score,
            "frequency_score": f_score,
            "monetary_score": m_score,
            "rfm_composite": composite_str,
            "rfm_segment": segment_name,
            "segment_description": seg_details["description"],
            "recommended_action": seg_details["recommended_action"],
        }

    @classmethod
    def _classify_persona(cls, r: int, f: int, m: int) -> Tuple[str, Dict[str, Any]]:
        for seg_name, rules in RFMSegmentDefinitions.SEGMENT_RULES.items():
            if r in rules["r_scores"] and f in rules["f_scores"] and m in rules["m_scores"]:
                return seg_name, rules
        return "Customers Needing Attention", RFMSegmentDefinitions.SEGMENT_RULES["Customers Needing Attention"]
