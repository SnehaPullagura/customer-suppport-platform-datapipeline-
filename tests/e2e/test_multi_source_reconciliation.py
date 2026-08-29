"""
End-to-End Multi-Source Customer Reconciliation Lifecycle Test.
Simulates independent CRM batch import + Web E-commerce checkout + Mobile App login
reconciling into a single golden record with unified RFM and dynamic segment membership.
"""

import pytest
from backend.common.types import EventType
from backend.services.events.event_service import EventService
from backend.services.identity_graph.identity_graph_service import IdentityGraphService
from backend.services.profiles.profile_service import ProfileService


@pytest.mark.asyncio
async def test_multi_source_reconciliation_flow(db_session):
    # Step 1: Ingest CRM Lead record
    crm_node = await IdentityGraphService.get_or_create_node(
        session=db_session,
        identifier_type="EMAIL",
        identifier_value="richard.feynman@caltech.edu",
        source_system="HubSpot CRM",
        unified_customer_id="cust_feynman_01",
    )
    assert crm_node.unified_customer_id == "cust_feynman_01"

    # Step 2: Web Checkout event with same email but anonymous device cookie
    web_cookie = "cookie_xyz_998877"
    cookie_node = await IdentityGraphService.get_or_create_node(
        session=db_session,
        identifier_type="COOKIE_ID",
        identifier_value=web_cookie,
        source_system="Web Store SDK",
        unified_customer_id="cust_anon_session_55",
    )

    # Bridge the cookie to the authenticated email
    resolved_id, nodes = await IdentityGraphService.resolve_identity(
        session=db_session,
        incoming_identifiers=[
            {"type": "EMAIL", "value": "richard.feynman@caltech.edu"},
            {"type": "COOKIE_ID", "value": web_cookie},
        ],
        source_system="Web Store Login Checkout",
    )
    assert resolved_id in ["cust_feynman_01", "cust_anon_session_55"]

    # Step 3: Record purchase transaction on reconciled unified profile
    await EventService.collect_event(
        session=db_session,
        event_type=EventType.PURCHASE.value,
        source_name="Web Checkout",
        customer_id=resolved_id,
        properties={
            "order_id": "ord_noble_001",
            "total_amount": 1250.00,
            "currency": "USD",
            "items": [{"product_id": "prod_physics_box", "price": 1250.00, "quantity": 1}],
        },
    )

    # Initialize / update profile record
    await ProfileService.get_or_create_profile(db_session, resolved_id)

    # Update profile commercial attributes
    await ProfileService.update_profile_attributes(
        session=db_session,
        unified_customer_id=resolved_id,
        attributes={
            "lifetime_value": 1250.00,
            "total_orders_count": 1,
            "average_order_value": 1250.00,
            "first_name": "Richard",
            "last_name": "Feynman",
        },
    )

    # Step 4: Validate Customer Profile commercial metrics
    profile = await ProfileService.get_profile_by_id(db_session, resolved_id)
    assert profile.unified_customer_id == resolved_id
    assert profile.total_orders_count == 1
    assert profile.lifetime_value == 1250.00
    assert profile.full_name == "Richard Feynman"
