"""
Q08 · Aliases
Task: ApiUser that reads camelCase input keys into snake_case attributes.
"""

import pytest
from pydantic import BaseModel, Field, ValidationError

# solution
class ApiUser(BaseModel):
    first_name: str = Field(alias="firstName")
    last_name: str = Field(alias="lastName")
    is_active: bool = Field(alias="isActive")

# test
def test_q08():
    u = ApiUser(firstName="Alice", lastName="Smith", isActive=True)
    assert u.first_name == "Alice"

    d = {"firstName": "A", "lastName": "B", "isActive": False}
    assert ApiUser.model_validate(d).is_active is False

    # Preview of Phase 3: dumping back out under the aliases
    assert u.model_dump(by_alias=True) == {"firstName": "Alice", "lastName": "Smith", "isActive": True}

    # By default, the Python attribute names are NOT accepted as input
    with pytest.raises(ValidationError):
        ApiUser(first_name="Alice", last_name="Smith", is_active=True)