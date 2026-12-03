import streamlit as st
from datetime import date
from app.components.dialogs import modal_insert_purchase, modal_insert_subscription, modal_insert_expense
from app.components.filters import card_filter, category_filter
from app.transforms.totals import build_month_breakdown
from app.services.purchases import load_purchases
from app.services.subscriptions import load_subscriptions
from app.services.expenses import load_expenses
from app.services.income import load_monthly_income
from app.charts.totals import values_by_card, monthly_breakdown


st.write("Cadastro de Compras")
OPTIONS = ["Compra", "Assinatura", "Despesa"]
insert_options = st.menu_button("Cadastrar", options=OPTIONS)

if insert_options == "Compra":
    modal_insert_purchase()
elif insert_options == "Assinatura":
    modal_insert_subscription()
elif insert_options == "Despesa":
    modal_insert_expense()

st.write("### Filtros")
cards_filter = card_filter()
categorys_filter = category_filter()

date_filter = st.date_input(
    "Filtrar por mês:",
    value=date.today(),
    format= "DD/MM/YYYY"
)

st.write("### Total do mês")
total_month, monthly_income, current_balance = st.columns(3)

frames = {
    "Purchases": load_purchases(date_filter, cards_filter, categorys_filter),
    "Subscriptions": load_subscriptions(date_filter),
    "Expenses": load_expenses(date_filter)
}

total = build_month_breakdown(frames)["valor"].sum()
income = load_monthly_income(date_filter)
balance = income - total

total_month.metric("Total do mês", f"R$ {total:.2f}", delta=None)
monthly_income.metric("Saldo Inicial", f"R$ {income:.2f}", delta=None)
current_balance.metric("Saldo Atual", f"R$ {balance:.2f}", delta=None)
st.write("### Compras")

st.dataframe(frames["Purchases"], hide_index=True)

df_subscription, df_expense = st.columns(2)

with df_subscription:
    st.write("### Assinaturas")
    st.dataframe(frames["Subscriptions"], hide_index=True)

with df_expense:
    st.write("### Despesas")
    st.dataframe(frames["Expenses"], hide_index=True)

# Charts
st.plotly_chart(
    values_by_card([frames["Purchases"], frames["Subscriptions"], frames["Expenses"]]),
    config={"responsive": True},

)

st.plotly_chart(
    monthly_breakdown(frames),
    config={"responsive": True},
)
