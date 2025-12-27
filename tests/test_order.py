from shop import Order
import pytest


@pytest.fixture
def default_price():
    return Order(price=100, discount=0)

@pytest.mark.positive
def test_price_without_discount(default_price):
    assert default_price.final_price() == 100

@pytest.mark.positive
@pytest.mark.parametrize("discount, expected_result",[
    (10,90),
    (50,50),
    (100,0)
])
def test_price_with_discount(discount,expected_result):
    price = Order(price=100,discount=discount)
    assert price.final_price() == expected_result

@pytest.mark.negative
@pytest.mark.parametrize("price, discount, expected_error, expected_text_error", [
    (-1, 50, ValueError, "Price cannot be negative"),
    (100, -1, ValueError, "Invalid discount"),
    (200, 150, ValueError, "Invalid discount")
])
def test_check_error(price, discount, expected_error, expected_text_error):
    with pytest.raises(expected_error) as excinfo:
        order = Order(price=price,discount=discount)
        order.final_price()
    assert expected_text_error in str(excinfo.value)