from pathlib import Path

from app.core.enums import Role
from app.prompts.assistant import SYSTEM
from app.providers.llm import LLMProvider


class AssistantService:
    def __init__(self, llm: LLMProvider, docs_dir: Path):
        self._llm = llm
        self._docs_dir = docs_dir

    def answer(self, question: str) -> str:
        context = "\n\n".join(p.read_text("utf-8") for p in sorted(self._docs_dir.glob("*.md")))
        return self._llm.chat([
            {"role": Role.SYSTEM, "content": SYSTEM.format(context=context)},
            {"role": Role.USER, "content": question},
        ])
