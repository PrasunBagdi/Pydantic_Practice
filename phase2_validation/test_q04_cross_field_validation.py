"""
Q04 · Cross-field validation
Task: Booking that rejects an end_date which is not strictly after start_date.
"""

import pytest
from datetime import date
from pydantic import BaseModel, model_validator, ValidationError

# solution
class Booking(BaseModel):
    start_date: date
    end_date: date

    @model_validator(mode="after")
    def check_dates(self):
        if self.end_date <= self.start_date:
            raise ValueError("end_date must be after start_date")
        return self

# test
def test_q04():
    Booking(start_date="2024-01-01", end_date="2024-01-02")

    bad_inputs = [
        dict(start_date="2024-01-02", end_date="2024-01-01"),   # reversed
        dict(start_date="2024-01-01", end_date="2024-01-01"),   # same day is not "after"
    ]
    for bad in bad_inputs:
        with pytest.raises(ValidationError) as exc:
            Booking(**bad)
        assert "end_date must be after start_date" in str(exc.value)