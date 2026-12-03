# Java notes

`BUSINESS_RULES.md` and `CONTEXT.md` apply to any language. This file holds only the Java choices.
To run the exercises in another language, replace this file.

- Java 21, Maven, JUnit 5.
- Money is `BigDecimal`. Build values from strings (`new BigDecimal("19.99")`), never from `double`.
- Returned currency values always have 2 decimal places, rounded with `RoundingMode.HALF_UP`.
- Method names are camelCase: `calculateDiscount`, `validate`, `processOrder`.
- Skeleton methods throw `UnsupportedOperationException` until a test drives their implementation.
- Test method names read as plain-language rules, with a `@DisplayName` that a non-Java reader
  can check.
