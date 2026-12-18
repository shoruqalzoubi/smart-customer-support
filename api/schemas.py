"""Pydantic schemas for the customer support API."""

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Incoming customer chat request."""

    message: str = Field(
        min_length=1,
        max_length=2000,
        description="Customer message",
    )

    conversation_id: str | None = Field(
        default=None,
        description="Existing conversation ID, if available",
    )


class ChatResponse(BaseModel):
    """Outgoing customer support response."""

    answer: str
    conversation_id: str
    success: bool = True