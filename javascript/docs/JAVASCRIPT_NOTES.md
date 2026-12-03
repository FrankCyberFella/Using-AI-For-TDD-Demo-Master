# JavaScript notes

`BUSINESS_RULES.md` and `CONTEXT.md` apply to any language. This file holds only the JavaScript choices.

- Node.js 20 or newer, ES modules, the built-in `node:test` runner and `node:assert/strict`, ESLint.
- Money goes in and comes out as a `number` of dollars. JavaScript has no decimal type, so
  calculate in whole cents to avoid floating-point errors.
- Returned currency values are rounded to cents, with half a cent rounding up.
- Names are camelCase: `calculateDiscount`, `validate`, `processOrder`.
- Skeleton methods throw `Error("Not implemented yet")` until a test drives their implementation.
- Test names read as plain-language rules that a non-JavaScript reader can check.
