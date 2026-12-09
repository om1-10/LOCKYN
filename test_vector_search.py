
from app.database import SessionLocal
from app.services.vector_search import search_similar_chunks


def main():
    db = SessionLocal()

    try:
        query = "What technical skills does this candidate have?"

        print("Question:", query)
        print("-" * 60)

        results = search_similar_chunks(
            db=db,
            query=query,
            document_id=1,
            limit=3
        )

        if not results:
            print("No matching chunks found.")
            return

        for index, result in enumerate(results, start=1):
            print(f"\nResult {index}")
            print(f"Chunk ID: {result['chunk_id']}")
            print(f"Similarity: {result['similarity']}")
            print(f"Content:\n{result['content']}")
            print("-" * 60)

    finally:
        db.close()


if __name__ == "__main__":
    main()

