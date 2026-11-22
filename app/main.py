import streamlit as st
from app.components.dialogs import modal_insert_card, modal_insert_category, modal_insert_income

pages = {
    "Páginas": [
        st.Page("pages/home.py", title="Home"),
    ],
}

with st.sidebar:
    st.divider()
    st.subheader("Cadastros")

    if st.button(
        "Cartão",
        type="tertiary"
    ):
        modal_insert_card()

    if st.button(
        "Categoria",
        type="tertiary"
    ):
        modal_insert_category()
    if st.button(
        "Renda",
        type="tertiary"
    ):
        modal_insert_income()

pg = st.navigation(pages)
pg.run()    