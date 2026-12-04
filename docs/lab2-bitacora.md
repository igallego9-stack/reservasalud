# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

- **Qué hice:** Preparé el entorno local, levanté los servicios con Compose y pasé el análisis estático con SonarQube Cloud junto con el historial del repositorio para diagnosticar el código heredado.
- **Qué medí:** Versiones del entorno: Python 3.12.3, git 2.43.0, Docker 29.8.0, Compose v5.5.1 y GNU Make 4.3. Métricas: 431 ncloc, 7 vulnerabilidades, 89 min de deuda técnica, ratio 89 / (30 × 431) = 0,688 % ≈ 0,7 %, V(G): reservar 13, cancelar 5, crear_tablas 3, historial 2, y un bus factor del 80 % (8 de 10 cambios de una sola persona).
- **Qué me bloqueó:** El arranque inicial de PostgreSQL y Mailpit tardó hasta estar listos para levantar la API y pasar las pruebas funcionales.
- **Cómo lo resolví:** Esperé a que los healthchecks de Docker Compose levantaran correctamente PostgreSQL y Mailpit antes de probar la API.
- **Evidencias:** E1 (versiones), E4 (SonarQube) y E5 (hotspots, bus factor y V(G)).

## Sesión 2 (Partes D a F)

- **Qué hice:** Blindé el comportamiento actual con pruebas de caracterización antes de tocar código, redacté el Plan de ACS v0.1 con sus riesgos y puertas de calidad (gates), y documenté la decisión arquitectónica en el ADR-0001.
- **Qué medí:** La suite quedó en 34 pruebas de caracterización aplicando particiones de equivalencia y valores límite (EP/BVA) sobre el horario; el plan define los requisitos RC-1 a RC-4 y las pruebas fijan el comportamiento para apoyar RC-4.
- **Qué me bloqueó:** La prueba de las 24 horas resultó no determinista al depender del reloj real del sistema, y la prueba de inyección SQL fallaba en rojo por la vulnerabilidad presente en el código.
- **Cómo lo resolví:** Anoté la no determinación de las 24 horas para resolverla en la refactorización, corregí la inyección SQL pasando la prueba de rojo a verde, y redacté el ADR-0001 para justificar la arquitectura hexagonal.
- **Evidencias:** 34 pruebas en E6, E7a/E7b (inyección SQL en rojo y verde), documento del Plan de ACS v0.1 y fichero ADR-0001.

## Sesión 3 (Partes G y H)

- **Qué hice:** Refactoricé el sistema separando dominio e infraestructura, añadí tests unitarios nuevos, configuré reglas de arquitectura con import-linter y documenté los contratos en el ADR-0002.
- **Qué medí:** Subí a 45 pruebas en total (34 de caracterización más 11 unitarias nuevas). En E10a obtuve 2,115 s de media en caracterización (62,2 ms/prueba) y 0,021 s en unitarias (1,9 ms/prueba), mientras que E10b corrió en 0,36 s sin Docker. Definí 3 contratos de import-linter.
- **Qué me bloqueó:** El ServicioCitas heredado mezclaba dominio, SQL, SMTP y reloj, por lo que los tests unitarios necesitaban Docker y el reloj era no determinista; además, la prueba de fuego rompió dos contratos de import-linter a propósito para verificar las reglas.
- **Cómo lo resolví:** Apliqué inversión de dependencias introduciendo el puerto Reloj y RelojFijo para estabilizar la prueba de las 24 horas, aislé el dominio de Docker, restauré las importaciones para cumplir los 3 contratos y los dejé registrados en el ADR-0002.
- **Evidencias:** E9 (refactor), tiempos de ejecución en E10a y E10b, E11a (dos contratos rotos), E11b (tres contratos cumplidos) y fichero ADR-0002.

## Sesión 4 (Partes I y J)

- **Qué hice:** Implanté el pipeline con sus puertas de calidad, audité dependencias, protegí la rama principal con un ruleset (I.5) y avancé en los ajustes de J.1 dejando pendientes los apartados §7, §12, el cambio de versión a 1.0.0 en pyproject.toml y la futura Release (J.2).
- **Qué medí:** Implanté y probé las puertas G0-G3 (demostrando el bloqueo de G3), detecté 4 CVE altas en python-multipart y, tras los ajustes de código en J.1, bajé la V(G) máxima a 5 dejando la suite en 46 pruebas.
- **Qué me bloqueó:** El pipeline saltaba por las 4 CVE altas de python-multipart; además, SonarQube marcó la contraseña por defecto en app.py y Ruff señaló una V(G)=8 que superaba el umbral.
- **Cómo lo resolví:** Eliminé python-multipart por no usarse y tener 4 CVE altas (ADR-0003), quité la contraseña por defecto en app.py, refactoricé aparte la función compleja para bajar la V(G) a 5 y configuré el ruleset en I.5 (queda pendiente terminar J.1 y publicar la Release v1.0.0 en J.2).
- **Evidencias:** E12a/E12b (G0 local), E13a/E13b y E14a (pipeline), E14b/E14c (bloqueo de G3), ruleset (I.5), ADR-0003 y E15 (pendiente, J.2).
