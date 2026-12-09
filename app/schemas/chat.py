
from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    # Question asked by the authenticated user
    question: str = Field(
        min_length=1,
        max_length=2000
    )

    # Maximum number of relevant document chunks
    limit: int = Field(
        default=3,
        ge=1,
        le=5
    )
