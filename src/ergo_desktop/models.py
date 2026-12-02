"""Core data models for conversations, messages, file edits, and agent actions."""

from datetime import datetime, timezone
from typing import Any, Literal
from pydantic import BaseModel, Field


Role = Literal["system", "user", "assistant", "tool"]
InferenceMode = Literal["cloud", "local"]


class Message(BaseModel):
    """Single turn in a conversation."""

    role: Role
    content: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    metadata: dict[str, Any] = Field(default_factory=dict)


class Conversation(BaseModel):
    """Local conversation record with per-conversation inference mode selection."""

    id: str
    title: str
    mode: InferenceMode = "cloud"
    messages: list[Message] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class FileChangePreview(BaseModel):
    """Unified diff preview for a proposed workspace file edit."""

    file_path: str
    unified_diff: str
    new_content: str


class AgentAction(BaseModel):
    """Discrete step proposed by an autonomous agent requiring user approval."""

    step_id: int
    description: str
    command_or_action: str
    approved: bool = False
