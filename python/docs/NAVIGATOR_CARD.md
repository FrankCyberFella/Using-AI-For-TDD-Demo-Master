# Navigator card

You don't need to know the programming language. Your job is to say **what should happen**, clearly enough that the
driver and the AI both understand it.

## Say it as an example

> Given a cart of **$____** with **____ items** and promo code **____**,
> the discount should be **$____**, because **____ (which rule?)**.

## The discount rules

| Cart total | Volume discount |
|---|---|
| Under $50.00 | 0% |
| $50.00 up to, but not including, $100.00 | 5% |
| $100.00 or more | 10% |

- `SAVE10` (any capitals, surrounding spaces ignored) adds $10.00, only if the cart is at least $20.00.
- Any other code, or no code, adds nothing.
- A cart total or item count of zero or less means no discount.
- The discount never exceeds the cart total.
- Money is rounded to cents, with half a cent rounding up.

## Good navigator questions

- What happens exactly **at** the limit? One cent **below** it?
- Did I say "over" when I meant "at least"?
- Does my example run into a second rule?
- What did we assume that nobody wrote down?
- Could this test pass while the behavior is still wrong?
