"""
Unit Tests for Pipeline DAG Topological Sorter and Cycle Detector.
"""

import pytest
from backend.common.exceptions import ValidationException
from backend.services.pipelines.pipeline_dag import DAGEdge, DAGNode, PipelineDAG


def test_valid_dag_topological_sort():
    """Verify linear and branching DAG topological execution order."""
    nodes = [
        DAGNode(id="step_extract", name="Extract", step_type="EXTRACT"),
        DAGNode(id="step_validate", name="Validate", step_type="VALIDATE", depends_on=["step_extract"]),
        DAGNode(id="step_transform", name="Transform", step_type="TRANSFORM", depends_on=["step_validate"]),
        DAGNode(id="step_identity", name="Identity", step_type="IDENTITY_RESOLVE", depends_on=["step_transform"]),
    ]

    dag = PipelineDAG(nodes)
    sorted_nodes = dag.validate_and_sort()
    sorted_ids = [n.id for n in sorted_nodes]

    assert sorted_ids == ["step_extract", "step_validate", "step_transform", "step_identity"]


def test_circular_cycle_detection():
    """Verify that circular dependency graphs raise ValidationException."""
    nodes = [
        DAGNode(id="node_a", name="Node A", step_type="TRANSFORM", depends_on=["node_c"]),
        DAGNode(id="node_b", name="Node B", step_type="TRANSFORM", depends_on=["node_a"]),
        DAGNode(id="node_c", name="Node C", step_type="TRANSFORM", depends_on=["node_b"]),
    ]

    dag = PipelineDAG(nodes)
    with pytest.raises(ValidationException) as exc_info:
        dag.validate_and_sort()

    assert "circular dependency cycle" in str(exc_info.value)
