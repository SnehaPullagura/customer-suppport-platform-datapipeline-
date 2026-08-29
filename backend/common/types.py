"""
Core Enterprise CDP Enumerations and Data Types.
"""

from enum import Enum, auto


class UserRole(str, Enum):
    """RBAC User Roles defined for the Customer Data Platform."""
    PLATFORM_ADMIN = "PLATFORM_ADMIN"
    DATA_ENGINEER = "DATA_ENGINEER"
    DATA_ANALYST = "DATA_ANALYST"
    DATA_SCIENTIST = "DATA_SCIENTIST"
    MARKETING_USER = "MARKETING_USER"
    BUSINESS_USER = "BUSINESS_USER"
    READ_ONLY_USER = "READ_ONLY_USER"


class SourceType(str, Enum):
    """Supported Data Ingestion Source Types."""
    REST_API = "REST_API"
    POSTGRESQL = "POSTGRESQL"
    MYSQL = "MYSQL"
    CSV = "CSV"
    JSON = "JSON"
    WEBHOOK = "WEBHOOK"
    KAFKA = "KAFKA"
    OBJECT_STORAGE = "OBJECT_STORAGE"
    SDK = "SDK"
    DATA_WAREHOUSE = "DATA_WAREHOUSE"


class SyncFrequency(str, Enum):
    """Data Source Synchronization Schedule Frequencies."""
    REALTIME = "REALTIME"
    HOURLY = "HOURLY"
    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    MONTHLY = "MONTHLY"
    MANUAL = "MANUAL"
    CRON = "CRON"


class SourceHealthStatus(str, Enum):
    """Health Status for Registered Data Sources."""
    HEALTHY = "HEALTHY"
    DEGRADED = "DEGRADED"
    UNHEALTHY = "UNHEALTHY"
    UNKNOWN = "UNKNOWN"
    CONNECTING = "CONNECTING"


class EventType(str, Enum):
    """Canonical Customer Behavior and Lifecycle Event Types."""
    PAGE_VIEW = "page_view"
    PRODUCT_VIEW = "product_view"
    SEARCH = "search"
    ADD_TO_CART = "add_to_cart"
    REMOVE_FROM_CART = "remove_from_cart"
    CHECKOUT_STARTED = "checkout_started"
    PURCHASE = "purchase"
    PAYMENT_COMPLETED = "payment_completed"
    REFUND_CREATED = "refund_created"
    LOGIN = "login"
    LOGOUT = "logout"
    EMAIL_OPEN = "email_open"
    EMAIL_CLICK = "email_click"
    CAMPAIGN_CLICK = "campaign_click"
    SUPPORT_CONTACT = "support_contact"
    CUSTOM = "custom"


class IngestionMode(str, Enum):
    """Ingestion Processing Modes."""
    BATCH = "BATCH"
    STREAMING = "STREAMING"
    HYBRID = "HYBRID"


class IngestionJobStatus(str, Enum):
    """Status of Ingestion Job."""
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    RETRYING = "RETRYING"


class PipelineStatus(str, Enum):
    """Pipeline Lifecycle Status."""
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    DRAFT = "DRAFT"
    ARCHIVED = "ARCHIVED"
    ERROR = "ERROR"


class PipelineRunStatus(str, Enum):
    """Execution Status of a Pipeline Run."""
    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    RETRYING = "RETRYING"
    PARTIALLY_SUCCESSFUL = "PARTIALLY_SUCCESSFUL"


class ValidationSeverity(str, Enum):
    """Severity Level for Data Validation Failures."""
    ERROR = "ERROR"
    WARNING = "WARNING"
    INFO = "INFO"


class ValidationRuleType(str, Enum):
    """Types of Validation Rules."""
    SCHEMA = "SCHEMA"
    REQUIRED_FIELD = "REQUIRED_FIELD"
    DATA_TYPE = "DATA_TYPE"
    FORMAT = "FORMAT"
    RANGE = "RANGE"
    NULL = "NULL"
    DUPLICATE = "DUPLICATE"
    REFERENCE = "REFERENCE"
    BUSINESS_RULE = "BUSINESS_RULE"
    CUSTOM_EXPRESSION = "CUSTOM_EXPRESSION"


class TransformationType(str, Enum):
    """Types of Data Transformations."""
    FIELD_MAPPING = "FIELD_MAPPING"
    NORMALIZATION = "NORMALIZATION"
    STANDARDIZATION = "STANDARDIZATION"
    TYPE_CONVERSION = "TYPE_CONVERSION"
    DERIVED_FIELD = "DERIVED_FIELD"
    CONDITIONAL = "CONDITIONAL"
    AGGREGATION = "AGGREGATION"
    CUSTOM_DSL = "CUSTOM_DSL"


class IdentityType(str, Enum):
    """Identifier Types for Identity Resolution."""
    EMAIL = "EMAIL"
    PHONE = "PHONE"
    EXTERNAL_ID = "EXTERNAL_ID"
    DEVICE_ID = "DEVICE_ID"
    ACCOUNT_ID = "ACCOUNT_ID"
    COOKIE_ID = "COOKIE_ID"
    IP_ADDRESS = "IP_ADDRESS"
    NATIONAL_ID = "NATIONAL_ID"
    LOYALTY_ID = "LOYALTY_ID"


