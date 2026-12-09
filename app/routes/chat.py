from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.chat import QuestionRequest

from app.core.permissions import Permission
from app.core.rbac import require_permission
from app.services.rag_service import answer_question


router = APIRouter(tags=["AI Chat"])


@router.post("/chat")
def chat(
    request: QuestionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission(Permission.DOCUMENT_READ)
    )
):
    """
    JWT-protected AI chat using authorized document chunks.
    """
    return answer_question(
        db=db,
        current_user=current_user,
        question=request.question,
        limit=request.limit
    )
