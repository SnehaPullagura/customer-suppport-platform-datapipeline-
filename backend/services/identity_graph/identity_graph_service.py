"""
Enterprise Customer Identity Graph Engine.
Constructs and maintains multi-source customer identifier graph networks, resolves connected components
into unified Golden Customer IDs, manages identity merge/split transactions, and generates explainability logs.
"""

import time
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Set, Tuple
import networkx as nx
from sqlalchemy import delete, func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException, IdentityResolutionException
from backend.common.logging import logger
from backend.common.telemetry import telemetry
from backend.common.types import IdentityType, MatchStrategy, RelationshipStatus
from backend.models.identities import (
    ExplainabilityRecord,
    IdentityEdge,
    IdentityMergeHistory,
    IdentityNode,
    IdentitySplitHistory,
)
from backend.services.identity_resolution.matching_engine import (
    IdentityMatchingEngine,
    MatchEvaluationResult,
)


class IdentityGraphService:
    """Graph-based Identity Resolution and Clustering Service."""

    @staticmethod
    async def get_or_create_node(
        session: AsyncSession,
        identifier_type: str,
        identifier_value: str,
        source_system: str,
        unified_customer_id: Optional[str] = None,
        confidence: float = 1.0,
    ) -> IdentityNode:
        """Find an existing identifier node or create a new node in the identity graph."""
        norm_val = identifier_value.strip().lower() if identifier_type.upper() == "EMAIL" else identifier_value.strip()

        result = await session.execute(
            select(IdentityNode).where(
                IdentityNode.identifier_type == identifier_type.upper(),
                IdentityNode.normalized_value == norm_val,
            )
        )
        node = result.scalar_one_or_none()

        now = datetime.now(timezone.utc)
        if node:
            node.last_seen_at = now
            if unified_customer_id and node.unified_customer_id != unified_customer_id:
                # Node points to a new cluster
                node.unified_customer_id = unified_customer_id
            await session.flush()
            return node

        # New Node
        cust_id = unified_customer_id or f"cust_{uuid.uuid4().hex[:12]}"
        node = IdentityNode(
            unified_customer_id=cust_id,
            identifier_type=identifier_type.upper(),
            identifier_value=identifier_value.strip(),
            normalized_value=norm_val,
            source_system=source_system,
            confidence_score=confidence,
            first_seen_at=now,
            last_seen_at=now,
            status=RelationshipStatus.ACTIVE.value,
        )
        session.add(node)
        await session.flush()
        return node

    @staticmethod
    async def link_identifiers(
        session: AsyncSession,
        source_node_id: str,
        target_node_id: str,
        match_result: MatchEvaluationResult,
    ) -> IdentityEdge:
        """Create a weighted relationship edge connecting two identifier nodes in the graph."""
        if source_node_id == target_node_id:
            raise IdentityResolutionException("Cannot link a node to itself.")

        # Check existing edge
        existing = await session.execute(
            select(IdentityEdge).where(
                ((IdentityEdge.source_node_id == source_node_id) & (IdentityEdge.target_node_id == target_node_id))
                | ((IdentityEdge.source_node_id == target_node_id) & (IdentityEdge.target_node_id == source_node_id))
            )
        )
        edge = existing.scalar_one_or_none()
        if edge:
            edge.confidence_score = max(edge.confidence_score, match_result.confidence_score)
            edge.evidence = match_result.signal_breakdown
            await session.flush()
            return edge

        edge = IdentityEdge(
            source_node_id=source_node_id,
            target_node_id=target_node_id,
            match_strategy=match_result.strategy_used,
            confidence_score=match_result.confidence_score,
            evidence=match_result.signal_breakdown,
            is_active=True,
        )
        session.add(edge)
        await session.flush()
        return edge

    @staticmethod
    async def resolve_identity(
        session: AsyncSession,
        incoming_identifiers: List[Dict[str, Any]],
        source_system: str,
    ) -> Tuple[str, List[IdentityNode]]:
        """
        Resolve an incoming set of customer identifiers (e.g. Email + CRM ID + Device ID).
        Performs graph connected-component clustering and returns the canonical Unified Customer ID.
        """
        start_time = time.perf_counter()
        nodes: List[IdentityNode] = []
        existing_customer_ids: Set[str] = set()

        for id_item in incoming_identifiers:
            id_type = id_item["type"]
            id_val = id_item["value"]
            node = await IdentityGraphService.get_or_create_node(
                session=session,
                identifier_type=id_type,
                identifier_value=id_val,
                source_system=source_system,
            )
            nodes.append(node)
            existing_customer_ids.add(node.unified_customer_id)

        # Connect all pairs of incoming identifiers with 1.0 confidence co-occurrence edges
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                match_res = MatchEvaluationResult(
                    is_match=True,
                    confidence_score=1.0,
                    strategy_used=MatchStrategy.DETERMINISTIC_EXACT.value,
                    rule_name="CROSS_EVENT_CO_OCCURRENCE",
                    explanation="Identifiers co-occurred in the same transaction or event payload.",
                    signal_breakdown={"source_system": source_system},
                )
                await IdentityGraphService.link_identifiers(session, nodes[i].id, nodes[j].id, match_res)

        # Merge clusters if incoming identifiers bridged two previously distinct customers
        if len(existing_customer_ids) > 1:
            # Pick surviving customer ID (the oldest or first alphabetically)
            sorted_cust_ids = sorted(list(existing_customer_ids))
            surviving_id = sorted_cust_ids[0]

            for absorbed_id in sorted_cust_ids[1:]:
                await IdentityGraphService.merge_customer_identities(
                    session=session,
                    surviving_customer_id=surviving_id,
                    absorbed_customer_id=absorbed_id,
                    reason=f"Bridge co-occurrence from source '{source_system}'",
                    confidence=1.0,
                )
            target_unified_id = surviving_id
        elif len(existing_customer_ids) == 1:
            target_unified_id = list(existing_customer_ids)[0]
        else:
            target_unified_id = f"cust_{uuid.uuid4().hex[:12]}"

        # Record explainability
        if len(nodes) >= 2:
            explain_rec = ExplainabilityRecord(
                unified_customer_id=target_unified_id,
                identifier_a=f"{nodes[0].identifier_type}:{nodes[0].identifier_value}",
                identifier_b=f"{nodes[1].identifier_type}:{nodes[1].identifier_value}",
                identifier_type="MULTI_SIGNAL",
                strategy_applied="GRAPH_CONNECTED_COMPONENT",
                calculated_score=1.0,
                threshold_applied=0.85,
                explanation_summary=f"Unified {len(nodes)} identifiers under customer '{target_unified_id}'",
                matching_breakdown={"identifiers": [n.normalized_value for n in nodes]},
            )
            session.add(explain_rec)

        await session.flush()
        return target_unified_id, nodes

    @staticmethod
    async def merge_customer_identities(
        session: AsyncSession,
        surviving_customer_id: str,
        absorbed_customer_id: str,
        reason: str,
        confidence: float = 1.0,
        merged_by: str = "SYSTEM_GRAPH_RESOLVER",
    ) -> IdentityMergeHistory:
        """Merge all identity graph nodes pointing to absorbed_customer_id into surviving_customer_id."""
        if surviving_customer_id == absorbed_customer_id:
            raise IdentityResolutionException("Cannot merge customer into itself.")

        # Update all identity nodes
        await session.execute(
            update(IdentityNode)
            .where(IdentityNode.unified_customer_id == absorbed_customer_id)
            .values(unified_customer_id=surviving_customer_id)
        )

        merge_log = IdentityMergeHistory(
            surviving_customer_id=surviving_customer_id,
            absorbed_customer_id=absorbed_customer_id,
            merge_reason=reason,
            confidence_score=confidence,
            merged_by=merged_by,
        )
        session.add(merge_log)
        await session.flush()

        logger.info(
            f"Merged customer identity '{absorbed_customer_id}' -> '{surviving_customer_id}' (Reason: {reason})",
            extra={"surviving_id": surviving_customer_id, "absorbed_id": absorbed_customer_id},
        )
        return merge_log

    @staticmethod
    async def get_customer_graph_visualization(
        session: AsyncSession,
        unified_customer_id: str,
    ) -> Dict[str, Any]:
        """Generate node-link graph visualization JSON for UI customer 360 graph viewer."""
        nodes_result = await session.execute(
            select(IdentityNode).where(IdentityNode.unified_customer_id == unified_customer_id)
        )
        nodes = list(nodes_result.scalars().all())
        node_ids = {n.id for n in nodes}

        if not nodes:
            return {"nodes": [], "links": []}

        # Query all edges connecting these nodes
        edges_result = await session.execute(
            select(IdentityEdge).where(
                IdentityEdge.source_node_id.in_(node_ids),
                IdentityEdge.target_node_id.in_(node_ids),
            )
        )
        edges = list(edges_result.scalars().all())

        vis_nodes = [
            {
                "id": n.id,
                "label": f"{n.identifier_type}: {n.identifier_value}",
                "type": n.identifier_type,
                "value": n.identifier_value,
                "source": n.source_system,
                "first_seen": n.first_seen_at.isoformat(),
                "last_seen": n.last_seen_at.isoformat(),
                "status": n.status,
            }
            for n in nodes
        ]

        vis_links = [
            {
                "id": e.id,
                "source": e.source_node_id,
                "target": e.target_node_id,
                "strategy": e.match_strategy,
                "confidence": e.confidence_score,
                "evidence": e.evidence,
            }
            for e in edges
        ]

        return {
            "customer_id": unified_customer_id,
            "total_nodes": len(vis_nodes),
            "total_edges": len(vis_links),
            "nodes": vis_nodes,
            "links": vis_links,
        }

    @staticmethod
    async def get_explainability_history(
        session: AsyncSession,
        unified_customer_id: str,
        limit: int = 50,
    ) -> List[ExplainabilityRecord]:
        """Fetch audit explainability records showing why identifiers were connected."""
        result = await session.execute(
            select(ExplainabilityRecord)
            .where(ExplainabilityRecord.unified_customer_id == unified_customer_id)
            .order_by(ExplainabilityRecord.created_at.desc())
            .limit(limit)
        )
        return list(result.scalars().all())
