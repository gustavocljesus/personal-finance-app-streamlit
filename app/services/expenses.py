import pandas as pd
from datetime import date
from app.database.session import get_session
from app.repositories.despesa_repository import list_expenses
from app.transforms.despesa import build_expenses_dataframe

def load_expenses(reference: date) -> pd.DataFrame:
    with get_session() as session:
        rows = list_expenses(session, reference)

    return build_expenses_dataframe(rows)