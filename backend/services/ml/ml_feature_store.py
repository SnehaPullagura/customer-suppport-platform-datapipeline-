"""
Customer 360 Machine Learning Feature Store.
Manages low-latency Online Feature Serving (Redis / Memory Cache) for real-time inference,
and High-Throughput Offline Feature Retrieval with point-in-time time travel for model training.
"""

import json
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Set
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.logging import logger
from backend.models.events import CustomerEvent
from backend.services.customer360.behavioral_feature_generator import BehavioralFeatureGenerator
from backend.services.customer360.rfm_quintile_calculator import RFMQuintileCalculator


class MLFeatureStore:
    """Enterprise Feature Store for real-time customer feature retrieval."""

    def __init__(self, ttl_seconds: int = 3600):
        self.ttl_seconds = ttl_seconds
        self._in_memory_cache: Dict[str, Dict[str, Any]] = {}
        self._cache_timestamps: Dict[str, float] = {}

    async def get_online_features(
        self,
        session: AsyncSession,
        customer_id: str,
        force_refresh: bool = False,
    ) -> Dict[str, Any]:
        """
        Fetch real-time feature vector for a customer.
        Uses in-memory / Redis cache with automatic expiration.
        """
        now_ts = time.time()
        if not force_refresh and customer_id in self._in_memory_cache:
            cache_age = now_ts - self._cache_timestamps.get(customer_id, 0)
            if cache_age < self.ttl_seconds:
                return self._in_memory_cache[customer_id]

        # Compute fresh features from event stream
        events_res = await session.execute(
            select(CustomerEvent)
            .where(CustomerEvent.customer_id == customer_id)
            .order_by(CustomerEvent.event_timestamp.desc())
            .limit(1000)
        )
        raw_events = list(events_res.scalars().all())

        event_dicts = [
            {
                "event_type": e.event_type,
                "event_timestamp": e.event_timestamp.isoformat(),
                "source_name": e.source_name,
                "properties": e.properties,
                "user_context": e.user_context,
            }
            for e in raw_events
        ]

        behavioral_feats = BehavioralFeatureGenerator.generate_features(customer_id, event_dicts)

        # Compute RFM Persona
        orders_count = behavioral_feats.get("purchases_count_365d", 0)
        revenue_sum = behavioral_feats.get("revenue_sum_365d", 0.0)
        recency = behavioral_feats.get("days_since_last_active", 999)

        rfm_feats = RFMQuintileCalculator.calculate_rfm_score(recency, orders_count, revenue_sum)

        feature_vector = {
            **behavioral_feats,
            **rfm_feats,
            "feature_store_version": "2.0.0",
            "served_at": datetime.now(timezone.utc).isoformat(),
        }

        # Cache vector
        self._in_memory_cache[customer_id] = feature_vector
        self._cache_timestamps[customer_id] = now_ts

        return feature_vector

    async def get_historical_features(
        self,
        session: AsyncSession,
        customer_ids: List[str],
        as_of_timestamp: datetime,
    ) -> List[Dict[str, Any]]:
        """
        Point-in-time correct historical feature retrieval for ML training pipelines (prevents data leakage).
        """
        results: List[Dict[str, Any]] = []

        for cid in customer_ids:
            events_res = await session.execute(
                select(CustomerEvent)
                .where(
                    CustomerEvent.customer_id == cid,
                    CustomerEvent.event_timestamp <= as_of_timestamp,
                )
                .order_by(CustomerEvent.event_timestamp.desc())
            )
            raw_events = list(events_res.scalars().all())

            event_dicts = [
                {
                    "event_type": e.event_type,
                    "event_timestamp": e.event_timestamp.isoformat(),
                    "properties": e.properties,
                }
                for e in raw_events
            ]

            feats = BehavioralFeatureGenerator.generate_features(
                cid, event_dicts, reference_time=as_of_timestamp
            )
            results.append(feats)

        return results


feature_store = MLFeatureStore()
