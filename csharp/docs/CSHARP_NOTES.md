# C# notes

`BUSINESS_RULES.md` and `CONTEXT.md` apply to any language. This file holds only the C# choices.

- .NET 10, xUnit.
- Money is `decimal`. Use the `m` suffix (`19.99m`), never `double`.
- Currency values are rounded to 2 decimal places with `MidpointRounding.AwayFromZero`.
- Methods are PascalCase: `CalculateDiscount`, `Validate`, `ProcessOrder`.
- Skeleton methods throw `NotImplementedException` until a test drives their implementation.
- Test method names read as plain-language rules that a non-C# reader can check.
