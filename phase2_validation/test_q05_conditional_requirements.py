"""
Q05 · Conditional requirements
Task: Shipping that requires an address for delivery and a store_id for pickup.
"""

import pytest
from typing import Literal
from pydantic import BaseModel, model_validator, ValidationError

# solution
class Shipping(BaseModel):
    method: Literal["pickup", "delivery"]
    address: str | None = None
    store_id: str | None = None

    @model_validator(mode="after")
    def check_method(self):
        if (self.method == "delivery") and  (not self.address):
            raise ValueError("address is required for delivery")
        if (self.method == "pickup") and (not self.store_id):
            raise ValueError("store_id is required for pickup")
        return self

# test
def test_q05():
    Shipping(method="delivery", address="1 Main St")
    Shipping(method="pickup", store_id="S1")

    cases = [
        (dict(method="delivery"), "address is required"),
        (dict(method="pickup"), "store_id is required"),
        (dict(method="delivery", store_id="S1"), "address is required"),
    ]
    for bad, msg in cases:
        with pytest.raises(ValidationError) as exc:
            Shipping(**bad)
        assert msg in str(exc.value)