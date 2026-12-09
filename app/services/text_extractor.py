
from pathlib import Path

import pymupdf

def extract_text(file_path: str) -> str:
    """
    Extract readable text from PDF or TXT files.
    """

    path = Path(file_path)

    # 1. Check whether the file exists
    if not path.is_file():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    # 2. Identify the file extension
    extension = path.suffix.lower()

    # 3. Extract text from PDF
    if extension == ".pdf":
        text_parts = []

        with pymupdf.open(str(path)) as document:
            for page in document:
                page_text = page.get_text("text")
                text_parts.append(page_text)

        extracted_text = "\n".join(text_parts)

    # 4. Extract text from TXT
    elif extension == ".txt":
        extracted_text = path.read_text(
            encoding="utf-8"
        )

    # 5. Reject unsupported file formats
    else:
        raise ValueError(
            "Unsupported file format. Only PDF and TXT allowed."
        )

    # 6. Remove unnecessary leading/trailing whitespace
    extracted_text = extracted_text.strip()

    # 7. Check whether readable text was found
    if not extracted_text:
        raise ValueError(
            "No readable text found in the document."
        )

    return extracted_text
