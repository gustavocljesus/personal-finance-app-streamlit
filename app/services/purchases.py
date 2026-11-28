import pandas as pd
from datetime import date
from app.database.session import get_session
from app.repositories.compra_repository import list_purchases
from app.transforms.compra import build_purchases_dataframe

def load_purchases(ref: date, card_ids: tuple[int, ...] | None,
        category_ids: tuple[int, ...] | None
    ) -> pd.DataFrame:
    with get_session() as session:
        rows = list_purchases(session, ref, card_ids, category_ids)
    return build_purchases_dataframe(rows)