
from fastapi import HTTPException, status

from app.models.user import User


# Check whether a user can access a department
def check_department_access(
    current_user: User,
    target_department_id: int
):

    # Admin can access all departments
    if (
        current_user.role
        and current_user.role.name.lower() == "admin"
    ):
        return True

    # Check whether user has an assigned department
    if current_user.department_id is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User is not assigned to any department"
        )

    # Check department ownership
    if current_user.department_id != target_department_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Different department"
        )

    return True
