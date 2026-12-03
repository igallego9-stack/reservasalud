"""Adaptador de reloj: devuelve la hora real del sistema."""

from datetime import datetime

from citas_api.dominio.puertos import Reloj


class RelojSistema(Reloj):
    def ahora(self) -> datetime:
        return datetime.now()
