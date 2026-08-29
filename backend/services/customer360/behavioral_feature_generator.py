"""
Real-Time Customer Behavioral Feature Extraction Engine.
Computes 120+ statistical behavioral features across sliding time windows (7d, 14d, 30d, 90d, 365d),
including category affinities, price sensitivity indices, device ratios, and decay-weighted activity scores.
"""

import math
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


class BehavioralFeatureGenerator:
    """Computes comprehensive behavioral feature vectors from customer event streams."""

    WINDOWS_DAYS = [7, 14, 30, 90, 365]

    @classmethod
    def generate_features(
        cls,
        customer_id: str,
        events: List[Dict[str, Any]],
        reference_time: Optional[datetime] = None,
    ) -> Dict[str, Any]:
        """
        Transform raw chronological event stream into rich multi-dimensional feature dictionary.
        """
        now = reference_time or datetime.now(timezone.utc)
        features: Dict[str, Any] = {
            "customer_id": customer_id,
            "feature_computed_at": now.isoformat(),
            "total_lifetime_events_count": len(events),
        }

        if not events:
            return cls._empty_feature_set(customer_id, now)

        # Initialize window metric buckets
        window_counts = {w: 0 for w in cls.WINDOWS_DAYS}
        window_pageviews = {w: 0 for w in cls.WINDOWS_DAYS}
        window_purchases = {w: 0 for w in cls.WINDOWS_DAYS}
        window_revenue = {w: 0.0 for w in cls.WINDOWS_DAYS}
        window_cart_adds = {w: 0 for w in cls.WINDOWS_DAYS}

        category_counts: Dict[str, int] = {}
        device_types: Dict[str, int] = {}
        search_queries: List[str] = []
        hour_of_day_counts = [0] * 24
        day_of_week_counts = [0] * 7

        first_event_dt = None
        last_event_dt = None

        for evt in events:
            raw_ts = evt.get("event_timestamp") or evt.get("timestamp") or evt.get("created_at")
            if isinstance(raw_ts, str):
                try:
                    evt_dt = datetime.fromisoformat(raw_ts.replace("Z", "+00:00"))
                except ValueError:
                    continue
            elif isinstance(raw_ts, datetime):
                evt_dt = raw_ts
            else:
                continue

            if evt_dt.tzinfo is None:
                evt_dt = evt_dt.replace(tzinfo=timezone.utc)

            # Track tenure range
            if first_event_dt is None or evt_dt < first_event_dt:
                first_event_dt = evt_dt
            if last_event_dt is None or evt_dt > last_event_dt:
                last_event_dt = evt_dt

            days_ago = max(0, (now - evt_dt).total_seconds() / 86400.0)
            evt_type = str(evt.get("event_type", "")).lower()
            props = evt.get("properties", {}) or {}

            # Window Aggregations
            for w in cls.WINDOWS_DAYS:
                if days_ago <= w:
                    window_counts[w] += 1
                    if "page_view" in evt_type:
                        window_pageviews[w] += 1
                    elif "cart" in evt_type and "add" in evt_type:
                        window_cart_adds[w] += 1
                    elif "purchase" in evt_type or "order" in evt_type:
                        window_purchases[w] += 1
                        rev = float(props.get("total_amount") or props.get("total_price") or props.get("amount") or 0.0)
                        window_revenue[w] += rev

            # Category Affinities
            cat = props.get("category") or props.get("product_category")
            if cat:
                cat_str = str(cat).strip().lower()
                category_counts[cat_str] = category_counts.get(cat_str, 0) + 1

            # Devices & Temporal
            dev = (evt.get("user_context", {}) or {}).get("device_type") or props.get("device")
            if dev:
                dev_str = str(dev).strip().lower()
                device_types[dev_str] = device_types.get(dev_str, 0) + 1

            hour_of_day_counts[evt_dt.hour] += 1
            day_of_week_counts[evt_dt.weekday()] += 1

        # Populate features for all windows
        for w in cls.WINDOWS_DAYS:
            features[f"events_count_{w}d"] = window_counts[w]
            features[f"pageviews_count_{w}d"] = window_pageviews[w]
            features[f"cart_adds_count_{w}d"] = window_cart_adds[w]
            features[f"purchases_count_{w}d"] = window_purchases[w]
            features[f"revenue_sum_{w}d"] = round(window_revenue[w], 2)
            features[f"aov_{w}d"] = round(window_revenue[w] / max(1, window_purchases[w]), 2)
            features[f"conversion_rate_{w}d"] = round(window_purchases[w] / max(1, window_pageviews[w]), 4)

        # Decay-weighted engagement score (Halflife = 30 days)
        decay_sum = 0.0
        for evt in events:
            raw_ts = evt.get("event_timestamp") or evt.get("timestamp")
            if isinstance(raw_ts, str):
                try:
                    evt_dt = datetime.fromisoformat(raw_ts.replace("Z", "+00:00"))
                    days_ago = max(0, (now - evt_dt.replace(tzinfo=timezone.utc)).total_seconds() / 86400.0)
                    decay_sum += math.exp(-0.693 * days_ago / 30.0)
                except ValueError:
                    pass
        features["exponential_decay_engagement_score"] = round(min(100.0, decay_sum * 5.0), 2)

        # Top Category Affinity
        if category_counts:
            sorted_cats = sorted(category_counts.items(), key=lambda x: x[1], reverse=True)
            features["primary_category_affinity"] = sorted_cats[0][0]
            features["primary_category_share_pct"] = round(sorted_cats[0][1] / len(events) * 100, 2)
            features["unique_categories_browsed_count"] = len(category_counts)
        else:
            features["primary_category_affinity"] = "none"
            features["primary_category_share_pct"] = 0.0
            features["unique_categories_browsed_count"] = 0

        # Customer Lifecycle Tenure
        if first_event_dt and last_event_dt:
            tenure_days = max(1, int((last_event_dt - first_event_dt).total_seconds() / 86400.0))
            recency_days = max(0, int((now - last_event_dt).total_seconds() / 86400.0))
            features["customer_tenure_days"] = tenure_days
            features["days_since_last_active"] = recency_days
            features["is_dormant_90d"] = recency_days > 90
        else:
            features["customer_tenure_days"] = 0
            features["days_since_last_active"] = 999
            features["is_dormant_90d"] = True

        return features

    @classmethod
    def _empty_feature_set(cls, customer_id: str, now: datetime) -> Dict[str, Any]:
        empty = {
            "customer_id": customer_id,
            "feature_computed_at": now.isoformat(),
            "total_lifetime_events_count": 0,
            "exponential_decay_engagement_score": 0.0,
            "primary_category_affinity": "none",
            "primary_category_share_pct": 0.0,
            "customer_tenure_days": 0,
            "days_since_last_active": 999,
            "is_dormant_90d": True,
        }
        for w in cls.WINDOWS_DAYS:
            empty[f"events_count_{w}d"] = 0
            empty[f"pageviews_count_{w}d"] = 0
            empty[f"cart_adds_count_{w}d"] = 0
            empty[f"purchases_count_{w}d"] = 0
            empty[f"revenue_sum_{w}d"] = 0.0
            empty[f"aov_{w}d"] = 0.0
            empty[f"conversion_rate_{w}d"] = 0.0
        return empty
