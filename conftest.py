import sqlite3
from pathlib import Path

import pytest

DB_PATH = Path(__file__).with_name("banking.db")


@pytest.fixture(autouse=True)
def reset_banco_antes_de_cada_teste():
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute("UPDATE contas SET saldo = 1000.00 WHERE id = 1")
        conn.execute("UPDATE contas SET saldo = 500.00 WHERE id = 2")
        conn.execute("UPDATE contas SET saldo = 0.00 WHERE id = 3")
        conn.execute("DELETE FROM transferencias")
        conn.commit()
    finally:
        conn.close()
    yield

@pytest.fixture
def client():
    from app import app
    app.config.update({'TESTING': True})
    with app.test_client() as client:
        yield client

