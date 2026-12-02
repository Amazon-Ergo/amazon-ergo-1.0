"""Standard chat mode backed by a selected ErgoBackend."""

from ergo_desktop.backends.base import ErgoBackend
from ergo_desktop.models import Conversation, Message


class ChatSession:
    """Manages multi-turn chat within a Conversation."""

    def __init__(self, conversation: Conversation, backend: ErgoBackend) -> None:
        self.conversation = conversation
        self.backend = backend

    def send(self, user_prompt: str) -> Message:
        """Append a user message, query the model, and append the assistant reply."""
        self.conversation.messages.append(Message(role="user", content=user_prompt))
        reply_text = self.backend.generate(self.conversation.messages)
        reply = Message(role="assistant", content=reply_text)
        self.conversation.messages.append(reply)
        return reply
