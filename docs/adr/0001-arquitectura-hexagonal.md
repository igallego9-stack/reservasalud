# ADR-0001: Adoptar arquitectura hexagonal en citas-api

- **Estado:** aceptada
- **Fecha:** 2026-12-01
- **Decisores:** Responsable de calidad

## Contexto
citas-api tiene toda la lógica mezclada en un único archivo, dentro de la clase ServicioCitas. Lo demuestran la complejidad ciclomática V(G) = 13 en el método reservar y un historial con 10 cambios donde el 80 % los hizo una sola persona (ver `docs/evidencias/lab2/E5_20261201T170901Z.txt`), además de las 7 vulnerabilidades detectadas en el análisis estático, entre ellas la inyección SQL en las consultas (ver `docs/evidencias/lab2/E4_20261201T170454Z.txt`). Todo esto impide probar reservar sin tener que arrancar PostgreSQL, Mailpit y el reloj del sistema, y por eso mismo hoy servicio_citas.py está sin pruebas propias, solo una de ejemplo en `tests/caracterizacion/`.

## Opciones consideradas
1. Puertos y adaptadores con inyección de dependencias. Nos permite probar la lógica sin base de datos ni correo, aunque obliga a crear bastantes archivos e interfaces nuevas al principio.
2. Capas clásicas sin inversión de dependencias. Ordena un poco el código, pero el negocio sigue dependiendo directamente de la base de datos y cuesta mucho hacer pruebas aisladas.
3. No refactorizar y probar solo de extremo a extremo con Docker. No hace falta tocar el código actual, pero las pruebas son muy lentas y dependen de tener todos los contenedores levantados.
4. No hacer nada. No cuesta tiempo ahora, pero seguimos sin tests y con el agujero de inyección SQL abierto.

## Decisión
Elegimos la opción 1 porque podemos probar toda la lógica de negocio sin arrancar Docker ni servicios externos, y además separamos las consultas a la base de datos en un adaptador propio para corregir la inyección SQL.

## Consecuencias
- Positivas: podemos pasar pruebas unitarias rápidas sin PostgreSQL ni Mailpit y bajar la complejidad del método reservar.
- Negativas (lo que aceptamos pagar): habrá más carpetas y archivos que mantener y nos llevará un poco más de tiempo montar la estructura inicial.
- Cómo sabremos si nos equivocamos (indicador y umbral): si después de refactorizar el método reservar sigue teniendo un V(G) mayor que 5 o si tenemos menos del 80 % de cobertura en pruebas unitarias sin Docker.
