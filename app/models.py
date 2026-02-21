from sqlalchemy import String, Boolean, Date, text
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base
from datetime import date
class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(String, nullable=False)
    priority: Mapped[str] = mapped_column(String, default="MEDIUM", nullable=False)
    due_date: Mapped[date] = mapped_column(Date, nullable=False, server_default=text('now()'))
