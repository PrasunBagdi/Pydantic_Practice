"""
Q06 · Exactly one of two fields
Task: UserFilter that requires exactly one of user_id or email.
"""

import pytest
from pydantic import BaseModel, model_validator, ValidationError

# solution
class UserFilter(BaseModel):
    user_id: int | None = None
    email: str | None = None

    @model_validator(mode="after")
    def check_field(self):
        provided = [f for f in (self.user_id, self.email) if f is not None]
        if len(provided) != 1:
            raise ValueError("provide exactly one of user_id or email")
        return self

# test
def test_q06():
    assert UserFilter(user_id=1).user_id == 1
    assert UserFilter(email="a@b.com").email == "a@b.com"

    for bad in [dict(), dict(user_id=1, email="a@b.com")]:
        with pytest.raises(ValidationError) as exc:
            UserFilter(**bad)
        assert "exactly one" in str(exc.value)

    assert UserFilter(user_id=0).user_id == 0