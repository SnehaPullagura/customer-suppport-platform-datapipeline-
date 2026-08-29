"""
Enterprise Data Lineage Tracking and Impact Analysis Engine.
Constructs end-to-end directed acyclic graph (DAG) data lineage from Ingestion to Activation,
tracks field-level transformations, and computes blast radius impact analysis.
"""

from typing import Any, Dict, List, Optional, Set, Tuple
import networkx as nx
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException, ValidationException
from backend.common.logging import logger
from backend.models.lineage import FieldLineageMapping, LineageEdge, LineageNode


class LineageService:
    """Service for end-to-end and field-level data movement lineage."""

    @staticmethod
    async def get_or_create_node(
        session: AsyncSession,
        node_key: str,
        node_name: str,
        node_type: str,
        entity_id: Optional[str] = None,
        description: Optional[str] = None,
    ) -> LineageNode:
        """Find or initialize a lineage node in the graph."""
        res = await session.execute(select(LineageNode).where(LineageNode.node_key == node_key))
        node = res.scalar_one_or_none()
        if node:
            return node

        node = LineageNode(
            node_key=node_key,
            node_name=node_name,
            node_type=node_type,
            entity_id=entity_id,
            description=description,
        )
        session.add(node)
        await session.flush()
        return node

    @staticmethod
    async def record_data_flow(
        session: AsyncSession,
        upstream_key: str,
        upstream_name: str,
        upstream_type: str,
        downstream_key: str,
        downstream_name: str,
        downstream_type: str,
        edge_type: str = "TRANSFORMS_INTO",
        logic: Optional[str] = None,
    ) -> LineageEdge:
        """Create a directed lineage link between an upstream data producer and downstream consumer."""
        u_node = await LineageService.get_or_create_node(session, upstream_key, upstream_name, upstream_type)
        d_node = await LineageService.get_or_create_node(session, downstream_key, downstream_name, downstream_type)

        edge_res = await session.execute(
            select(LineageEdge).where(
                LineageEdge.upstream_node_id == u_node.id,
                LineageEdge.downstream_node_id == d_node.id,
            )
        )
        edge = edge_res.scalar_one_or_none()
        if edge:
            return edge

        edge = LineageEdge(
            upstream_node_id=u_node.id,
            downstream_node_id=d_node.id,
            edge_type=edge_type,
            transformation_logic=logic,
            is_active=True,
        )
        session.add(edge)
        await session.flush()
        return edge

    @staticmethod
    async def get_lineage_graph(session: AsyncSession) -> Dict[str, Any]:
        """Fetch entire enterprise lineage DAG formatted for UI visualization."""
        nodes_res = await session.execute(select(LineageNode))
        nodes = list(nodes_res.scalars().all())

        edges_res = await session.execute(select(LineageEdge).where(LineageEdge.is_active == True))
        edges = list(edges_res.scalars().all())

        vis_nodes = [
            {
                "id": n.id,
                "key": n.node_key,
                "name": n.node_name,
                "type": n.node_type,
                "description": n.description,
            }
            for n in nodes
        ]

        vis_edges = [
            {
                "id": e.id,
                "source": e.upstream_node_id,
                "target": e.downstream_node_id,
                "type": e.edge_type,
                "logic": e.transformation_logic,
            }
            for e in edges
        ]

        return {"nodes": vis_nodes, "edges": vis_edges}

    @staticmethod
    async def compute_impact_analysis(
        session: AsyncSession,
        source_node_key: str,
    ) -> Dict[str, Any]:
        """
        Calculate downstream blast radius impact if a specific source, pipeline, or dataset changes.
        Uses NetworkX BFS traversal to find all affected downstream components.
        """
        graph_data = await LineageService.get_lineage_graph(session)
        G = nx.DiGraph()

        key_to_id = {n["key"]: n["id"] for n in graph_data["nodes"]}
        id_to_node = {n["id"]: n for n in graph_data["nodes"]}

        for n in graph_data["nodes"]:
            G.add_node(n["id"], **n)

        for e in graph_data["edges"]:
            G.add_edge(e["source"], e["target"], **e)

        start_id = key_to_id.get(source_node_key)
        if not start_id or start_id not in G:
            return {"source_key": source_node_key, "impacted_nodes": [], "total_impacted": 0}

        # Descendants via BFS
        descendants = nx.descendants(G, start_id)
        impacted_items = [id_to_node[d_id] for d_id in descendants if d_id in id_to_node]

        return {
            "source_key": source_node_key,
            "total_impacted": len(impacted_items),
            "impacted_nodes": impacted_items,
        }

    @staticmethod
    async def get_upstream_dependencies(
        session: AsyncSession,
        target_node_key: str,
    ) -> Dict[str, Any]:
        """Calculate upstream ancestors required to produce the given target node."""
        graph_data = await LineageService.get_lineage_graph(session)
        G = nx.DiGraph()

        key_to_id = {n["key"]: n["id"] for n in graph_data["nodes"]}
        id_to_node = {n["id"]: n for n in graph_data["nodes"]}

        for n in graph_data["nodes"]:
            G.add_node(n["id"], **n)

        for e in graph_data["edges"]:
            G.add_edge(e["source"], e["target"], **e)

        target_id = key_to_id.get(target_node_key)
        if not target_id or target_id not in G:
            return {"target_key": target_node_key, "upstream_nodes": [], "total_upstream": 0}

        ancestors = nx.ancestors(G, target_id)
        upstream_items = [id_to_node[a_id] for a_id in ancestors if a_id in id_to_node]

        return {
            "target_key": target_node_key,
            "total_upstream": len(upstream_items),
            "upstream_nodes": upstream_items,
        }

    @staticmethod
    async def detect_cycles(session: AsyncSession) -> List[List[str]]:
        """Detect circular lineage dependencies in the DAG."""
        graph_data = await LineageService.get_lineage_graph(session)
        G = nx.DiGraph()

        id_to_key = {n["id"]: n["key"] for n in graph_data["nodes"]}

        for n in graph_data["nodes"]:
            G.add_node(n["id"], **n)

        for e in graph_data["edges"]:
            G.add_edge(e["source"], e["target"], **e)

        cycles = []
        for cycle in nx.simple_cycles(G):
            cycle_keys = [id_to_key.get(node_id, str(node_id)) for node_id in cycle]
            cycles.append(cycle_keys)

        return cycles

    @staticmethod
    async def record_field_lineage(
        session: AsyncSession,
        target_entity: str,
        target_field: str,
        source_entity: str,
        source_field: str,
        derivation_expression: Optional[str] = None,
    ) -> FieldLineageMapping:
        """Record column-level derivation lineage."""
        mapping = FieldLineageMapping(
            target_entity=target_entity,
            target_field=target_field,
            source_entity=source_entity,
            source_field=source_field,
            derivation_expression=derivation_expression,
        )
        session.add(mapping)
        await session.flush()
        return mapping

    @staticmethod
    async def get_field_lineage(
        session: AsyncSession,
        target_entity: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """Retrieve column-level lineage mappings."""
        query = select(FieldLineageMapping)
        if target_entity:
            query = query.where(FieldLineageMapping.target_entity == target_entity)
        res = await session.execute(query)
        mappings = res.scalars().all()
        return [
            {
                "id": m.id,
                "target_entity": m.target_entity,
                "target_field": m.target_field,
                "source_entity": m.source_entity,
                "source_field": m.source_field,
                "derivation_expression": m.derivation_expression,
            }
            for m in mappings
        ]
