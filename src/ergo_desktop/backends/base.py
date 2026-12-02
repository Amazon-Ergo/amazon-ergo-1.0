"""Abstract interface for Ergo 1.0 inference backends."""

from abc import ABC, abstractmethod
from ergo_desktop.models import Message


class ErgoBackend(ABC):
    """Base contract for cloud (Bedrock) and local (MXFP4) model execution."""

    @abstractmethod
    def generate(self, messages: list[Message], max_tokens: int = 2048) -> str:
        """Generate a response from a list of conversation messages."""

    @abstractmethod
    def is_available(self) -> bool:
        """Return whether this backend is ready to serve requests."""
