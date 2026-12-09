
from enum import Enum


# Available permissions in RBACRAG
class Permission(str, Enum):

    USER_CREATE = "user:create"
    USER_READ = "user:read"
    USER_DELETE = "user:delete"

    DEPARTMENT_MANAGE = "department:manage"

    DOCUMENT_UPLOAD = "document:upload"
    DOCUMENT_READ = "document:read"
    DOCUMENT_DELETE = "document:delete"


# Permissions assigned to each role
ROLE_PERMISSIONS = {

    "admin": [
        Permission.USER_CREATE,
        Permission.USER_READ,
        Permission.USER_DELETE,
        Permission.DEPARTMENT_MANAGE,
        Permission.DOCUMENT_UPLOAD,
        Permission.DOCUMENT_READ,
        Permission.DOCUMENT_DELETE
    ],

    "manager": [
        Permission.USER_READ,
        Permission.DOCUMENT_UPLOAD,
        Permission.DOCUMENT_READ,
        Permission.DOCUMENT_DELETE
    ],

    "employee": [
        Permission.DOCUMENT_UPLOAD,
        Permission.DOCUMENT_READ
    ]
}

