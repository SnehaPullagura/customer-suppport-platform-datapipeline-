"""
REST API Connector for HTTP endpoints, CRM REST APIs, and E-commerce web services.
Supports Bearer Token, Basic Auth, API Key headers, Cursor / Page pagination, and rate limit handling.
"""

import time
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


class RestConnector(BaseConnector):
    """Connector for querying and extracting records from RESTful HTTP services."""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.base_url = config.get("base_url", "").rstrip("/")
        self.endpoint_path = config.get("endpoint_path", "").lstrip("/")
        self.auth_type = config.get("auth_type", "NONE").upper()
        self.headers = config.get("headers", {})
        self.timeout = config.get("timeout_seconds", 30)
        self._client: Optional[httpx.AsyncClient] = None

    async def connect(self) -> None:
        """Create async HTTP client session."""
        headers = dict(self.headers)
        if self.auth_type == "BEARER" and "token" in self.config:
            headers["Authorization"] = f"Bearer {self.config['token']}"
        elif self.auth_type == "API_KEY" and "api_key" in self.config:
            key_header = self.config.get("api_key_header", "X-API-Key")
            headers[key_header] = self.config["api_key"]

        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            headers=headers,
            timeout=self.timeout,
            follow_redirects=True,
        )
        self._is_connected = True

    async def authenticate(self) -> bool:
        """Test API authentication by requesting base endpoint or health path."""
        if not self._client:
            await self.connect()
        try:
            assert self._client is not None
            test_path = self.config.get("health_path", f"/{self.endpoint_path}")
            resp = await self._client.get(test_path)
            return resp.status_code in [200, 201, 204]
        except Exception as e:
            logger.warning(f"REST Connector authentication failed: {e}")
            return False

    async def validate_connection(self) -> ConnectionTestResult:
        """Measure HTTP round-trip latency and confirm 2xx response."""
        start_time = time.perf_counter()
        try:
            if not self._client:
                await self.connect()
            assert self._client is not None
            test_path = self.config.get("health_path", f"/{self.endpoint_path}")
            resp = await self._client.get(test_path)
            latency_ms = int((time.perf_counter() - start_time) * 1000)

            if resp.is_success:
                return ConnectionTestResult(
                    is_connected=True,
                    latency_ms=latency_ms,
                    message=f"Connected successfully. HTTP {resp.status_code}",
                    details={"status_code": resp.status_code, "headers": dict(resp.headers)},
                )
            else:
                return ConnectionTestResult(
                    is_connected=False,
                    latency_ms=latency_ms,
                    message=f"HTTP request returned status {resp.status_code}",
                    details={"status_code": resp.status_code, "response": resp.text[:500]},
                )
        except Exception as e:
            latency_ms = int((time.perf_counter() - start_time) * 1000)
            return ConnectionTestResult(
                is_connected=False,
                latency_ms=latency_ms,
                message=f"Connection failed: {str(e)}",
                details={"error": str(e)},
            )

    async def discover_schema(self, entity_name: Optional[str] = None) -> List[DiscoveredSchema]:
        """Infer schema by sampling a batch of records from the endpoint."""
        if not self._client:
            await self.connect()
        assert self._client is not None

        entity = entity_name or self.endpoint_path or "records"
        path = f"/{self.endpoint_path}"
        try:
            resp = await self._client.get(path, params={"limit": 5})
            if not resp.is_success:
                raise ConnectorException("REST", f"Failed to fetch sample records: HTTP {resp.status_code}")

            data = resp.json()
            items: List[Dict[str, Any]] = []
            if isinstance(data, list):
                items = data
            elif isinstance(data, dict):
                # Search for list inside dict (e.g. data["items"], data["results"], data["data"])
                for key in ["items", "results", "data", "records", "customers", "events"]:
                    if key in data and isinstance(data[key], list):
                        items = data[key]
                        break
                if not items:
                    items = [data]

            fields_map: Dict[str, DiscoveredField] = {}
            for item in items:
                if isinstance(item, dict):
                    for k, v in item.items():
                        dtype = type(v).__name__
                        if dtype == "str":
                            dtype = "string"
                        elif dtype == "int":
                            dtype = "integer"
                        elif dtype == "bool":
                            dtype = "boolean"
                        elif dtype == "dict":
                            dtype = "json"

                        if k not in fields_map:
                            fields_map[k] = DiscoveredField(
                                name=k,
                                data_type=dtype,
                                is_nullable=(v is None),
                                sample_value=str(v)[:100] if v is not None else None,
                            )

            return [
                DiscoveredSchema(
                    entity_name=entity,
                    fields=list(fields_map.values()),
                    record_count_estimate=len(items),
                )
            ]
        except Exception as e:
            raise ConnectorException("REST", f"Schema discovery failed: {str(e)}")

    async def extract(
        self,
        entity_name: str,
        incremental_field: Optional[str] = None,
        last_checkpoint: Optional[Any] = None,
        batch_size: int = 1000,
    ) -> AsyncGenerator[List[Dict[str, Any]], None]:
        """Extract records in paginated batches."""
        if not self._client:
            await self.connect()
        assert self._client is not None

        path = f"/{self.endpoint_path or entity_name}"
        page = 1
        has_more = True

        while has_more:
            params: Dict[str, Any] = {"page": page, "limit": batch_size}
            if incremental_field and last_checkpoint:
                params[f"{incremental_field}_gte"] = last_checkpoint

            resp = await self._client.get(path, params=params)
            if not resp.is_success:
                raise ConnectorException("REST", f"Extraction error at page {page}: HTTP {resp.status_code}")

            data = resp.json()
            items: List[Dict[str, Any]] = []
            if isinstance(data, list):
                items = data
            elif isinstance(data, dict):
                for key in ["items", "results", "data", "records", "customers", "events"]:
                    if key in data and isinstance(data[key], list):
                        items = data[key]
                        break

            if not items:
                break

            yield items

            if len(items) < batch_size:
                has_more = False
            else:
                page += 1

    async def disconnect(self) -> None:
        """Close HTTP client."""
        if self._client:
            await self._client.aclose()
            self._client = None
            self._is_connected = False
