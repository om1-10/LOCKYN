
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import Department
from app.models.user import User

from app.schemas.department import (
    DepartmentCreate,
    DepartmentResponse
)

from app.core.rbac import require_permission
from app.core.permissions import Permission


router = APIRouter()


# HOME
@router.get("/")
def home():
    return {"message": "RBACRAG is here"}


# HEALTH CHECK
@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "Enterprise RAG System"
    }


# DATABASE HEALTH CHECK
@router.get("/health/db")
def database_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }


# GET DEPARTMENTS
# Admin can view all departments.
# Other authenticated users can view only their own department.
@router.get(
    "/departments",
    response_model=list[DepartmentResponse]
)
def get_departments(
    current_user: User = Depends(
        require_permission(Permission.USER_READ)
    ),
    db: Session = Depends(get_db)
):
    if (
        current_user.role
        and current_user.role.name.lower() == "admin"
    ):
        departments = db.query(Department).all()

    else:
        if current_user.department_id is None:
            return []

        departments = db.query(Department).filter(
            Department.id == current_user.department_id
        ).all()

    return departments


# CREATE DEPARTMENT
# Only users with department:manage permission can create departments.
@router.post(
    "/departments",
    response_model=DepartmentResponse
)
def create_department(
    request: DepartmentCreate,
    current_user: User = Depends(
        require_permission(Permission.DEPARTMENT_MANAGE)
    ),
    db: Session = Depends(get_db)
):
    department = Department(
        name=request.name,
        description=request.description
    )

    try:
        db.add(department)
        db.commit()
        db.refresh(department)

        return department

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Department with this name already exists"
        )
