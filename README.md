# Study Assistant

Answers questions from **your own lectures** and says which one, accepts new lecture
files safely, and makes a study plan before an exam. Design: [docs/RFC.md](docs/RFC.md).

`data/lectures/` holds our course's Sessions 1–4, summarised from the handouts.

## Run
```bash
uv sync
cp .env.example .env    # put your Gemini key in it
uv run fastapi dev      # http://127.0.0.1:8000/docs
```
`uv run ask.py 1..4` runs the Session 1 attempts; `uv run main.py` is the terminal loop.
