"""A minimal shopping cart."""

from dataclasses import dataclass, field
from decimal import Decimal

from shop.pricing import round_money
from shop.validators import is_valid_quantity


@dataclass
class CartItem:
    sku: str
    name: str
    unit_price: Decimal
    quantity: int = 1

    @property
    def line_total(self) -> Decimal:
        return self.unit_price * self.quantity


@dataclass
class Cart:
    items: dict[str, CartItem] = field(default_factory=dict)
    discount_percent: Decimal = Decimal("0")
    tax_rate: Decimal = Decimal("0")

    def add_item(self, sku: str, name: str, unit_price: Decimal, quantity: int = 1) -> None:
        """Add an item; adding an existing SKU increases its quantity."""
        if not is_valid_quantity(quantity):
            raise ValueError(f"invalid quantity: {quantity}")
        if unit_price < 0:
            raise ValueError("unit_price must not be negative")
        if sku in self.items:
            self.items[sku].quantity += quantity
        else:
            self.items[sku] = CartItem(sku, name, unit_price, quantity)

    def remove_item(self, sku: str, quantity: int | None = None) -> None:
        """Remove `quantity` units of a SKU, or the whole line when quantity is None."""
        if sku not in self.items:
            raise KeyError(sku)
        if quantity is None or quantity >= self.items[sku].quantity:
            del self.items[sku]
        else:
            self.items[sku].quantity -= quantity

    def apply_discount(self, percent: Decimal) -> None:
        """Apply a percentage discount to the whole cart."""
        d_percent = Decimal(percent)
        if not (Decimal("0") <= d_percent <= Decimal("100")):
            raise ValueError("discount percent must be between 0 and 100")
        self.discount_percent = d_percent

    @property
    def item_count(self) -> int:
        return sum(i.quantity for i in self.items.values())

    @property
    def subtotal(self) -> Decimal:
        return round_money(sum((i.line_total for i in self.items.values()), Decimal("0")))

    @property
    def discount_amount(self) -> Decimal:
        return round_money(self.subtotal * self.discount_percent / 100)

    @property
    def tax_amount(self) -> Decimal:
        return round_money((self.subtotal - self.discount_amount) * self.tax_rate)

    @property
    def total(self) -> Decimal:
        return round_money(self.subtotal - self.discount_amount + self.tax_amount)
