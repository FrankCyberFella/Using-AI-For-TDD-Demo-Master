"""Exercise 1 in BUSINESS_RULES.md."""

from decimal import ROUND_HALF_UP, Decimal

MID_TIER_MINIMUM = Decimal("50.00")
TOP_TIER_MINIMUM = Decimal("100.00")
MID_TIER_RATE = Decimal("0.05")
TOP_TIER_RATE = Decimal("0.10")
PROMO_CODE = "SAVE10"
PROMO_MINIMUM = Decimal("20.00")
PROMO_AMOUNT = Decimal("10.00")
NO_DISCOUNT = Decimal("0")
CENT = Decimal("0.01")


class DiscountCalculator:
    # The rules also cap the discount at the cart total. No valid input can exceed it, so no test
    # can drive that code and it is left out.
    def calculate_discount(
        self, cart_total: Decimal | None, item_count: int, promo_code: str | None
    ) -> Decimal:
        if cart_total is None or cart_total <= 0 or item_count <= 0:
            return self._currency(NO_DISCOUNT)
        return self._currency(
            self._volume_discount(cart_total) + self._promo_discount(cart_total, promo_code)
        )

    def _volume_discount(self, cart_total: Decimal) -> Decimal:
        if cart_total >= TOP_TIER_MINIMUM:
            return cart_total * TOP_TIER_RATE
        if cart_total >= MID_TIER_MINIMUM:
            return cart_total * MID_TIER_RATE
        return NO_DISCOUNT

    def _promo_discount(self, cart_total: Decimal, promo_code: str | None) -> Decimal:
        applies = (
            promo_code is not None
            and promo_code.strip().upper() == PROMO_CODE
            and cart_total >= PROMO_MINIMUM
        )
        return PROMO_AMOUNT if applies else NO_DISCOUNT

    def _currency(self, value: Decimal) -> Decimal:
        return value.quantize(CENT, rounding=ROUND_HALF_UP)
