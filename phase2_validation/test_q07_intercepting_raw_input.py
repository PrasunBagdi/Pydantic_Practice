"""
Q07 · Intercepting raw input (model_validator before)
Task: Signup that renames legacy keys (user, pwd) without mutating the caller's dict.
"""

import pytest
from pydantic import BaseModel, model_validator, ValidationError

# solution
class Signup(BaseModel):
    username: str
    password: str

    @model_validator(mode="before")
    @classmethod
    def change_field(cls, data):
        if isinstance(data, dict):
            data = data.copy()
            if "pwd" in data:
                data["password"] = data.pop("pwd")
            if "user" in data:
                data["username"] = data.pop("user")
        return data

# test
def test_q07():
    legacy = {"user": "alice", "pwd": "secret"}
    s = Signup.model_validate(legacy)
    assert (s.username, s.password) == ("alice", "secret")
    assert legacy == {"user": "alice", "pwd": "secret"}

    assert Signup(username="bob", password="pw").username == "bob"

    with pytest.raises(ValidationError) as exc:
        Signup.model_validate({"user": "alice"})
    assert exc.value.errors()[0]["loc"] == ("password",)