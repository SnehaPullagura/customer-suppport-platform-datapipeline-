"""
API Contract and OpenAPI Spec Conformance Tests for FastAPI Gateway.
"""

import pytest
from httpx import ASGITransport, AsyncClient
from backend.gateway.app import app


@pytest.mark.asyncio
async def test_openapi_json_contract_and_title():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res = await client.get("/openapi.json")
        assert res.status_code == 200
        schema = res.json()

        assert "openapi" in schema
        assert schema["info"]["title"] == "Enterprise Customer Data Platform (CDP) API"
        assert "/api/v1/auth/login" in schema["paths"]
        assert "/api/v1/profiles" in schema["paths"]
        assert "/api/v1/events/ingest" in schema["paths"]
        assert "/api/v1/identities/{customer_id}/graph" in schema["paths"]
        assert "/api/v1/pipelines" in schema["paths"]
        assert "/api/v1/segments" in schema["paths"]
        assert "/api/v1/activation/audiences/{audience_id}/trigger" in schema["paths"]


@pytest.mark.asyncio
async def test_health_check_endpoint_contract():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res = await client.get("/health")
        assert res.status_code == 200
        data = res.json()
        assert data["status"] == "healthy"
        assert "version" in data
        assert "environment" in data
        assert "timestamp" in data
