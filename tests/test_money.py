from shop.money import format_price


def test_format_price_defaults_to_inr():
    assert format_price(1250) == "₹1,250.00"


def test_format_price_in_usd():
    assert format_price(19.5, "USD") == "$19.50"
