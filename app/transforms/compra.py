import pandas as pd
from app.transforms.dataframe import rows_to_dataframe

COLUMNS_ORDER = ["descrição", "cartão", "categoria", "data", "parcela", "valor"]

def build_purchases_dataframe(rows) -> pd.DataFrame:
    df = rows_to_dataframe(rows)

    if df.empty:
        return df

    df = calculate_value_installment(df)
    df = create_installment_column(df)
    df = alter_format_date(df) 
    df = df.rename(columns={"descricao": "descrição", "cartao": "cartão"})

    
    return df[COLUMNS_ORDER] 

def create_installment_column(df: pd.DataFrame) -> pd.DataFrame:
    df["parcela"] = df["parcela_atual"].astype(str) + "/" + df["numero_parcelas"].astype(str)

    return df

def alter_format_date(df: pd.DataFrame) -> pd.DataFrame:
    df["data"] = pd.to_datetime(df["data_compra"]).dt.strftime("%d/%m/%Y")

    return df

def calculate_value_installment(df: pd.DataFrame) -> pd.DataFrame:
    df["valor"] = (df["valor_total"].astype(float) / df["numero_parcelas"]).round(2) 

    return df

def calculate_total_month(df: pd.DataFrame) -> float:
    if df.empty:
        return 0.0

    return df["valor"].sum()