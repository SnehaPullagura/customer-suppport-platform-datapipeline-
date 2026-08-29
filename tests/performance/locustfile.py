"""
Locust Performance Load Testing Suite for Enterprise Customer Data Platform (CDP).
Simulates concurrent high-throughput real-time ingestion, Customer 360 profile lookups,
and identity resolution matching requests.
"""

import json
import random
import uuid
from locust import HttpUser, between, task


class CDPLoadTestUser(HttpUser):
    wait_time = between(0.1, 0.5)
    token: str = ""

    def on_start(self):
        """Authenticate user on test startup."""
        response = self.client.post(
            "/api/v1/auth/login",
            json={"email": "admin@enterprise-cdp.io", "password": "Admin123!Safe"},
        )
        if response.status_code == 200:
            self.token = response.json().get("access_token", "")

    def get_headers(self):
        return {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

    @task(5)
    def test_ingest_page_view_event(self):
        """High-frequency event ingestion stress test."""
        cust_id = f"cust_perf_{random.randint(100, 999)}"
        event_payload = {
            "event_type": "page_view",
            "customer_id": cust_id,
            "anonymous_id": f"anon_{uuid.uuid4().hex[:8]}",
            "source_name": "Web Store SDK",
            "properties": {
                "url": "https://store.enterprise-cdp.io/products/wireless-headphones",
                "path": "/products/wireless-headphones",
                "title": "Noise-Cancelling Premium Headphones",
                "referrer": "https://google.com",
            },
            "user_context": {
                "ip": f"192.168.1.{random.randint(1, 254)}",
                "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            },
        }
        self.client.post(
            "/api/v1/events/ingest",
            json=event_payload,
            headers=self.get_headers(),
        )

    @task(3)
    def test_customer_360_lookup(self):
        """Customer 360 profile query latency test."""
        self.client.get(
            "/api/v1/profiles/cust_100001",
            headers=self.get_headers(),
        )

    @task(2)
    def test_search_profiles(self):
        """Profile fuzzy search endpoint test."""
        self.client.get(
            "/api/v1/profiles?min_ltv=100",
            headers=self.get_headers(),
        )

    @task(1)
    def test_identity_graph_traversal(self):
        """Identity graph traversal endpoint test."""
        self.client.get(
            "/api/v1/identities/cust_100001/graph",
            headers=self.get_headers(),
        )
