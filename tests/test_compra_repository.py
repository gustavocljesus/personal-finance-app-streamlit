import pytest
from datetime import date
from decimal import Decimal
from app.repositories.compra_repository import list_purchases, insert_purchase
from app.repositories.cartao_repository import insert_card
from app.repositories.categoria_repository import insert_category
from app.models.compra import Compra

@pytest.mark.integration
def test_list_purchases_installment_window(session):
    cid = _setup(session)

    assert parcela(session, cid, date(2025, 12, 1)) == []    # antes da 1ª parcela do teclado e monitor
    assert parcela(session, cid, date(2026, 1, 1))  == [1, 1]   # primeira do teclado e monitor
    assert parcela(session, cid, date(2026, 3, 1))  == [3, 3]   # última do teclado
    assert parcela(session, cid, date(2026, 4, 1))  == [4]    # depois da última do teclado
    assert parcela(session, cid, date(2026, 12, 1)) == [12, 1]   # final de ano
    assert parcela(session, cid, date(2027, 1, 1))  == [2]   # virada de ano
    assert parcela(session, cid, date(2027, 2, 1))  == [3]   

def _setup(session):
    cartao = insert_card(session, instituicao="Teste", data_fechamento=10)
    categoria = insert_category(session, nome="Teste")
    session.add(Compra(
        cartao_id=cartao.cartao_id, categoria_id=categoria.categoria_id,
        descricao="Teclado", valor_total=Decimal("300.00"), numero_parcelas=3,
        data_compra=date(2026, 1, 5), primeira_fatura=date(2026, 1, 10),
    ))
    session.add(Compra(
        cartao_id=cartao.cartao_id, categoria_id=categoria.categoria_id,
        descricao="Monitor", valor_total=Decimal("800.00"), numero_parcelas=12,
        data_compra=date(2026, 1, 5), primeira_fatura=date(2026, 1, 10),
    ))
    session.add(Compra(
        cartao_id=cartao.cartao_id, categoria_id=categoria.categoria_id,
        descricao="Mouse", valor_total=Decimal("100.00"), numero_parcelas=3,
        data_compra=date(2026, 12, 5), primeira_fatura=date(2026, 12, 10),
    ))
    
    session.flush()
    return cartao.cartao_id

def parcela(session, cid, ref):
    rows = list_purchases(session, ref, cartao_ids=[cid])
    
    return [r.parcela_atual for r in rows]

@pytest.mark.integration
def test_insert_purchase_set_primeira_fatura(session):
    cartao = insert_card(session, instituicao="Teste", data_fechamento=10)
    categoria = insert_category(session, nome="Teste")

    compra = insert_purchase(
        session, cartao_id=cartao.cartao_id, descricao="Teclado",
        categoria_id=categoria.categoria_id, valor_total=Decimal("100.00"),
        numero_parcelas=2, data_compra=(date(2026, 1, 10))
    )

    assert compra.primeira_fatura == date(2026, 2, 10)

@pytest.mark.integration
def test_insert_purchase_unknown_card(session):
    with pytest.raises(ValueError):
        insert_purchase(
            session, cartao_id=999, descricao="X",
            categoria_id=1, valor_total=Decimal("10.00"),
            numero_parcelas=1, data_compra=date(2026, 1, 1)
        )

@pytest.mark.integration
def test_insert_purchase_unknown_category(session):
    with pytest.raises(ValueError):
        insert_purchase(
            session, cartao_id=1, descricao="X",
            categoria_id=999, valor_total=Decimal("10.00"),
            numero_parcelas=1, data_compra=date(2026, 1, 1)
        )