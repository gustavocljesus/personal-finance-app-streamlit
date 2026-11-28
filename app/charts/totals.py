import plotly.graph_objects as go
import pandas as pd
from app.transforms.totals import build_month_breakdown, calculate_total_by_card

def values_by_card(frames: list[pd.DataFrame]) -> go.Figure:
    df = calculate_total_by_card(frames)

    max_value = df["valor"].max()

    figure = go.Figure(
        go.Bar(
            x=df["valor"],
            y=df["cartão"],
            text=df["valor"],
            texttemplate="R$ %{text:.2f}",
            textposition="outside",
            cliponaxis=False,
            orientation="h",
        ),
        layout=dict(barcornerradius=15,),
    )
    figure.update_layout(
        title="Total de Gastos por Cartão",
        xaxis_title="Valor (R$)",
        yaxis_title="Cartão",
        height=400,
        autosize=True,
        margin=dict(l=60, r=100, t=70, b=60),
    )
    figure.update_xaxes(
        range=[0, max_value * 1.35],
        rangemode="tozero",
    )

    return figure

def monthly_breakdown(frames: dict[str, pd.DataFrame]) -> go.Figure:
    df = build_month_breakdown(frames)

    figure = go.Figure(
        go.Pie(
            labels=df["tipo"],
            values=df["percentual"],
            hole=.3
        )
    )
    figure.update_layout(
            title="Distribuição de Gastos do Mês",
            height=400,
            autosize=True,
            margin=dict(l=60, r=100, t=70, b=60),
        )

    return figure
