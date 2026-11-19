import pandas as pd
from app.transforms.dataframe import rows_to_dataframe

COLUMNS_ORDER = ["descrição", "cartão", "categoria", "valor"]

def build_subscriptions_dataframe(rows) -> pd.DataFrame:
    df = rows_to_dataframe(rows)

    if df.empty:
        return df

    df = df.rename(columns={"descricao": "descrição", "cartao": "cartão"})
    
    return df[COLUMNS_ORDER]