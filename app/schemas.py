import datetime

from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    description: str = Field(min_length=1)
    category: str
    date: datetime.date
    currency: str = "BRL"


class ExpenseRead(ExpenseCreate):
    id: int
