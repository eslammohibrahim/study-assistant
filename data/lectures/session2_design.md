# Session 2: Design before building

## RFC
One page written before code: problem, goals and non-goals, requirements (each with a source), main flow, constraints (who could be hurt).

## Nine smells in ask.py
1. ask() does four jobs.
2. Settings are incomplete and nobody owns them: core/config.py.
3. Plain strings like "sytem": core/enums.py.
4. Prompt text inside code: a prompts module.
5. The openai client is created everywhere: one LLM provider.
6. print instead of returning the result: return, and logging in one place.
7. Nothing happens on failure: a timeout and LLMError.
8. Work happens at import time: it moves to main.py.
9. Paths depend on where you run from: built in settings.

## Layers (AD-1)
API, Services (the rules), Providers (LLM), Repositories, plus Core (settings, logs, enums) and Prompts. Calls go one direction. Services never import FastAPI.
Price of AD-1: more files.

Key idea: every problem should name itself.
