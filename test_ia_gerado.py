# Claudinei de Oliveira - Pt-br - UTF-8
# test_ia_gerado.py
import requests

BASE_URL = "http://127.0.0.1:5000"

# ENDPOINT: GET /saldo/<conta_id>
# Primeiro teste TDD
def test_saldo_conta_existente():
    r = requests.get(f"{BASE_URL}/saldo/1")
    assert r.status_code == 200
    data = r.json()
    assert data["conta_id"] == 1
    assert data["titular"] == "Alice"
    assert isinstance(data.get("saldo"), (int, float))


def test_saldo_conta_inexistente():
    r = requests.get(f"{BASE_URL}/saldo/999")
    assert r.status_code == 404


def test_transferencia_valida():
    r = requests.post(
        f"{BASE_URL}/transferencia",
        json={"origem": 1, "destino": 2, "valor": 100.0},
    )
    assert r.status_code == 200
    data = r.json()
    assert data.get("mensagem") == "Transferencia realizada"
    assert data.get("valor") == 100.0


def test_transferencia_saldo_exato():
    # garante estado inicial via conftest.py
    r_saldo = requests.get(f"{BASE_URL}/saldo/1")
    assert r_saldo.status_code == 200
    saldo_inicial = float(r_saldo.json()["saldo"])

    # usar exatamente o saldo atual para transferir
    r_tx = requests.post(
        f"{BASE_URL}/transferencia",
        json={"origem": 1, "destino": 2, "valor": float(saldo_inicial)},
    )
    assert r_tx.status_code == 200
    data = r_tx.json()
    assert data.get("mensagem") == "Transferencia realizada"
    assert float(data.get("valor")) == float(saldo_inicial)

    # saldo da origem deve zerar
    r_saldo2 = requests.get(f"{BASE_URL}/saldo/1")
    assert r_saldo2.status_code == 200
    assert abs(float(r_saldo2.json()["saldo"]) - 0.0) < 1e-9


def test_transferencia_saldo_insuficiente():
    r = requests.post(
        f"{BASE_URL}/transferencia",
        json={"origem": 1, "destino": 2, "valor": 9999.0},
    )
    assert r.status_code == 422


def test_transferencia_valor_negativo():
    r = requests.post(
        f"{BASE_URL}/transferencia",
        json={"origem": 1, "destino": 2, "valor": -50.0},
    )
    assert r.status_code == 422


def test_transferencia_valor_zero():
    r = requests.post(
        f"{BASE_URL}/transferencia",
        json={"origem": 1, "destino": 2, "valor": 0},
    )
    assert r.status_code == 422


def test_transferencia_campos_ausentes():
    r = requests.post(f"{BASE_URL}/transferencia", json={"origem": 1})
    assert r.status_code == 400


def test_transferencia_conta_origem_inexistente():
    r = requests.post(
        f"{BASE_URL}/transferencia",
        json={"origem": 999, "destino": 2, "valor": 100.0},
    )
    assert r.status_code == 404


# ENDPOINT: GET /extrato/<conta_id>
def test_extrato_conta_existente():
    r = requests.get(f"{BASE_URL}/extrato/1")
    assert r.status_code == 200
    data = r.json()
    assert data["conta_id"] == 1
    assert "historico" in data
    assert "saldo_atual" in data


def test_extrato_conta_inexistente():
    r = requests.get(f"{BASE_URL}/extrato/999")
    assert r.status_code == 404
def test_extrato_conta_inexistente():
    response = requests.get(f"{BASE_URL}/extrato/999")
    assert response.status_code == 404
