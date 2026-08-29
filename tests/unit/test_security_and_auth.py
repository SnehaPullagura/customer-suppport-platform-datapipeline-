"""
Unit Tests for Security, Password Hashing, JWT Tokens, and RBAC Permissions.
"""

import pytest
from backend.common.exceptions import AuthenticationException
from backend.common.security import (
    check_permission,
    create_access_token,
    create_refresh_token,
    decode_token,
    generate_api_key,
    get_password_hash,
    hash_api_key,
    verify_password,
)
from backend.common.types import UserRole


def test_password_hashing_and_verification():
    """Verify bcrypt hash generation and correct verification."""
    password = "SuperSecretPassword123!"
    hashed = get_password_hash(password)

    assert hashed != password
    assert verify_password(password, hashed) is True
    assert verify_password("WrongPassword", hashed) is False


def test_jwt_access_and_refresh_token_lifecycle():
    """Verify JWT access and refresh token encoding, claim extraction, and expiration."""
    user_id = "user_abc123"
    role = UserRole.PLATFORM_ADMIN

    access_token = create_access_token(subject=user_id, role=role, extra_claims={"email": "admin@cdp.io"})
    assert isinstance(access_token, str)

    payload = decode_token(access_token)
    assert payload["sub"] == user_id
    assert payload["role"] == UserRole.PLATFORM_ADMIN.value
    assert payload["email"] == "admin@cdp.io"
    assert payload["type"] == "access"

    refresh_token = create_refresh_token(subject=user_id)
    r_payload = decode_token(refresh_token)
    assert r_payload["sub"] == user_id
    assert r_payload["type"] == "refresh"


def test_rbac_permission_matrix():
    """Verify role permission access checks."""
    assert check_permission(UserRole.PLATFORM_ADMIN, "users:delete") is True
    assert check_permission(UserRole.PLATFORM_ADMIN, "sources:write") is True

    # Data Analyst should have read permissions but not users:delete
    assert check_permission(UserRole.DATA_ANALYST, "profiles:read") is True
    assert check_permission(UserRole.DATA_ANALYST, "users:delete") is False

    # Marketing User permissions
    assert check_permission(UserRole.MARKETING_USER, "activation:trigger") is True
    assert check_permission(UserRole.MARKETING_USER, "sources:write") is False


def test_api_key_generation_and_hashing():
    """Verify API key randomness, prefixes, and SHA-256 hash validation."""
    key1 = generate_api_key(prefix="cdp_live_")
    key2 = generate_api_key(prefix="cdp_live_")

    assert key1.startswith("cdp_live_")
    assert key1 != key2

    hash1 = hash_api_key(key1)
    hash2 = hash_api_key(key1)
    assert hash1 == hash2
    assert hash1 != hash_api_key(key2)


def test_middleware_security_headers_and_correlation():
    """Verify security header helper injection and regex safety."""
    from backend.gateway.middleware import _inject_security_headers, SAFE_CORRELATION_ID_REGEX

    headers = {}
    _inject_security_headers(headers, "corr-12345", 42)

    assert headers["X-Correlation-ID"] == "corr-12345"
    assert headers["X-Request-ID"] == "corr-12345"
    assert headers["X-Response-Time"] == "42ms"
    assert headers["X-Content-Type-Options"] == "nosniff"
    assert headers["X-Frame-Options"] == "DENY"
    assert headers["Referrer-Policy"] == "strict-origin-when-cross-origin"
    assert "camera=()" in headers["Permissions-Policy"]

    # Regex safety check
    assert SAFE_CORRELATION_ID_REGEX.match("valid-corr_id-123") is not None
    assert SAFE_CORRELATION_ID_REGEX.match("invalid\r\nCRLF-injection") is None
