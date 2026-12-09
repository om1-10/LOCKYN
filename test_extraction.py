
from app.database import SessionLocal
from app.models.document import Document
from app.services.text_extractor import extract_text


def test_extraction():
    db = SessionLocal()

    try:
        # 1. Find the document we uploaded earlier
        document = db.query(Document).filter(
            Document.id == 1
        ).first()

        if document is None:
            print("Document not found in database.")
            return

        # 2. Extract text from its saved file
        text = extract_text(document.file_path)

        # 3. Display a preview
        print("\nDocument:", document.filename)
        print("Extracted characters:", len(text))
        print("\nText preview:\n")
        print(text[:1000])

    finally:
        # Always close the database connection
        db.close()


if __name__ == "__main__":
    test_extraction()
