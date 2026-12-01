"""
Q05 · default_factory
Task: Task model with an auto UUID, a per-instance tags list, and created_at set at creation.
"""

import uuid
from datetime import datetime
from pydantic import BaseModel, Field

# solution
class Task(BaseModel):
    title: str
    identity: uuid.UUID = Field(default_factory=uuid.uuid4)
    tags: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)

# test
def test_q05():
    t1, t2 = Task(title="a"), Task(title="b")
    t1.tags.append("urgent")
    assert t2.tags == []
    assert t1.identity != t2.identity
    assert isinstance(t1.created_at, datetime)