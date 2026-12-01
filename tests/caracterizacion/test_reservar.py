"""Pruebas de caracterización: reserva de citas (Parte E).

Fijan el comportamiento actual del sistema heredado. No corregimos nada aquí;
si algo parece un error, se anota en un Issue y se corrige después.
"""

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(minute=45).isoformat()
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"


def test_reservar_asigna_primer_profesional_libre(cliente):
    """Dos reservas seguidas de cardiología: Lucía primero, Andrés después."""
    inicio = dia_laborable(hora=10)

    r1 = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )
    assert r1.status_code == 201
    assert r1.json()["profesional"] == "Dra. Lucía Ferrer"

    r2 = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )
    assert r2.status_code == 201
    assert r2.json()["profesional"] == "Dr. Andrés Molina"


def test_si_todos_ocupados_devuelve_409(cliente):
    """Tercera reserva de dermatología a la misma hora (solo hay dos dermatólogos)."""
    inicio = dia_laborable(hora=11)

    cliente.post(
        "/citas", json=solicitud(especialidad="dermatologia", inicio=inicio.isoformat())
    )
    cliente.post(
        "/citas", json=solicitud(especialidad="dermatologia", inicio=inicio.isoformat())
    )

    r = cliente.post(
        "/citas", json=solicitud(especialidad="dermatologia", inicio=inicio.isoformat())
    )
    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}


def test_telefono_con_spaces_se_normaliza_en_sms(cliente, buzon_sms):
    """El destinatario del SMS no lleva espacios."""
    inicio = dia_laborable(hora=12)

    r = cliente.post(
        "/citas",
        json=solicitud(
            telefono="+34 600 111 222",
            especialidad="dermatologia",
            inicio=inicio.isoformat(),
        ),
    )
    assert r.status_code == 201

    sms = buzon_sms.mensajes()
    assert len(sms) == 1
    assert sms[0]["para"] == "34600111222@sms.reservasalud.test"


def test_texto_exacto_sms_confirmacion(cliente, buzon_sms):
    """El texto del SMS incluye fecha, hora, profesional y referencia."""
    inicio = dia_laborable(hora=10, minuto=0)

    r = cliente.post(
        "/citas",
        json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat()),
    )
    assert r.status_code == 201
    cita = r.json()

    sms = buzon_sms.mensajes()
    assert len(sms) == 1
    assert sms[0]["asunto"] == "Cita confirmada"
    esperado = (
        f"ReservaSalud: cita de cardiologia el {inicio:%d/%m/%Y} "
        f"a las {inicio:%H:%M} con Dra. Lucía Ferrer. Ref. {cita['id']}"
    )
    assert sms[0]["texto"] == esperado


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "600"}, "Teléfono no válido"),
        ({"telefono": "600-111-222"}, "Teléfono no válido"),
        ({"inicio": "no-es-una-fecha"}, "Fecha no válida"),
        ({"inicio": "2020-01-01T10:00:00"}, "No se puede reservar en el pasado"),
    ],
)
def test_datos_no_validos_devuelven_422_sin_sms(cliente, buzon_sms, cambios, detalle):
    """Seis entradas inválidas devuelven 422 y no envían SMS."""
    buzon_sms.limpiar()

    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_dos_citas_cardiologia_1000_y_1015(cliente):
    """La cita de las 10:00 dura 45 min (hasta 10:45). A las 10:15 el sistema
    también asigna Dra. Lucía Ferrer porque solo comprueba el inicio exacto,
    no solapamiento de franjas. Es un comportamiento actual que fijamos tal cual.

    ✎ Abrir Issue para revisar este solapamiento después de la refactorización.
    """
    h10 = dia_laborable(hora=10, minuto=0)
    h1015 = dia_laborable(hora=10, minuto=15)

    r1 = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=h10.isoformat())
    )
    assert r1.status_code == 201
    assert r1.json()["profesional"] == "Dra. Lucía Ferrer"

    r2 = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=h1015.isoformat())
    )
    assert r2.status_code == 201
    assert r2.json()["profesional"] == "Dra. Lucía Ferrer"