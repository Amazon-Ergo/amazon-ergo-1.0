"""Application configuration and system requirements validation."""

from pathlib import Path
from typing import Literal
from pydantic import BaseModel, Field


class InferenceConfig(BaseModel):
    """Configuration for cloud (Bedrock) and local (MXFP4) inference."""

    mode: Literal["cloud", "local"] = "cloud"
    model_id: str = "amazon.ergo-1-0"
    hf_repo_id: str = "Amazon-FMR/Ergo"
    aws_region: str = "us-east-1"
    context_length: int = Field(default=32768, ge=1024, le=262144)
    local_model_dir: Path = Field(
        default_factory=lambda: Path.home() / ".ergo-desktop" / "models" / "Ergo-1.0-MXFP4"
    )
    history_db_path: Path = Field(
        default_factory=lambda: Path.home() / ".ergo-desktop" / "history.json"
    )


def check_local_requirements(model_dir: Path, required_disk_gb: float = 600.0) -> tuple[bool, str]:
    """Verify disk space availability before downloading or running local weights."""
    target = model_dir if model_dir.exists() else model_dir.parent
    target.mkdir(parents=True, exist_ok=True)

    # Check free space on the target filesystem
    import shutil

    free_bytes = shutil.disk_usage(target).free
    free_gb = free_bytes / (1024**3)
    if free_gb < required_disk_gb:
        return (
            False,
            f"Insufficient disk space: {free_gb:.1f} GB available, ~{required_disk_gb:.0f} GB recommended.",
        )
    return True, f"Disk check passed ({free_gb:.1f} GB free)."
