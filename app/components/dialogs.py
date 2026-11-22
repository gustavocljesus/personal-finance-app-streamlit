import streamlit as st
from decimal import Decimal
from sqlalchemy.exc import IntegrityError
from app.database.session import get_session
from app.repositories.compra_repository import insert_purchase
from app.repositories.cartao_repository import insert_card, list_cards
from app.repositories.categoria_repository import insert_category, list_categories
from app.repositories.despesa_repository import insert_expense
from app.repositories.assinatura_repository import insert_subscription
from app.repositories.renda_repository import insert_income

@st.dialog("Cadastre sua compra")
def modal_insert_purchase():
    description = st.text_input("Descrição da compra", max_chars=255)
    cards = _options_selectbox("card")
    categories = _options_selectbox("category")
    value = st.number_input(
        "Valor da compra",
        min_value=0.01,
        value=None,
        step=0.01,
        format="%.2f"
    )
    installments = st.number_input(
        "Número de parcelas",
        min_value=1,
        value=None,
        step=1,
        format="%d" 
    )
    date = st.date_input("Data da compra", value=None, format="DD/MM/YYYY")

    if st.button("Cadastrar"):
        if not cards:
            st.error("Cartão da compra é obrigatório.")
        elif not description:
            st.error("Descrição da compra é obrigatória.")
        elif not categories:
            st.error("Categoria da compra é obrigatória.")
        elif not value:
            st.error("Valor da compra é obrigatório.")
        elif not installments:
            st.error("Número de parcelas é obrigatório.")
        elif not date:
            st.error("Data da compra é obrigatória.")
        else:
            try:
                with get_session() as session:
                    insert_purchase(
                        session,
                        cartao_id=cards,
                        descricao=description,
                        categoria_id=categories,
                        valor_total=Decimal(str(value)),
                        numero_parcelas=int(installments),
                        data_compra=date
                    )
                
                st.success("Compra cadastrada com sucesso!")
            except Exception as e:
                st.error(f"Erro ao cadastrar compra: {e}")

@st.dialog("Cadastre seu cartão")
def modal_insert_card():
    name = st.text_input("Instituição do cartão", max_chars=255)
    closing_date = st.number_input(
        "Dia de fechamento da fatura",
        min_value=1,
        max_value=31,
        value=None,
        step=1,
        format="%d",
        placeholder="Digite o dia de fechamento da fatura..."
    )

    if st.button("Cadastrar"):
        if not name:
            st.error("Intistuição do cartão é obrigatória.")
        elif not closing_date:
            st.error("Dia de fechamento da fatura é obrigatório.")
        else:
            try:
                with get_session() as session:
                    insert_card(session, instituicao=name, data_fechamento=int(closing_date))

                st.success("Cartão cadastrado com sucesso!")
            except IntegrityError:
                st.error(f"Já existe um cartão com essa instituição.")

@st.dialog("Cadastre uma categoria")
def modal_insert_category():
    name = st.text_input("Nome da categoria", max_chars=255)

    if st.button("Cadastrar"):
        if not name:
            st.error("Nome da categoria é obrigatório.")
        else:
            try:
                with get_session() as session:
                    insert_category(session, nome=name)

                st.success("Categoria cadastrada com sucesso!")
            except IntegrityError:
                st.error(f"Já existe uma categoria com esse nome.")

@st.dialog("Cadastre uma assinatura")
def modal_insert_subscription():
    description = st.text_input("Nome da assinatura", max_chars=255)
    card = _options_selectbox("card")
    category = _options_selectbox("category")
    value = st.number_input(
        "Valor da assinatura",
        min_value=0.01,
        value=None,
        step=0.01,
        format="%.2f"
    )
    date = st.date_input("Data de início da assinatura", value=None, format="DD/MM/YYYY")

    if st.button("Cadastrar"):
        if not description:
            st.error("Nome da assinatura é obrigatório.")
        elif not card:
            st.error("Cartão da assinatura é obrigatório.")
        elif not category:
            st.error("Categoria da assinatura é obrigatória.")
        elif not value:
            st.error("Valor da assinatura é obrigatório.")
        elif not date:
            st.error("Data de início da assinatura é obrigatória.")
        else:
            try:
                with get_session() as session:
                    insert_subscription(
                        session,
                        descricao=description,
                        cartao_id=card,
                        categoria_id=category,
                        valor=Decimal(str(value)),
                        data_inicio=date 
                    )
                st.success("Assinatura cadastrada com sucesso!")
            except Exception as e:
                st.error(f"Erro ao cadastrar assinatura: {e}")

@st.dialog("Cadastre uma despesa")
def modal_insert_expense():
    description = st.text_input("Nome da despesa", max_chars=255)
    category = _options_selectbox("category")
    value = st.number_input(
        "Valor da despesa",
        min_value=0.01,
        value=None,
        step=0.01,
        format="%.2f"
    )
    date = st.date_input("Data de pagamento", value=None, format="DD/MM/YYYY")

    if st.button("Cadastrar"):
        if not description:
            st.error("Nome da despesa é obrigatório.")
        elif not category:
            st.error("Categoria da despesa é obrigatória.")
        elif not value:
            st.error("Valor da despesa é obrigatório.")
        elif not date:
            st.error("Data de pagamento da despesa é obrigatória.")
        else:
            try:
                with get_session() as session:
                    insert_expense(
                        session,
                        descricao=description,
                        categoria_id=category,
                        valor=Decimal(str(value)),
                        data_pagamento=date
                    )
                st.success("Despesa cadastrada com sucesso!")
            except Exception as e:
                st.error(f"Erro ao cadastrar despesa: {e}")

@st.dialog("Cadastre sua renda")
def modal_insert_income():
    value = st.number_input(
        "Valor da renda",
        min_value=0.01,
        value=None,
        step=0.01,
        format="%.2f"
    )
    date = st.date_input("Data da renda", value=None, format="DD/MM/YYYY")

    if st.button("Cadastrar"):
        if not value:
            st.error("Valor da renda é obrigatório.")
        elif not date:
            st.error("Data da renda é obrigatória.")
        else:
            try:
                with get_session() as session:
                    insert_income(
                        session,
                        valor=Decimal(str(value)),
                        data=date
                    )
                st.success("Renda cadastrada com sucesso!")
            except Exception as e:
                st.error(f"Erro ao cadastrar a renda: {e}")

def _options_selectbox(option: str) -> int | None:
    with get_session() as session:
        if option == "card":
            items = list_cards(session)
            options = {c.cartao_id: c.instituicao for c in items}
            text = "Selecione o cartão"
        elif option == "category":
            items = list_categories(session)
            options = {c.categoria_id: c.nome for c in items}
            text = "Selecione a categoria"
        else: 
            raise ValueError("Opção inválida: {option}")

    return st.selectbox(
        text,
        options=list(options),
        index=None,
        format_func=options.get
    )