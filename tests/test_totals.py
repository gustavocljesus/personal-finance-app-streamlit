import pandas as pd
import pytest
import app.transforms.totals as t

def test_calculate_totals():
    frames = {
        "A": pd.DataFrame({"valor": [10, 20, 30]}),
        "B": pd.DataFrame({"valor": [5, 15]}),
        "C": pd.DataFrame({"valores": [20, 50, 60]}),
        "D": pd.DataFrame({"valor": []})
    }

    df_totals = t.calculate_totals(frames)


    assert list(df_totals["tipo"]) == ["A", "B", "C", "D"]
    assert list(df_totals["valor"]) == [60.0, 20.0, 0.0, 0.0]

def test_calculate_percentages():
    totals = pd.DataFrame({
        "tipo": ["A", "B", "C"],
        "valor": [60.0, 20.0, 0.0]
    })
    totals_equal_zero = pd.DataFrame({
            "tipo": ["A", "B", "C"],
            "valor": [0.0, 0.0, 0.0]
        })

    df_percentages_1 = t.calculate_percentages(totals)
    df_percentages_2 = t.calculate_percentages(totals_equal_zero)

    assert list(df_percentages_1["percentual"]) == [75.0, 25.0, 0.0]
    assert list(df_percentages_2["percentual"]) == [0.0, 0.0, 0.0]

def test_calculate_total_by_card():
    frames = [
        pd.DataFrame({"cartão": ["A", "B", "A"], "valor": [10, 20, 30]}),
        pd.DataFrame({"cartão": ["B", "C"], "valor": [5, 15]}),
        pd.DataFrame({"cartão": ["D"], "valores": [20]}),
        pd.DataFrame({"cartão": [], "valor": []})
    ]

    df_totals = t.calculate_total_by_card(frames)

    assert list(df_totals["cartão"]) == ["A", "B", "C"]
    assert list(df_totals["valor"]) == [40.0, 25.0, 15.0]

def test_calculate_total_by_card_empty():
    frames = [
        pd.DataFrame({"cartões": ["A", "B", "A"], "valores": [10, 20, 30]}),
        pd.DataFrame({"cartões": ["B", "C"], "valores": [5, 15]}),
        pd.DataFrame({"cartões": ["D"], "valores": [20]}),
    ]

    df_totals = t.calculate_total_by_card(frames)

    assert df_totals.empty