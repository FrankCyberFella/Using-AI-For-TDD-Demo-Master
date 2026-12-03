import pytest

from tdd_demo.discount_calculator import DiscountCalculator


@pytest.fixture
def calculator() -> DiscountCalculator:
    return DiscountCalculator()


# RED: add one failing test per business rule example, then run the tests.
