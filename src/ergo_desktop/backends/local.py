"""Local MXFP4 model management and offline inference backend."""

from pathlib import Path
from ergo_desktop.backends.base import ErgoBackend
from ergo_desktop.config import InferenceConfig, check_local_requirements
from ergo_desktop.models import Message


class LocalErgoBackend(ErgoBackend):
    """Manages local MXFP4 weights from Hugging Face and serves offline inference."""

    def __init__(self, config: InferenceConfig) -> None:
        self.config = config
        self.model_dir: Path = config.local_model_dir

    def download_weights(self, resume: bool = True) -> Path:
        """Download MXFP4 quantized weights from Hugging Face with resume support."""
        ok, message = check_local_requirements(self.model_dir)
        if not ok:
            raise RuntimeError(message)

        from huggingface_hub import snapshot_download

        # snapshot_download supports resuming interrupted downloads by default
        local_path = snapshot_download(
            repo_id=self.config.hf_repo_id,
            local_dir=str(self.model_dir),
            resume_download=resume,
        )
        return Path(local_path)

    def is_available(self) -> bool:
        """Check whether local model files exist on disk."""
        return self.model_dir.exists() and any(self.model_dir.iterdir())

    def generate(self, messages: list[Message], max_tokens: int = 2048) -> str:
        """Run local inference without sending data off the machine."""
        if not self.is_available():
            raise FileNotFoundError(
                f"Local Ergo 1.0 weights not found in {self.model_dir}. "
                "Download them first via Settings -> Models -> Download Ergo 1.0."
            )

        # Placeholder hook where a local 1.1T MoE / MXFP4 runtime engine is bound
        last_user_msg = next((m.content for m in reversed(messages) if m.role == "user"), "")
        return (
            f"[Local MXFP4 @ {self.model_dir}] Processed {len(messages)} turns "
            f"(ctx={self.config.context_length}) for prompt: {last_user_msg[:120]}"
        )
