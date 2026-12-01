"""
Q01 · Required vs default fields
Task: Product model with required name and price, and defaults for quantity and in_stock.
"""

import pytest
from pydantic import BaseModel, ValidationError

# solution
class Product(BaseModel):
    name: str
    price: float
    quantity: int = 0
    in_stock: bool = True

# test
def test_q01():
    p = Product(name="Pen", price=1.5)
    assert p.quantity == 0 and p.in_stock is True
    assert Product(name="Pen", price="2.5").price == 2.5

    with pytest.raises(ValidationError):
        Product(name="Pen")