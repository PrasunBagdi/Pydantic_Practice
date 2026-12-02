"""
Q03 · One validator on several fields
Task: Profile with a strip validator on every field and a blank check on first_name and last_name.
"""

import pytest
from pydantic import BaseModel, field_validator, ValidationError

# solution
class Profile(BaseModel):
    first_name: str
    last_name: str
    bio: str

    @field_validator("*")
    @classmethod
    def strip_white_space(cls, v):
        if isinstance(v, str):
            return v.strip()
        return v

    @field_validator("first_name", "last_name")
    @classmethod
    def blank_check(cls, v:str):
        if not v.strip():
            raise ValueError("must not be blank")
        return v

# test
def test_q03():
    p = Profile(first_name="  Al ", last_name=" Bo", bio="  hi  ")
    assert (p.first_name, p.last_name, p.bio) == ("Al", "Bo", "hi")

    bad_inputs = [
        dict(first_name="   ", last_name="Bo", bio="x"),    # only whitespace -> blank after stripping
        dict(first_name="Al", last_name="", bio="x"),
    ]
    for bad in bad_inputs:
        with pytest.raises(ValidationError):
            Profile(**bad)