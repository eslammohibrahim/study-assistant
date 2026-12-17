"""Session 1: the four attempts on our domain. Usage: uv run ask.py <1|2|3|4>"""
import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
sys.stdout.reconfigure(encoding="utf-8")
client = OpenAI(base_url=os.getenv("OPENAI_BASE_URL") or None)
MODEL = os.getenv("MODEL", "gemini-3.5-flash-lite")
DOCS = Path("data/lectures")
QUESTION = "attempt 3 كلفت كام في الشهر؟ وإيه قاعدة الـ allowlist؟"


def ask(question: str, system: str | None = None) -> None:
    messages = [{"role": "system", "content": system}] if system else []
    messages.append({"role": "user", "content": question})
    start = time.perf_counter()
    resp = client.chat.completions.create(model=MODEL, messages=messages)
    print(resp.choices[0].message.content)
    print(f"\n[tokens in={resp.usage.prompt_tokens} time={time.perf_counter() - start:.1f}s]")


attempt = sys.argv[1] if len(sys.argv) > 1 else "1"
if attempt == "1":
    ask(QUESTION)
elif attempt == "2":
    ask(QUESTION, "Answer only from this:\n" + (DOCS / "session1_problem_first.md").read_text("utf-8"))
elif attempt == "3":
    ask(QUESTION, "Answer only from these:\n" + "\n\n".join(p.read_text("utf-8") for p in DOCS.iterdir()))
elif attempt == "4":
    ask("اعملي جدول مذاكرة للامتحان يوم 25 وسجّله.", "You are the study assistant.")
