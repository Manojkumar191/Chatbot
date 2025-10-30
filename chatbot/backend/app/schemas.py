"""Pydantic schemas for request/response validation."""
from pydantic import BaseModel
from typing import List, Optional


class Message(BaseModel):
    """Chat message schema."""
    role: str
    content: str


class ChatRequest(BaseModel):
    """Chat request schema containing message history."""
    messages: List[Message]
    stream: Optional[bool] = False


class ChatResponse(BaseModel):
    """Chat response schema."""
    response: str
    model: str
