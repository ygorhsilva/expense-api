import datetime

from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Expense(Base):
    __tablename__ = "expenses"

    id: Mapped[int] = mapped_column(primary_key=True)
    amount: Mapped[float]
    description: Mapped[str] = mapped_column(String(255))
    category: Mapped[str] = mapped_column(String(100))
    date: Mapped[datetime.date]
    currency: Mapped[str] = mapped_column(String(3), default="BRL")
