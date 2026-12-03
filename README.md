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

## Run instructions

There's no application to launch: running a project means running its tests. Clone the repo, then
start each set of commands from the repo root.

```bash
git clone https://github.com/FrankCyberFella/Using-AI-For-TDD-Demo-Master.git
cd Using-AI-For-TDD-Demo-Master
```

### Java (JDK 21+, Maven 3.9+)

```bash
cd java
mvn test              # run the tests
mvn checkstyle:check  # check style
```

### Python (3.11+)

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest                           # run the tests
ruff check .                     # check style
```

### C# (.NET 10 SDK)

```bash
cd csharp
dotnet test                        # run the tests
dotnet format --verify-no-changes  # check style
```

### JavaScript (Node.js 20+)

```bash
cd javascript
npm install   # first time only
npm test      # run the tests
npm run lint  # check style
```

### What to expect

On `main` there are no tests yet, so running none is correct. `pytest` exits with code 5, and C# may
print "No test is available".

To see the finished version of exercise 1, switch branches and run the same test command. Each
language reports 19 passing tests.

```bash
git switch answer-key
```

## Maintaining

`BUSINESS_RULES.md`, `CONTEXT.md` and `docs/NAVIGATOR_CARD.md` are intentionally copied into each
folder so a folder can be used on its own. Apply any change to all four.
