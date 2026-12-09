
from fastapi import HTTPException

from app.database import SessionLocal
from app.models.user import User
from app.models.role import Role
from app.services.secure_vector_search import search_authorized_chunks


def make_test_user(department_id, is_active=True):
    # Temporary user, NOT saved to database
    user = User(
        full_name="Temporary Test User",
        email="temporary@example.com",
        hashed_password="not-used",
        department_id=department_id,
        is_active=is_active
    )

    # Existing employee permission policy
    user.role = Role(name="employee")
    return user


def main():
    db = SessionLocal()

    try:
        tests = [
            ("HR EMPLOYEE", 1, True),
            ("FINANCE EMPLOYEE", 2, True),
            ("NO DEPARTMENT", None, True),
            ("INACTIVE HR EMPLOYEE", 1, False),
        ]

        question = "What technical skills does this candidate have?"

        for label, department_id, active in tests:
            print("\n" + "=" * 50)
            print("TEST:", label)

            user = make_test_user(department_id, active)

            try:
                results = search_authorized_chunks(
                    db=db,
                    current_user=user,
                    query=question,
                    limit=3
                )

                print("Access allowed")
                print("Chunks found:", len(results))

                for result in results:
                    print(
                        "Document:", result["document_id"],
                        "| Chunk:", result["chunk_id"]
                    )

            except HTTPException as error:
                print("Access denied:", error.status_code)
                print("Reason:", error.detail)

    finally:
        db.close()


if __name__ == "__main__":
    main()
