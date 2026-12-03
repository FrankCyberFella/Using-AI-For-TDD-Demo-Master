"""Exercise 3 in BUSINESS_RULES.md."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class OrderResult:
    is_success: bool
    final_amount: Decimal
    message: str


class OrderProcessor:
    def process_order(
        self, amount: Decimal | None, state: str, is_member: bool, loyalty_years: int
    ) -> OrderResult:
        raise NotImplementedError("Not implemented yet")
