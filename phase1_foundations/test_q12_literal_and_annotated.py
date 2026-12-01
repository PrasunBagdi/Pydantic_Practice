"""
Q12 · Literal and reusable Annotated types
Task: Username and Percentage type aliases, reused in User and Team, plus a Literal role.
"""

import pytest
from typing import Annotated, Literal
from pydantic import BaseModel, Field, ValidationError

# solution
Username = Annotated[str, Field(min_length=3, max_length=20)]
Percentage = Annotated[float, Field(ge=0, le=100)]
Roles = Literal["admin", "user", "guest"]

class User(BaseModel):
    username: Username
    role: Roles = "user"

class Team(BaseModel):
    owner: Username
    progress: Percentage = 0

# test
def test_q12():
    assert User(username="alice").role == "user"
    assert Team(owner="alice", progress=100).progress == 100

    failing_calls = [
        lambda: User(username="alice", role="superuser"),    # role not allowed
        lambda: User(username="al"),                          # too short
        lambda: Team(owner="al"),                             # same alias, same rule
        lambda: Team(owner="alice", progress=101),
    ]
    for call in failing_calls:
        with pytest.raises(ValidationError):
            call()