"""
Q09 · title and description
Task: Product whose name and price carry a title and description.
"""

from pydantic import BaseModel, Field

# solution
class Product(BaseModel):
    name: str = Field(
        title="Product Name",
        description="Display name shown to customers."
    )
    price: float = Field(
        gt=0,
        title="Product Price",
        description="Unit price in USD, must be positive."
    )

# test
def test_q09():
    schema = Product.model_json_schema()
    assert schema["properties"]["name"]["title"] == "Product Name"
    assert schema["properties"]["price"]["description"] == "Unit price in USD, must be positive."
    assert schema["properties"]["price"]["exclusiveMinimum"] == 0