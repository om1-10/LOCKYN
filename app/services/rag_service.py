
from sqlalchemy.orm import Session

from app.models.user import User
from app.services.secure_vector_search import search_authorized_chunks
from app.services.llm_service import generate_answer


def answer_question(
    db: Session,
    current_user: User,
    question: str,
    limit: int = 3
):
    """
    Generate an answer using only authorized document chunks.
    """

    # 1. Retrieve authorized document chunks
    results = search_authorized_chunks(
        db=db,
        current_user=current_user,
        query=question,
        limit=limit
    )

    # 2. Handle no accessible documents
    if not results:
        return {
            "question": question,
            "answer": "I could not find relevant information in the accessible documents.",
            "sources": []
        }

    # 3. Build the LLM context using authorized chunks only
    context_parts = []

    for index, result in enumerate(results, start=1):
        context_parts.append(
            f"[Source {index} | Document ID {result['document_id']} | "
            f"Chunk ID {result['chunk_id']}]\n"
            f"{result['content']}"
        )

    context = "\n\n".join(context_parts)

    # 4. Generate response locally with Qwen
    answer = generate_answer(
        question=question,
        context=context
    )

    # 5. Return answer and source metadata
    sources = [
        {
            "document_id": result["document_id"],
            "chunk_id": result["chunk_id"],
            "chunk_index": result["chunk_index"],
            "similarity": result["similarity"]
        }
        for result in results
    ]

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }
