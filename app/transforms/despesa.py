import pandas as pd
from app.transforms.dataframe import rows_to_dataframe

COLUMNS_ORDER = ["descrição", "categoria", "valor", "data do pagamento"]

def build_expenses_dataframe(rows) -> pd.DataFrame:
    df = rows_to_dataframe(rows)

    if df.empty:
        return df

    df = alter_format_date(df)
    df = df.rename(columns={"descricao": "descrição", "data_pagamento": "data de pagamento"})
    
    return df[COLUMNS_ORDER]

def alter_format_date(df: pd.DataFrame) -> pd.DataFrame:
    df["data do pagamento"] = pd.to_datetime(df["data_pagamento"]).dt.strftime("%d/%m/%Y")

    return df