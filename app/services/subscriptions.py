import pandas as pd
from datetime import date
from app.database.session import get_session
from app.repositories.assinatura_repository import list_subscriptions
from app.transforms.assinatura import build_subscriptions_dataframe

def load_subscriptions(ref: date) -> pd.DataFrame:
    with get_session() as session:
        rows = list_subscriptions(session, ref)

    return build_subscriptions_dataframe(rows)
