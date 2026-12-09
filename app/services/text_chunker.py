
def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[str]:
    """
    Split text into overlapping chunks.
    """

    # 1. Validate chunk settings
    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be between 0 and chunk_size"
        )

    # 2. Remove leading/trailing whitespace
    text = text.strip()

    if not text:
        return []

    chunks = []
    start = 0

    # 3. Split text into overlapping pieces
    while start < len(text):

        end = min(start + chunk_size, len(text))

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        # Stop when the end of the text is reached
        if end == len(text):
            break

        # Move forward, keeping some overlap
        start = end - overlap

    return chunks
