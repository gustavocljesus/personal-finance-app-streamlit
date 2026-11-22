from decimal import Decimal
from datetime import date
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import CheckConstraint, Numeric, Date 
from app.database.base import Base

class Renda(Base):
    __tablename__ = "renda"
    __table_args__ = (
        CheckConstraint("valor > 0", name="ck_renda_valor"),
    )

    renda_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    valor: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    data: Mapped[date] = mapped_column(Date, nullable=False)
