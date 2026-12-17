"""Session 2 terminal loop."""
import sys

from app.core.config import get_settings
from app.core.errors import AppError
from app.core.logging import log, setup_logging
from app.providers.llm import LLMProvider
from app.services.assistant import AssistantService

sys.stdout.reconfigure(encoding="utf-8")
settings = get_settings()
setup_logging(settings.log_level)
service = AssistantService(LLMProvider(settings), settings.docs_dir)

while (q := input("\nسؤالك: ").strip()) not in {"", "exit"}:
    try:
        print(service.answer(q))
    except AppError as e:
        log.error("answer_failed", code=e.code, message=e.message)
