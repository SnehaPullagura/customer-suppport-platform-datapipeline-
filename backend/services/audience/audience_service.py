"""
Enterprise Audience Management Service.
Manages Audience cohorts linked to Segments and Activation Destinations, schedules syncs, and computes audience overlap matrices.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Set, Tuple
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException, ValidationException
from backend.common.logging import logger
from backend.models.activation import ActivationDestination, Audience, AudienceMember
from backend.models.segmentation import Segment, SegmentMembership


class AudienceService:
    """Service layer for Audience cohort management and overlap analytics."""

    @staticmethod
    async def create_audience(
        session: AsyncSession,
        name: str,
        segment_id: str,
        destination_id: str,
        sync_frequency: str = "HOURLY",
        cron_expression: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Audience:
        """Create a new Audience linked to a Segment and Activation Destination."""
        # Verify segment and destination exist
        seg_res = await session.execute(select(Segment).where(Segment.id == segment_id))
        if not seg_res.scalar_one_or_none():
            raise EntityNotFoundException("Segment", segment_id)

        dest_res = await session.execute(select(ActivationDestination).where(ActivationDestination.id == destination_id))
        if not dest_res.scalar_one_or_none():
            raise EntityNotFoundException("ActivationDestination", destination_id)

        audience = Audience(
            name=name.strip(),
            segment_id=segment_id,
            destination_id=destination_id,
            sync_frequency=sync_frequency,
            cron_expression=cron_expression,
            description=description,
            is_active=True,
            current_size=0,
        )
        session.add(audience)
        await session.flush()
        logger.info(f"Audience created: '{audience.name}'")
        return audience

    @staticmethod
    async def calculate_audience_overlap(
        session: AsyncSession,
        segment_id_a: str,
        segment_id_b: str,
    ) -> Dict[str, Any]:
        """Compute the Venn diagram overlap (intersection, union, distinct counts) between two segments/audiences."""
        res_a = await session.execute(
            select(SegmentMembership.unified_customer_id).where(
                SegmentMembership.segment_id == segment_id_a,
                SegmentMembership.is_active == True,
            )
        )
        set_a: Set[str] = set(res_a.scalars().all())

        res_b = await session.execute(
            select(SegmentMembership.unified_customer_id).where(
                SegmentMembership.segment_id == segment_id_b,
                SegmentMembership.is_active == True,
            )
        )
        set_b: Set[str] = set(res_b.scalars().all())

        intersection = set_a.intersection(set_b)
        union = set_a.union(set_b)

        overlap_pct_a = (len(intersection) / len(set_a) * 100.0) if set_a else 0.0
        overlap_pct_b = (len(intersection) / len(set_b) * 100.0) if set_b else 0.0
        jaccard_similarity = (len(intersection) / len(union)) if union else 0.0

        return {
            "segment_a_id": segment_id_a,
            "segment_a_count": len(set_a),
            "segment_b_id": segment_id_b,
            "segment_b_count": len(set_b),
            "intersection_count": len(intersection),
            "union_count": len(union),
            "overlap_percent_of_a": round(overlap_pct_a, 2),
            "overlap_percent_of_b": round(overlap_pct_b, 2),
            "jaccard_similarity": round(jaccard_similarity, 4),
        }
