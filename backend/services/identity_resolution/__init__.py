"""
CDP Identity Resolution Package.
Provides string similarity metrics, phonetic matching, and deterministic/probabilistic matching engines.
"""

from backend.services.identity_resolution.matching_engine import (
    IdentityMatchingEngine,
    MatchEvaluationResult,
)
from backend.services.identity_resolution.similarity_algorithms import SimilarityAlgorithms

__all__ = [
    "IdentityMatchingEngine",
    "MatchEvaluationResult",
    "SimilarityAlgorithms",
]
