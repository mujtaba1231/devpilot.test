"""Input validation helpers."""

import re

_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+$")
_COUPON = re.compile(r"^[A-Z0-9]{4,12}$")


def is_valid_email(email: str) -> bool:
    """Return True if `email` looks like an email address."""
    return bool(_EMAIL.match(email.strip()))


def is_valid_quantity(quantity: int) -> bool:
    """Quantities must be whole numbers between 1 and 99."""
    return isinstance(quantity, int) and 1 <= quantity <= 99


def normalize_coupon(code: str) -> str | None:
    """Upper-case and validate a coupon code; None if invalid."""
    code = code.strip().upper()
    return code if _COUPON.match(code) else None
