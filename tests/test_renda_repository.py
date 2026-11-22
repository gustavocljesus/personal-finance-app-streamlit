import pytest
from datetime import date
from decimal import Decimal
from app.models.renda import Renda
from app.repositories.renda_repository import get_monthly_income

@pytest.mark.integration
def test_get_last_income(session):
    _setup(session)

    income_month_1 = get_monthly_income(session, date(2026, 1, 10))
    income_month_2 = get_monthly_income(session, date(2026, 2, 15))
    income_month_3 = get_monthly_income(session, date(2026, 3, 20))
    income_month_4 = get_monthly_income(session, date(2026, 4, 5))

    assert income_month_1 == Decimal("2050.00")
    assert income_month_2 == Decimal("2000.00")
    assert income_month_3 == Decimal("2100.00")
    assert income_month_4 == Decimal("0")

def _setup(session):

    session.add(Renda(
        valor=Decimal("2050.00"),
        data=date(2026, 1, 1)
    )),
    session.add(Renda(
        valor=Decimal("2000.00"),
        data=date(2026, 2, 1)
    )),
    session.add(Renda(
        valor=Decimal("2100.00"),
        data=date(2026, 3, 1)
    ))

    session.flush()