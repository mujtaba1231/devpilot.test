from decimal import Decimal

import pytest

from shop.cart import Cart


def make_cart() -> Cart:
    cart = Cart()
    cart.add_item("A1", "Notebook", Decimal("4.50"), 2)
    cart.add_item("B2", "Pen", Decimal("1.25"), 4)
    return cart


def test_subtotal_and_count():
    cart = make_cart()
    assert cart.subtotal == Decimal("14.00")
    assert cart.item_count == 6


def test_adding_same_sku_increases_quantity():
    cart = make_cart()
    cart.add_item("A1", "Notebook", Decimal("4.50"), 1)
    assert cart.items["A1"].quantity == 3


def test_remove_partial_and_whole_line():
    cart = make_cart()
    cart.remove_item("B2", 1)
    assert cart.items["B2"].quantity == 3
    cart.remove_item("B2")
    assert "B2" not in cart.items


def test_remove_missing_sku_raises():
    with pytest.raises(KeyError):
        make_cart().remove_item("nope")


def test_invalid_quantity_rejected():
    with pytest.raises(ValueError):
        Cart().add_item("A1", "Notebook", Decimal("4.50"), 0)


def test_discount_and_tax():
    cart = make_cart()
    cart.apply_discount(Decimal("10"))
    cart.tax_rate = Decimal("0.08")
    assert cart.discount_amount == Decimal("1.40")
    assert cart.tax_amount == Decimal("1.01")
    assert cart.total == Decimal("13.61")


def test_apply_discount_invalid_range_raises():
    cart = make_cart()
    with pytest.raises(ValueError):
        cart.apply_discount(Decimal("-1"))
    with pytest.raises(ValueError):
        cart.apply_discount(Decimal("101"))
