import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from testcontainers.community.mysql import MySqlContainer
from pathlib import Path

SEED_DIR = Path(__file__).parent.parent / "sql" / "ddl"

@pytest.fixture(scope="session")
def engine():
    with MySqlContainer(
        "mysql:8.4", dialect="pymysql", seed=str(SEED_DIR)
    ) as mysql:
        yield create_engine(mysql.get_connection_url())

@pytest.fixture
def session(engine):
    with Session(engine) as s:
        yield s
        s.rollback()