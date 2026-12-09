
from fastapi import HTTPException

from app.database import SessionLocal
from app.models.user import User
from app.services.secure_vector_search import search_authorized_chunks


def main():
    db = SessionLocal()

    try:
        question = "What technical skills does this candidate have?"

        test_users = [
            (2, "ADMIN USER"),
            (1, "USER WITHOUT ROLE"),
        ]

        for user_id, label in test_users:
            print(f"\n{'=' * 50}")
            print(f"TEST: {label}")
            print(f"User ID: {user_id}")

            user = db.query(User).filter(
                User.id == user_id
            ).first()

            if user is None:
                print("User not found")
                continue

            try:
                results = search_authorized_chunks(
                    db=db,
                    current_user=user,
                    query=question,
                    limit=3
                )

                print(f"Access allowed: {len(results)} chunks found")

                for result in results:
                    print(
                        f"Document: {result['document_id']} | "
                        f"Chunk: {result['chunk_id']} | "
                        f"Similarity: {result['similarity']}"
                    )

            except HTTPException as error:
                print(f"Access denied: HTTP {error.status_code}")
                print(f"Reason: {error.detail}")

    finally:
        db.close()


if __name__ == "__main__":
    main()
