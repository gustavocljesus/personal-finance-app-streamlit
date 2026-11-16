import pytest
from datetime import date
from decimal import Decimal
from app.models.despesa import Despesa
from app.repositories.despesa_repository import insert_expense, list_expenses
from app.repositories.categoria_repository import insert_category

@pytest.mark.integration
def test_insert_expense_unknown_category(session):
    with pytest.raises(ValueError):
        insert_expense(
            session, descricao="X", categoria_id=999,
            valor=Decimal("10.00"), data_pagamento=date(2026, 1, 1)
        )

@pytest.mark.integration
def test_list_expenses(session):
    _setup(session)

    assert len(list_expenses(session, reference=date(2026, 1, 1))) == 2
    assert len(list_expenses(session, reference=date(2026, 2, 1))) == 1
    assert len(list_expenses(session, reference=date(2026, 3, 1))) == 0

def _setup(session):
    categoria = insert_category(session, nome="Teste")

    session.add(Despesa(
        descricao="Despesa 1", categoria_id=categoria.categoria_id,
        valor=Decimal("50.00"), data_pagamento=date(2026, 1, 1)
    )),
    session.add(Despesa(
        descricao="Despesa 2", categoria_id=categoria.categoria_id,
        valor=Decimal("75.00"), data_pagamento=date(2026, 1, 15)
    )),
    session.add(Despesa(
        descricao="Despesa 3", categoria_id=categoria.categoria_id,
        valor=Decimal("100.00"), data_pagamento=date(2026, 2, 1)
    ))

    session.flush()