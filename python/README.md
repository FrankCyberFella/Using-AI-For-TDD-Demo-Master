# Using AI with TDD: Python

A 30-minute demo of Test-Driven Development with an AI pair-programming partner. The point is
**set the AI up before telling it what to build**: give it the business rules, the context and the
guardrails, check that it understood them, and only then start Red-Green-Refactor.

The code is Python, but the approach works in any language.

## What's here

| Path | Purpose |
|---|---|
| `BUSINESS_RULES.md` | What the software must do (language agnostic) |
| `CONTEXT.md` | How the AI must behave: the guardrails |
| `docs/PYTHON_NOTES.md` | The only Python-specific instructions |
| `CLAUDE.md` | Loads the three files above into Claude Code automatically |
| `docs/NAVIGATOR_CARD.md` | One-page handout for navigators; no code |
| `docs/instructor/INSTRUCTOR_SCRIPT.md` | Step-by-step script for running the demo |
| `src/`, `tests/` | Skeleton classes and empty test modules |
| `pyproject.toml` | Test and style settings |

A finished version of exercise 1 is on the `answer-key` branch.

## Requirements

Python 3.11 or newer and an AI assistant. Run these from this folder.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest                           # run the tests
ruff check .                     # check style
```

On a fresh checkout pytest collects no tests (exit code 5). That's your starting point.

## Try it yourself

1. Load the context. Claude Code reads `CLAUDE.md` automatically. In other assistants, attach
   `CONTEXT.md`, `BUSINESS_RULES.md` and `docs/PYTHON_NOTES.md` to the chat.
2. Ask the AI to restate the rules and list anything ambiguous. No code yet.
3. **Red:** ask for tests only. Run them and watch them fail.
4. **Green:** ask for the minimum code that passes them.
5. **Refactor:** ask for one specific structural improvement, then run the tests again.

Start with `DiscountCalculator`, then try `PasswordValidator` and `OrderProcessor`.
