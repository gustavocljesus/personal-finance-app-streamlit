import pytest
from datetime import date
from decimal import Decimal
from app.models.assinatura import Assinatura
from app.repositories.assinatura_repository import insert_subscription, list_subscriptions
from app.repositories.cartao_repository import insert_card
from app.repositories.categoria_repository import insert_category

@pytest.mark.integration
def test_insert_subscription(session):
    categoria = insert_category(session, nome="Teste")
    cartao = insert_card(session, instituicao="Teste", data_fechamento=10)

    assinatura =insert_subscription(
        session, cartao_id=cartao.cartao_id, descricao="Teste",
        categoria_id=categoria.categoria_id, valor=Decimal("10.00"),
        data_inicio=date(2026, 1, 1)
    )

    assert assinatura.data_fim is None 

@pytest.mark.integration
def test_insert_subscription_unknown_card(session):
    with pytest.raises(ValueError):
        insert_subscription(
            session, cartao_id=999, descricao="X",
            categoria_id=1, valor=Decimal("10.00"),
            data_inicio=date(2026, 1, 1)
        )

@pytest.mark.integration
def test_insert_subscription_unknown_category(session):
    with pytest.raises(ValueError):
        insert_subscription(
            session, cartao_id=1, descricao="X",
            categoria_id=999, valor=Decimal("10.00"),
            data_inicio=date(2026, 1, 1)
        )

@pytest.mark.integration
def test_list_subscriptions(session):
    _setup(session)

    assert len(list_subscriptions(session, date(2026, 1, 1))) == 3
    assert len(list_subscriptions(session, date(2026, 12, 1))) == 3
    assert len(list_subscriptions(session, date(2027, 1, 1))) == 2

def _setup(session):
    categoria = insert_category(session, nome="Teste")
    cartao = insert_card(session, instituicao="Teste", data_fechamento=10)

    session.add(Assinatura(
        cartao_id=cartao.cartao_id, descricao="Assinatura 1",
        categoria_id=categoria.categoria_id, valor=Decimal("10.00"),
        data_inicio=date(2026, 1, 1)
    ))
    session.add(Assinatura(
            cartao_id=cartao.cartao_id, descricao="Assinatura 2",
            categoria_id=categoria.categoria_id, valor=Decimal("15.00"),
            data_inicio=date(2026, 1, 1)
    ))
    session.add(Assinatura(
            cartao_id=cartao.cartao_id, descricao="Assinatura 3",
            categoria_id=categoria.categoria_id, valor=Decimal("20.00"),
            data_inicio=date(2026, 1, 1), data_fim=date(2026, 12, 31)
    ))

    session.flush()   