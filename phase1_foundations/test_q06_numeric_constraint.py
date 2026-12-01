"""
Q06 · Numeric constraints
Task: Product with price greater than 0, discount 0 to 100 inclusive, and non-negative stock.
"""

import pytest
from pydantic import BaseModel, Field, ValidationError

# solution
class Product(BaseModel):
    price: float = Field(gt=0)
    discount_percent: int = Field(ge=0, le=100)
    stock: int = Field(ge=0, default=0)

# test
def test_q06():
    Product(price=0.01, discount_percent=100)
    Product(price=1, discount_percent=0, stock=0)

    bad_inputs = [
        dict(price=0, discount_percent=10),                 # price must be > 0
        dict(price=5, discount_percent=101),                # too high
        dict(price=5, discount_percent=-1),                 # too low
        dict(price=5, discount_percent=10, stock=-1),       # negative stock
    ]
    for bad in bad_inputs:
        with pytest.raises(ValidationError):
            Product(**bad)