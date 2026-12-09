
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.core.permissions import Permission
from app.core.rbac import require_permission
from app.services.secure_vector_search import search_authorized_chunks


router = APIRouter(
    prefix="/search",
    tags=["Semantic Search"]
)


class SemanticSearchRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    limit: int = Field(default=3, ge=1, le=20)


@router.post("/semantic")
def semantic_search(
    request: SemanticSearchRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_permission(Permission.DOCUMENT_READ)
    )
):
    # Search only documents this user is allowed to access
    results = search_authorized_chunks(
        db=db,
        current_user=current_user,
        query=request.question,
        limit=request.limit
    )

    return {
        "question": request.question,
        "results_count": len(results),
        "results": results
    }

