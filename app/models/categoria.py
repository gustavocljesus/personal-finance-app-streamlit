from sqlalchemy import SmallInteger, String
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class Categoria(Base):
    __tablename__ = "categoria"

    categoria_id: Mapped[int] = mapped_column(SmallInteger, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(255), nullable=False) 