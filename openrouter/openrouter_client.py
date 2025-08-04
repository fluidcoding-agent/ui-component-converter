from collections.abc import AsyncGenerator
from dataclasses import dataclass
import json
import types
from typing import Any

import aiohttp

# HTTP Status Code Constants
HTTP_OK = 200

SONNET_MODEL = "anthropic/claude-sonnet-4"
SONNET4_MAX_TOKENS = 16_384


class OpenRouterError(Exception):
    """Base exception for OpenRouter client errors."""


@dataclass
class Message:
    role: str
    content: str


class OpenRouterClient:
    def __init__(
        self, api_key: str, base_url: str = "https://openrouter.ai/api/v1"
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url
        self.session: aiohttp.ClientSession | None = None

    async def __aenter__(self) -> "OpenRouterClient":
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: types.TracebackType | None,
    ) -> None:
        if self.session:
            await self.session.close()

    def get_headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/cline/cline",
            "X-Title": "Cline",
        }

    async def create_message_stream(
        self,
        model: str = SONNET_MODEL,
        system_prompt: str = "",
        messages: list[Message] | None = None,
        max_tokens: int = SONNET4_MAX_TOKENS,
        temperature: float = 0.0,
    ) -> AsyncGenerator[dict[str, Any], None]:
        """Generates streaming responses using the OpenRouter API."""
        if messages is None:
            messages = []

        if not self.session:

            def _raise_session_error() -> None:
                """Raise RuntimeError for uninitialized session."""
                error_msg = (
                    "Client session not initialized. Use 'async with' context manager."
                )
                raise RuntimeError(error_msg)

            _raise_session_error()

        formatted_messages = []
        if system_prompt:
            formatted_messages.append({"role": "system", "content": system_prompt})

        formatted_messages.extend(
            [{"role": msg.role, "content": msg.content} for msg in messages]
        )

        payload = {
            "model": model,
            "messages": formatted_messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": True,
        }

        try:
            async with self.session.post(
                f"{self.base_url}/chat/completions",
                headers=self.get_headers(),
                json=payload,
            ) as response:

                def _raise_for_status(status_code: int, error_text: str) -> None:
                    """Raise OpenRouterError for non-200 status codes."""
                    msg = f"API request failed with status {status_code}"
                    full_error_msg = f"{msg}: {error_text}"
                    raise OpenRouterError(full_error_msg)

                if response.status != HTTP_OK:
                    error_text = await response.text()
                    _raise_for_status(response.status, error_text)

                async for line in response.content:
                    line_text = line.decode("utf-8").strip()

                    if line_text.startswith("data: "):
                        data = line_text[6:]  # Remove 'data: ' prefix

                        if data == "[DONE]":
                            break

                        try:
                            chunk = json.loads(data)
                            yield chunk
                        except json.JSONDecodeError:
                            continue

        except (aiohttp.ClientError, OSError, ValueError) as e:

            def _raise_stream_error(exception: Exception) -> None:
                """Raise OpenRouterError for stream request failures."""
                error_msg = f"Stream request failed: {exception!s}"
                raise OpenRouterError(error_msg) from exception

            _raise_stream_error(e)

    async def get_complete_response(
        self,
        model: str = SONNET_MODEL,
        system_prompt: str = "",
        messages: list[Message] | None = None,
        max_tokens: int = SONNET4_MAX_TOKENS,
        temperature: float = 0.0,
    ) -> str:
        """Collects complete response text from the stream."""
        complete_text = ""

        async for chunk in self.create_message_stream(
            model=model,
            system_prompt=system_prompt,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
        ):
            if "choices" in chunk and len(chunk["choices"]) > 0:
                delta = chunk["choices"][0].get("delta", {})
                if "content" in delta:
                    complete_text += delta["content"]

        return complete_text
