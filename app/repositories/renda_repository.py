from datetime import date
from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.models.renda import Renda

def insert_income(session: Session, *, valor, data):
    renda = Renda(
        valor=valor,
        data=data
    )

    session.add(renda)
    session.flush()

    return renda

def list_incomes(session: Session):
    stmt = select(
        Renda.valor,
        Renda.data
    )

    return session.execute(stmt).all()

def get_monthly_income(session: Session, reference: date):
    reference_month_idx = reference.year * 12 + reference.month
    current_month_idx = _month_idx(Renda.data)

    stmt = select(
        Renda.valor,
    ).where(reference_month_idx == current_month_idx)

    return session.execute(stmt).scalar_one_or_none() or Decimal("0")

def _month_idx(col):
    return func.year(col) * 12 + func.month(col)