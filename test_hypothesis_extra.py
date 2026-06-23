import requests
from hypothesis import given, settings, assume
import hypothesis.strategies as st

BASE_URL = "http://127.0.0.1:5000"


@settings(max_examples=30)
@given(
    origem=st.sampled_from([1, 2]),
    destino=st.sampled_from([1, 2, 3]),
    valor=st.floats(min_value=0.01, max_value=2000.0, allow_nan=False, allow_infinity=False),
)
def test_invariante_conservacao_saldo(origem, destino, valor):
    assume(origem != destino)

    total_inicial = 0.0
    for cid in (1, 2, 3):
        r = requests.get(f"{BASE_URL}/saldo/{cid}")
        assert r.status_code == 200
        total_inicial += float(r.json()["saldo"])

    r_origem = requests.get(f"{BASE_URL}/saldo/{origem}")
    assert r_origem.status_code == 200
    assume(float(r_origem.json()["saldo"]) >= float(valor))

    r_tx = requests.post(
        f"{BASE_URL}/transferencia",
        json={"origem": int(origem), "destino": int(destino), "valor": float(valor)},
    )
    assert r_tx.status_code == 200

    total_final = 0.0
    for cid in (1, 2, 3):
        r = requests.get(f"{BASE_URL}/saldo/{cid}")
        assert r.status_code == 200
        total_final += float(r.json()["saldo"])

    assert abs(total_final - total_inicial) < 1e-6


@settings(max_examples=30)
@given(
    origem=st.sampled_from([1, 2]),
    destino=st.sampled_from([1, 2, 3]),
    valor=st.floats(min_value=0.01, max_value=2000.0, allow_nan=False, allow_infinity=False),
)
def test_invariante_transferencia_registro_consistente(origem, destino, valor):
    assume(origem != destino)

    r_origem = requests.get(f"{BASE_URL}/saldo/{origem}")
    assert r_origem.status_code == 200
    assume(float(r_origem.json()["saldo"]) >= float(valor))

    r_tx = requests.post(
        f"{BASE_URL}/transferencia",
        json={"origem": int(origem), "destino": int(destino), "valor": float(valor)},
    )
    assert r_tx.status_code == 200

    r_ex_origem = requests.get(f"{BASE_URL}/extrato/{origem}")
    r_ex_dest = requests.get(f"{BASE_URL}/extrato/{destino}")
    assert r_ex_origem.status_code == 200
    assert r_ex_dest.status_code == 200

    hist_o = r_ex_origem.json().get("historico", [])
    hist_d = r_ex_dest.json().get("historico", [])

    matches_o = [e for e in hist_o if int(e.get("origem")) == int(origem)
                 and int(e.get("destino")) == int(destino)
                 and abs(float(e.get("valor")) - float(valor)) < 1e-6]
    matches_d = [e for e in hist_d if int(e.get("origem")) == int(origem)
                 and int(e.get("destino")) == int(destino)
                 and abs(float(e.get("valor")) - float(valor)) < 1e-6]

    assert matches_o and matches_d

    found = False
    for eo in matches_o:
        for ed in matches_d:
            if eo.get("data_hora") == ed.get("data_hora"):
                found = True
                break
        if found:
            break

    assert found
