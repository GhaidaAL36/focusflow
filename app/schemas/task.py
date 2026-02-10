from pydantic import BaseModel, Field
from uuid import uuid4, UUID
from datetime import date as DateType

class Task(BaseModel):
    id: UUID = Field(default_factory=uuid4) 
    title: str
    completed: bool = False
    date: DateType = Field(default_factory=DateType.today)
