
from fastapi import HTTPException

from app.database import SessionLocal
from app.models.user import User
from app.services.rag_service import answer_question


def main():
    db = SessionLocal()

    try:
        # Existing Admin account
        user = db.query(User).filter(User.id == 2).first()

        if user is None:
            print("Admin user not found!")
            return

        question = "What technical skills does this candidate have?"

        print("User ID:", user.id)
        print("Question:", question)
        print("-" * 60)

        # Complete secure RAG pipeline
        result = answer_question(
            db=db,
            current_user=user,
            question=question,
            limit=3
        )

        print("\nAI ANSWER:")
        print(result["answer"])

        print("\nSOURCES:")
        for source in result["sources"]:
            print(
                f"Document ID: {source['document_id']} | "
                f"Chunk ID: {source['chunk_id']} | "
                f"Similarity: {source['similarity']}"
            )

    except HTTPException as error:
        print(f"Access denied: HTTP {error.status_code}")
        print("Reason:", error.detail)

    finally:
        db.close()


if __name__ == "__main__":
    main()
