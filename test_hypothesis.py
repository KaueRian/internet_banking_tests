import requests
from hypothesis import given, settings, assume
import hypothesis.strategies as st

BASE_URL = "http://127.0.0.1:5000"


# Invariante 1: para qualquer valor não-positivo, retornar 422
@given(valor=st.floats(max_value=0.0, allow_nan=False, allow_infinity=False))
def test_invariante_valor_nao_positivo(valor):
    payload = {"origem": 1, "destino": 2, "valor": float(valor)}
    r = requests.post(f"{BASE_URL}/transferencia", json=payload)
    assert r.status_code == 422


# Invariante 2: extrato de conta válida sempre retorna 200
@given(conta=st.integers(min_value=1, max_value=3))
def test_invariante_extrato_conta_valida(conta):
    r = requests.get(f"{BASE_URL}/extrato/{conta}")
    assert r.status_code == 200


# Invariante 3: transferência de valor X resulta em saldo_inicial - X
@settings(max_examples=30)
@given(
    origem=st.sampled_from([1, 2]),
    destino=st.sampled_from([1, 2, 3]),
    valor=st.floats(min_value=0.01, max_value=2000.0, allow_nan=False, allow_infinity=False),
)
def test_invariante_transferencia_altera_saldo(origem, destino, valor):
    assume(origem != destino)

    # obter saldo inicial da conta de origem
    r_saldo = requests.get(f"{BASE_URL}/saldo/{origem}")
    assert r_saldo.status_code == 200
    saldo_inicial = float(r_saldo.json()["saldo"])

    # só faz sentido quando há saldo suficiente
    assume(saldo_inicial >= float(valor))

    # efetua a transferência
    payload = {"origem": int(origem), "destino": int(destino), "valor": float(valor)}
    r_tx = requests.post(f"{BASE_URL}/transferencia", json=payload)
    assert r_tx.status_code == 200

    # verifica novo saldo
    r_saldo2 = requests.get(f"{BASE_URL}/saldo/{origem}")
    assert r_saldo2.status_code == 200
    saldo_final = float(r_saldo2.json()["saldo"])

    expected = saldo_inicial - float(valor)
    assert abs(saldo_final - expected) < 1e-6
