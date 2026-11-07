from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.cartao import Cartao

def insert_card(session: Session, *, instituicao, data_fechamento) -> Cartao:
    cartao = Cartao(instituicao=instituicao, data_fechamento=data_fechamento)
    
    session.add(cartao)
    session.flush() 

    return cartao

def list_cards(session: Session):
    stmt = select(
        Cartao.cartao_id,
        Cartao.instituicao,
        Cartao.data_fechamento
    )

    return session.execute(stmt).all()