class MatchStrategy(str, Enum):
    """Identity Resolution Matching Strategies."""
    DETERMINISTIC_EXACT = "DETERMINISTIC_EXACT"
    PROBABILISTIC = "PROBABILISTIC"
    LEVENSHTEIN = "LEVENSHTEIN"
    JARO_WINKLER = "JARO_WINKLER"
    SOUNDEX = "SOUNDEX"
    GRAPH_CONNECTED_COMPONENT = "GRAPH_CONNECTED_COMPONENT"
    HYBRID = "HYBRID"


class RelationshipStatus(str, Enum):
    """Status of Identity Graph Relationships."""
    ACTIVE = "ACTIVE"
    TENTATIVE = "TENTATIVE"
    DISPUTED = "DISPUTED"
    MERGED = "MERGED"
    SPLIT = "SPLIT"
    REVOKED = "REVOKED"


class SegmentType(str, Enum):
    """Customer Segment Types."""
    STATIC = "STATIC"
    DYNAMIC = "DYNAMIC"
    REALTIME = "REALTIME"
    PREDICTIVE = "PREDICTIVE"


class SegmentOperator(str, Enum):
    """Rule Operators for Dynamic Segmentation."""
    EQUALS = "EQUALS"
    NOT_EQUALS = "NOT_EQUALS"
    GREATER_THAN = "GREATER_THAN"
    GREATER_THAN_OR_EQUAL = "GREATER_THAN_OR_EQUAL"
    LESS_THAN = "LESS_THAN"
    LESS_THAN_OR_EQUAL = "LESS_THAN_OR_EQUAL"
    CONTAINS = "CONTAINS"
    NOT_CONTAINS = "NOT_CONTAINS"
    STARTS_WITH = "STARTS_WITH"
    ENDS_WITH = "ENDS_WITH"
    IN = "IN"
    NOT_IN = "NOT_IN"
    IS_NULL = "IS_NULL"
    IS_NOT_NULL = "IS_NOT_NULL"
    MATCHES_REGEX = "MATCHES_REGEX"
    WITHIN_PAST_DAYS = "WITHIN_PAST_DAYS"
    BETWEEN = "BETWEEN"


class QualityDimension(str, Enum):
    """Dimensions of Data Quality Assessment."""
    COMPLETENESS = "COMPLETENESS"
    ACCURACY = "ACCURACY"
    VALIDITY = "VALIDITY"
    CONSISTENCY = "CONSISTENCY"
    UNIQUENESS = "UNIQUENESS"
    FRESHNESS = "FRESHNESS"


class DataClassification(str, Enum):
    """Enterprise Data Governance Classifications."""
    PUBLIC = "PUBLIC"
    INTERNAL = "INTERNAL"
    CONFIDENTIAL = "CONFIDENTIAL"
    RESTRICTED = "RESTRICTED"


class ConsentPurpose(str, Enum):
    """Auditable Consent Purposes."""
    EMAIL_MARKETING = "EMAIL_MARKETING"
    SMS_MARKETING = "SMS_MARKETING"
    PUSH_MARKETING = "PUSH_MARKETING"
    PERSONALIZATION = "PERSONALIZATION"
    DATA_PROCESSING = "DATA_PROCESSING"
    ANALYTICS = "ANALYTICS"
    THIRD_PARTY_SHARING = "THIRD_PARTY_SHARING"


class ConsentStatus(str, Enum):
    """Customer Consent Status."""
    OPTED_IN = "OPTED_IN"
    OPTED_OUT = "OPTED_OUT"
    PENDING = "PENDING"
    REVOKED = "REVOKED"


class ActivationDestinationType(str, Enum):
    """Downstream Activation Destinations."""
    WEBHOOK = "WEBHOOK"
    REST_API = "REST_API"
    CRM = "CRM"
    MARKETING_PLATFORM = "MARKETING_PLATFORM"
    EMAIL_SERVICE = "EMAIL_SERVICE"
    PUSH_SERVICE = "PUSH_SERVICE"
    SFTP = "SFTP"
    S3_EXPORT = "S3_EXPORT"
    KAFKA_TOPIC = "KAFKA_TOPIC"


class AuditAction(str, Enum):
    """Standard System Audit Actions."""
    SOURCE_CREATED = "SOURCE_CREATED"
    SOURCE_UPDATED = "SOURCE_UPDATED"
    SOURCE_DELETED = "SOURCE_DELETED"
    CONNECTOR_CREATED = "CONNECTOR_CREATED"
    CONNECTOR_UPDATED = "CONNECTOR_UPDATED"
    PIPELINE_CREATED = "PIPELINE_CREATED"
    PIPELINE_UPDATED = "PIPELINE_UPDATED"
    PIPELINE_EXECUTED = "PIPELINE_EXECUTED"
    PROFILE_CREATED = "PROFILE_CREATED"
    PROFILE_UPDATED = "PROFILE_UPDATED"
    PROFILE_DELETED = "PROFILE_DELETED"
    IDENTITY_MERGED = "IDENTITY_MERGED"
    IDENTITY_SPLIT = "IDENTITY_SPLIT"
    SEGMENT_CREATED = "SEGMENT_CREATED"
    SEGMENT_UPDATED = "SEGMENT_UPDATED"
    AUDIENCE_EXPORTED = "AUDIENCE_EXPORTED"
    ACTIVATION_TRIGGERED = "ACTIVATION_TRIGGERED"
    CONSENT_CHANGED = "CONSENT_CHANGED"
    POLICY_UPDATED = "POLICY_UPDATED"
    USER_LOGGED_IN = "USER_LOGGED_IN"
    USER_LOGGED_OUT = "USER_LOGGED_OUT"
    PERMISSION_CHANGED = "PERMISSION_CHANGED"
