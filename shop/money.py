from babel.numbers import format_currency


def format_price(amount, currency="INR"):
    return format_currency(amount, currency, locale="en_IN")
