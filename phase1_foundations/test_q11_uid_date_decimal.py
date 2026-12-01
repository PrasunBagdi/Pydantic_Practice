"""
Q11 · UUID, datetime, date, Decimal
Task: Transaction model that parses all four types from strings.
"""

import pytest
from uuid import UUID
from decimal import Decimal
from datetime import datetime, date
from pydantic import BaseModel, ValidationError

# solution
class Transaction(BaseModel):
    identity: UUID
    amount: Decimal
    created_at: datetime
    due_date: date

# test
def test_q11():
    tx = Transaction(
        identity="550e8400-e29b-41d4-a716-446655440000",
        amount="19.99",
        created_at="2024-01-15T10:30:00",
        due_date="2024-02-01",
    )
    assert isinstance(tx.identity, UUID)
    assert tx.amount == Decimal("19.99")
    assert tx.created_at == datetime(2024, 1, 15, 10, 30)
    assert tx.due_date == date(2024, 2, 1)

    with pytest.raises(ValidationError):
        Transaction(id="nope", amount="19.99", created_at="2024-01-15T10:30:00", due_date="2024-02-01")