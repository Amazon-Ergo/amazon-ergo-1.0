"""Local JSON persistence for conversation history."""

import json
from pathlib import Path
from ergo_desktop.models import Conversation


class LocalHistoryStore:
    """Stores and retrieves conversations on the local filesystem."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.db_path.exists():
            self._write_all({})

    def _read_all(self) -> dict[str, dict]:
        """Load raw conversation mapping from disk."""
        raw = self.db_path.read_text(encoding="utf-8")
        return json.loads(raw) if raw.strip() else {}

    def _write_all(self, data: dict[str, dict]) -> None:
        """Persist raw conversation mapping to disk."""
        self.db_path.write_text(json.dumps(data, indent=2, default=str), encoding="utf-8")

    def save_conversation(self, conversation: Conversation) -> None:
        """Insert or update a conversation."""
        data = self._read_all()
        data[conversation.id] = conversation.model_dump(mode="json")
        self._write_all(data)

    def get_conversation(self, conversation_id: str) -> Conversation | None:
        """Fetch a single conversation by ID."""
        data = self._read_all()
        record = data.get(conversation_id)
        return Conversation.model_validate(record) if record else None

    def list_conversations(self) -> list[Conversation]:
        """Return all stored conversations."""
        data = self._read_all()
        return [Conversation.model_validate(rec) for rec in data.values()]
