
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_chunk import DocumentChunk

from app.services.chunk_storage import store_document_chunks
from app.services.embedding_storage import store_document_embeddings


def process_document(db: Session, document_id: int):
    """
    Process a document:
    1. Extract text and save chunks
    2. Generate and save embeddings
    3. Mark document as ready
    """

    # Find document
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if document is None:
        raise ValueError(f"Document {document_id} not found")

    # Documents must belong to a department
    if document.department_id is None:
        raise ValueError(
            "Document must have a department before processing"
        )

    # Avoid processing already completed documents
    if document.status == "ready":
        return {
            "document_id": document_id,
            "status": "ready",
            "message": "Document already processed"
        }

    # Mark processing as started
    document.status = "processing"
    db.commit()

    try:
        # Step 1: Extract text and store chunks
        chunk_result = store_document_chunks(
            db=db,
            document_id=document_id
        )

        # Step 2: Generate and store embeddings
        embedding_result = store_document_embeddings(
            db=db,
            document_id=document_id
        )

        # Step 3: Verify all chunks have embeddings
        total_chunks = db.query(DocumentChunk).filter(
            DocumentChunk.document_id == document_id
        ).count()

        missing_embeddings = db.query(DocumentChunk).filter(
            DocumentChunk.document_id == document_id,
            DocumentChunk.embedding.is_(None)
        ).count()

        if total_chunks == 0:
            raise ValueError("Document has no text chunks")

        if missing_embeddings > 0:
            raise ValueError(
                f"{missing_embeddings} chunks are missing embeddings"
            )

        # Step 4: Document is ready for AI search
        document.status = "ready"
        db.commit()

        return {
            "document_id": document_id,
            "status": "ready",
            "total_chunks": total_chunks,
            "chunks_saved": chunk_result["chunks_saved"],
            "embeddings_saved": embedding_result["embeddings_saved"],
            "message": "Document processed successfully"
        }

    except Exception:
        db.rollback()

        # Reset to uploaded so processing can be retried
        document = db.query(Document).filter(
            Document.id == document_id
        ).first()

        if document is not None:
            document.status = "uploaded"
            db.commit()

        raise
