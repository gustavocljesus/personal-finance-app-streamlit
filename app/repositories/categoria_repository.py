from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.categoria import Categoria

def insert_category(session: Session, *, nome) -> Categoria:
    categoria = Categoria(nome=nome)
    
    session.add(categoria)
    session.flush() 

    return categoria

def list_categories(session: Session):
    stmt = select(
        Categoria.categoria_id,
        Categoria.nome
    )

    return session.execute(stmt).all()