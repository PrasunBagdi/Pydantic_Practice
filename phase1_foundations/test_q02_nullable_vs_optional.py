"""
Q02 · Nullable vs optional
Task: Profile with a required username, an optional bio, and a required-but-nullable nickname.
"""

import pytest
from pydantic import BaseModel, ValidationError

# solution
class Profile(BaseModel):
    username: str
    bio: str | None = None
    nickname: str | None

# test
def test_q02():
    pr = Profile(username="alice", nickname=None)
    assert pr.bio is None and pr.nickname is None
    assert Profile(username="alice", nickname="Al", bio="Hi").bio == "Hi"

    with pytest.raises(ValidationError) as exc:
        Profile(username="alice")
    assert exc.value.errors()[0]["loc"] == ("nickname",)