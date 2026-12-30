
import pytest

from scanner.validator import validate_product_id


@pytest.mark.parametrize(
    "value",
    [1, 2, 99, "123", "0"]
)
def test_valid_product_ids(value):
    assert validate_product_id(value) is True


@pytest.mark.parametrize(
    "value",
    ["abc", "", None, -1, 1.5, True, False, "12a"]
)
def test_invalid_product_ids(value):
    assert validate_product_id(value) is False
