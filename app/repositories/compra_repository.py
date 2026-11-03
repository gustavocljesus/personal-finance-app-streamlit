from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.models.compra import Compra
from app.models.cartao import Cartao
from app.models.categoria import Categoria
from app.services.billing import calculate_first_billing_date
from datetime import date
from collections.abc import Sequence

def insert_purchase(session: Session, *, cartao_id, descricao, categoria_id,
          valor_total, numero_parcelas, data_compra) -> Compra:
    cartao = session.get(Cartao, cartao_id)

    if cartao is None:
        raise ValueError(f"Card {cartao_id} not found")
    
    compra = Compra(
        cartao_id=cartao_id, descricao=descricao, categoria_id=categoria_id,
        valor_total=valor_total, numero_parcelas=numero_parcelas,
        data_compra=data_compra,
        primeira_fatura=calculate_first_billing_date(data_compra, cartao.data_fechamento),
    )

    session.add(compra)
    session.flush() 

    return compra

def list_purchases(session: Session, reference: date, cartao_ids: Sequence[int] | None = None):
    if cartao_ids is not None and not cartao_ids:
        return []
    
    ref_idx = reference.year * 12 + reference.month
    first = _month_idx(Compra.primeira_fatura)
    
    stmt = (
        select(
            Compra.descricao,
            Categoria.nome.label("categoria"),
            Cartao.instituicao.label("cartao"),
            Compra.data_compra,
            (ref_idx - first + 1).label("parcela_atual"),
            Compra.numero_parcelas,
            Compra.valor_total,
        )
        .join(Categoria, Compra.categoria_id == Categoria.categoria_id)
        .join(Cartao, Compra.cartao_id == Cartao.cartao_id)
        .where(first <= ref_idx, ref_idx < first + Compra.numero_parcelas)
    )
    if cartao_ids is not None:
        stmt = stmt.where(Compra.cartao_id.in_(cartao_ids))

    return session.execute(stmt).all()

def _month_idx(col):
    return func.year(col) * 12 + func.month(col)