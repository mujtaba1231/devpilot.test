# devpilot.test

A small sample shop library used to try out the DevPilot AI agent.

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
ruff check .
```

## Modules
- `shop/cart.py` — shopping cart: add/remove items, subtotal, discounts, tax.
- `shop/validators.py` — input validation (email, quantity, coupon codes).
- `shop/pricing.py` — money helpers (rounding, formatting).
