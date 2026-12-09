
from pathlib import Path
from uuid import uuid4
import logging

from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    File,
    HTTPException,
    UploadFile
)
from sqlalchemy.orm import Session

from app.database import get_db, SessionLocal
from app.models.document import Document
from app.models.user import User
from app.core.rbac import require_permission
from app.core.permissions import Permission
from app.core.department_access import check_department_access
from app.services.document_processing import process_document


router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".txt"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

logger = logging.getLogger(__name__)


def process_document_in_background(document_id: int):
    """
    Each background task uses its own database session.
    """
    db = SessionLocal()

    try:
        result = process_document(
            db=db,
            document_id=document_id
        )
        logger.info(
            "Document %s processed successfully: %s",
            document_id,
            result
        )

    except Exception:
        logger.exception(
            "Document %s processing failed",
            document_id
        )

    finally:
        db.close()


@router.post("/upload", status_code=201)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    current_user: User = Depends(
        require_permission(Permission.DOCUMENT_UPLOAD)
    ),
    db: Session = Depends(get_db)
):
    # 1. Check department assignment
    if current_user.department_id is None:
        raise HTTPException(
            status_code=403,
            detail="You must belong to a department to upload documents"
        )

    # 2. Verify department access
    check_department_access(
        current_user,
        current_user.department_id
    )

    # 3. Validate filename and extension
    original_filename = Path(file.filename or "").name
    extension = Path(original_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are allowed"
        )

    # 4. Read file with size limit
    content = await file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File exceeds the 10 MB limit"
        )

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Cannot upload an empty file"
        )

    # 5. Validate basic file content
    if extension == ".pdf" and not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    if extension == ".txt":
        try:
            content.decode("utf-8")
        except UnicodeDecodeError:
            raise HTTPException(
                status_code=400,
                detail="TXT files must use UTF-8 encoding"
            )

    # 6. Generate unique stored filename
    stored_filename = f"{uuid4().hex}{extension}"
    file_path = UPLOAD_DIR / stored_filename

    try:
        # 7. Save document file
        with open(file_path, "xb") as saved_file:
            saved_file.write(content)

        # 8. Store document metadata with its department
        document = Document(
            filename=original_filename,
            file_path=str(file_path.resolve()),
            uploaded_by_id=current_user.id,
            department_id=current_user.department_id,
            status="uploaded"
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        document_id = document.id

    except Exception:
        db.rollback()
        file_path.unlink(missing_ok=True)
        raise

    finally:
        await file.close()

    # 9. Schedule processing after successful upload
    background_tasks.add_task(
        process_document_in_background,
        document_id
    )

    return {
        "message": "Document uploaded. Processing scheduled.",
        "document_id": document_id,
        "filename": original_filename,
        "department_id": current_user.department_id,
        "status": "uploaded",
        "uploaded_by_id": current_user.id
    }
