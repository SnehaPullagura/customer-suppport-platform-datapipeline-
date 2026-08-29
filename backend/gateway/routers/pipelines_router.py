"""
Pipelines & DAG Orchestration REST API Router (/api/v1/pipelines).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.auth import User
from backend.services.pipelines.execution_engine import PipelineExecutionEngine
from backend.services.pipelines.pipeline_service import PipelineService

router = APIRouter(prefix="/pipelines", tags=["Pipeline Management & DAG"])


class StepConfigDTO(BaseModel):
    step_name: str
    step_type: str
    depends_on_steps: List[str] = Field(default_factory=list)
    configuration: Dict[str, Any] = Field(default_factory=dict)
    is_enabled: bool = True


class CreatePipelineDTO(BaseModel):
    name: str = Field(min_length=2)
    description: Optional[str] = None
    steps: List[StepConfigDTO]


@router.get("", response_model=Dict[str, Any])
async def list_pipelines(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all configured data pipelines."""
    pipelines, total = await PipelineService.list_pipelines(db, skip=skip, limit=limit)
    return {
        "total": total,
        "items": [
            {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "status": p.status,
                "version": p.version,
                "steps_count": len(p.steps),
                "created_at": p.created_at.isoformat(),
            }
            for p in pipelines
        ],
    }


@router.post("", response_model=Dict[str, Any])
async def create_pipeline(
    req: CreatePipelineDTO,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """Create a new pipeline DAG."""
    pipeline = await PipelineService.create_pipeline(
        session=db,
        name=req.name,
        steps_config=[s.model_dump() for s in req.steps],
        description=req.description,
        created_by=current_user.email,
    )
    return {"id": pipeline.id, "name": pipeline.name, "status": pipeline.status}


@router.get("/{pipeline_id}", response_model=Dict[str, Any])
async def get_pipeline(
    pipeline_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get pipeline DAG configuration and step details."""
    pipeline = await PipelineService.get_pipeline_by_id(db, pipeline_id)
    return {
        "id": pipeline.id,
        "name": pipeline.name,
        "description": pipeline.description,
        "status": pipeline.status,
        "steps": [
            {
                "id": s.id,
                "name": s.step_name,
                "type": s.step_type,
                "order": s.step_order,
                "depends_on": s.depends_on_steps,
                "config": s.configuration,
            }
            for s in pipeline.steps
        ],
    }


@router.post("/{pipeline_id}/execute", response_model=Dict[str, Any])
async def trigger_pipeline_run(
    pipeline_id: str,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """Trigger an execution run of a pipeline DAG."""
    run = await PipelineExecutionEngine.execute_pipeline(db, pipeline_id, trigger_type="MANUAL")
    return {
        "run_id": run.id,
        "pipeline_id": pipeline_id,
        "status": run.run_status,
        "duration_seconds": run.duration_seconds,
        "records_processed": run.records_processed,
    }


@router.get("/{pipeline_id}/runs", response_model=List[Dict[str, Any]])
async def get_pipeline_runs(
    pipeline_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve execution history runs for a pipeline."""
    runs = await PipelineService.get_pipeline_runs(db, pipeline_id)
    return [
        {
            "run_id": r.id,
            "status": r.run_status,
            "trigger_type": r.trigger_type,
            "duration_seconds": r.duration_seconds,
            "records_processed": r.records_processed,
            "started_at": r.started_at.isoformat() if r.started_at else None,
            "completed_at": r.completed_at.isoformat() if r.completed_at else None,
        }
        for r in runs
    ]
