
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.services.text_extractor import extract_text
from app.services.text_chunker import chunk_text


def store_document_chunks(db: Session, document_id: int):
    """Extract, chunk, and save a document's text."""

    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if document is None:
        raise ValueError(f"Document {document_id} not found")

    existing_count = db.query(DocumentChunk).filter(
        DocumentChunk.document_id == document_id
    ).count()

    if existing_count > 0:
        return {
            "document_id": document_id,
            "message": "Chunks already exist",
            "chunks_saved": 0
        }

    text = extract_text(document.file_path)
    chunks = chunk_text(text)

    if not chunks:
        raise ValueError("No text chunks generated")

    for index, content in enumerate(chunks):
        db.add(
            DocumentChunk(
                document_id=document_id,
                chunk_index=index,
                content=content,
                page_number=None
            )
        )

    db.commit()

    return {
        "document_id": document_id,
        "message": "Chunks stored successfully",
        "chunks_saved": len(chunks)
    }
