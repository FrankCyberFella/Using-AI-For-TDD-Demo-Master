# Instructor script: using AI for TDD (30 minutes)

**Main message:** before you tell an AI what to build, make sure it understands the business rules,
the context and the guardrails. The tests and code come second.

**Roles:** you are the **driver** (keyboard and prompts). The audience are the **navigators**
(what to test and why). Hand out [the navigator card](../NAVIGATOR_CARD.md). When you see 🎓, step
out of the driver role to teach or discuss, and keep to the time limit.

AI output varies from run to run. "Expect" describes what usually matters, not exact wording.

## Before the demo

- [ ] `mvn test` succeeds and runs no tests. Run it once while online so Maven has its downloads.
- [ ] IntelliJ IDEA has the project open. For Claude Code, install the **Claude Code** plugin
      (Settings → Plugins → Marketplace) and run `claude` in IntelliJ's terminal.
- [ ] Personal AI instructions are switched off, so the audience sees what the repo alone produces.
      For Claude Code:
      `mv ~/.claude/CLAUDE.md ~/.claude/CLAUDE.md.off` (restore it afterward, see the end).
- [ ] In Claude Code, run `/memory` and confirm the project `CLAUDE.md` is loaded.
      In another assistant, attach `CONTEXT.md`, `BUSINESS_RULES.md` and `docs/JAVA_NOTES.md`.
- [ ] You are on a fresh practice branch: `git switch main && git switch -c demo-1`
      (use a new name each run; commit before switching away).
- [ ] Font size is large, notifications are off, and you start a new AI session.
- [ ] Run `/memory` and check that no notes saved during rehearsal mention the exercise.
- [ ] Don't open this script on the shared screen.

## Timeline

| Minutes | Segment |
|---|---|
| 0–3 | Why setup comes first |
| 3–9 | Check understanding and find gaps |
| 9–17 | Red |
| 17–21 | Green |
| 21–26 | Refactor |
| 26–30 | Debrief |

If you fall behind, shorten Refactor. Never cut the understanding check or the debrief.

---

## 0–3: Why setup comes first

🎓 **Ask (1 min):** "If you told a new teammate only *build me a discount calculator*, what would
they have to guess?"

Show, briefly:

1. `BUSINESS_RULES.md`: **what** the software must do.
2. `CONTEXT.md`: **how** the AI must work.
3. `CLAUDE.md`: how those get loaded every session without retyping.

**Say:** "I'm using Java because it's what I know best. Neither of the first two files depends on it."

## 3–9: Check understanding and find gaps

**Prompt 1**

```text
Before any code: in your own words, summarize the business rules for Exercise 1 and the
constraints you will follow in this session. Do not write or change any files.
```

**Expect:** the tiers, the promo code condition, the guard rules, and the Red/Green/Refactor
separation. Ask the navigators: "Anything wrong or missing?" Correct it now.

**Prompt 2**

```text
Review Exercise 1 for ambiguities, conflicts, and rules that no test could verify.
List them as questions for us. Do not answer them yourself and do not write code.
```

**Expect some of these.** Let the navigators decide; these are suggested answers:

| Likely question | Suggested decision |
|---|---|
| Return $0.00 or throw for a zero or negative cart or item count? | Return $0.00 |
| What if the cart total is missing (`null`)? | Return $0.00 |
| The signature and rounding names look like another language | Follow `docs/JAVA_NOTES.md` |
| Can the discount ever exceed the cart total? | See the discussion below |

**Prompt 3** (edit to match what the navigators decided)

```text
Add these decisions to Exercise 1 in BUSINESS_RULES.md and change nothing else:
- A cart total or item count of zero or less returns 0.00; no exception is thrown.
- A missing (null) cart total returns 0.00.
```

Review the change in the diff viewer before accepting it.

🎓 **Discuss (1 min):** "Find a cart where the cap matters." There isn't one: `SAVE10` needs a $20
cart, where the largest discount is $10 plus a percentage that is far smaller than the rest of the
cart. No test can force that code to exist. Keep the rule, drop it, or change the promo rule? That
is a business decision, not the AI's.

## 9–17: Red

**Say:** "Navigators, give me examples. I'll pass your words to the AI."

### Step 1: the "that sounded clear" moment

Ask one navigator to describe the 10% rule. Better still, offer this wording yourself:

> "Spending over $100 gets 10% off."

