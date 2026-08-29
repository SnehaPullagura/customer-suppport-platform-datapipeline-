"""
Unit Tests for Data Lineage Graph and BFS Blast Radius / Impact Analysis Engine.
"""

import pytest
from backend.services.lineage.lineage_service import LineageService


@pytest.mark.asyncio
async def test_lineage_graph_and_impact_analysis(db_session):
    # Record directed lineage links
    await LineageService.record_data_flow(
        session=db_session,
        upstream_key="src_hubspot",
        upstream_name="HubSpot CRM Source",
        upstream_type="SOURCE",
        downstream_key="tbl_customer_profiles",
        downstream_name="Customer 360 Profiles",
        downstream_type="DATASET",
        edge_type="INGEST_AND_RESOLVE",
    )
    await LineageService.record_data_flow(
        session=db_session,
        upstream_key="tbl_customer_profiles",
        upstream_name="Customer 360 Profiles",
        upstream_type="DATASET",
        downstream_key="seg_high_value",
        downstream_name="High Value VIP Segment",
        downstream_type="SEGMENT",
        edge_type="SEGMENTATION_FILTER",
    )
    await LineageService.record_data_flow(
        session=db_session,
        upstream_key="seg_high_value",
        upstream_name="High Value VIP Segment",
        upstream_type="SEGMENT",
        downstream_key="sink_klaviyo",
        downstream_name="Klaviyo Marketing Sink",
        downstream_type="ACTIVATION",
        edge_type="ACTIVATION_DELIVERY",
    )

    # Compute BFS Blast Radius Impact Analysis
    impact = await LineageService.compute_impact_analysis(session=db_session, source_node_key="src_hubspot")

    assert impact["total_impacted"] == 3
    node_names = [item["name"] for item in impact["impacted_nodes"]]
    assert "Customer 360 Profiles" in node_names
    assert "High Value VIP Segment" in node_names
    assert "Klaviyo Marketing Sink" in node_names

    # Compute Upstream Dependencies for the Sink
    upstream = await LineageService.get_upstream_dependencies(session=db_session, target_node_key="sink_klaviyo")
    assert upstream["total_upstream"] == 3
    up_names = [item["name"] for item in upstream["upstream_nodes"]]
    assert "HubSpot CRM Source" in up_names

    # Verify no DAG cycles exist
    cycles = await LineageService.detect_cycles(session=db_session)
    assert len(cycles) == 0
