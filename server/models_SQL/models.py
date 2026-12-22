from sqlalchemy.orm import Mapped, DeclarativeBase, mapped_column
from enum import Enum 
from sqlalchemy import Enum as SAEnum


class Base(DeclarativeBase):
    pass

class Status(str, Enum):
    PENDING = "pending"
    FAILED = "failed"
    OK = "ok"

class Payment(Base):
    __tablename__='Payment'
    id: Mapped[int] = mapped_column(primary_key=True)
    status: Mapped[Status] = mapped_column(SAEnum(Status), default=Status.PENDING)
    