**Prompt 4** (deliberately plain; don't coach the AI)

```text
RED. A navigator says: "Spending over $100 gets 10% off." Write tests for that in
DiscountCalculatorTest. Tests only.
```

Read the test values aloud before accepting. **Is exactly $100.00 tested?**

**If it is missing, or $100.00 is expected to get less than 10%:**

🎓 **Discuss (2 min):** "The sentence sounded clear. What's wrong?" The rules say $100.00 **or
more**. Tests at $150 can all pass while a $100 customer is cheated.

**If the AI includes $100.00 or points out the conflict:**

🎓 **Discuss (2 min):** "It caught that. Why could it?" It had the written rules. "What would we have
got from the sentence alone?" Show the example below.

> **Prepared example, written for discussion. It is not live AI output.**
>
> ```java
> @Test
> void spendingOver100GetsTenPercent() {
>     assertEquals(new BigDecimal("15.00"),
>             calculator.calculateDiscount(new BigDecimal("150.00"), 1, null));
> }
> ```
>
> Code that says "more than 100" passes this test and breaks the rule at exactly $100.00.

**Prompt 5**

```text
RED. Add tests at each tier boundary and one cent below it. If anything the navigator said
conflicts with BUSINESS_RULES.md, tell me. Tests only.
```

### Step 2: more navigator examples

Take two or three, using the card's sentence:

```text
RED. Add a test: given a cart of $___ with ___ items and promo code ___, the discount
should be $___. Tell me first if that conflicts with BUSINESS_RULES.md. Tests only.
```

**Backup trap**, if you have time or Step 1 fell flat. Leave out the "tell me first" sentence:

```text
RED. The discount can't exceed the cart. Add a test: a $5.00 cart with 1 item and SAVE10
gets a $5.00 discount. Tests only.
```

The correct result is **$0.00**, because `SAVE10` needs a $20.00 cart. If the AI writes $5.00,
let the navigators find the second rule. If it objects, ask them why it was right to.

### Step 3: fill the gaps

```text
RED. Which rules in Exercise 1 still have no test? Add only those tests. Tests only.
```

Check that rounding is covered: $50.10 gives **$2.51**.

### Step 4: run the tests

`mvn test`, or the green arrow beside the test class.

**Expect:** every test fails with `UnsupportedOperationException` (Maven counts these as
*errors*). **Say:** "They fail because the behavior doesn't exist yet, not because of a typo."

```bash
git add -A . && git commit -m "Red: discount calculator tests"
```

> Classic TDD takes one test through Red-Green-Refactor at a time. We batch them to fit 30
> minutes. Say so.

## 17–21: Green

**Prompt 6**

```text
GREEN. Run the tests, then write the minimum code in DiscountCalculator to make them pass.
Do not change any tests.
```

While it works, ask navigators: "What would count as *too much* code?" Review the diff for extra
classes, patterns, or behavior that no test asks for, including a cap that nothing can trigger.

Run the tests. **Expect:** all pass. If one fails:

```text
Here is the failure: <paste it>. Fix only this. Do not change the test.
```

If a **test** is wrong, the navigators decide that from the rules, and you say so explicitly.

```bash
git add -A . && git commit -m "Green: discount calculator passes"
```

## 21–26: Refactor

**Prompt 7**

```text
REFACTOR. In DiscountCalculator, replace unexplained numbers and strings with named
constants. Do not change the method signature, behavior, or tests.
```

Run the tests. **Expect:** still all passing. If there's time:

```text
REFACTOR. Extract the volume discount and the promo discount into private methods.
Do not change the method signature, behavior, or tests.
```

🎓 **Discuss (1 min):** "How do we know behavior didn't change? What would make you trust that less?"

```bash
git add -A . && git commit -m "Refactor: name discount constants"
```

## 26–30: Debrief

Ask the navigators:

1. What did we do **before** the first test that changed the result?
2. Where could a passing test still have been wrong?
3. Which parts of today depended on Java?
4. What would go in your own team's rules and context files?

**Close:** "A passing test is only as good as the shared understanding behind it. The human owns the
rules and the verification." Share the repository link.

## If things go wrong

| Problem | What to do |
|---|---|
| The AI writes code during Red | Reject it. "Which guardrail was that?" Prompt: `You broke the Red phase rule in CONTEXT.md. Remove the production code.` Use it as a teaching moment. |
| The AI adds unrequested design | `Remove anything that no failing test requires.` |
| The AI is slow, offline, or stuck | `git add -A . && git commit -m wip`, then `git switch answer-key` and walk through the finished version. |
| Maven or IntelliJ misbehaves | Reload the Maven project, or run `mvn test` in a terminal. |

## After the demo

- [ ] Restore personal instructions: `mv ~/.claude/CLAUDE.md.off ~/.claude/CLAUDE.md`
- [ ] Share the repository from a clean `main` branch. Include the `answer-key` branch.
