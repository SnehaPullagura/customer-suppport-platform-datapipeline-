"""
Enterprise User Management, Role-Based Access Control (RBAC), Service Accounts, and API Keys Service.
"""

from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import delete, func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import AuthorizationException, EntityNotFoundException, ValidationException
from backend.common.logging import logger
from backend.common.security import generate_api_key, get_password_hash, hash_api_key
from backend.common.types import UserRole
from backend.models.auth import APIKey, Permission, Role, ServiceAccount, User


class UserService:
    """Enterprise User Management and RBAC operations."""

    @staticmethod
    async def get_user_by_id(session: AsyncSession, user_id: str) -> User:
        """Fetch user by ID with loaded roles and permissions."""
        result = await session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            raise EntityNotFoundException("User", user_id)
        return user

    @staticmethod
    async def get_user_by_email(session: AsyncSession, email: str) -> Optional[User]:
        """Fetch user by email address."""
        result = await session.execute(select(User).where(User.email == email.strip().lower()))
        return result.scalar_one_or_none()

    @staticmethod
    async def list_users(
        session: AsyncSession,
        skip: int = 0,
        limit: int = 50,
        role: Optional[str] = None,
        is_active: Optional[bool] = None,
    ) -> Tuple[List[User], int]:
        """List platform users with filtering and total count."""
        query = select(User)
        count_query = select(func.count(User.id))

        if role:
            query = query.where(User.primary_role == role)
            count_query = count_query.where(User.primary_role == role)
        if is_active is not None:
            query = query.where(User.is_active == is_active)
            count_query = count_query.where(User.is_active == is_active)

        total_result = await session.execute(count_query)
        total = total_result.scalar() or 0

        users_result = await session.execute(query.order_by(User.created_at.desc()).offset(skip).limit(limit))
        users = list(users_result.scalars().all())

        return users, total

    @staticmethod
    async def update_user(
        session: AsyncSession,
        user_id: str,
        full_name: Optional[str] = None,
        role: Optional[UserRole] = None,
        is_active: Optional[bool] = None,
        password: Optional[str] = None,
    ) -> User:
        """Update user profile, status, or password."""
        user = await UserService.get_user_by_id(session, user_id)

        if full_name is not None:
            user.full_name = full_name.strip()
        if role is not None:
            user.primary_role = role.value if isinstance(role, UserRole) else str(role)
        if is_active is not None:
            user.is_active = is_active
        if password is not None:
            if len(password) < 8:
                raise ValidationException("Password must be at least 8 characters long.")
            user.hashed_password = get_password_hash(password)

        await session.flush()
        logger.info(f"User updated: {user.email}", extra={"user_id": user.id})
        return user

    @staticmethod
    async def delete_user(session: AsyncSession, user_id: str) -> None:
        """Permanently delete a user account."""
        user = await UserService.get_user_by_id(session, user_id)
        await session.delete(user)
        await session.flush()
        logger.info(f"User deleted: {user.email}", extra={"user_id": user_id})

    # -------------------------------------------------------------------------
    # Role & Permission Management
    # -------------------------------------------------------------------------
    @staticmethod
    async def list_roles(session: AsyncSession) -> List[Role]:
        """List all platform RBAC roles."""
        result = await session.execute(select(Role).order_by(Role.name))
        return list(result.scalars().all())

    @staticmethod
    async def create_role(
        session: AsyncSession,
        name: str,
        description: Optional[str] = None,
        permission_codes: Optional[List[str]] = None,
    ) -> Role:
        """Create a new RBAC role with assigned permission codes."""
        clean_name = name.strip().upper()
        existing = await session.execute(select(Role).where(Role.name == clean_name))
        if existing.scalar_one_or_none():
            raise ValidationException(f"Role '{clean_name}' already exists.")

        role = Role(name=clean_name, description=description, is_system_role=False)

        if permission_codes:
            perm_result = await session.execute(
                select(Permission).where(Permission.code.in_(permission_codes))
            )
            role.permissions = list(perm_result.scalars().all())

        session.add(role)
        await session.flush()
        return role

    @staticmethod
    async def list_permissions(session: AsyncSession) -> List[Permission]:
        """List all system permissions."""
        result = await session.execute(select(Permission).order_by(Permission.module, Permission.code))
        return list(result.scalars().all())

    # -------------------------------------------------------------------------
    # Service Accounts & API Keys
    # -------------------------------------------------------------------------
    @staticmethod
    async def create_service_account(
        session: AsyncSession,
        name: str,
        description: Optional[str] = None,
        role: UserRole = UserRole.DATA_ENGINEER,
        created_by_user_id: Optional[str] = None,
    ) -> ServiceAccount:
        """Create a service account for background jobs or external pipelines."""
        existing = await session.execute(select(ServiceAccount).where(ServiceAccount.name == name.strip()))
        if existing.scalar_one_or_none():
            raise ValidationException(f"Service account '{name}' already exists.")

        sa = ServiceAccount(
            name=name.strip(),
            description=description,
            role=role.value if isinstance(role, UserRole) else str(role),
            is_active=True,
            created_by_user_id=created_by_user_id,
        )
        session.add(sa)
        await session.flush()
        return sa

    @staticmethod
    async def list_service_accounts(session: AsyncSession) -> List[ServiceAccount]:
        """List all service accounts."""
        result = await session.execute(select(ServiceAccount).order_by(ServiceAccount.created_at.desc()))
        return list(result.scalars().all())

    @staticmethod
    async def generate_api_key_for_entity(
        session: AsyncSession,
        name: str,
        user_id: Optional[str] = None,
        service_account_id: Optional[str] = None,
        expires_in_days: int = 365,
    ) -> Tuple[APIKey, str]:
        """Generate and securely hash an API key for a user or service account."""
        if not user_id and not service_account_id:
            raise ValidationException("API key must be associated with a user or service account.")

        raw_key = generate_api_key()
        key_prefix = raw_key[:12]
        key_hash = hash_api_key(raw_key)

        api_key = APIKey(
            name=name.strip(),
            key_prefix=key_prefix,
            key_hash=key_hash,
            user_id=user_id,
            service_account_id=service_account_id,
            is_active=True,
            expires_at=datetime.now(timezone.utc) + timedelta(days=expires_in_days),
        )
        session.add(api_key)
        await session.flush()

        logger.info(f"API key generated: {name} (prefix: {key_prefix})")
        return api_key, raw_key

    @staticmethod
    async def verify_api_key(session: AsyncSession, raw_key: str) -> Tuple[Optional[User], Optional[ServiceAccount]]:
        """Verify raw API key hash and return associated User or ServiceAccount."""
        key_hash = hash_api_key(raw_key)
        result = await session.execute(
            select(APIKey).where(
                APIKey.key_hash == key_hash,
                APIKey.is_active == True,
            )
        )
        api_key = result.scalar_one_or_none()
        if not api_key:
            return None, None

        if api_key.expires_at and api_key.expires_at < datetime.now(timezone.utc):
            return None, None

        # Update last used timestamp
        api_key.last_used_at = datetime.now(timezone.utc)

        if api_key.user_id:
            user_res = await session.execute(select(User).where(User.id == api_key.user_id, User.is_active == True))
            return user_res.scalar_one_or_none(), None
        elif api_key.service_account_id:
            sa_res = await session.execute(select(ServiceAccount).where(ServiceAccount.id == api_key.service_account_id, ServiceAccount.is_active == True))
            return None, sa_res.scalar_one_or_none()

        return None, None
