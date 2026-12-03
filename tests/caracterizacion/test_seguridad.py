"""Prueba de caracterización de seguridad: inyección SQL en el historial (Parte E.5).

Esta prueba reproduce el ataque detectado en la Parte C. Antes de corregir
el SQL, debe fallar (la API devuelve citas de otro paciente).
"""

from tests.caracterizacion.conftest import solicitud


def test_historial_no_es_vulnerable_a_inyeccion_sql(cliente):
    cliente.post("/citas", json=solicitud(telefono="+34600111222"))

    r = cliente.get("/pacientes/x' OR '1'='1/citas")

    assert r.status_code == 200
    assert r.json() == []
