"""
Pipeline Directed Acyclic Graph (DAG) Engine.
Validates pipeline DAG topologies, detects circular dependency cycles, and executes Kahn's Algorithm for topological sorting.
"""

from collections import defaultdict, deque
from typing import Any, Dict, List, Optional, Set, Tuple
from pydantic import BaseModel, Field

from backend.common.exceptions import PipelineExecutionException, ValidationException


class DAGNode(BaseModel):
    """Execution step node in a pipeline DAG."""
    id: str
    name: str
    step_type: str  # EXTRACT, VALIDATE, TRANSFORM, ENRICH, IDENTITY_RESOLVE, PROFILE_UPDATE, ACTIVATE
    config: Dict[str, Any] = Field(default_factory=dict)
    depends_on: List[str] = Field(default_factory=list)


class DAGEdge(BaseModel):
    """Directed connection from source node to target node."""
    source: str
    target: str


class PipelineDAG:
    """Represents a validated, executable pipeline Directed Acyclic Graph."""

    def __init__(self, nodes: List[DAGNode], edges: Optional[List[DAGEdge]] = None):
        self.nodes = {n.id: n for n in nodes}
        self.adj_list: Dict[str, List[str]] = defaultdict(list)
        self.in_degree: Dict[str, int] = {n.id: 0 for n in nodes}

        # Build adjacency graph
        if edges:
            for e in edges:
                if e.source in self.nodes and e.target in self.nodes:
                    self.adj_list[e.source].append(e.target)
                    self.in_degree[e.target] += 1
        else:
            # Infer edges from node depends_on
            for n in nodes:
                for dep_id in n.depends_on:
                    if dep_id in self.nodes:
                        self.adj_list[dep_id].append(n.id)
                        self.in_degree[n.id] += 1

    def validate_and_sort(self) -> List[DAGNode]:
        """
        Validate DAG acyclicity and compute topological execution order using Kahn's Algorithm.
        Raises ValidationException if a circular cycle is detected.
        """
        in_deg = dict(self.in_degree)
        queue = deque([node_id for node_id, deg in in_deg.items() if deg == 0])
        sorted_node_ids: List[str] = []

        while queue:
            curr_id = queue.popleft()
            sorted_node_ids.append(curr_id)

            for neighbor in self.adj_list[curr_id]:
                in_deg[neighbor] -= 1
                if in_deg[neighbor] == 0:
                    queue.append(neighbor)

        if len(sorted_node_ids) != len(self.nodes):
            unresolved = [nid for nid, deg in in_deg.items() if deg > 0]
            raise ValidationException(
                message=f"Pipeline DAG contains circular dependency cycle involving nodes: {unresolved}"
            )

        return [self.nodes[nid] for nid in sorted_node_ids]
