from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.assinatura import Assinatura
from app.models.cartao import Cartao
from app.models.categoria import Categoria

def insert_subscription(session: Session, *, cartao_id, descricao, categoria_id,
                        valor, data_inicio, data_fim = None) -> Assinatura:
    cartao = session.get(Cartao, cartao_id)
    categoria = session.get(Categoria, categoria_id)
    
    if cartao is None:
        raise ValueError(f"Card {cartao_id} not found")
    elif categoria is None:
        raise ValueError(f"Category {categoria_id} not found")
    
    assinatura = Assinatura(
        cartao_id=cartao_id,
        descricao=descricao,
        categoria_id=categoria_id,
        valor=valor,
        data_inicio=data_inicio
    )

    session.add(assinatura)
    session.flush()

    return assinatura

def list_subscriptions(session: Session):
    stmt = (
        select(
            Assinatura.descricao,
            Categoria.nome.label("categoria"),
            Cartao.instituicao.label("cartao"),
            Assinatura.valor 
        )
        .join(Categoria, Assinatura.categoria_id == Categoria.categoria_id)
        .join(Cartao, Assinatura.cartao_id == Cartao.cartao_id)
        .where(Assinatura.data_fim.is_(None))
    )

    return session.execute(stmt).all()