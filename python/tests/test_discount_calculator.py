from decimal import Decimal

import pytest

from tdd_demo.discount_calculator import DiscountCalculator


@pytest.fixture
def calculator() -> DiscountCalculator:
    return DiscountCalculator()


def assert_discount(calculator, expected, cart_total, item_count=1, promo_code=None):
    total = None if cart_total is None else Decimal(cart_total)
    # Comparing text also checks that the result has exactly two decimal places.
    assert str(calculator.calculate_discount(total, item_count, promo_code)) == expected


@pytest.mark.parametrize(
    ("cart_total", "expected"),
    [("49.99", "0.00"), ("50.00", "2.50"), ("99.99", "5.00"), ("100.00", "10.00"),
     ("150.00", "15.00")],
)
def test_volume_discount_tiers(calculator, cart_total, expected):
    assert_discount(calculator, expected, cart_total)


def test_half_a_cent_rounds_up(calculator):
    assert_discount(calculator, "2.51", "50.10")


@pytest.mark.parametrize(
    ("cart_total", "promo_code", "expected"),
    [("19.99", "SAVE10", "0.00"), ("20.00", "SAVE10", "10.00"), ("5.00", "SAVE10", "0.00"),
     ("100.00", "  save10  ", "20.00")],
)
def test_save10_needs_twenty_dollars_and_ignores_case_and_spaces(
    calculator, cart_total, promo_code, expected
):
    assert_discount(calculator, expected, cart_total, promo_code=promo_code)


@pytest.mark.parametrize("promo_code", [None, "", "   ", "SAVE20"])
def test_missing_blank_or_unknown_code_adds_nothing(calculator, promo_code):
    assert_discount(calculator, "10.00", "100.00", promo_code=promo_code)


@pytest.mark.parametrize(
    ("cart_total", "item_count"),
    [("0.00", 1), ("-100.00", 1), ("100.00", 0), ("100.00", -1), (None, 1)],
)
def test_no_discount_for_invalid_input(calculator, cart_total, item_count):
    assert_discount(calculator, "0.00", cart_total, item_count, "SAVE10")
