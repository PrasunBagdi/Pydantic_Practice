"""
Q04 · Lists and dicts of models
Task: Inventory with a list of Item and a dict mapping warehouse name to Item.
"""

import pytest
from pydantic import BaseModel, ValidationError

# solution
class Item(BaseModel):
    sku: str
    price: float

class Inventory(BaseModel):
    items: list[Item]
    by_warehouse: dict[str, Item]

# test
def test_q04():
    inv = Inventory(
        items=[{"sku": "A1", "price": 9.99}, {"sku": "B2", "price": 4.5}],
        by_warehouse={"north": {"sku": "A1", "price": 9.99}},
    )
    assert all(isinstance(i, Item) for i in inv.items)
    assert isinstance(inv.by_warehouse["north"], Item)

    with pytest.raises(ValidationError) as exc:
        Inventory(
            items=[{"sku": "A1", "price": 9.99}, {"sku": "B2", "price": "abc"}],
            by_warehouse={},
        )
    assert exc.value.errors()[0]["loc"] == ("items", 1, "price")