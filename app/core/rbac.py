
from fastapi import Depends, HTTPException, status

from app.models.user import User
from app.core.dependencies import get_current_user
from app.core.permissions import (
    Permission,
    ROLE_PERMISSIONS
)


# Check whether the logged-in user has required permission
def require_permission(required_permission: Permission):

    def permission_checker(
        current_user: User = Depends(get_current_user)
    ):

        # Check whether user has an assigned role
        if not current_user.role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User has no assigned role"
            )

        # Get user's role name
        role_name = current_user.role.name.lower()

        # Get permissions assigned to that role
        allowed_permissions = ROLE_PERMISSIONS.get(
            role_name, []
        )

        # Check required permission
        if required_permission not in allowed_permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied"
            )

        # Return authenticated and authorized user
        return current_user

    return permission_checker
