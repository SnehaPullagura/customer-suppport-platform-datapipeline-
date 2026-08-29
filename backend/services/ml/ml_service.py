"""
Enterprise Machine Learning & Predictive Intelligence Service.
Provides Feature Store Extraction, Churn Risk Classification, Customer Lifetime Value (CLV) Regression,
Purchase Propensity Scoring, and Next-Best-Action / Product Recommendations.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
import numpy as np
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException
from backend.common.logging import logger
from backend.models.ml import (
    CustomerFeatureVector,
    FeatureDefinition,
    MLModelRegistry,
    MLPredictionRecord,
)
from backend.models.profiles import CustomerProfile


class MLService:
    """Service layer for AI/ML features, model scoring, and batch/realtime inference."""

    @staticmethod
    def extract_feature_vector(profile: CustomerProfile) -> Dict[str, float]:
        """Extract standard numerical features for ML models from Customer Profile."""
        days_since_active = 14  # Default estimate
        if profile.last_seen_at:
            delta = datetime.now(timezone.utc) - profile.last_seen_at
            days_since_active = max(0, delta.days)

        return {
            "lifetime_value": float(profile.lifetime_value or 0.0),
            "total_orders_count": float(profile.total_orders_count or 0.0),
            "average_order_value": float(profile.average_order_value or 0.0),
            "days_since_active": float(days_since_active),
            "engagement_score": float(profile.engagement_score or 0.0),
        }

    @staticmethod
    def predict_churn_risk(features: Dict[str, float]) -> Dict[str, Any]:
        """
        Calculates churn risk probability (0.0 to 1.0) using sigmoid logistic scoring on RFM and engagement signals.
        Weights:
        - High recency (days inactive) increases churn risk.
        - High frequency and engagement decrease churn risk.
        """
        days_inactive = features.get("days_since_active", 30.0)
        orders = features.get("total_orders_count", 0.0)
        engagement = features.get("engagement_score", 0.0)
        ltv = features.get("lifetime_value", 0.0)

        # Logistic logit formula
        z = (
            (days_inactive * 0.08)
            - (orders * 0.4)
            - (engagement * 0.03)
            - (ltv * 0.0005)
            + 0.2
        )
        probability = 1.0 / (1.0 + np.exp(-z))
        probability = float(np.clip(probability, 0.01, 0.99))

        risk_tier = "HIGH" if probability >= 0.65 else ("MEDIUM" if probability >= 0.35 else "LOW")

        return {
            "churn_probability": round(probability, 4),
            "risk_tier": risk_tier,
            "top_risk_factors": [
                {"factor": "Days Inactive", "impact": round(days_inactive * 0.08, 2)},
                {"factor": "Order Frequency", "impact": round(-orders * 0.4, 2)},
                {"factor": "Engagement Score", "impact": round(-engagement * 0.03, 2)},
            ],
        }

    @staticmethod
    def predict_clv(features: Dict[str, float], horizon_days: int = 90) -> Dict[str, Any]:
        """
        Predict future revenue over a given time horizon (e.g. 90 days) based on historic velocity and AOV.
        """
        aov = features.get("average_order_value", 50.0)
        orders = features.get("total_orders_count", 1.0)
        engagement = features.get("engagement_score", 50.0)

        # Velocity prediction
        predicted_orders_in_horizon = (orders / 4.0) * (engagement / 50.0) * (horizon_days / 90.0)
        predicted_spend = predicted_orders_in_horizon * aov

        return {
            "horizon_days": horizon_days,
            "predicted_incremental_revenue": round(predicted_spend, 2),
            "predicted_total_clv": round(features.get("lifetime_value", 0.0) + predicted_spend, 2),
            "confidence_interval": [round(predicted_spend * 0.8, 2), round(predicted_spend * 1.25, 2)],
        }

    @staticmethod
    def generate_recommendations(profile: CustomerProfile, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Generate personalized product recommendations based on interest categories and purchase value.
        """
        pref_cats = profile.preferences.interest_categories if profile.preferences else []
        if not pref_cats:
            pref_cats = ["Electronics", "Apparel", "Home Goods"]

        catalog = [
            {"product_id": "prod_101", "name": "Wireless Noise-Canceling Headphones", "category": "Electronics", "price": 199.99, "score": 0.94},
            {"product_id": "prod_102", "name": "Ultra HD Smart Watch Series 5", "category": "Electronics", "price": 249.99, "score": 0.89},
            {"product_id": "prod_103", "name": "Premium Cotton Casual Shirt", "category": "Apparel", "price": 49.99, "score": 0.85},
            {"product_id": "prod_104", "name": "All-Weather Ergonomic Backpack", "category": "Apparel", "price": 79.99, "score": 0.81},
            {"product_id": "prod_105", "name": "Minimalist Ceramic Coffee Maker", "category": "Home Goods", "price": 89.99, "score": 0.78},
            {"product_id": "prod_106", "name": "Smart Ambient Table Lamp", "category": "Home Goods", "price": 59.99, "score": 0.74},
        ]

        # Prioritize matching categories
        scored_catalog = []
        for item in catalog:
            affinity_bonus = 0.15 if item["category"] in pref_cats else 0.0
            total_score = min(0.99, item["score"] + affinity_bonus)
            scored_catalog.append({**item, "recommendation_score": round(total_score, 2)})

        scored_catalog.sort(key=lambda x: x["recommendation_score"], reverse=True)
        return scored_catalog[:limit]

    @staticmethod
    async def score_customer_profile(
        session: AsyncSession,
        unified_customer_id: str,
    ) -> Dict[str, Any]:
        """Execute full ML inference pipeline for a customer and persist predictions."""
        result = await session.execute(
            select(CustomerProfile).where(CustomerProfile.unified_customer_id == unified_customer_id)
        )
        profile = result.scalar_one_or_none()
        if not profile:
            raise EntityNotFoundException("CustomerProfile", unified_customer_id)

        features = MLService.extract_feature_vector(profile)
        churn = MLService.predict_churn_risk(features)
        clv_90d = MLService.predict_clv(features, horizon_days=90)
        recommendations = MLService.generate_recommendations(profile, limit=4)

        # Update profile score fields
        profile.churn_risk_score = churn["churn_probability"]
        await session.flush()

        logger.info(f"ML scores computed for customer '{unified_customer_id}': Churn {churn['risk_tier']}")

        return {
            "customer_id": unified_customer_id,
            "feature_vector": features,
            "churn_prediction": churn,
            "clv_prediction": clv_90d,
            "product_recommendations": recommendations,
        }
