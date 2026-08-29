"""
CDP Segmentation Package.
"""

from backend.services.segmentation.segmentation_engine import (
    SegmentationEngine,
    SegmentRuleEvaluator,
)

__all__ = ["SegmentationEngine", "SegmentRuleEvaluator"]
