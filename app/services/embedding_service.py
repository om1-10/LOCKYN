
import json
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


OLLAMA_URL = "http://127.0.0.1:11434/api/embed"
EMBEDDING_MODEL = "nomic-embed-text"
EMBEDDING_DIMENSIONS = 768


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Generate local embeddings for a list of text chunks.
    """

    # 1. Reject empty input
    if not texts:
        return []

    if any(not text.strip() for text in texts):
        raise ValueError("Text chunks cannot be empty")

    # 2. Prepare the request for Ollama
    payload = json.dumps({
        "model": EMBEDDING_MODEL,
        "input": texts,
        "keep_alive": "0"
    }).encode("utf-8")

    request = Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    # 3. Send text to the local Ollama server
    try:
        with urlopen(request, timeout=180) as response:
            result = json.load(response)

    except (URLError, HTTPError) as error:
        raise RuntimeError(
            f"Cannot generate embeddings: {error}"
        ) from error

    # 4. Extract embedding vectors
    embeddings = result.get("embeddings")

    if not isinstance(embeddings, list):
        raise ValueError("Ollama returned no embeddings")

    # 5. Validate number of vectors
    if len(embeddings) != len(texts):
        raise ValueError(
            "Embedding count does not match chunk count"
        )

    # 6. Validate vector dimensions
    for embedding in embeddings:
        if len(embedding) != EMBEDDING_DIMENSIONS:
            raise ValueError(
                "Unexpected embedding dimensions"
            )

    return embeddings
