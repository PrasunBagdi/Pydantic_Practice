"""
Q01 · Basic field validator (after)
Task: User whose username must be alphanumeric and is normalized to lowercase.
"""

import pytest
from pydantic import BaseModel, field_validator, ValidationError

# solution
class User(BaseModel):
    username: str

    @field_validator("username", mode="after")
    @classmethod
    def name_check(cls, v:str):
        if not v.isalnum():
            raise ValueError("username must be alphanumeric")
        else:
            return v.lower()

# test
def test_q01():
    assert User(username="Alice1").username == "alice1"

    for bad in ["bad name!", "has-dash", ""]:
        with pytest.raises(ValidationError) as exc:
            User(username=bad)
        assert "username must be alphanumeric" in str(exc.value)