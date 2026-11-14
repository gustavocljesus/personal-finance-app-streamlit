from app.database.session import get_session
from app.repositories.cartao_repository import list_cards
from app.repositories.categoria_repository import list_categories

def load_card_names() -> dict[int, str]:
    with get_session() as session:
        return {c.cartao_id: c.instituicao for c in list_cards(session)}

def load_category_names() -> dict[int, str]:
    with get_session() as session:
        return {c.categoria_id: c.nome for c in list_categories(session)}