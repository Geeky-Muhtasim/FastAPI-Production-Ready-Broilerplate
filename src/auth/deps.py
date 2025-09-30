
from typing import Optional
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from core.config import settings
from core.exceptions.errors import UnauthorizedError, ForbiddenError
from auth.permissions import Permission, Role, has_permission

ALGORITHM = "HS256"
reauth = HTTPBearer(auto_error=False)

def get_current_subject(credentials: Optional[HTTPAuthorizationCredentials] = Depends(reauth)) -> str:
    """Get current user subject from JWT token."""
    if credentials is None:
        raise UnauthorizedError("Authentication required")
    
    token = credentials.credentials
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        sub = payload.get("sub")
        if sub is None:
            raise UnauthorizedError("Invalid token")
        return sub
    except JWTError:
        raise UnauthorizedError("Invalid token")

def get_current_user_id(credentials: Optional[HTTPAuthorizationCredentials] = Depends(reauth)) -> int:
    """Get current user ID from JWT token."""
    subject = get_current_subject(credentials)
    try:
        return int(subject)
    except ValueError:
        raise UnauthorizedError("Invalid user ID in token")

def get_current_user_role(credentials: Optional[HTTPAuthorizationCredentials] = Depends(reauth)) -> Role:
    """Get current user role from JWT token."""
    if credentials is None:
        raise UnauthorizedError("Authentication required")
    
    token = credentials.credentials
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        role = payload.get("role", Role.USER)
        return Role(role)
    except (JWTError, ValueError):
        raise UnauthorizedError("Invalid token")

def require_permission(permission: Permission):
    """Dependency factory for permission-based authorization."""
    def permission_dependency(
        user_role: Role = Depends(get_current_user_role)
    ) -> None:
        if not has_permission(user_role, permission):
            raise ForbiddenError(f"Permission '{permission}' required")
    
    return permission_dependency

def require_role(required_role: Role):
    """Dependency factory for role-based authorization."""
    def role_dependency(
        user_role: Role = Depends(get_current_user_role)
    ) -> None:
        role_hierarchy = {
            Role.USER: 1,
            Role.ADMIN: 2,
            Role.SUPER_ADMIN: 3,
        }
        
        user_level = role_hierarchy.get(user_role, 0)
        required_level = role_hierarchy.get(required_role, 0)
        
        if user_level < required_level:
            raise ForbiddenError(f"Role '{required_role}' required")
    
    return role_dependency
