"""
Enterprise Customer Data Enrichment Engine.
Enhances raw customer records with GeoIP location metadata, Device/Browser parsing,
RFM (Recency, Frequency, Monetary) scores, Lifetime Commercial Aggregates, and Behavioral Engagement Indices.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


class EnrichmentService:
    """Enrichment processing engine."""

    # -------------------------------------------------------------------------
    # 1. GeoIP Location Enrichment
    # -------------------------------------------------------------------------
    @staticmethod
    def enrich_ip_location(ip_address: Optional[str]) -> Dict[str, Any]:
        """Infer country, region, and city from client IP address."""
        if not ip_address or ip_address in ["127.0.0.1", "localhost", "::1"]:
            return {
                "country": "United States",
                "country_code": "US",
                "region": "California",
                "city": "San Francisco",
                "postal_code": "94105",
                "timezone": "America/Los_Angeles",
            }

        # Deterministic simulation based on IP octets
        octets = [int(p) for p in ip_address.split(".") if p.isdigit()]
        if len(octets) >= 1:
            first = octets[0]
            if first < 64:
                return {"country": "United States", "country_code": "US", "region": "New York", "city": "New York", "timezone": "America/New_York"}
            elif first < 128:
                return {"country": "United Kingdom", "country_code": "GB", "region": "England", "city": "London", "timezone": "Europe/London"}
            elif first < 192:
                return {"country": "Germany", "country_code": "DE", "region": "Bavaria", "city": "Munich", "timezone": "Europe/Berlin"}
            else:
                return {"country": "Japan", "country_code": "JP", "region": "Kanto", "city": "Tokyo", "timezone": "Asia/Tokyo"}

        return {"country": "Unknown", "country_code": "XX", "region": "Unknown", "city": "Unknown"}

    # -------------------------------------------------------------------------
    # 2. User-Agent / Device Enrichment
    # -------------------------------------------------------------------------
    @staticmethod
    def enrich_user_agent(user_agent: Optional[str]) -> Dict[str, Any]:
        """Parse browser name, operating system, and device type from User-Agent string."""
        if not user_agent:
            return {"device_type": "desktop", "os": "Unknown", "browser": "Unknown"}

        ua = user_agent.lower()
        device_type = "desktop"
        if "mobile" in ua or "android" in ua or "iphone" in ua:
            device_type = "mobile"
        elif "tablet" in ua or "ipad" in ua:
            device_type = "tablet"

        os = "Unknown"
        if "ios" in ua or "iphone" in ua or "ipad" in ua:
            os = "iOS"
        elif "android" in ua:
            os = "Android"
        elif "windows" in ua:
            os = "Windows"
        elif "macintosh" in ua or "mac os" in ua:
            os = "macOS"
        elif "linux" in ua:
            os = "Linux"

        browser = "Unknown"
        if "chrome" in ua and "edg" not in ua and "opr" not in ua:
            browser = "Chrome"
        elif "safari" in ua and "chrome" not in ua:
            browser = "Safari"
        elif "firefox" in ua:
            browser = "Firefox"
        elif "edg" in ua:
            browser = "Edge"

        return {"device_type": device_type, "os": os, "browser": browser}

    # -------------------------------------------------------------------------
    # 3. RFM Scoring & Customer Lifecycle Segmentation
    # -------------------------------------------------------------------------
    @staticmethod
    def calculate_rfm(
        days_since_last_purchase: int,
        total_orders_count: int,
        total_spend: float,
    ) -> Dict[str, Any]:
        """
        Calculate standard 5-point quintile RFM scores and customer lifecycle label.
        - R Score: Recency (1 = inactive > 180d, 5 = purchased in last 14d)
        - F Score: Frequency (1 = 1 order, 5 = 10+ orders)
        - M Score: Monetary (1 = <$50, 5 = $1000+)
        """
        # Recency score
        if days_since_last_purchase <= 14:
            r = 5
        elif days_since_last_purchase <= 30:
            r = 4
        elif days_since_last_purchase <= 60:
            r = 3
        elif days_since_last_purchase <= 120:
            r = 2
        else:
            r = 1

        # Frequency score
        if total_orders_count >= 10:
            f = 5
        elif total_orders_count >= 5:
            f = 4
        elif total_orders_count >= 3:
            f = 3
        elif total_orders_count >= 2:
            f = 2
        else:
            f = 1

        # Monetary score
        if total_spend >= 1000.0:
            m = 5
        elif total_spend >= 500.0:
            m = 4
        elif total_spend >= 200.0:
            m = 3
        elif total_spend >= 50.0:
            m = 2
        else:
            m = 1

        rfm_score = f"{r}{f}{m}"

        # Assign Customer Persona / Segment
        if r >= 4 and f >= 4 and m >= 4:
            segment_label = "Champions"
        elif r >= 3 and f >= 3:
            segment_label = "Loyal Customers"
        elif r >= 4 and f <= 2:
            segment_label = "Promising / New Customers"
        elif r <= 2 and f >= 3 and m >= 3:
            segment_label = "At Risk / High Value"
        elif r <= 2 and f <= 2:
            segment_label = "Hibernating / Lost"
        else:
            segment_label = "Need Attention"

        return {
            "recency_score": r,
            "frequency_score": f,
            "monetary_score": m,
            "rfm_score": rfm_score,
            "rfm_segment_label": segment_label,
        }

    # -------------------------------------------------------------------------
    # 4. Behavioral Engagement Score
    # -------------------------------------------------------------------------
    @staticmethod
    def calculate_engagement_score(
        events_count_30d: int,
        page_views_30d: int,
        email_clicks_30d: int,
        cart_adds_30d: int,
    ) -> float:
        """Calculate weighted engagement index between 0.0 and 100.0."""
        score = (
            (events_count_30d * 0.5)
            + (page_views_30d * 0.2)
            + (email_clicks_30d * 3.0)
            + (cart_adds_30d * 4.0)
        )
        return min(100.0, round(score, 1))

    @staticmethod
    def enrich_customer_record(record: Dict[str, Any]) -> Dict[str, Any]:
        """Apply all standard enrichments to a unified customer profile or event record."""
        enriched = dict(record)

        # 1. IP location
        if "ip_address" in record:
            geo = EnrichmentService.enrich_ip_location(record["ip_address"])
            enriched["location_geo"] = geo
            if not enriched.get("country"):
                enriched["country"] = geo.get("country")
            if not enriched.get("city"):
                enriched["city"] = geo.get("city")

        # 2. User-Agent
        if "user_agent" in record:
            device = EnrichmentService.enrich_user_agent(record["user_agent"])
            enriched["device_info"] = device

        # 3. RFM if commercial metrics present
        order_count = int(record.get("total_orders_count") or 0)
        spend = float(record.get("lifetime_value") or record.get("total_spend") or 0.0)
        days_active = int(record.get("days_since_last_purchase") or 30)

        rfm = EnrichmentService.calculate_rfm(
            days_since_last_purchase=days_active,
            total_orders_count=order_count,
            total_spend=spend,
        )
        enriched.update(rfm)

        # 4. Average order value
        if order_count > 0:
            enriched["average_order_value"] = round(spend / order_count, 2)
        else:
            enriched["average_order_value"] = 0.0

        return enriched
