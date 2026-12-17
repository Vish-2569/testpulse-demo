import pytest

from shop import Cart


def test_empty_cart():
    assert Cart().total() == 0


def test_total_includes_quantities_and_multiple_items():
    cart = Cart()
    cart.add_item("Tea", 2.50, 3)
    cart.add_item("Milk", 1, 1)
    assert cart.total() == 8.50


def test_remove_item_removes_all_units_of_that_item():
    cart = Cart()
    cart.add_item("Tea", 2, 1)
    cart.add_item("Tea", 2, 2)
    cart.add_item("Milk", 1, 1)
    assert cart.total() == 7
    cart.remove_item("Tea")
    assert cart.total() == 1


def test_discount_can_be_changed_or_cleared():
    cart = Cart()
    cart.add_item("Tea", 4, 2)
    cart.apply_discount(25)
    assert cart.total() == 6
    cart.apply_discount(100)
    assert cart.total() == 0
    cart.apply_discount(0)
    assert cart.total() == 8


def test_negative_price_raises_value_error():
    with pytest.raises(ValueError):
        Cart().add_item("Tea", -1, 1)


def test_negative_quantity_raises_value_error():
    with pytest.raises(ValueError):
        Cart().add_item("Tea", 2, -1)


@pytest.mark.parametrize("percent", [-1, 101])
def test_out_of_range_discount_raises_value_error(percent):
    with pytest.raises(ValueError):
        Cart().apply_discount(percent)
