"""
Q03 · Nested models
Task: Address model and a Customer model that holds an Address.
"""

import pytest
from pydantic import BaseModel, ValidationError

# solution
class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class Customer(BaseModel):
    name: str
    address: Address

# test
def test_q03():
    c = Customer(
        name="Alice",
        address={"street": "1 Main St", "city": "Springfield", "zip_code": "00000"},
    )
    assert isinstance(c.address, Address) and c.address.city == "Springfield"

    with pytest.raises(ValidationError) as exc:
        Customer(name="Alice", address={"street": "1 Main St", "zip_code": "00000"})
    assert exc.value.errors()[0]["loc"] == ("address", "city")