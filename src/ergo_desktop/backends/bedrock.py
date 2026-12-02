"""Amazon Bedrock backend adapter for cloud inference."""

import json
from ergo_desktop.backends.base import ErgoBackend
from ergo_desktop.config import InferenceConfig
from ergo_desktop.models import Message


class BedrockErgoBackend(ErgoBackend):
    """Calls Amazon Ergo 1.0 via Amazon Bedrock."""

    def __init__(self, config: InferenceConfig) -> None:
        self.config = config
        self._client = None

    def _get_client(self):
        """Lazily initialize the boto3 Bedrock runtime client."""
        if self._client is None:
            import boto3

            self._client = boto3.client("bedrock-runtime", region_name=self.config.aws_region)
        return self._client

    def is_available(self) -> bool:
        """Verify AWS credentials and Bedrock client initialization."""
        try:
            self._get_client()
            return True
        except Exception:
            return False

    def generate(self, messages: list[Message], max_tokens: int = 2048) -> str:
        """Invoke Amazon Ergo 1.0 on Bedrock with conversation history."""
        payload = {
            "messages": [{"role": m.role, "content": m.content} for m in messages],
            "max_tokens": max_tokens,
            "max_context_length": self.config.context_length,
        }
        client = self._get_client()
        response = client.invoke_model(
            modelId=self.config.model_id,
            body=json.dumps(payload),
            contentType="application/json",
            accept="application/json",
        )
        body = json.loads(response["body"].read().decode("utf-8"))
        # Support standard text or completion response shapes
        if "content" in body and isinstance(body["content"], list) and body["content"]:
            return body["content"][0].get("text", "")
        return body.get("completion", "")
