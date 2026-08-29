"""
Customer Timeline Aggregator & Multi-Touch Attribution Engine.
Reconstructs chronological customer touchpoint paths, performs 30-minute sessionization,
and calculates multi-touch attribution credit across First-Touch, Last-Touch, Linear, Time-Decay, and U-Shaped models.
"""

import math
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple


class MultiTouchAttributionCalculator:
    """Calculates channel conversion credit across marketing touchpoints."""

    @staticmethod
    def calculate_attribution(
        touchpoints: List[Dict[str, Any]],
        conversion_value: float,
        model: str = "LINEAR",
    ) -> Dict[str, float]:
        """
        Input touchpoints format: [{"channel": "Google Search", "timestamp": "...", "campaign": "..."}]
        Returns mapping: {"Google Search": 450.00, "Facebook Ads": 150.00}
        """
        if not touchpoints or conversion_value <= 0:
            return {}

        n = len(touchpoints)
        if n == 1:
            return {touchpoints[0]["channel"]: conversion_value}

        attribution: Dict[str, float] = {}

        if model == "FIRST_TOUCH":
            attribution[touchpoints[0]["channel"]] = conversion_value

        elif model == "LAST_TOUCH":
            attribution[touchpoints[-1]["channel"]] = conversion_value

        elif model == "LINEAR":
            credit_per_touch = conversion_value / float(n)
            for tp in touchpoints:
                ch = tp["channel"]
                attribution[ch] = round(attribution.get(ch, 0.0) + credit_per_touch, 2)

        elif model == "U_SHAPED" or model == "POSITION_BASED":
            # 40% First, 40% Last, 20% distributed among middle touches
            first_ch = touchpoints[0]["channel"]
            last_ch = touchpoints[-1]["channel"]

            first_credit = conversion_value * 0.40
            last_credit = conversion_value * 0.40
            middle_pool = conversion_value * 0.20

            attribution[first_ch] = attribution.get(first_ch, 0.0) + first_credit
            attribution[last_ch] = attribution.get(last_ch, 0.0) + last_credit

            if n > 2:
                middle_credit_each = middle_pool / float(n - 2)
                for tp in touchpoints[1:-1]:
                    ch = tp["channel"]
                    attribution[ch] = round(attribution.get(ch, 0.0) + middle_credit_each, 2)

        elif model == "TIME_DECAY":
            # 7-day half-life decay from conversion event
            conv_ts = datetime.fromisoformat(str(touchpoints[-1].get("timestamp", "")).replace("Z", "+00:00"))
            weights: List[float] = []
            for tp in touchpoints:
                ts = datetime.fromisoformat(str(tp.get("timestamp", "")).replace("Z", "+00:00"))
                days_before = max(0.0, (conv_ts - ts).total_seconds() / 86400.0)
                w = math.exp(-0.693 * days_before / 7.0)
                weights.append(w)

            total_weight = sum(weights) or 1.0
            for i, tp in enumerate(touchpoints):
                ch = tp["channel"]
                credit = conversion_value * (weights[i] / total_weight)
                attribution[ch] = round(attribution.get(ch, 0.0) + credit, 2)

        return attribution


class CustomerSessionizer:
    """Groups continuous raw event logs into bounded browsing sessions (30-min timeout)."""

    INACTIVITY_TIMEOUT_SECONDS = 1800  # 30 minutes

    @classmethod
    def sessionize(cls, events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Group raw events into structured chronological sessions."""
        if not events:
            return []

        sorted_events = sorted(
            events,
            key=lambda x: str(x.get("event_timestamp") or x.get("timestamp") or ""),
        )

        sessions: List[Dict[str, Any]] = []
        current_session_events: List[Dict[str, Any]] = []
        last_event_time: Optional[datetime] = None

        for evt in sorted_events:
            raw_ts = evt.get("event_timestamp") or evt.get("timestamp")
            if not raw_ts:
                continue
            try:
                evt_dt = datetime.fromisoformat(str(raw_ts).replace("Z", "+00:00"))
            except ValueError:
                continue

            if last_event_time is None:
                current_session_events.append(evt)
                last_event_time = evt_dt
            else:
                gap = (evt_dt - last_event_time).total_seconds()
                if gap > cls.INACTIVITY_TIMEOUT_SECONDS:
                    # Finalize current session
                    sessions.append(cls._finalize_session(current_session_events))
                    current_session_events = [evt]
                else:
                    current_session_events.append(evt)
                last_event_time = evt_dt

        if current_session_events:
            sessions.append(cls._finalize_session(current_session_events))

        return sessions

    @classmethod
    def _finalize_session(cls, session_events: List[Dict[str, Any]]) -> Dict[str, Any]:
        first_evt = session_events[0]
        last_evt = session_events[-1]

        start_dt = datetime.fromisoformat(str(first_evt.get("event_timestamp") or first_evt.get("timestamp")).replace("Z", "+00:00"))
        end_dt = datetime.fromisoformat(str(last_evt.get("event_timestamp") or last_evt.get("timestamp")).replace("Z", "+00:00"))

        duration_sec = int((end_dt - start_dt).total_seconds())

        pages_viewed = [
            e.get("properties", {}).get("url")
            for e in session_events
            if "page_view" in str(e.get("event_type", "")).lower() and e.get("properties", {}).get("url")
        ]

        has_cart_add = any("cart" in str(e.get("event_type", "")).lower() for e in session_events)
        has_purchase = any("purchase" in str(e.get("event_type", "")).lower() for e in session_events)

        return {
            "session_start": start_dt.isoformat(),
            "session_end": end_dt.isoformat(),
            "duration_seconds": duration_sec,
            "total_events_count": len(session_events),
            "pageviews_count": len(pages_viewed),
            "entry_url": pages_viewed[0] if pages_viewed else None,
            "exit_url": pages_viewed[-1] if pages_viewed else None,
            "has_cart_add": has_cart_add,
            "has_purchase": has_purchase,
            "channel": first_evt.get("properties", {}).get("utm_source") or first_evt.get("source_name") or "Direct",
        }
