from datetime import date 
from app.services.billing import calculate_first_billing_date, invoice_month
import pytest

@pytest.mark.parametrize("purchase, closing_day, expected", [
    (date(2026, 1, 1),  10, date(2026, 1, 10)),   # antes do fechamento
    (date(2026, 1, 10), 10, date(2026, 2, 10)),   # no dia do fechamento
    (date(2026, 1, 11), 10, date(2026, 2, 10)),   # depois do fechamento
    (date(2026, 12, 15), 10, date(2027, 1, 10)),  # virada de ano
    (date(2026, 2, 10), 31, date(2026, 2, 28)),   # fev, fechamento 31
    (date(2026, 1, 31), 31, date(2026, 2, 28)),
    (date(2026, 2, 1),  30, date(2026, 2, 28)),
    (date(2028, 2, 1),  30, date(2028, 2, 29))
])
def test_calculate_first_billing_date(purchase, closing_day, expected):
    assert calculate_first_billing_date(purchase, closing_day) == expected

@pytest.mark.parametrize("today, closing_day, expected", [
    (date(2026, 10, 10),  15, date(2026, 9, 1)),   # antes do fechamento
    (date(2026, 10, 10), 10, date(2026, 10, 1)),   # no dia do fechamento
    (date(2026, 1, 11), 10, date(2026, 1, 1)),   # depois do fechamento 
    (date(2027, 1, 10), 11, date(2026, 12, 1)),
])
def test_invoice_month(today, closing_day, expected):
    assert invoice_month(today, closing_day) == expected