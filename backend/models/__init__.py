"""
SQLAlchemy ORM Models Package for Enterprise Customer Data Platform.
Exports all relational database models across all 29 platform modules.
"""

from backend.models.auth import User, Role, Permission, ServiceAccount, APIKey, UserSession
from backend.models.sources import DataSource, ConnectorConfig, SourceSchema, SourceField, SyncSchedule
from backend.models.events import CustomerEvent, EventSchemaDefinition, EventIngestionLog, DeadLetterRecord
from backend.models.pipelines import Pipeline, PipelineStep, PipelineRun, PipelineStepLog, PipelineSchedule
from backend.models.validation import ValidationRule, ValidationRuleSet, ValidationRunLog
from backend.models.transformations import TransformationPipeline, FieldMappingRule, DerivedFieldRule
from backend.models.identities import (
    IdentityNode,
    IdentityEdge,
    IdentityMergeHistory,
    IdentitySplitHistory,
    MatchingRule,
    ExplainabilityRecord,
)
from backend.models.profiles import (
    CustomerProfile,
    CustomerIdentifier,
    CustomerDevice,
    CustomerLocation,
    CustomerAttribute,
    CustomerPreference,
)
from backend.models.segmentation import (
    Segment,
    SegmentRule,
    SegmentMembership,
    RealtimeTrigger,
    SegmentHistory,
)
from backend.models.activation import (
    ActivationDestination,
    Audience,
    AudienceMember,
    ActivationExecution,
    DeliveryLog,
)
from backend.models.quality import (
    QualityRule,
    DatasetQualityScore,
    DimensionScore,
    QualityAnomaly,
)
from backend.models.catalog import (
    CatalogAsset,
    CatalogField,
    DataDictionaryEntry,
    ClassificationTag,
)
from backend.models.lineage import (
    LineageNode,
    LineageEdge,
    FieldLineageMapping,
    LineageRunTrace,
)
from backend.models.governance import (
    DataPolicy,
    MaskingRule,
    RetentionPolicy,
    AccessAuditLog,
)
from backend.models.consent import (
    CustomerConsent,
    ConsentPurposeRegistry,
    ConsentAuditRecord,
    RightToBeForgottenRequest,
)
from backend.models.analytics import (
    AnalyticsCohort,
    FunnelDefinition,
    MetricAggregate,
    CustomerLifetimeMetric,
)
from backend.models.ml import (
    FeatureDefinition,
    CustomerFeatureVector,
    MLModelRegistry,
    MLPredictionRecord,
)
from backend.models.audit import AuditEventLog, AlertIncident, SystemNotification

__all__ = [
    "User", "Role", "Permission", "ServiceAccount", "APIKey", "UserSession",
    "DataSource", "ConnectorConfig", "SourceSchema", "SourceField", "SyncSchedule",
    "CustomerEvent", "EventSchemaDefinition", "EventIngestionLog", "DeadLetterRecord",
    "Pipeline", "PipelineStep", "PipelineRun", "PipelineStepLog", "PipelineSchedule",
    "ValidationRule", "ValidationRuleSet", "ValidationRunLog",
    "TransformationPipeline", "FieldMappingRule", "DerivedFieldRule",
    "IdentityNode", "IdentityEdge", "IdentityMergeHistory", "IdentitySplitHistory", "MatchingRule", "ExplainabilityRecord",
    "CustomerProfile", "CustomerIdentifier", "CustomerDevice", "CustomerLocation", "CustomerAttribute", "CustomerPreference",
    "Segment", "SegmentRule", "SegmentMembership", "RealtimeTrigger", "SegmentHistory",
    "ActivationDestination", "Audience", "AudienceMember", "ActivationExecution", "DeliveryLog",
    "QualityRule", "DatasetQualityScore", "DimensionScore", "QualityAnomaly",
    "CatalogAsset", "CatalogField", "DataDictionaryEntry", "ClassificationTag",
    "LineageNode", "LineageEdge", "FieldLineageMapping", "LineageRunTrace",
    "DataPolicy", "MaskingRule", "RetentionPolicy", "AccessAuditLog",
    "CustomerConsent", "ConsentPurposeRegistry", "ConsentAuditRecord", "RightToBeForgottenRequest",
    "AnalyticsCohort", "FunnelDefinition", "MetricAggregate", "CustomerLifetimeMetric",
    "FeatureDefinition", "CustomerFeatureVector", "MLModelRegistry", "MLPredictionRecord",
    "AuditEventLog", "AlertIncident", "SystemNotification",
]
