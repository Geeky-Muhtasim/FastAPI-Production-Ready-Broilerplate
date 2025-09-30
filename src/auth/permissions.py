from typing import Optional, List
from enum import Enum
from dataclasses import dataclass

class Permission(str, Enum):
    """Application permissions."""
    # User permissions
    USER_READ = "user:read"
    USER_WRITE = "user:write"
    USER_DELETE = "user:delete"
    
    # Todo permissions
    TODO_READ = "todo:read"
    TODO_WRITE = "todo:write"
    TODO_DELETE = "todo:delete"
    
    # Admin permissions
    ADMIN_READ = "admin:read"
    ADMIN_WRITE = "admin:write"
    ADMIN_DELETE = "admin:delete"

class Role(str, Enum):
    """User roles."""
    USER = "user"
    ADMIN = "admin"
    SUPER_ADMIN = "super_admin"

@dataclass(slots=True)
class RolePermission:
    """Role permission mapping."""
    role: Role
    permissions: List[Permission]

# Role permission mappings
ROLE_PERMISSIONS = {
    Role.USER: [
        Permission.USER_READ,
        Permission.TODO_READ,
        Permission.TODO_WRITE,
    ],
    Role.ADMIN: [
        Permission.USER_READ,
        Permission.USER_WRITE,
        Permission.TODO_READ,
        Permission.TODO_WRITE,
        Permission.TODO_DELETE,
        Permission.ADMIN_READ,
    ],
    Role.SUPER_ADMIN: [
        Permission.USER_READ,
        Permission.USER_WRITE,
        Permission.USER_DELETE,
        Permission.TODO_READ,
        Permission.TODO_WRITE,
        Permission.TODO_DELETE,
        Permission.ADMIN_READ,
        Permission.ADMIN_WRITE,
        Permission.ADMIN_DELETE,
    ],
}

def get_permissions_for_role(role: Role) -> List[Permission]:
    """Get permissions for a given role."""
    return ROLE_PERMISSIONS.get(role, [])

def has_permission(user_role: Role, required_permission: Permission) -> bool:
    """Check if user role has required permission."""
    user_permissions = get_permissions_for_role(user_role)
    return required_permission in user_permissions
