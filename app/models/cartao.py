from sqlalchemy import CheckConstraint, SmallInteger, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class Cartao(Base):
    __tablename__ = "cartao"
    __table_args__ = (
        CheckConstraint("data_fechamento BETWEEN 1 AND 31", name="ck_cartao_data_fechamento"),
    )

    cartao_id: Mapped[int] = mapped_column(SmallInteger, primary_key=True, autoincrement=True)
    instituicao: Mapped[str] = mapped_column(String(255), nullable=False)
    data_fechamento: Mapped[int] = mapped_column(Integer, nullable=False)  