import pytest

from tdd_demo.order_processor import OrderProcessor


@pytest.fixture
def processor() -> OrderProcessor:
    return OrderProcessor()


# RED: add one failing test per business rule example, then run the tests.
