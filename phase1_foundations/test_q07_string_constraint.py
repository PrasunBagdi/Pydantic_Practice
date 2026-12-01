"""
Q07 · String constraints
Task: Account with username length 3 to 20, password of at least 8 characters, and a 5-digit zip.
"""

import pytest
from pydantic import BaseModel, Field, ValidationError

# solution
class Account(BaseModel):
    username: str = Field(min_length=3, max_length=20)
    password: str = Field(min_length=8)
    zip_code: str = Field(pattern=r"^\d{5}$")

# test
def test_q07():
    Account(username="alice", password="longenough", zip_code="12345")

    bad_inputs = [
        dict(username="al", password="longenough", zip_code="12345"),        # too short
        dict(username="a" * 21, password="longenough", zip_code="12345"),    # too long
        dict(username="alice", password="short", zip_code="12345"),          # password too short
        dict(username="alice", password="longenough", zip_code="1234"),      # 4 digits
        dict(username="alice", password="longenough", zip_code="abcde"),     # not digits
    ]
    for bad in bad_inputs:
        with pytest.raises(ValidationError):
            Account(**bad)