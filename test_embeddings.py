
from app.database import SessionLocal
from app.models import Document

from app.services.text_extractor import extract_text
from app.services.text_chunker import chunk_text
from app.services.embedding_service import generate_embeddings


def test_embeddings():
    db = SessionLocal()

    try:
        # 1. Get the PDF uploaded earlier
        document = db.query(Document).filter(
            Document.id == 1
        ).first()

        if document is None:
            print("Document not found in database.")
            return

        print("Document:", document.filename)

        # 2. Extract text from PDF
        text = extract_text(document.file_path)

        # 3. Split text into overlapping chunks
        chunks = chunk_text(
            text,
            chunk_size=500,
            overlap=100
        )

        print("Total chunks:", len(chunks))

        # 4. Generate embeddings using local Ollama
        embeddings = generate_embeddings(chunks)

        # 5. Display dimensions without printing huge vectors
        print("Total embeddings:", len(embeddings))

        for index, embedding in enumerate(embeddings, start=1):
            print(
                f"Chunk {index}: "
                f"{len(embedding)} dimensions"
            )

        print("\nEmbedding generation successful!")

    finally:
        db.close()


if __name__ == "__main__":
    test_embeddings()
