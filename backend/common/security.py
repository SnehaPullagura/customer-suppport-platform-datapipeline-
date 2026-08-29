"""
Enterprise Security, Authentication, Token Management, and RBAC Module.
Provides bcrypt password hashing, JWT signing/verification, API key hashing, and RBAC permission checks.
"""

import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Set

import bcrypt
from jose import JWTError, jwt

from backend.common.config import settings
from backend.common.exceptions import AuthenticationException, AuthorizationException
from backend.common.types import UserRole

# RBAC Permissions Mapping: Defines granular permissions granted to each platform role
ROLE_PERMISSIONS: Dict[UserRole, Set[str]] = {
    UserRole.PLATFORM_ADMIN: {
        "users:read", "users:write", "users:delete", "roles:manage",
        "sources:read", "sources:write", "sources:delete",
        "connectors:read", "connectors:write", "connectors:delete",
        "pipelines:read", "pipelines:write", "pipelines:execute", "pipelines:delete",
        "events:read", "events:write",
        "profiles:read", "profiles:write", "profiles:delete",
        "identities:read", "identities:write", "identities:merge", "identities:split",
        "segments:read", "segments:write", "segments:delete",
        "audiences:read", "audiences:write", "audiences:export",
        "activation:read", "activation:write", "activation:trigger",
        "quality:read", "quality:write", "quality:execute",
        "catalog:read", "catalog:write",
        "lineage:read",
        "governance:read", "governance:write", "policies:manage",
        "consent:read", "consent:write", "consent:delete",
        "analytics:read",
        "ml:read", "ml:write", "ml:train", "ml:predict",
        "admin:settings", "audit:read",
    },
    UserRole.DATA_ENGINEER: {
        "sources:read", "sources:write",
        "connectors:read", "connectors:write",
        "pipelines:read", "pipelines:write", "pipelines:execute",
        "events:read", "events:write",
        "profiles:read", "profiles:write",
        "identities:read", "identities:write", "identities:merge", "identities:split",
        "quality:read", "quality:write", "quality:execute",
        "catalog:read", "catalog:write",
        "lineage:read",
        "governance:read",
        "analytics:read",
        "audit:read",
    },
    UserRole.DATA_ANALYST: {
        "sources:read",
        "pipelines:read",
        "events:read",
        "profiles:read",
        "identities:read",
        "segments:read", "segments:write",
        "audiences:read", "audiences:write",
        "quality:read",
        "catalog:read",
        "lineage:read",
        "analytics:read",
    },
    UserRole.DATA_SCIENTIST: {
        "sources:read",
        "events:read",
        "profiles:read",
        "identities:read",
        "segments:read",
        "audiences:read",
        "catalog:read",
        "analytics:read",
        "ml:read", "ml:write", "ml:train", "ml:predict",
    },
    UserRole.MARKETING_USER: {
        "profiles:read",
        "segments:read", "segments:write",
        "audiences:read", "audiences:write", "audiences:export",
        "activation:read", "activation:write", "activation:trigger",
        "analytics:read",
        "consent:read",
    },
    UserRole.BUSINESS_USER: {
        "profiles:read",
        "segments:read",
        "audiences:read",
        "analytics:read",
    },
    UserRole.READ_ONLY_USER: {
        "sources:read",
        "pipelines:read",
        "profiles:read",
        "segments:read",
        "audiences:read",
        "quality:read",
        "catalog:read",
        "analytics:read",
    },
}


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against its bcrypt hash."""
    try:
        pw_bytes = plain_password.encode("utf-8")[:72]
        hash_bytes = hashed_password.encode("utf-8")
        return bcrypt.checkpw(pw_bytes, hash_bytes)
    except Exception:
        return False


def get_password_hash(password: str) -> str:
    """Generate bcrypt hash for a password."""
    pw_bytes = password.encode("utf-8")[:72]
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pw_bytes, salt).decode("utf-8")


def create_access_token(
    subject: str,
    role: UserRole,
    expires_delta: Optional[timedelta] = None,
    extra_claims: Optional[Dict[str, Any]] = None,
) -> str:
    """Create a signed JWT access token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )

    to_encode: Dict[str, Any] = {
        "sub": subject,
        "role": role.value if isinstance(role, UserRole) else str(role),
        "exp": expire,
        "iat": datetime.now(timezone.utc),
        "type": "access",
    }
    if extra_claims:
        to_encode.update(extra_claims)

    encoded_jwt = jwt.encode(
        to_encode, settings.APP_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
    )
    return encoded_jwt


def create_refresh_token(
    subject: str,
    expires_delta: Optional[timedelta] = None,
) -> str:
    """Create a signed JWT refresh token."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        )

    to_encode: Dict[str, Any] = {
        "sub": subject,
        "exp": expire,
        "iat": datetime.now(timezone.utc),
        "type": "refresh",
    }
    encoded_jwt = jwt.encode(
        to_encode, settings.APP_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
    )
    return encoded_jwt


def decode_token(token: str) -> Dict[str, Any]:
    """Decode and validate a JWT token payload."""
    try:
        payload = jwt.decode(
            token, settings.APP_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
        )
        return payload
    except JWTError as e:
        raise AuthenticationException(
            message="Invalid or expired token.",
            details={"error": str(e)},
        )


def generate_api_key(prefix: str = "cdp_live_") -> str:
    """Generate a high-entropy random API key."""
    random_hex = secrets.token_hex(24)
    return f"{prefix}{random_hex}"


def hash_api_key(api_key: str) -> str:
    """Compute SHA-256 hash for secure storage of API keys."""
    return hashlib.sha256(api_key.encode("utf-8")).hexdigest()


def check_permission(user_role: UserRole, required_permission: str) -> bool:
    """Check whether a user role has the required permission."""
    role_enum = UserRole(user_role) if isinstance(user_role, str) else user_role
    permissions = ROLE_PERMISSIONS.get(role_enum, set())
    return required_permission in permissions


def require_permission(user_role: UserRole, required_permission: str) -> None:
    """Raise AuthorizationException if role lacks the required permission."""
    if not check_permission(user_role, required_permission):
        raise AuthorizationException(
            message=f"Role '{user_role.value if isinstance(user_role, UserRole) else user_role}' does not possess required permission '{required_permission}'.",
            required_permission=required_permission,
        )
