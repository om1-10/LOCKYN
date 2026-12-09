
from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk
from app.services.embedding_service import generate_embeddings


def search_similar_chunks(
    db: Session,
    query: str,
    document_id: int,
    limit: int = 3
):
    """
    Search for semantically similar chunks
    within a specific document.
    """

    if not query.strip():
        raise ValueError("Search query cannot be empty")

    if limit <= 0:
        raise ValueError("Limit must be positive")

    # 1. Generate embedding for the user's question
    query_embedding = generate_embeddings([query])[0]

    # 2. Calculate cosine distance using pgvector
    distance = DocumentChunk.embedding.cosine_distance(
        query_embedding
    )

    # 3. Retrieve closest chunks
    results = (
        db.query(DocumentChunk, distance.label("distance"))
        .filter(
            DocumentChunk.document_id == document_id,
            DocumentChunk.embedding.isnot(None)
        )
        .order_by(distance)
        .limit(limit)
        .all()
    )

    # 4. Format search results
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
