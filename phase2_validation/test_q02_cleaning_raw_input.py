"""
Q02 · Cleaning raw input (before)
Task: Product whose price string has "$" and "," removed before it is parsed as a float.
"""

import pytest
from pydantic import BaseModel, field_validator, ValidationError

# solution
class Product(BaseModel):
    price: float

    @field_validator("price", mode="before")
    @classmethod
    def format_price(cls, v):
        if isinstance(v, str):
            v = v.replace("$","").replace(",","")
        return v

# test
def test_q02():
    assert Product(price="$1,234.50").price == 1234.5
    assert Product(price=10).price == 10.0

    with pytest.raises(ValidationError):
        Product(price="abc")