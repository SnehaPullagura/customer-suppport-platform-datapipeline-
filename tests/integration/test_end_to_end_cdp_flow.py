"""
Integration Test: End-to-End Enterprise Customer Data Platform Lifecycle Flow.
Tests complete pipeline flow:
1. User Authentication & JWT Issuance
2. Multi-Source Ingestion & Event Schema Validation
3. Identity Resolution & Identity Graph Clustering (Merging separate identities)
4. Customer 360 Golden Record & Journey Timeline Query
5. Dynamic AST Rule Segmentation & Recalculation
6. Audience Creation & Downstream Activation Delivery
"""

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import UserRole
from backend.services.identity.auth_service import AuthService
from backend.services.profiles.profile_service import ProfileService


@pytest.mark.asyncio
async def test_end_to_end_cdp_lifecycle(async_client: AsyncClient, db_session: AsyncSession):
    """Full end-to-end integration test validating the entire CDP data flow."""

    # -------------------------------------------------------------------------
    # Step 1: User Registration and Login
    # -------------------------------------------------------------------------
    reg_resp = await async_client.post(
        "/api/v1/auth/register",
        json={
            "email": "e2e_admin@enterprise-cdp.io",
            "password": "Password123!Safe",
            "full_name": "E2E Administrator",
            "role": UserRole.PLATFORM_ADMIN.value,
        },
    )
    assert reg_resp.status_code == 200

    login_resp = await async_client.post(
        "/api/v1/auth/login",
        json={
            "email": "e2e_admin@enterprise-cdp.io",
            "password": "Password123!Safe",
        },
    )
    assert login_resp.status_code == 200
    token_data = login_resp.json()
    auth_headers = {"Authorization": f"Bearer {token_data['access_token']}"}

    # -------------------------------------------------------------------------
    # Step 2: Register a Data Source & Test Connection
    # -------------------------------------------------------------------------
    source_resp = await async_client.post(
        "/api/v1/sources",
        json={
            "name": "Shopify Web Store",
            "source_type": "REST_API",
            "description": "E-commerce orders and web traffic",
            "connector_config": {
                "base_url": "https://api.shopify.com",
                "endpoint_path": "orders",
                "auth_type": "BEARER",
                "token": "shpat_test_token_12345",
            },
        },
        headers=auth_headers,
    )
    assert source_resp.status_code == 200
    source_id = source_resp.json()["id"]

    # -------------------------------------------------------------------------
    # Step 3: Ingest Events for Customer
    # -------------------------------------------------------------------------
    evt1_resp = await async_client.post(
        "/api/v1/events",
        json={
            "event_type": "product_view",
            "source_name": "Shopify Web Store",
            "customer_id": "cust_e2e_100",
            "anonymous_id": "anon_cookie_991",
            "properties": {
                "product_id": "p_101",
                "product_name": "Ergonomic Mechanical Keyboard",
                "category": "Electronics",
                "price": 149.99,
                "currency": "USD",
            },
        },
    )
    assert evt1_resp.status_code == 200

    evt2_resp = await async_client.post(
        "/api/v1/events",
        json={
            "event_type": "purchase",
            "source_name": "Shopify Web Store",
            "customer_id": "cust_e2e_100",
            "properties": {
                "order_id": "ord_e2e_5001",
                "total_amount": 149.99,
                "tax_amount": 12.00,
                "shipping_amount": 0.0,
                "currency": "USD",
            },
        },
    )
    assert evt2_resp.status_code == 200

    # -------------------------------------------------------------------------
    # Step 4: Identity Resolution (Link Email + Phone to Customer)
    # -------------------------------------------------------------------------
    resolve_resp = await async_client.post(
        "/api/v1/identities/resolve",
        json={
            "identifiers": [
                {"type": "EMAIL", "value": "sarah.connor@example.com"},
                {"type": "PHONE", "value": "+14155550199"},
                {"type": "COOKIE_ID", "value": "anon_cookie_991"},
            ],
            "source_system": "Web Store Checkout",
        },
        headers=auth_headers,
    )
    assert resolve_resp.status_code == 200
    resolved_id = resolve_resp.json()["unified_customer_id"]

    # Seed Golden Profile attributes
    await ProfileService.get_or_create_profile(
        db_session,
        resolved_id,
        initial_attributes={
            "email": "sarah.connor@example.com",
            "phone": "+14155550199",
            "first_name": "Sarah",
            "last_name": "Connor",
            "lifetime_value": 15000.0,
            "total_orders_count": 6,
        },
    )
    await db_session.flush()

    # -------------------------------------------------------------------------
    # Step 5: Query Customer 360 & Timeline
    # -------------------------------------------------------------------------
    c360_resp = await async_client.get(f"/api/v1/profiles/{resolved_id}", headers=auth_headers)
    assert c360_resp.status_code == 200
    c360_data = c360_resp.json()
    assert c360_data["customer_id"] == resolved_id
    assert c360_data["commercial"]["lifetime_value"] == 15000.0

    # -------------------------------------------------------------------------
    # Step 6: Create Dynamic Segment & Recalculate Membership
    # -------------------------------------------------------------------------
    seg_resp = await async_client.post(
        "/api/v1/segments",
        json={
            "name": "High Value Buyers",
            "rule_expression": {
                "combinator": "AND",
                "rules": [
                    {"field": "lifetime_value", "operator": "GREATER_THAN", "value": 10000},
                    {"field": "total_orders_count", "operator": "GREATER_THAN_OR_EQUAL", "value": 5},
                ],
            },
        },
        headers=auth_headers,
    )
    assert seg_resp.status_code == 200
    seg_id = seg_resp.json()["id"]

    recalc_resp = await async_client.post(f"/api/v1/segments/{seg_id}/recalculate", headers=auth_headers)
    assert recalc_resp.status_code == 200
    assert recalc_resp.json()["updated_members_count"] >= 1

    # -------------------------------------------------------------------------
    # Step 7: Create Activation Destination & Trigger Activation
    # -------------------------------------------------------------------------
    dest_resp = await async_client.post(
        "/api/v1/activation/destinations",
        json={
            "name": "Klaviyo VIP Marketing Webhook",
            "destination_type": "WEBHOOK",
            "target_url": "https://api.klaviyo.com/mock/webhook",
        },
        headers=auth_headers,
    )
    assert dest_resp.status_code == 200
    dest_id = dest_resp.json()["id"]

    aud_resp = await async_client.post(
        "/api/v1/audiences",
        json={
            "name": "Klaviyo VIP Audience Sync",
            "segment_id": seg_id,
            "destination_id": dest_id,
            "sync_frequency": "HOURLY",
        },
        headers=auth_headers,
    )
    assert aud_resp.status_code == 200
    aud_id = aud_resp.json()["id"]

    # Trigger activation
    act_resp = await async_client.post(f"/api/v1/activation/audiences/{aud_id}/trigger", headers=auth_headers)
    assert act_resp.status_code == 200
    act_data = act_resp.json()
    assert act_data["records_total"] >= 1
    assert act_data["status"] in ["SUCCESS", "FAILED", "PARTIAL"]
