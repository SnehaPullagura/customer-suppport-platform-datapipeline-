"""
FastAPI Dependency Injection Providers for Authentication, RBAC, Database Sessions, and Client Context.
"""

from typing import AsyncGenerator, Callable, Optional
from fastapi import Depends, Header, HTTPException, Request, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.database import get_db_session, get_session
from backend.common.exceptions import AuthenticationException, AuthorizationException
from backend.common.security import check_permission, decode_token
from backend.common.types import UserRole
from backend.models.auth import ServiceAccount, User
from backend.services.users.user_service import UserService

security_bearer = HTTPBearer(auto_error=False)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Provide transactional database session to route handler."""
    session = get_session()
    try:
        yield session
        await session.commit()
    except Exception:
        await session.rollback()
        raise
    finally:
        await session.close()


async def get_current_user(
    auth_creds: Optional[HTTPAuthorizationCredentials] = Security(security_bearer),
    x_api_key: Optional[str] = Header(None, alias="X-API-Key"),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Extract and authenticate current User or Service Account from Bearer JWT or X-API-Key."""
    # 1. Check API Key
    if x_api_key:
        user, sa = await UserService.verify_api_key(db, x_api_key)
        if user:
            return user
        if sa:
            # Wrap service account as user model interface
            return User(
                id=sa.id,
                email=f"{sa.name}@serviceaccount.cdp",
                full_name=sa.name,
                primary_role=sa.role,
                is_active=sa.is_active,
                is_superuser=(sa.role == UserRole.PLATFORM_ADMIN.value),
            )
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired API key.",
        )

    # 2. Check Bearer Token
    if not auth_creds or not auth_creds.credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing Authorization token or API Key.",
        )

    try:
        payload = decode_token(auth_creds.credentials)
        if payload.get("type") != "access":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type.",
            )
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token subject.",
            )

        user = await UserService.get_user_by_id(db, user_id)
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is deactivated.",
            )
        return user
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Authentication failed: {str(e)}",
        )


def require_roles(*allowed_roles: UserRole) -> Callable:
    """Dependency factory restricting route access to specified UserRoles."""
    allowed_values = {r.value if isinstance(r, UserRole) else str(r) for r in allowed_roles}

    async def role_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.is_superuser:
            return current_user
        if current_user.primary_role not in allowed_values:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access forbidden. Requires one of roles: {list(allowed_values)}",
            )
        return current_user

    return role_checker


def require_perm(permission_code: str) -> Callable:
    """Dependency factory restricting route access to callers with specific permission."""
    async def permission_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.is_superuser:
            return current_user
        role_enum = UserRole(current_user.primary_role)
        if not check_permission(role_enum, permission_code):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access forbidden. Missing permission: '{permission_code}'",
            )
        return current_user

    return permission_checker
