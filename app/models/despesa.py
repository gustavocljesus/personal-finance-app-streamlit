from decimal import Decimal
from datetime import date
from sqlalchemy import CheckConstraint, SmallInteger, Numeric, String, Date
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class Despesa(Base):
    __tablename__ = "despesa"
    __table_args__ = (
        CheckConstraint("valor > 0", name="ck_despesa_valor"),
    )

    despesa_id: Mapped[int] = mapped_column(SmallInteger, primary_key=True, autoincrement=True)
    descricao: Mapped[str] = mapped_column(String(255), nullable=False)
    categoria_id: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    valor: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    data_pagamento: Mapped[date] = mapped_column(Date, nullable=False)