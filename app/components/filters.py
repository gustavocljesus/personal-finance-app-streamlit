import streamlit as st
from app.services.catalog import load_card_names, load_category_names

def card_filter() -> tuple[int, ...]:
    names = load_card_names()
    return tuple(st.multiselect("Filtrar por cartão:", options=list(names), format_func=names.get))

def category_filter() -> tuple[int, ...]:
    names = load_category_names()
    return tuple(st.multiselect("Filtrar por categoria:", options=list(names), format_func=names.get))
