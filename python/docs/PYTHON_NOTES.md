# Python notes

`BUSINESS_RULES.md` and `CONTEXT.md` apply to any language. This file holds only the Python choices.

- Python 3.11 or newer, pytest, Ruff.
- Money is `decimal.Decimal`. Build values from strings (`Decimal("19.99")`), never from `float`.
- Returned currency values always have 2 decimal places, rounded with `ROUND_HALF_UP`.
- Names are snake_case: `calculate_discount`, `validate`, `process_order`.
- Skeleton methods raise `NotImplementedError` until a test drives their implementation.
- Test function names read as plain-language rules that a non-Python reader can check.
