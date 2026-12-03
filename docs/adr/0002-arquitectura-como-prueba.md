# ADR-0002: La arquitectura como prueba con import-linter

- **Estado:** aceptada
- **Fecha:** 2026-12-03
- **Decisores:** Responsable de calidad

## Contexto
La ADR-0001 separa `citas-api` en dominio, aplicación, adaptadores y API, y afirma que el dominio no depende de la tecnología. Esa regla solo estaba sostenida por la revisión manual: nada impedía que alguien importara `sqlalchemy` o `smtplib` desde `dominio` y que la arquitectura se degradara poco a poco. El riesgo no es solo el import directo: `aplicacion` importa `dominio.modelos`, así que un import prohibido en el dominio se cuela en los casos de uso sin que nadie lo vea en la revisión. La prueba de fuego de la evidencia `E11a` lo demuestra: dos imports temporales en `dominio/modelos.py` rompen dos contratos a la vez, el del dominio y el de los casos de uso.

## Opciones consideradas
1. Contratos ejecutables con import-linter: capas (`api > adaptadores > aplicacion > dominio`) y dos contratos `forbidden`, uno para el dominio y otro para los casos de uso.
2. Revisión manual en cada Pull Request con una lista de comprobación. No añade herramientas, pero depende de que el revisor se acuerde y no detecta dependencias transitivas.
3. Una prueba propia que recorra los imports con el módulo `ast`. Control total, pero hay que escribir y mantener el analizador, resolver imports dinámicos y explicar los fallos con nuestro propio formato.
4. No hacer nada y confiar en que el equipo respete la ADR-0001.

## Decisión
Elegimos la opción 1 porque convierte la ADR-0001 en un contrato que se ejecuta en segundos, detecta cadenas de imports transitivas y se integra en el pre-commit y en el pipeline (G0 y G1). La configuración vive en `pyproject.toml` con `include_external_packages = true`, y la evidencia `E11b` demuestra que los tres contratos quedan en verde: `Contracts: 3 kept, 0 broken`.

## Consecuencias
- Positivas: una dependencia prohibida falla antes de llegar a la revisión; el mensaje de import-linter muestra la cadena completa (`aplicacion -> dominio.modelos -> sqlalchemy`), no solo el archivo culpable; el coste de ejecución es de segundos.
- Negativas (lo que aceptamos pagar): añadimos una herramienta de desarrollo (import-linter 2.17) y una configuración que hay que mantener; existe la tentación de tapar un fallo con `ignore_imports` en lugar de corregir el diseño.
- Cómo sabremos si nos equivocamos (indicador y umbral): si aparece un `ignore_imports` sin justificar en una ADR, o si `lint-imports` deja de ejecutarse en el pre-commit o en el pipeline. Mientras los tres contratos se mantengan en `3 kept, 0 broken`, la decisión sigue siendo válida.
EOF
