"""Pruebas de caracterización: cancelar y historial (Parte E, Paso E.4).

Fijan el comportamiento actual del sistema heredado.
"""

from tests.caracterizacion.conftest import dia_laborable, solicitud


def _reservar_dermatologia(cliente, telefono, hora=10):
    """Reserva una cita de dermatología y devuelve el id."""
    inicio = dia_laborable(hora=hora)
    r = cliente.post(
        "/citas", json=solicitud(telefono=telefono, inicio=inicio.isoformat())
    )
    assert r.status_code == 201
    return r.json()["id"], inicio


def test_cancelar_con_antelacion_devuelve_204_y_sms(cliente, buzon_sms):
    """Cancelar con más de 24 h de antelación devuelve 204 y envía SMS."""
    cita_id, _ = _reservar_dermatologia(cliente, "+34600111222")

    buzon_sms.limpiar()
    r = cliente.delete(f"/citas/{cita_id}")
    assert r.status_code == 204

    sms = buzon_sms.mensajes()
    assert len(sms) == 1
    assert sms[0]["asunto"] == "Cita cancelada"


def test_cancelar_dos_veces_devuelve_409(cliente):
    """Cancelar una cita ya cancelada devuelve 409."""
    cita_id, _ = _reservar_dermatologia(cliente, "+34600111333")

    r1 = cliente.delete(f"/citas/{cita_id}")
    assert r1.status_code == 204

    r2 = cliente.delete(f"/citas/{cita_id}")
    assert r2.status_code == 409
    assert r2.json() == {"detail": "La cita ya estaba cancelada"}


def test_cancelar_cita_inexistente_devuelve_404(cliente):
    """Cancelar una cita que no existe devuelve 404."""
    r = cliente.delete("/citas/999999")
    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


def test_cita_cancelada_libera_el_hueco(cliente):
    """Tras cancelar, otro paciente puede reservar la misma franja."""
    inicio = dia_laborable(hora=11)

    r1 = cliente.post(
        "/citas", json=solicitud(telefono="+34600111444", inicio=inicio.isoformat())
    )
    assert r1.status_code == 201
    cita_id = r1.json()["id"]

    cliente.delete(f"/citas/{cita_id}")

    r2 = cliente.post(
        "/citas", json=solicitud(telefono="+34600111555", inicio=inicio.isoformat())
    )
    assert r2.status_code == 201


def test_historial_ordenado_por_fecha_con_estado(cliente):
    """El historial devuelve las citas ordenadas por inicio y con su estado."""
    h1 = dia_laborable(hora=9)
    h2 = dia_laborable(hora=11)

    cliente.post("/citas", json=solicitud(inicio=h1.isoformat()))
    cliente.post("/citas", json=solicitud(inicio=h2.isoformat()))

    telefono = "+34600111222"
    r = cliente.get(f"/pacientes/{telefono}/citas")
    assert r.status_code == 200

    citas = r.json()
    assert len(citas) == 2
    assert citas[0]["inicio"] <= citas[1]["inicio"]
    for c in citas:
        assert "estado" in c
        assert c["estado"] in ("activa", "cancelada")


def test_paciente_sin_citas_recibe_lista_vacia(cliente):
    """Un paciente sin citas obtiene una lista vacía."""
    r = cliente.get("/pacientes/+34600999888/citas")
    assert r.status_code == 200
    assert r.json() == []


def test_especialidades_devuelve_tres_con_duracion(cliente):
    """GET /especialidades devuelve las tres especialidades con su duración."""
    r = cliente.get("/especialidades")
    assert r.status_code == 200

    esp = {e["especialidad"]: e["duracion_min"] for e in r.json()}
    assert esp == {"cardiologia": 45, "dermatologia": 30, "medicina_general": 30}