from shop.validators import is_valid_email, is_valid_quantity, normalize_coupon


def test_valid_emails():
    assert is_valid_email("alice@example.com")
    assert is_valid_email("  bob.smith@shop.co.uk ")


def test_invalid_emails():
    assert not is_valid_email("not-an-email")
    assert not is_valid_email("a b@example.com")


def test_quantity_bounds():
    assert is_valid_quantity(1) and is_valid_quantity(99)
    assert not is_valid_quantity(0) and not is_valid_quantity(100)


def test_normalize_coupon():
    assert normalize_coupon(" save10 ") == "SAVE10"
    assert normalize_coupon("x") is None
