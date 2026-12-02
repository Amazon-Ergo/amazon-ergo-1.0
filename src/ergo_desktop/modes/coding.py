"""Coding mode with project folder access and unified file-diff previews."""

import difflib
from pathlib import Path
from ergo_desktop.backends.base import ErgoBackend
from ergo_desktop.models import FileChangePreview, Message


class CodingWorkspace:
    """Provides safe file reading, diff previews, and diff application for a project folder."""

    def __init__(self, project_root: Path, backend: ErgoBackend) -> None:
        self.project_root = project_root.resolve()
        self.backend = backend

    def _resolve_safe_path(self, relative_path: str) -> Path:
        """Ensure file access stays strictly inside project_root."""
        candidate = (self.project_root / relative_path).resolve()
        if not candidate.is_relative_to(self.project_root):
            raise ValueError(f"Path escapes project root: {relative_path}")
        return candidate

    def read_file(self, relative_path: str) -> str:
        """Read a UTF-8 source file from the project folder."""
        target = self._resolve_safe_path(relative_path)
        return target.read_text(encoding="utf-8")

    def propose_edit(self, relative_path: str, instruction: str) -> FileChangePreview:
        """Ask Ergo 1.0 to rewrite a file and generate a unified diff preview."""
        target = self._resolve_safe_path(relative_path)
        original = target.read_text(encoding="utf-8") if target.exists() else ""

        prompt = (
            f"File: {relative_path}\n"
            f"Instruction: {instruction}\n"
            f"Current content:\n```\n{original}\n```\n"
            "Return only the full updated file content."
        )
        updated = self.backend.generate([Message(role="user", content=prompt)])

        diff = "".join(
            difflib.unified_diff(
                original.splitlines(keepends=True),
                updated.splitlines(keepends=True),
                fromfile=f"a/{relative_path}",
                tofile=f"b/{relative_path}",
            )
        )
        return FileChangePreview(
            file_path=relative_path,
            unified_diff=diff,
            new_content=updated,
        )

    def apply_preview(self, preview: FileChangePreview) -> Path:
        """Write approved changes to disk."""
        target = self._resolve_safe_path(preview.file_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(preview.new_content, encoding="utf-8")
        return target
