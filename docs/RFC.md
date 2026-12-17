# RFC-001: Study Assistant

## 1. Problem
Before an exam, students search through many lecture PDFs for one rule or number.
General chatbots answer from the internet, not from our lectures, and say things the doctor never said.

## 2. Goals / non-goals
- Goals: answer from the student's own lectures and name the source; accept new lecture files safely; make a study plan.
- Non-goals: solving graded assignments, answering from the internet.

## 3. Requirements
| ID | Requirement | Source |
|----|-------------|--------|
| R-1 | Answers come from our lectures | Attempt 1 |
| R-2 | Say "not in the lectures" when it isn't there | Attempt 2 |
| R-3 | Send only the relevant parts | Attempt 3 |
| R-4 | Actions (saving a plan) go through real tools | Attempt 4 |

## 4. Constraints
- A wrong answer before an exam costs the student marks.
- Uploaded files come from strangers.

## 5. Layers (AD-1)
`api → services → providers / repositories`, with `prompts` and `core` (settings, logs, errors) used by all.

## 6. API contract
All errors: `{"error": {"code", "message"}}`.

| Endpoint | Method | Success | Errors |
|----------|--------|---------|--------|
| `/health` | GET | 200 | – |
| `/chat` | POST | 200 | 422 · 502 llm_error |
| `/study-plans` | POST | 201 | 409 plan exists for subject · 422 bad input or exam < 2 days away |
| `/study-plans/{plan_id}` | GET | 200 | 404 · 422 bad id |
| `/documents` | POST | 201 | 413 too large · 415 type · 422 bad content |

## 7. Document ingestion
- Allowlist `.pdf .md .txt`, max 10 MB (lecture PDFs are bigger), PDF must start with `%PDF-`, text must be UTF-8.
- Saved under a random name in `data/uploads/`; the user's filename is never a path.
- Each piece keeps its page (PDF) or section (Markdown) so answers can say where they came from.
- Cleaned (NFKC, hidden chars) and cut into 800-char chunks with 120 overlap.
