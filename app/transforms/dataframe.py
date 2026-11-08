import pandas as pd

def rows_to_dataframe(rows) -> pd.DataFrame:
    return pd.DataFrame([row._mapping for row in rows])