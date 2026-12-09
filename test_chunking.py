
from app.database import SessionLocal
from app.models import Document
from app.services.text_extractor import extract_text
from app.services.text_chunker import chunk_text

db = SessionLocal()

try:
    document = db.query(Document).filter(
        Document.id == 1
    ).first()

    if document is None:
        print("Document not found")
    else:
        text = extract_text(document.file_path)

        chunks = chunk_text(
            text,
            chunk_size=500,
            overlap=100
        )

        print("CHUNKING TEST RUNNING")
        print("Document:", document.filename)
        print("Total characters:", len(text))
        print("Total chunks:", len(chunks))

        for i, chunk in enumerate(chunks, start=1):
            print(f"\n--- CHUNK {i} ---")
            print("Characters:", len(chunk))
            print(chunk[:150])

finally:
    db.close()
