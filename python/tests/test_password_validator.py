import pytest

from tdd_demo.password_validator import PasswordValidator


@pytest.fixture
def validator() -> PasswordValidator:
    return PasswordValidator()


# RED: add one failing test per business rule example, then run the tests.
