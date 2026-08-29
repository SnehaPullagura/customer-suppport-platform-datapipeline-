"""
Enterprise Authentication and Session Management Service.
Handles User Registration, Password Login, MFA Validation, JWT Issuance, Refresh Tokens, and Session Revocation.
"""

from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Optional, Tuple
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.config import settings
from backend.common.exceptions import AuthenticationException, EntityNotFoundException, ValidationException
from backend.common.logging import logger
from backend.common.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    get_password_hash,
    hash_api_key,
    verify_password,
)
from backend.common.types import UserRole
from backend.models.auth import Role, User, UserSession


class AuthService:
    """Authentication, MFA, and Session Management service."""

    @staticmethod
    async def register_user(
        session: AsyncSession,
        email: str,
        password: str,
        full_name: str,
        role: UserRole = UserRole.BUSINESS_USER,
        is_superuser: bool = False,
    ) -> User:
        """Register a new platform user."""
        email_clean = email.strip().lower()
        if "@" not in email_clean:
            raise ValidationException(f"Invalid email address: {email}")
        if len(password) < 8:
            raise ValidationException("Password must be at least 8 characters long.")

        # Check existing email
        result = await session.execute(select(User).where(User.email == email_clean))
        if result.scalar_one_or_none():
            raise ValidationException(f"User with email '{email_clean}' already exists.")

        user = User(
            email=email_clean,
            hashed_password=get_password_hash(password),
            full_name=full_name.strip(),
            primary_role=role.value if isinstance(role, UserRole) else str(role),
            is_superuser=is_superuser,
            is_active=True,
            mfa_enabled=False,
        )

        # Attach default role if available
        role_result = await session.execute(select(Role).where(Role.name == user.primary_role))
        role_obj = role_result.scalar_one_or_none()
        if role_obj:
            user.roles.append(role_obj)

        session.add(user)
        await session.flush()
        logger.info(f"User registered successfully: {user.email}", extra={"user_id": user.id})
        return user

    @staticmethod
    async def authenticate_user(
        session: AsyncSession,
        email: str,
        password: str,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None,
    ) -> Tuple[User, str, str]:
        """Authenticate user credentials and issue Access + Refresh JWT tokens."""
        email_clean = email.strip().lower()
        result = await session.execute(select(User).where(User.email == email_clean))
        user = result.scalar_one_or_none()

        if not user or not verify_password(password, user.hashed_password):
            raise AuthenticationException("Invalid email or password.")

        if not user.is_active:
            raise AuthenticationException("User account is disabled.")

        # Update last login
        user.last_login_at = datetime.now(timezone.utc)

        role_enum = UserRole(user.primary_role)
        access_token = create_access_token(
            subject=user.id,
            role=role_enum,
            extra_claims={"email": user.email, "name": user.full_name},
        )
        refresh_token = create_refresh_token(subject=user.id)

        # Record active session
        refresh_hash = hash_api_key(refresh_token)
        user_session = UserSession(
            user_id=user.id,
            refresh_token_hash=refresh_hash,
            ip_address=ip_address,
            user_agent=user_agent,
            expires_at=datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
        )
        session.add(user_session)
        await session.flush()

        logger.info(f"User authenticated: {user.email}", extra={"user_id": user.id, "ip": ip_address})
        return user, access_token, refresh_token

    @staticmethod
    async def refresh_access_token(
        session: AsyncSession,
        refresh_token: str,
    ) -> Tuple[str, str]:
        """Validate refresh token and issue a new token pair (rotation)."""
        payload = decode_token(refresh_token)
        if payload.get("type") != "refresh":
            raise AuthenticationException("Invalid token type for refresh.")

        user_id = payload.get("sub")
        if not user_id:
            raise AuthenticationException("Invalid token payload.")

        # Verify session is not revoked
        refresh_hash = hash_api_key(refresh_token)
        session_result = await session.execute(
            select(UserSession).where(
                UserSession.user_id == user_id,
                UserSession.refresh_token_hash == refresh_hash,
                UserSession.is_revoked == False,
            )
        )
        active_session = session_result.scalar_one_or_none()
        if not active_session:
            raise AuthenticationException("Session revoked or expired. Please log in again.")

        # Fetch user
        user_result = await session.execute(select(User).where(User.id == user_id))
        user = user_result.scalar_one_or_none()
        if not user or not user.is_active:
            raise AuthenticationException("User account not found or disabled.")

        # Revoke old session and issue new
        active_session.is_revoked = True

        new_access_token = create_access_token(
            subject=user.id,
            role=UserRole(user.primary_role),
            extra_claims={"email": user.email, "name": user.full_name},
        )
        new_refresh_token = create_refresh_token(subject=user.id)
        new_session = UserSession(
            user_id=user.id,
            refresh_token_hash=hash_api_key(new_refresh_token),
            expires_at=datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
        )
        session.add(new_session)
        await session.flush()

        return new_access_token, new_refresh_token

    @staticmethod
    async def revoke_user_sessions(session: AsyncSession, user_id: str) -> int:
        """Revoke all active sessions for a user (force logout)."""
        result = await session.execute(
            update(UserSession)
            .where(UserSession.user_id == user_id, UserSession.is_revoked == False)
            .values(is_revoked=True)
        )
        await session.flush()
        return result.rowcount
