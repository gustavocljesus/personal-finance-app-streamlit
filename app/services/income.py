from datetime import date
from decimal import Decimal
from app.database.session import get_session
from app.repositories.renda_repository import get_monthly_income

def load_monthly_income(reference: date) -> Decimal:
    with get_session() as session:
        return float(get_monthly_income(session, reference))