import streamlit as st
from datetime import date
from app.components.dialogs import modal_insert_purchase, modal_insert_subscription, modal_insert_expense
from app.transforms.compra import calculate_total_month
from app.components.filters import card_filter, category_filter
from app.services.purchases import load_purchases
from app.services.subscriptions import load_subscriptions
from app.services.expenses import load_expenses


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

df_purchases = load_purchases(date_filter, cards_filter)
df_subscriptions = load_subscriptions()
df_expenses = load_expenses(date_filter)

total = calculate_total_month(df_purchases)

total_month.metric("Total do mês", f"R$ {total:.2f}", delta=None)
monthly_income.metric("Renda Mensal", f"R$ 100.00", delta=None)
current_balance.metric("Saldo Atual", f"R$ 50.00", delta=None)
st.write("### Compras")

st.dataframe(df_purchases, hide_index=True)

df_subscription, df_expense = st.columns(2)

with df_subscription:
    st.write("### Assinaturas")
    st.dataframe(df_subscriptions, hide_index=True)

with df_expense:
    st.write("### Despesas")
    st.dataframe(df_expenses, hide_index=True)
