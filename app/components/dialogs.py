import streamlit as st
from decimal import Decimal
from sqlalchemy.exc import IntegrityError
from app.database.session import get_session
from app.repositories.compra_repository import insert_purchase
from app.repositories.cartao_repository import insert_card, list_cards
from app.repositories.categoria_repository import insert_category, list_categories

@st.dialog("Cadastre sua compra")
def modal_insert_purchase():
    with get_session() as session:
        cards = list_cards(session)
        categories = list_categories(session)

    names_card = {c.cartao_id: c.instituicao for c in cards}
    names_category = {c.categoria_id: c.nome for c in categories}
    
    options_card = st.selectbox(
        "Selecione o cartão",
        options=list(names_card),
        index=None,
        format_func=lambda x: names_card[x]
    )

    description = st.text_input("Descrição da compra", max_chars=255)

    options_category = st.selectbox(
        "Selecione a categoria",
        options=list(names_category),
        index=None,
        format_func=lambda x: names_category[x]
    )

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
        if not options_card:
            st.error("Cartão da compra é obrigatório.")
        elif not description:
            st.error("Descrição da compra é obrigatória.")
        elif not options_category:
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
                        cartao_id=options_card,
                        descricao=description,
                        categoria_id=options_category,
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