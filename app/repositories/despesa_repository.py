from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.models.despesa import Despesa
from app.models.categoria import Categoria

def insert_expense(session: Session, *, descricao, categoria_id, valor, data_pagamento):
    categoria = session.get(Categoria, categoria_id)

    if not categoria:
        raise ValueError(f"Category {categoria_id} not found")

    despesa = Despesa(
        descricao=descricao,
        categoria_id=categoria_id,
        valor=valor,
        data_pagamento=data_pagamento
    )
    session.add(despesa)
    session.flush()

    return despesa

def list_expenses(session: Session, reference: date):
    reference_month_idx = reference.year * 12 + reference.month
    current_month_idx = _month_idx(Despesa.data_pagamento)

    stmt = (
        select(
            Despesa.descricao,
            Categoria.nome.label("categoria"),
            Despesa.valor,
            Despesa.data_pagamento
        )
        .join(Categoria, Despesa.categoria_id == Categoria.categoria_id)
        .where(current_month_idx == reference_month_idx)
    )

    return session.execute(stmt).all()

def _month_idx(col):
    return func.year(col) * 12 + func.month(col)