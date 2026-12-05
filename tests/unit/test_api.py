"""Pruebas de la capa HTTP con dobles: traducen errores de dominio a códigos HTTP."""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app, dependencias_de_produccion
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9, 0)  # lunes
LUNES_10 = "2026-11-30T10:00:00"


@pytest.fixture
def cliente():
    app = crear_app(Dependencias(RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(AHORA)))
    with TestClient(app) as c:
        yield c


def test_cita_inexistente_se_traduce_a_404(cliente):
    r = cliente.delete("/citas/99")
    assert r.status_code == 404
    assert r.json()["detail"] == "La cita no existe"


def test_datos_no_validos_se_traducen_a_422(cliente):
    r = cliente.post(
        "/citas",
        json={
            "paciente": "A",
            "telefono": "600111222",
            "especialidad": "desconocida",
            "inicio": LUNES_10,
        },
    )
    assert r.status_code == 422
    assert r.json()["detail"] == "Especialidad desconocida"


def test_sin_disponibilidad_se_traduce_a_409(cliente):
    solicitud = {
        "paciente": "A",
        "telefono": "600111222",
        "especialidad": "dermatologia",
        "inicio": LUNES_10,
    }
    assert cliente.post("/citas", json=solicitud).status_code == 201
    assert cliente.post("/citas", json=solicitud).status_code == 201
    assert cliente.post("/citas", json=solicitud).status_code == 409


def test_dependencias_de_produccion_exige_database_url(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    with pytest.raises(RuntimeError, match="DATABASE_URL"):
        dependencias_de_produccion()
