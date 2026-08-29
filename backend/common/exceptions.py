"""
CDP Enterprise Exception Hierarchy.
Provides structured, actionable domain exceptions with error codes, details, and HTTP status mappings.
"""

from typing import Any, Dict, Optional


class CDPException(Exception):
    """Base exception for all CDP platform errors."""

    def __init__(
        self,
        message: str,
        error_code: str = "CDP_INTERNAL_ERROR",
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.status_code = status_code
        self.details = details or {}

    def to_dict(self) -> Dict[str, Any]:
        """Convert exception to structured dictionary response."""
        return {
            "error": {
                "code": self.error_code,
                "message": self.message,
                "status_code": self.status_code,
                "details": self.details,
            }
        }


class EntityNotFoundException(CDPException):
    """Raised when a requested resource is not found."""

    def __init__(
        self,
        entity_name: str,
        entity_id: Any,
        details: Optional[Dict[str, Any]] = None,
    ):
        message = f"{entity_name} with ID '{entity_id}' was not found."
        merged_details = {"entity_name": entity_name, "entity_id": str(entity_id)}
        if details:
            merged_details.update(details)
        super().__init__(
            message=message,
            error_code="RESOURCE_NOT_FOUND",
            status_code=404,
            details=merged_details,
        )


class ValidationException(CDPException):
    """Raised when data validation rules fail."""

    def __init__(
        self,
        message: str,
        field_errors: Optional[Dict[str, Any]] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        merged_details = details or {}
        if field_errors:
            merged_details["field_errors"] = field_errors
        super().__init__(
            message=message,
            error_code="DATA_VALIDATION_FAILED",
            status_code=422,
            details=merged_details,
        )


class AuthenticationException(CDPException):
    """Raised when authentication fails."""

    def __init__(
        self,
        message: str = "Authentication failed or token invalid.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            error_code="AUTHENTICATION_FAILED",
            status_code=401,
            details=details,
        )


class AuthorizationException(CDPException):
    """Raised when a user or service account lacks necessary permissions."""

    def __init__(
        self,
        message: str = "Access forbidden. Insufficient permissions for this action.",
        required_permission: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        merged_details = details or {}
        if required_permission:
            merged_details["required_permission"] = required_permission
        super().__init__(
            message=message,
            error_code="PERMISSION_DENIED",
            status_code=403,
            details=merged_details,
        )


class IdentityResolutionException(CDPException):
    """Raised when identity resolution or graph operations encounter an error."""

    def __init__(
        self,
        message: str,
        rule_name: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        merged_details = details or {}
        if rule_name:
            merged_details["rule_name"] = rule_name
        super().__init__(
            message=message,
            error_code="IDENTITY_RESOLUTION_ERROR",
            status_code=400,
            details=merged_details,
        )


class PipelineExecutionException(CDPException):
    """Raised when a pipeline DAG execution fails."""

    def __init__(
        self,
        pipeline_id: str,
        step_name: str,
        reason: str,
        details: Optional[Dict[str, Any]] = None,
    ):
        message = f"Pipeline '{pipeline_id}' failed at step '{step_name}': {reason}"
        merged_details = {
            "pipeline_id": pipeline_id,
            "step_name": step_name,
            "reason": reason,
        }
        if details:
            merged_details.update(details)
        super().__init__(
            message=message,
            error_code="PIPELINE_EXECUTION_FAILED",
            status_code=500,
            details=merged_details,
        )


class ConnectorException(CDPException):
    """Raised when an external data source connector fails."""

    def __init__(
        self,
        connector_type: str,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ):
        merged_details = {"connector_type": connector_type}
        if details:
            merged_details.update(details)
        super().__init__(
            message=f"Connector [{connector_type}] error: {message}",
            error_code="CONNECTOR_ERROR",
            status_code=502,
            details=merged_details,
        )


class TransformationException(CDPException):
    """Raised when data transformation or mapping fails."""

    def __init__(
        self,
        transformation_id: str,
        message: str,
        record_sample: Optional[Dict[str, Any]] = None,
    ):
        details = {"transformation_id": transformation_id}
        if record_sample:
            details["record_sample"] = record_sample
        super().__init__(
            message=f"Transformation '{transformation_id}' failed: {message}",
            error_code="TRANSFORMATION_ERROR",
            status_code=400,
            details=details,
        )


class RateLimitExceededException(CDPException):
    """Raised when a client exceeds configured rate limits."""

    def __init__(
        self,
        limit: int,
        window_seconds: int = 60,
        retry_after_seconds: int = 60,
    ):
        details = {
            "limit": limit,
            "window_seconds": window_seconds,
            "retry_after_seconds": retry_after_seconds,
        }
        super().__init__(
            message=f"Rate limit of {limit} requests per {window_seconds}s exceeded.",
            error_code="RATE_LIMIT_EXCEEDED",
            status_code=429,
            details=details,
        )


class ConsentViolationException(CDPException):
    """Raised when an action violates customer consent policies."""

    def __init__(
        self,
        customer_id: str,
        purpose: str,
        message: str = "Action violates customer consent preferences.",
    ):
        details = {"customer_id": customer_id, "purpose": purpose}
        super().__init__(
            message=f"Consent violation for customer '{customer_id}' on purpose '{purpose}': {message}",
            error_code="CONSENT_VIOLATION",
            status_code=403,
            details=details,
        )
