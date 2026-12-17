"""The one place that talks to the LLM provider."""
import time

from openai import APIError, APITimeoutError, OpenAI

from app.core.config import Settings
from app.core.errors import LLMError
from app.core.logging import log


class LLMProvider:
    def __init__(self, settings: Settings):
        self._client = OpenAI(
            api_key=settings.openai_api_key.get_secret_value(),
            base_url=settings.openai_base_url,
            timeout=settings.llm_timeout_s,
            max_retries=1,
        )
        self._model = settings.model

    def chat(self, messages: list[dict]) -> str:
        start = time.perf_counter()
        try:
            resp = self._client.chat.completions.create(model=self._model, messages=messages)
        except APITimeoutError as e:
            raise LLMError("The model took too long to answer") from e
        except APIError as e:
            raise LLMError(f"The model provider failed: {e.__class__.__name__}") from e
        u = resp.usage
        log.info("llm_call", model=self._model, tokens_in=u.prompt_tokens if u else None,
                 tokens_out=u.completion_tokens if u else None,
                 ms=round((time.perf_counter() - start) * 1000))
        return resp.choices[0].message.content or ""
