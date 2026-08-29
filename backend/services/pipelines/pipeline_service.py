"""
Enterprise Pipeline Management Service.
Handles Pipeline CRUD, Visual Node Step Configuration, Versioning, Schedules, and Run History retrieval.
"""

from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException, ValidationException
from backend.common.logging import logger
from backend.common.types import PipelineStatus
from backend.models.pipelines import Pipeline, PipelineRun, PipelineSchedule, PipelineStep


class PipelineService:
    """Service layer for defining, versioning, and inspecting data pipelines."""

    @staticmethod
    async def create_pipeline(
        session: AsyncSession,
        name: str,
        steps_config: List[Dict[str, Any]],
        description: Optional[str] = None,
        created_by: Optional[str] = None,
    ) -> Pipeline:
        """Create a new Pipeline with configured DAG steps."""
        clean_name = name.strip()
        existing = await session.execute(select(Pipeline).where(Pipeline.name == clean_name))
        if existing.scalar_one_or_none():
            raise ValidationException(f"Pipeline '{clean_name}' already exists.")

        pipeline = Pipeline(
            name=clean_name,
            description=description,
            status=PipelineStatus.ACTIVE.value,
            version=1,
            created_by=created_by,
        )

        for idx, s in enumerate(steps_config):
            step = PipelineStep(
                step_name=s.get("step_name", f"step_{idx+1}"),
                step_type=s.get("step_type", "TRANSFORM").upper(),
                step_order=idx,
                depends_on_steps=s.get("depends_on_steps", []),
                configuration=s.get("configuration", {}),
                is_enabled=s.get("is_enabled", True),
            )
            pipeline.steps.append(step)

        session.add(pipeline)
        await session.flush()
        logger.info(f"Pipeline created: '{pipeline.name}' with {len(pipeline.steps)} steps.")
        return pipeline

    @staticmethod
    async def list_pipelines(
        session: AsyncSession,
        skip: int = 0,
        limit: int = 50,
    ) -> Tuple[List[Pipeline], int]:
        """List pipelines with total count."""
        count_res = await session.execute(select(func.count(Pipeline.id)))
        total = count_res.scalar() or 0

        res = await session.execute(select(Pipeline).order_by(Pipeline.created_at.desc()).offset(skip).limit(limit))
        return list(res.scalars().all()), total

    @staticmethod
    async def get_pipeline_by_id(session: AsyncSession, pipeline_id: str) -> Pipeline:
        """Fetch pipeline by ID with steps."""
        res = await session.execute(select(Pipeline).where(Pipeline.id == pipeline_id))
        pipeline = res.scalar_one_or_none()
        if not pipeline:
            raise EntityNotFoundException("Pipeline", pipeline_id)
        return pipeline

    @staticmethod
    async def get_pipeline_runs(
        session: AsyncSession,
        pipeline_id: str,
        limit: int = 20,
    ) -> List[PipelineRun]:
        """Retrieve execution history runs for a pipeline."""
        res = await session.execute(
            select(PipelineRun)
            .where(PipelineRun.pipeline_id == pipeline_id)
            .order_by(PipelineRun.created_at.desc())
            .limit(limit)
        )
        return list(res.scalars().all())
