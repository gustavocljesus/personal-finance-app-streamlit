from datetime import date
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.cartao import Cartao
from app.repositories.compra_repository import list_purchases
from app.services.billing import invoice_month

def open_invoices(session: Session, today: date, cartao_id: int | None = None):
    stmt = select(Cartao)
    if cartao_id is not None:
        stmt = stmt.where(Cartao.cartao_id == cartao_id)

    rows = []
    for card in session.scalars(stmt):
        reference = invoice_month(today, card.data_fechamento)
        rows += list_purchases(session, reference, card.cartao_id)
    return rows