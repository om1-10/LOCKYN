
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.document import Document
from app.models.document_chunk import DocumentChunk

from app.core.permissions import Permission, ROLE_PERMISSIONS
from app.services.embedding_service import generate_embeddings


def search_authorized_chunks(
    db: Session,
    current_user: User,
    query: str,
    limit: int = 3
):
    """
    Search document chunks using role permissions
    and department-level authorization.
    """

    # 1. Validate search input
    if not query or not query.strip():
        raise ValueError("Search query cannot be empty")

    if limit < 1 or limit > 20:
        raise ValueError("Limit must be between 1 and 20")

    # 2. Block inactive users
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive"
        )

    # 3. Verify role and DOCUMENT_READ permission
    if current_user.role is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User has no assigned role"
        )

    role_name = current_user.role.name.lower()

    allowed_permissions = ROLE_PERMISSIONS.get(
        role_name, []
    )

    if Permission.DOCUMENT_READ not in allowed_permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Document read permission denied"
        )

    # 4. Start with chunks linked to existing documents
    #    and exclude documents without department ownership
    query_embedding = generate_embeddings([query])[0]

    distance = DocumentChunk.embedding.cosine_distance(
        query_embedding
    )

    search_query = (
    db.query(DocumentChunk, distance.label("distance"))
    .join(Document, DocumentChunk.document_id == Document.id)
    .filter(
        Document.department_id.isnot(None),
        Document.status == "ready",
        DocumentChunk.embedding.isnot(None)
    )
)

    # 5. Apply department restriction IN the SQL query
    if role_name != "admin":
        if current_user.department_id is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User is not assigned to any department"
            )

        search_query = search_query.filter(
            Document.department_id == current_user.department_id
        )

    # 6. Retrieve only authorized matching chunks
    results = (
        search_query
        .order_by(distance)
        .limit(limit)
        .all()
    )

    # 7. Format results
    return [
        {
            "chunk_id": chunk.id,
            "document_id": chunk.document_id,
            "chunk_index": chunk.chunk_index,
            "content": chunk.content,
            "similarity": round(1 - float(score), 4)
        }
        for chunk, score in results
    ]
