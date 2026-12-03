"""Exercise 1 in BUSINESS_RULES.md."""

from decimal import Decimal


class DiscountCalculator:
    def calculate_discount(
        self, cart_total: Decimal | None, item_count: int, promo_code: str | None
    ) -> Decimal:
        raise NotImplementedError("Not implemented yet")
