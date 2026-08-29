"""
CDP Common Infrastructure Package
Provides shared configuration, logging, database connections, security, event bus, exceptions, and telemetry.
"""

from backend.common.config import settings
from backend.common.exceptions import (
    CDPException,
    EntityNotFoundException,
    ValidationException,
    IdentityResolutionException,
    PipelineExecutionException,
    AuthenticationException,
    AuthorizationException,
    RateLimitExceededException,
    ConnectorException,
)
from backend.common.types import (
    UserRole,
    SourceType,
    EventType,
    PipelineStatus,
    PipelineRunStatus,
    QualityDimension,
    DataClassification,
    IdentityType,
    MatchStrategy,
    ConsentStatus,
    ConsentPurpose,
    ActivationDestinationType,
)

__all__ = [
    "settings",
    "CDPException",
    "EntityNotFoundException",
    "ValidationException",
    "IdentityResolutionException",
    "PipelineExecutionException",
    "AuthenticationException",
    "AuthorizationException",
    "RateLimitExceededException",
    "ConnectorException",
    "UserRole",
    "SourceType",
    "EventType",
    "PipelineStatus",
    "PipelineRunStatus",
    "QualityDimension",
    "DataClassification",
    "IdentityType",
    "MatchStrategy",
    "ConsentStatus",
    "ConsentPurpose",
    "ActivationDestinationType",
]
