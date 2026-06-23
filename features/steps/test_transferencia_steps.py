import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from app import app

# Load scenarios
scenarios("../transferencia.feature")

@pytest.fixture
def state():
    return {}

@given(parsers.parse("que a conta {conta_id:d} possui saldo de {saldo:f}"))
def check_saldo_inicial(client, conta_id, saldo):
    response = client.get(f"/saldo/{conta_id}")
    assert response.status_code == 200
    data = response.get_json()
    assert float(data["saldo"]) == float(saldo)

@when(parsers.parse("a conta {origem:d} transfere {valor:f} para a conta {destino:d}"))
def realiza_transferencia(client, state, origem, valor, destino):
    response = client.post("/transferencia", json={"origem": origem, "destino": destino, "valor": valor})
    state["response"] = response

@then("a transferencia e realizada com sucesso")
def verifica_transferencia(state):
    response = state["response"]
    assert response.status_code == 200
    data = response.get_json()
    assert data["mensagem"] == "Transferencia realizada"

@then(parsers.parse("o saldo da conta {conta_id:d} deve ser {saldo_esperado:f}"))
def verifica_saldo_final(client, conta_id, saldo_esperado):
    response = client.get(f"/saldo/{conta_id}")
    assert response.status_code == 200
    data = response.get_json()
    assert float(data["saldo"]) == float(saldo_esperado)
