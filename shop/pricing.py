"""Money helpers. All amounts are Decimal to avoid float rounding errors."""

from decimal import ROUND_HALF_UP, Decimal


def round_money(amount: Decimal) -> Decimal:
    """Round to cents, half up (2.345 -> 2.35)."""
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def format_money(amount: Decimal, currency: str = "USD") -> str:
    """Format an amount for display, e.g. Decimal("1234.5") -> "$1,234.50"."""
    symbols = {"USD": "$", "EUR": "€", "GBP": "£"}
    symbol = symbols.get(currency, currency + " ")
    return f"{symbol}{round_money(amount):,.2f}"
