"""Pruebas de caracterización: horario de consulta (Parte E, Paso E.3).

Partición de equivalencia y valores límite del horario de reservar.
"""

from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def _sabado_cercano():
    """Próximo sábado a partir de dentro de 14 días."""
    d = dia_laborable(dias_vista=14)
    while d.weekday() != 5:  # 5 = sábado
        d += timedelta(days=1)
    return d.replace(hour=10, minute=0, second=0, microsecond=0)


# ---------- Partición de equivalencia ----------


@pytest.mark.parametrize(
    ("inicio_texto", "espera_422"),
    [
        ("07:45", True),  # antes de la apertura
        ("20:00", True),  # después del último inicio permitido
        ("10:07", True),  # minuto que no es múltiplo de 15
    ],
    ids=["07:45", "20:00", "10:07"],
)
def test_horario_fuera_de_particion_valida_devuelve_422(cliente, inicio_texto, espera_422):
    """Entradas fuera de las clases válidas devuelven 422."""
    d = dia_laborable(hora=10)
    inicio = d.replace(hour=int(inicio_texto[:2]), minute=int(inicio_texto[3:]))

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    assert r.status_code == 422


@pytest.mark.parametrize(
    ("inicio_texto",),
    [
        ("08:00",),  # apertura exacta
        ("08:15",),  # dentro del horario, múltiplo de 15
        ("12:00",),  # dentro del horario
        ("19:30",),  # último inicio permitido
    ],
    ids=["08:00", "08:15", "12:00", "19:30"],
)
def test_horario_dentro_de_particion_valida_devuelve_201(cliente, inicio_texto):
    """Entradas dentro de la clase válida devuelven 201."""
    d = dia_laborable(hora=10)
    inicio = d.replace(hour=int(inicio_texto[:2]), minute=int(inicio_texto[3:]))

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    assert r.status_code == 201


# ---------- Valores límite ----------


@pytest.mark.parametrize(
    ("inicio_texto", "espera_422"),
    [
        ("07:45", True),  # justo debajo de apertura (08:00)
        ("08:00", False),  # en el límite de apertura: válido
        ("19:30", False),  # en el límite de último inicio: válido
        ("19:45", True),  # justo encima de último inicio (19:30 + 15 min)
    ],
    ids=["07:45", "08:00", "19:30", "19:45"],
)
def test_limites_horario(cliente, inicio_texto, espera_422):
    """Valores justo debajo, en el límite y justo encima de los bordes."""
    d = dia_laborable(hora=10)
    inicio = d.replace(hour=int(inicio_texto[:2]), minute=int(inicio_texto[3:]))

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    if espera_422:
        assert r.status_code == 422
    else:
        assert r.status_code == 201


# ---------- Fin de semana ----------


def test_fin_de_semana_devuelve_422(cliente):
    """Sábado o domingo: la consulta no abre."""
    sabado = _sabado_cercano()

    r = cliente.post("/citas", json=solicitud(inicio=sabado.isoformat()))
    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}


# ---------- Pregunta incómoda ----------


def test_cardiologia_a_las_1930_termina_despues_de_cerrar(cliente):
    """Una cita de cardiología a las 19:30 es aceptada (inicio <= 19:30)
    y termina a las 20:15, fuera del horario de consulta.

    ✎ Esto es el comportamiento actual. Abrir Issue para decidir si se permite.
    """
    d = dia_laborable(hora=10)
    inicio = d.replace(hour=19, minute=30)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )
    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(hour=20, minute=15).isoformat()
