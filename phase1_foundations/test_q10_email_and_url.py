"""
Q10 · EmailStr and HttpUrl
Task: Contact with a valid email and an http/https-only website.
"""

import pytest
from pydantic import BaseModel, EmailStr, HttpUrl, ValidationError

# solution
class Contact(BaseModel):
    email: EmailStr
    website: HttpUrl

# test
def test_q10():
    ct = Contact(email="a@b.com", website="https://example.com/about")
    assert ct.website.host == "example.com" and ct.website.scheme == "https"

    bad_inputs = [
        dict(email="not-an-email", website="https://example.com"),
        dict(email="a@b.com", website="ftp://files.example.com"),    # wrong scheme
    ]
    for bad in bad_inputs:
        with pytest.raises(ValidationError):
            Contact(**bad)