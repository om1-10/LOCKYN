
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.services.text_extractor import extract_text
from app.services.text_chunker import chunk_text


def store_document_chunks(db: Session, document_id: int):
    """
    Extract document text, generate chunks,
    and store them in PostgreSQL.
    """

    # 1. Find document in database
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise ValueError(f"Document {document_id} not found")

    # 2. Check whether chunks are already stored
    existing_chunks = db.query(DocumentChunk).filter(
        DocumentChunk.document_id == document_id
    ).count()

    if existing_chunks > 0:
        return {
            "document_id": document_id,
            "message": "Chunks already exist",
            "chunks_saved": 0
        }

    # 3. Extract text from uploaded PDF or TXT
    text = extract_text(document.file_path)

    # 4. Generate overlapping chunks
    chunks = chunk_text(text)

    if not chunks:
        raise ValueError("No text chunks generated")

    # 5. Store each chunk in database
    for index, content in enumerate(chunks):
        db.add(
            DocumentChunk(
                document_id=document_id,
                chunk_index=index,
                content=content,
                page_number=None
            )
        )

    # 6. Save changes
    db.commit()

    return {
        "document_id": document_id,
        "message": "Chunks stored successfully",
        "chunks_saved": len(chunks)
    }

