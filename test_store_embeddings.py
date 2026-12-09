from app.database import SessionLocal
from app.models.document_chunk import DocumentChunk
from app.services.embedding_storage import store_document_embeddings


def test_store_embeddings():
    db = SessionLocal()

    try:
        document_id = 1

        # 1. Count total chunks for this document
        total_chunks = (
            db.query(DocumentChunk)
            .filter(DocumentChunk.document_id == document_id)
            .count()
        )

        print(f"Document ID: {document_id}")
        print(f"Total chunks: {total_chunks}")

        # 2. Count chunks that already have embeddings
        before_count = (
            db.query(DocumentChunk)
            .filter(
                DocumentChunk.document_id == document_id,
                DocumentChunk.embedding.isnot(None)
            )
            .count()
        )

        print(f"Chunks with embeddings before: {before_count}")

        # 3. Generate and store embeddings
        result = store_document_embeddings(db, document_id)
        print("\nStorage result:")
        print(result)

        # 4. Count again after storing
        after_count = (
            db.query(DocumentChunk)
            .filter(
                DocumentChunk.document_id == document_id,
                DocumentChunk.embedding.isnot(None)
            )
            .count()
        )

        print(f"\nChunks with embeddings after: {after_count}")

        # 5. Fetch one sample chunk to verify embedding exists
        sample_chunk = (
            db.query(DocumentChunk)
            .filter(
                DocumentChunk.document_id == document_id,
                DocumentChunk.embedding.isnot(None)
            )
            .order_by(DocumentChunk.chunk_index)
            .first()
        )

        if sample_chunk:
            print(f"Sample chunk index: {sample_chunk.chunk_index}")
            print(f"Embedding dimensions: {len(sample_chunk.embedding)}")

    finally:
        db.close()


if __name__ == "__main__":
    test_store_embeddings()