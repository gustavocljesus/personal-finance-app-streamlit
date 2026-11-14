import streamlit as st
from datetime import date
from app.components.dialogs import modal_insert_purchase
from app.transforms.compra import calculate_total_month
from app.components.filters import card_filter, category_filter
from app.services.purchases import load_purchases


st.write("Cadastro de Compras")
OPTIONS = ["Compra"]
insert_options = st.menu_button("Cadastrar", options=OPTIONS)

if insert_options == "Compra":
    modal_insert_purchase()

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

df = load_purchases(date_filter, cards_filter)

total = calculate_total_month(df)

total_month.metric("Total do mês", f"R$ {total:.2f}", delta=None)
monthly_income.metric("Renda Mensal", f"R$ 100.00", delta=None)
current_balance.metric("Saldo Atual", f"R$ 50.00", delta=None)
st.write("### Compras")

st.dataframe(df, hide_index=True)