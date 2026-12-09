
from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk
from app.services.embedding_service import generate_embeddings


def store_document_embeddings(db: Session, document_id: int):
    """
    Generate and save embeddings for document chunks.
    Existing embeddings are not regenerated.
    """

    chunks = (
        db.query(DocumentChunk)
        .filter(DocumentChunk.document_id == document_id)
        .order_by(DocumentChunk.chunk_index)
        .all()
    )

    if not chunks:
        return {
            "document_id": document_id,
            "message": "No chunks found",
            "embeddings_saved": 0
        }

    pending_chunks = [
        chunk for chunk in chunks
        if chunk.embedding is None
    ]

    if not pending_chunks:
        return {
            "document_id": document_id,
            "message": "All chunks already have embeddings",
            "embeddings_saved": 0
        }

    texts = [chunk.content for chunk in pending_chunks]

    # Generate all embeddings using Ollama
    embeddings = generate_embeddings(texts)

    if len(embeddings) != len(pending_chunks):
        raise ValueError("Embedding count does not match chunk count")

    for chunk, embedding in zip(pending_chunks, embeddings):
        if len(embedding) != 768:
            raise ValueError("Expected a 768-dimensional embedding")

        chunk.embedding = embedding

    db.commit()

    return {
        "document_id": document_id,
        "message": "Embeddings stored successfully",
        "embeddings_saved": len(pending_chunks)
    }
