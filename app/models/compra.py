from decimal import Decimal
from datetime import date

from sqlalchemy import CheckConstraint, SmallInteger, Integer, String, Date, Numeric, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base



class Compra(Base):
    __tablename__ = "compra"
    __table_args__ = (
        CheckConstraint("valor_total > 0", name="ck_valor_total"),
        CheckConstraint("numero_parcelas > 0", name="ck_numero_parcelas"),
        CheckConstraint("primeira_fatura >= data_compra", name="ck_primeira_fatura")
    )

    compra_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cartao_id: Mapped[int] = mapped_column(SmallInteger, ForeignKey("cartao.cartao_id"), nullable=False)
    descricao: Mapped[str] = mapped_column(String(255), nullable=False)
    categoria_id: Mapped[int] = mapped_column(SmallInteger, ForeignKey("categoria.categoria_id"), nullable=False)
    valor_total: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    numero_parcelas: Mapped[int] = mapped_column(Integer, nullable=False)
    data_compra: Mapped[date] = mapped_column(Date, nullable=False)
    primeira_fatura: Mapped[date] = mapped_column(Date, nullable=False)