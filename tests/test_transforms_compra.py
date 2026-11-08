import pandas as pd
from types import SimpleNamespace
from datetime import date 
from decimal import Decimal
from app.transforms.compra import (build_purchases_dataframe, create_installment_column, calculate_value_installment)

def test_create_installment_column():
    data = {
        "parcela_atual": [1, 2, 3],
        "numero_parcelas": [3, 3, 3]
    }
    df = pd.DataFrame(data)

    result_df = create_installment_column(df)

    assert result_df["parcela"].tolist() == ["1/3", "2/3", "3/3"]

def test_calculate_value_installment():
    data = {
        "valor_total": [300.0, 450.0, 600.0, 100.0],
        "numero_parcelas": [3, 3, 3, 3]
    }
    df = pd.DataFrame(data)

    result_df = calculate_value_installment(df)

    assert result_df["valor"].tolist() == [100.0, 150.0, 200.0, 33.33]

def test_build_purchases_dataframe():
    rows = [
        fake_row(descricao="Teclado", categoria="Perifericos", cartao="Nubank",
                 data_compra=date(2026, 1, 5), parcela_atual=2, numero_parcelas=3,
                 valor_total=Decimal("300.00")),
        fake_row(descricao="Sofá", categoria="Móveis", cartao="Bradesco",
                         data_compra=date(2026, 11, 11), parcela_atual=5, numero_parcelas=10,
                         valor_total=Decimal("500.00")),
        fake_row(descricao="Camisa", categoria="Roupas", cartao="Nubank",
                                 data_compra=date(2026, 8, 25), parcela_atual=1, numero_parcelas=3,
                                 valor_total=Decimal("90.50")),
        fake_row(descricao="Lanches", categoria="Alimentação", cartao="Nubank",
                                         data_compra=date(2026, 1, 1), parcela_atual=1, numero_parcelas=1,
                                         valor_total=Decimal("30.00")),
    ]

    df = build_purchases_dataframe(rows)



    assert df["parcela"].tolist() == ["2/3", "5/10", "1/3", "1/1"]
    assert df["valor"].tolist() == [100.0, 50.0, 30.17, 30.0]
    assert df["data"].tolist() == ["05/01/2026", "11/11/2026", "25/08/2026", "01/01/2026"]
    assert df.columns.tolist() == ["descrição", "cartão", "categoria", "data", "parcela", "valor"]

def test_build_purchases_dataframe_empty():
    assert build_purchases_dataframe([]).empty


 
def fake_row(**kwargs):
    return SimpleNamespace(_mapping=kwargs)