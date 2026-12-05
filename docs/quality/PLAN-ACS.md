# Plan de ACS · ReservaSalud · v0.1

<!--
Estructura de las diapositivas 3.8.3 (contenido mínimo de cada sección) y 3.8.4
(extracto del plan v3.2 de ReservaSalud) del Tema 3.
Este documento explica el QUÉ y el PORQUÉ. El CÓMO ejecutable vive en el repositorio:
.github/workflows/, .pre-commit-config.yaml, pyproject.toml, sonar-project.properties...
Cada cambio de este plan se hace por Pull Request, como el código.
-->

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla vacía |
| 0.1 | 2026-12-01 | E017 | Primera versión: línea base, requisitos, gates y riesgos |

## 1. Propósito, alcance y contexto  ·  Lab 2
`citas-api` es el servicio backend de ReservaSalud para gestionar citas médicas. Lo usan los pacientes para pedir o cancelar citas y el personal sanitario para ver sus agendas.

En esta versión 0.1 toda la lógica está metida en `ServicioCitas`, sin pruebas propias (solo una de ejemplo), con V(G) = 13 en `reservar` y 7 vulnerabilidades abiertas (`docs/evidencias/lab2/E4_20261201T170454Z.txt` y `E5_20261201T170901Z.txt`).

| ID | Característica ISO/IEC 25010 | Requisito medible | Cómo se mide |
|---|---|---|---|
| RC-1 | Mantenibilidad (Analizabilidad) | Complejidad ciclomática V(G) ≤ 5 en las funciones del dominio. | Ruff (`C901`) y SonarQube Cloud. |
| RC-2 | Mantenibilidad (Capacidad de ser probado) | Cobertura de pruebas unitarias ≥ 80 % en el dominio sin Docker. | `pytest --cov` y SonarQube Cloud. |
| RC-3 | Seguridad (Confidencialidad) | 0 vulnerabilidades críticas o altas y 0 secretos en el código. | Semgrep, Trivy y Gitleaks. |
| RC-4 | Fiabilidad (Tolerancia a fallos) | 0 citas duplicadas en el mismo hueco y rechazo de datos no válidos. | Existe al menos una prueba unitaria en `pytest` que intenta reservar el mismo hueco dos veces y falla. |

## 2. Marco normativo  ·  Lab 2
- **RGPD:** Aplica porque guardamos datos personales y de salud de los pacientes en las citas, así que hay que evitar accesos sin permiso o fugas de datos.
- **NIS2 / CRA:** Aplica por ser un servicio del sector salud (NIS2) y un producto con elementos digitales (CRA), lo que nos obliga a vigilar fallos de seguridad y revisar las librerías externas que usamos.
- **AI Act:** Aplica al módulo que recomienda huecos libres, que debe ser transparente y tener supervisión humana para no dejar fuera a ningún paciente.

## 3. Organización y roles  ·  Lab 2
| Actividad | Autor | Revisor | Profesor (Tech Lead) |
|---|---|---|---|
| Escribir código y pruebas | R | C | I |
| Revisar Pull Requests | I | R | A |
| Cambiar el Plan de ACS y ADRs | R | C | A |
| Aprobar excepciones en los gates | C | I | R / A |

*R = Responsable, A = Aprobador, C = Consultado, I = Informado.*

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5
<!-- Se completa en el Lab 5. -->

## 5. Estándares y Definition of Done  ·  Lab 2
Un Pull Request está terminado y listo para hacer merge cuando cumple todo esto:
- Pasa el formato, el linter y las reglas de arquitectura en local (`pre-commit`).
- El dominio no importa nada de PostgreSQL, Mailpit ni del reloj del sistema.
- Tiene pruebas unitarias nuevas para lo que se haya tocado y pasan todas.
- Pasa todos los checks obligatorios de GitHub Actions y SonarQube Cloud.
- Si cambia una decisión de diseño, se añade o actualiza su ADR en `docs/adr/`.
- Tiene al menos una revisión aprobada por otra persona.

## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3
Usamos una pirámide de pruebas con muchos tests unitarios en la base y pocos tests lentos arriba:
- **Unitarias (base):** Prueban las reglas de los casos de uso y del dominio usando dobles en memoria para la base de datos, el correo y el reloj. Se ejecutan con `pytest` sin arrancar Docker.
- **Integración (medio):** Comprueban que los adaptadores reales hablan bien con PostgreSQL y Mailpit.
- **Extremo a extremo (cima):** Prueban la API completa con todos los contenedores levantados.

En este Lab 2 separamos el dominio para empezar la base unitaria y llegar al 80 % de cobertura. En el Lab 3 añadiremos integración, E2E y mutación.

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)
| Gate | Criterio | Umbral | Acción | Responsable | Evidencia |
|---|---|---|---|---|---|
| **G0** | `pre-commit` en local con Ruff, Gitleaks e `import-linter` | 0 errores de estilo, 0 secretos y 0 saltos de capa | Hard (bloquea commit) | Autor | E12a (Gitleaks) y E12b (import-linter), más la salida de pre-commit |
| **G1** | CI en GitHub Actions: `build`, `pytest`, Semgrep y Trivy | Build OK, 100 % tests OK y 0 hallazgos altos o críticos de Semgrep y Trivy | Hard (bloquea merge) | Autor / CI | E13a (Trivy en rojo), E13b (cuatro checks en verde) y E14a (Semgrep) |
| **G2** | SonarQube Cloud con perfil «Sonar way» sobre código nuevo | Quality Gate «Passed» (incluye cobertura ≥ 80 %) | Hard (bloquea merge) | Revisor / CI | E13b y el panel de SonarQube Cloud |
| **G3** | Revisión humana en GitHub (`CODEOWNERS` y ruleset) | 1 aprobación obligatoria | Hard (bloquea merge) | Revisor | E14b/E14c y el ruleset main protegida (28493791) |
| **G4** | Planificado (Lab 4) | Planificado (Lab 4) | Planificado | — | — |
| **G5** | Planificado (Lab 3) | Planificado (Lab 3) | Planificado | — | — |
| **G6** | Planificado (Lab 5) | Planificado (Lab 5) | Planificado | — | — |

## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4
- **Herramientas:** Gitleaks en local para no subir secretos, Semgrep en CI para análisis estático de seguridad, Trivy para revisar fallos en dependencias/contenedores y Dependabot para avisar de librerías desactualizadas.
- **Plazos de corrección:**
  - **Crítica** (por ejemplo, inyección SQL o una contraseña en el código): máximo **48 h**.
  - **Alta** (por ejemplo, una librería con fallo grave): máximo **7 días**.

## 9. Despliegue y gestión de cambios  ·  Lab 4

## 10. Observabilidad e incidentes  ·  Lab 5

## 11. Fiabilidad y resiliencia  ·  Lab 5

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5
| Medida | Valor v0.1 | Valor v1.0.0 |
|---|---|---|
| Líneas de código (LOC) | 431 | 404 |
| Deuda técnica | 89 min (0,7 %) | 5 min (0,0 %) |
| Complejidad ciclomática V(G) de `reservar` | 13 | 3 en ReservarCita.__call__ (máxima del proyecto: 5) |
| Vulnerabilidades abiertas | 7 | 0 (S6698 corregida) |

## 13. Riesgos  ·  Lab 2
| Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|
| Inyección SQL en las consultas | Alta | Alto | Llevar las consultas a un adaptador propio con parámetros y revisarlo con Semgrep y SonarQube. |
| Bus factor del 80 % (una persona hizo 8 de 10 cambios) | Alta | Medio | Separar el código en puertos y adaptadores pequeños y exigir revisión en cada PR. |
| Contraseñas o secretos en el código | Media | Alto | Sacar credenciales a variables de entorno y bloquear commits con Gitleaks en G0. |

## 14. Mejora continua y revisión  ·  Lab 2
Este plan se revisa al terminar cada laboratorio o cuando haya un cambio importante de arquitectura. Los cambios se proponen por Pull Request y los aprueba el Profesor (Tech Lead) junto con el Revisor. Todo el historial queda guardado en los commits y Pull Requests de GitHub.
