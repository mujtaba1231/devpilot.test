from decimal import Decimal

from shop.pricing import format_money, round_money


def test_round_half_up():
    assert round_money(Decimal("2.345")) == Decimal("2.35")


def test_format_money():
    assert format_money(Decimal("1234.5")) == "$1,234.50"
    assert format_money(Decimal("3"), "EUR") == "€3.00"
