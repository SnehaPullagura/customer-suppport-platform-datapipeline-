"""
Shopify E-Commerce Storefront & Admin API Connector.
Extracts Orders, Customers, Products, Fulfillments, and Abandoned Checkouts via GraphQL & REST Admin API v2024-01,
computes order lifecycle transformations, and verifies Shopify HMAC webhook headers.
"""

import hashlib
import hmac
import time
from datetime import datetime, timezone
from typing import Any, AsyncGenerator, Dict, List, Optional
import httpx

from backend.common.exceptions import ConnectorException
from backend.common.logging import logger
from backend.services.connectors.base_connector import (
    BaseConnector,
    ConnectionTestResult,
    DiscoveredField,
    DiscoveredSchema,
)


class ShopifyConnector(BaseConnector):
    """E-Commerce Connector for Shopify Stores."""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.shop_domain = config.get("shop_domain", "").strip().lower()
        if not self.shop_domain.endswith(".myshopify.com") and not self.config.get("is_virtual"):
            self.shop_domain = f"{self.shop_domain}.myshopify.com"
        self.access_token = config.get("access_token", "")
        self.api_version = config.get("api_version", "2024-01")
        self.webhook_secret = config.get("webhook_secret", "")
        self._http_client: Optional[httpx.AsyncClient] = None

    async def connect(self) -> None:
        """Initialize HTTP client with Shopify authentication headers."""
        headers = {
            "X-Shopify-Access-Token": self.access_token,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        self._http_client = httpx.AsyncClient(
            base_url=f"https://{self.shop_domain}/admin/api/{self.api_version}",
            headers=headers,
            timeout=httpx.Timeout(30.0, connect=10.0),
        )
        self._is_connected = True

    async def authenticate(self) -> bool:
        """Validate that shop domain and access token are provided."""
        if self.config.get("is_virtual"):
            return True
        return bool(self.shop_domain and self.access_token)

    async def validate_connection(self) -> ConnectionTestResult:
        """Query shop.json metadata endpoint to verify API credentials."""
        start_time = time.perf_counter()
        if self.config.get("is_virtual"):
            return ConnectionTestResult(
                is_connected=True,
                latency_ms=8,
                message="Virtual Shopify connection active.",
                details={"shop": "mock-store.myshopify.com", "currency": "USD"},
            )

        try:
            assert self._http_client is not None
            resp = await self._http_client.get("/shop.json")
            latency_ms = int((time.perf_counter() - start_time) * 1000)

            if resp.status_code == 200:
                shop_info = resp.json().get("shop", {})
                return ConnectionTestResult(
                    is_connected=True,
                    latency_ms=latency_ms,
                    message=f"Connected to Shopify store '{shop_info.get('name')}'.",
                    details={
                        "shop_id": shop_info.get("id"),
                        "name": shop_info.get("name"),
                        "email": shop_info.get("email"),
                        "currency": shop_info.get("currency"),
                        "plan_name": shop_info.get("plan_name"),
                    },
                )
            return ConnectionTestResult(
                is_connected=False,
                latency_ms=latency_ms,
                message=f"Shopify verification failed (HTTP {resp.status_code}): {resp.text}",
            )
        except Exception as e:
            return ConnectionTestResult(
                is_connected=False,
                latency_ms=int((time.perf_counter() - start_time) * 1000),
                message=f"Shopify connection failed: {str(e)}",
            )

    async def discover_schema(self, entity_name: Optional[str] = None) -> List[DiscoveredSchema]:
        """Discover standard Shopify e-commerce entities."""
        schemas = [
            DiscoveredSchema(
                entity_name="customers",
                primary_key="id",
                fields=[
                    DiscoveredField(name="id", data_type="integer", is_primary_key=True),
                    DiscoveredField(name="email", data_type="string", is_nullable=False),
                    DiscoveredField(name="first_name", data_type="string"),
                    DiscoveredField(name="last_name", data_type="string"),
                    DiscoveredField(name="phone", data_type="string"),
                    DiscoveredField(name="orders_count", data_type="integer"),
                    DiscoveredField(name="total_spent", data_type="float"),
                    DiscoveredField(name="currency", data_type="string"),
                    DiscoveredField(name="tags", data_type="string"),
                    DiscoveredField(name="created_at", data_type="datetime"),
                    DiscoveredField(name="updated_at", data_type="datetime"),
                ],
            ),
            DiscoveredSchema(
                entity_name="orders",
                primary_key="id",
                fields=[
                    DiscoveredField(name="id", data_type="integer", is_primary_key=True),
                    DiscoveredField(name="order_number", data_type="integer"),
                    DiscoveredField(name="customer_id", data_type="integer"),
                    DiscoveredField(name="email", data_type="string"),
                    DiscoveredField(name="total_price", data_type="float"),
                    DiscoveredField(name="subtotal_price", data_type="float"),
                    DiscoveredField(name="total_tax", data_type="float"),
                    DiscoveredField(name="total_discounts", data_type="float"),
                    DiscoveredField(name="financial_status", data_type="string"),
                    DiscoveredField(name="fulfillment_status", data_type="string"),
                    DiscoveredField(name="line_items", data_type="array"),
                    DiscoveredField(name="created_at", data_type="datetime"),
                    DiscoveredField(name="updated_at", data_type="datetime"),
                ],
            ),
            DiscoveredSchema(
                entity_name="checkouts",
                primary_key="id",
                fields=[
                    DiscoveredField(name="id", data_type="integer", is_primary_key=True),
                    DiscoveredField(name="token", data_type="string"),
                    DiscoveredField(name="email", data_type="string"),
                    DiscoveredField(name="subtotal_price", data_type="float"),
                    DiscoveredField(name="total_price", data_type="float"),
                    DiscoveredField(name="completed_at", data_type="datetime", is_nullable=True),
                    DiscoveredField(name="abandoned_checkout_url", data_type="string"),
                ],
            ),
        ]
        if entity_name:
            return [s for s in schemas if s.entity_name.lower() == entity_name.lower()]
        return schemas

    async def extract(
        self,
        entity_name: str,
        incremental_field: Optional[str] = "updated_at_min",
        last_checkpoint: Optional[Any] = None,
        batch_size: int = 250,
    ) -> AsyncGenerator[List[Dict[str, Any]], None]:
        """Extract records with Shopify Cursor pagination using Link header."""
        if self.config.get("is_virtual"):
            yield [
                {
                    "id": 890123 + i,
                    "email": f"shopper_{i}@brand-store.com",
                    "first_name": f"Shopper_{i}",
                    "last_name": f"Doe_{i}",
                    "total_spent": 120.50 * i,
                    "orders_count": i,
                    "updated_at": datetime.now(timezone.utc).isoformat(),
                }
                for i in range(1, 6)
            ]
            return

        assert self._http_client is not None
        params: Dict[str, Any] = {"limit": min(batch_size, 250)}
        if incremental_field and last_checkpoint:
            params[incremental_field] = str(last_checkpoint)

        url = f"/{entity_name}.json"
        while url:
            resp = await self._http_client.get(url, params=params)
            if resp.status_code != 200:
                raise ConnectorException("SHOPIFY", f"Failed to extract {entity_name}: {resp.text}")

            data = resp.json()
            records = data.get(entity_name, [])
            if records:
                yield records

            # Check Link header for next page cursor
            link_header = resp.headers.get("Link", "")
            next_url = None
            if 'rel="next"' in link_header:
                for part in link_header.split(","):
                    if 'rel="next"' in part:
                        next_url = part.split(";")[0].strip("<> ")
                        break

            if next_url:
                url = next_url
                params = {}  # Parameters are encoded inside cursor URL
            else:
                break

    def verify_webhook_signature(self, raw_body: bytes, hmac_header: str) -> bool:
        """Validate Shopify HMAC-SHA256 signature for incoming webhooks."""
        if not self.webhook_secret:
            return True
        digest = hmac.new(self.webhook_secret.encode("utf-8"), raw_body, hashlib.sha256).digest()
        import base64
        computed_hmac = base64.b64encode(digest).decode()
        return hmac.compare_digest(computed_hmac, hmac_header)

    async def disconnect(self) -> None:
        """Close HTTP client session."""
        if self._http_client and not self._http_client.is_closed:
            await self._http_client.aclose()
        self._is_connected = False
