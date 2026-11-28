import pandas as pd

def build_month_breakdown(frames: dict[str, pd.DataFrame]) -> pd.DataFrame:
    totals = calculate_totals(frames)

    totals["tipo"] = totals["tipo"].replace({"Purchases": "Compras", "Subscriptions": "Assinaturas", "Expenses": "Despesas"})

    return calculate_percentages(totals)

def calculate_totals(frames: dict[str, pd.DataFrame]) -> pd.DataFrame:
    types = []
    values = []

    for name, df in frames.items():
        if "valor" in df.columns:
            total = float(df["valor"].sum())
        else:
            total = 0.0

        types.append(name)
        values.append(total)

    return pd.DataFrame({"tipo": types, "valor": values})

def calculate_percentages(totals: pd.DataFrame) -> pd.DataFrame:
    sum = totals["valor"].sum()

    if sum > 0:
        totals["percentual"] = totals["valor"] / sum * 100
    else:
        totals["percentual"] = 0.0

    return totals

def calculate_total_by_card(frames: list[pd.DataFrame]) -> pd.DataFrame:
    parts = []

    for df in frames:
        if {"cartão", "valor"}.issubset(df.columns):
            parts.append(df[["cartão", "valor"]])

    if not parts:
        return pd.DataFrame(columns=["cartão", "valor"])

    joined = pd.concat(parts, ignore_index=True)

    joined["valor"] = joined["valor"].astype(float)
    
    return joined.groupby("cartão", as_index=False)["valor"].sum()


     