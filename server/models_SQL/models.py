from sqlalchemy.orm import Mapped, DeclarativeBase, mapped_column, relationship
from enum import Enum 
from sqlalchemy import Enum as SAEnum
from sqlalchemy import String, ForeignKey


class Base(DeclarativeBase):
    pass

class Status(str, Enum):
    PENDING = "pending"
    FAILED = "failed"
    OK = "ok"

class Payment(Base):
    __tablename__='payment'
    id: Mapped[int] = mapped_column(primary_key=True)
    status: Mapped[Status] = mapped_column(SAEnum(Status), default=Status.PENDING)
    number_card: Mapped[str] = mapped_column(ForeignKey('card.number_card'), nullable=False)
    
    card: Mapped['Card'] = relationship(back_populates='payments')


class Client(Base):
    __tablename__ = 'client'
    id: Mapped[int] = mapped_column(primary_key=True)
    login: Mapped[str] = mapped_column(String(48), nullable=False, unique=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    card_id: Mapped[int | None] = mapped_column(ForeignKey('card.id'), nullable=True, default=None)

    card: Mapped['Card'] = relationship(back_populates='clients')

class Card(Base):
    __tablename__ = "card"
    id: Mapped[int] = mapped_column(primary_key=True)
    number_card: Mapped[str] = mapped_column(String(16), nullable=False, unique=True)
    ccv: Mapped[str] = mapped_column(String(3), nullable=False)
    from_date: Mapped[str] = mapped_column(String(2), nullable=False)
    to_date: Mapped[str] = mapped_column(String(2), nullable=False)

    payments: Mapped[list['Payment']] = relationship(back_populates='card')
    clients: Mapped[list['Client']] = relationship(back_populates='card')
    

    
