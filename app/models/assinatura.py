from decimal import Decimal
from datetime import date
from sqlalchemy import SmallInteger, CheckConstraint, ForeignKey, String, Numeric, Date
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class Assinatura(Base):
    __tablename__ = "assinatura"
    __table_args__ = (
        CheckConstraint("valor > 0", name="ck_assinatura_valor"),
        CheckConstraint("data_fim IS NULL OR data_fim >= data_inicio",
                        name="ck_assinatura_data_fim")
    )

    assinatura_id: Mapped[int] = mapped_column(SmallInteger, primary_key=True, autoincrement=True)
    cartao_id: Mapped[int] = mapped_column(SmallInteger, ForeignKey("cartao.cartao_id"), nullable=False)
    descricao: Mapped[str] = mapped_column(String(255), nullable=False)
    categoria_id: Mapped[int] = mapped_column(SmallInteger, ForeignKey("categoria.categoria_id"), nullable=False)
    valor: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    data_inicio: Mapped[date] = mapped_column(Date, nullable=False)
    data_fim: Mapped[date] = mapped_column(Date, nullable=True)
