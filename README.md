# Using AI for TDD: demo starters

A 30-minute demo of Test-Driven Development with an AI pair-programming partner. The point is
**set the AI up before telling it what to build**: give it the business rules, the context and the
guardrails, check that it understood them, and only then start Red-Green-Refactor.

Pick the language you know best. Each folder is a self-contained project with the same exercises,
rules and guardrails, plus its own instructor script and navigator card.

| Folder | Stack | Run the tests |
|---|---|---|
| [`java/`](java/README.md) | Java 21, Maven, JUnit 5 | `mvn test` |
| [`python/`](python/README.md) | Python 3.11+, pytest | `pytest` |
| [`csharp/`](csharp/README.md) | .NET 10, xUnit | `dotnet test` |
| [`javascript/`](javascript/README.md) | Node.js 20+, `node:test` | `npm test` |

Open the language folder itself in your IDE and start your AI assistant there, so it picks up that
folder's instructions.

The `answer-key` branch holds a finished version of exercise 1 in every language.

## Maintaining

`BUSINESS_RULES.md`, `CONTEXT.md` and `docs/NAVIGATOR_CARD.md` are intentionally copied into each
folder so a folder can be used on its own. Apply any change to all four.
