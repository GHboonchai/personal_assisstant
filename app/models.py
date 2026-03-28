from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    description: Optional[str] = None
    priority: str = Field(default="medium")
    is_completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.now)
    deadline: Optional[datetime] = None