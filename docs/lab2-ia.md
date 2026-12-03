He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E017

## Entrada 1

- **Herramienta:** Claude (asistente de IA de Anthropic, aplicación Claude)
- **Prompt (literal, copiado tal cual):**

  > Vamos a pasar con el laboratorio 2, esto es lo que me ha proporcionado el profesor [ruta de la carpeta reservasalud-lab2] y [ruta del PDF de la guía del Lab 2]

  > Como tutor

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Visión general de la guía y del repositorio heredado; Parte 0
- **Propósito (para qué lo necesitaba):** Entender qué pide el laboratorio, la política de IA y qué comprueba cada paso de la Parte 0, usando la IA solo como tutor
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante con sus palabras]
- **Evidencia de ejecución:** no aplica

## Entrada 2

- **Herramienta:** Claude (asistente de IA de Anthropic, aplicación Claude)
- **Prompt (literal, copiado tal cual):**

  > Vale pero quiero que el md de ia lo hagas tu, pero lo que tenga que explicar yo con mis palabras lo vemos al final del laboratorio

- **Código recibido (el fragmento, o la ruta del archivo donde está):** la estructura de este mismo archivo (docs/lab2-ia.md), preparada a partir de plantillas/IA.md
- **Dónde lo usé (parte, archivo o pregunta):** docs/lab2-ia.md, Paso A.7
- **Propósito (para qué lo necesitaba):** Que el borrador de la declaración de uso de IA esté preparado con la estructura de la plantilla y con las entradas ya registradas
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante con sus palabras]
- **Evidencia de ejecución:** [PENDIENTE: enlace al commit o al PR de tu repositorio donde subes este archivo]

## Entrada 3

- **Herramienta:** Claude (asistente de IA de Anthropic, aplicación Claude)
- **Prompt (literal, copiado tal cual):**

  > (Pegué en el chat la salida de `git status` tras copiar el repositorio con `cp -r`: 32 archivos «modified». Después pegué la salida de `git diff --stat`, `git diff --ignore-cr-at-eol --stat`, `git config core.autocrlf` y `file src/citas_api/main.py`.)

- **Código recibido (el fragmento, o la ruta del archivo donde está):**

  ```
  git diff | head -8
  git config core.fileMode false && git status
  ```

- **Dónde lo usé (parte, archivo o pregunta):** Parte A, Paso A.1, justo después de copiar el repositorio a Ubuntu
- **Propósito (para qué lo necesitaba):** Entender por qué Git marcaba 32 archivos como modificados sin cambios de contenido y dejar el árbol de trabajo limpio
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante con sus palabras]
- **Evidencia de ejecución:** [PENDIENTE: salida de `git status` con «working tree clean» (ya la tienes en tu terminal; guárdala con scripts/evidencia.sh si quieres)]

## Entrada 4

- **Herramienta:** Claude (asistente de IA de Anthropic, aplicación Claude)
- **Prompt (literal, copiado tal cual):**

  > Los merges damelos por comando, que no me tenga que meter a git

- **Código recibido (el fragmento, o la ruta del archivo donde está):**

  ```
  gh pr merge 2 --squash --delete-branch
  gh pr merge 4 --squash --delete-branch
  ```

- **Dónde lo usé (parte, archivo o pregunta):** Parte A, pasos A.3 y A.6 (PR #2 y PR #4)
- **Propósito (para qué lo necesitaba):** Fusionar los PR con Squash and merge desde la terminal en lugar de la web
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante con sus palabras]
- **Evidencia de ejecución:** Pull requests #2 y #4 de mi repositorio, fusionados con squash

## Entrada 5

- **Herramienta:** Claude (asistente de IA de Anthropic, aplicación Claude)
- **Prompt (literal, copiado tal cual):**

  > (Opción 1 elegida al ofrecerme activar Dependabot por comando; ejecuté los dos comandos que me dio Claude.)

- **Código recibido (el fragmento, o la ruta del archivo donde está):**

  ```
  gh api -X PUT repos/igallego9-stack/reservasalud/vulnerability-alerts
  gh api -X PUT repos/igallego9-stack/reservasalud/automated-security-fixes
  ```

- **Dónde lo usé (parte, archivo o pregunta):** Parte A, Paso A.6 (interruptores de Dependabot)
- **Propósito (para qué lo necesitaba):** Activar Dependabot alerts y Dependabot security updates sin entrar en la web
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante con sus palabras]
- **Evidencia de ejecución:** salida de `gh api repos/igallego9-stack/reservasalud --jq '.security_and_analysis'` mostrando `dependabot_security_updates` enabled

## Entrada 6

- **Herramienta:** Claude (asistente de IA de Anthropic, aplicación Claude)
- **Prompt (literal, copiado tal cual):**

  > israel@DESKTOP-PR9SCKU:~/reservasalud$ gh api repos/igallego9-stack/reservasalud/rulesets
  > []

  (Había pegado antes la salida vacía de `gh api .../rulesets --jq '.[] | {name, enforcement}'` y Claude me ofreció crear el ruleset por comando.)

- **Código recibido (el fragmento, o la ruta del archivo donde está):** un `gh api -X POST repos/igallego9-stack/reservasalud/rulesets --input -` con un JSON que define el ruleset «main protegida»: `enforcement` active, `bypass_actors` vacío, `~DEFAULT_BRANCH`, reglas `deletion`, `non_fast_forward` y `pull_request` con 0 aprobaciones
- **Dónde lo usé (parte, archivo o pregunta):** Parte A, Paso A.5 (proteger main)
- **Propósito (para qué lo necesitaba):** Crear el ruleset de la tabla de la guía desde la terminal en lugar de la web
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante con sus palabras]
- **Evidencia de ejecución:** salida de `gh api repos/igallego9-stack/reservasalud/rulesets --jq '.[] | {name, enforcement}'` con `main protegida` y `enforcement: active`; y la evidencia E2b del paso A.7

## Entrada 7

- **Herramienta:** OpenCode (DeepSeek V4.1 Flash Free)
- **Prompt (literal, copiado tal cual):**

  > Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica: línea, principio o regla que incumple, gravedad (alta, media, baja) y una propuesta concreta de cambio. Incluye diseño (SOLID), seguridad, pruebas y estilo.

- **Código recibido (el fragmento, o la ruta del archivo donde está):** la revisión completa de `servicio_citas.py`, guardada en `docs/evidencias/lab2/E8_revision-ia.md`
- **Dónde lo usé (parte, archivo o pregunta):** Parte F, pasos F.2 y F.3; `docs/revision-estructural.md`
- **Propósito (para qué lo necesitaba):** Obtener una segunda revisión del servicio heredado y auditar sus aciertos, opiniones y alucinaciones
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante]
- **Evidencia de ejecución:** `docs/evidencias/lab2/E8_revision-ia.md` y el PR de la Parte F

## Entrada 8

- **Herramienta:** OpenCode (DeepSeek V4.1 Flash Free)
- **Prompt (literal, copiado tal cual):**

  > Se ha quedado asi la cosa

  > (Adjunté dos capturas del estado del repositorio y de los PRs. La IA comprobó que faltaban las pruebas unitarias de G.7 y las evidencias de G.8, y las generó sin que yo se lo pidiera explícitamente.)

- **Código recibido (el fragmento, o la ruta del archivo donde está):** `tests/unit/__init__.py`, `tests/unit/dobles.py`, `tests/unit/test_casos_de_uso.py` y `tests/unit/test_api.py`; los comandos de `ruff`, `pytest`, `scripts/medir_suites.sh` y `scripts/evidencia.sh`; y el PR #16
- **Dónde lo usé (parte, archivo o pregunta):** Parte G, pasos G.7 y G.8; `tests/unit/`; `docs/evidencias/lab2/E9_20261203T123345Z.txt`, `E10a_20261203T123849Z.txt` y `E10b_20261203T123929Z.txt`; PR #16
- **Propósito (para qué lo necesitaba):** Completar las pruebas unitarias con dobles y la medición de las dos suites que había dejado pendientes, sin volver a arrancar Docker
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante]
- **Evidencia de ejecución:** PR #16 y las evidencias E9, E10a y E10b

## Entrada 9

- **Herramienta:** OpenCode (DeepSeek V4.1 Flash Free)
- **Prompt (literal, copiado tal cual):**

  > Vale entonces tiene que aprovarme el pr 16 y 17, podemos seguir sin que los apruebe? Ahora mismo no esta disponible

  > (La IA siguió con la Parte H a partir de esta pregunta y ejecutó los cambios: editó `pyproject.toml`, escribió la ADR-0002, generó las evidencias E11a/E11b y hizo los commits y el PR #18. Yo revisé el resultado después.)

- **Código recibido (el fragmento, o la ruta del archivo donde está):** la configuración de `[tool.importlinter]` en `pyproject.toml` con los tres contratos, `docs/adr/0002-arquitectura-como-prueba.md`, los comandos `lint-imports` y `scripts/evidencia.sh` de E11a/E11b, y el PR #18
- **Dónde lo usé (parte, archivo o pregunta):** Parte H, pasos H.1 a H.3; `pyproject.toml`, `docs/adr/0002-arquitectura-como-prueba.md`, `docs/evidencias/lab2/E11a_20261203T130851Z.txt` y `E11b_20261203T130856Z.txt`; PR #18
- **Propósito (para qué lo necesitaba):** Convertir la arquitectura hexagonal de la ADR-0001 en contratos ejecutables y comprobar que fallan si el dominio o la aplicación importan tecnología
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante]
- **Evidencia de ejecución:** PR #18 y las evidencias E11a (2 contratos roto) y E11b (3 kept, 0 broken)

**Incidencia:** la IA ejecutó esta parte y hizo los commits y el PR #18 sin mi consentimiento. Por eso cerré el #18 y rehago la Parte H yo mismo; la constancia del rehacer está en la Entrada 10.

## Entrada 10

- **Herramienta:** OpenCode (DeepSeek V4.1 Flash Free)
- **Prompt (literal, copiado tal cual):**

  > Si, vamos a rehacer la parte H, y deja constancia en el ia-md que la hemos rehecho porq tu la hiciste sin mi consentimiento

- **Código recibido (el fragmento, o la ruta del archivo donde está):** los comandos para cerrar el PR #18, recrear la rama, añadir los contratos de import-linter, ejecutar la prueba de fuego, generar E11a/E11b y abrir el PR; y el borrador de la ADR-0002
- **Dónde lo usé (parte, archivo o pregunta):** Parte H rehecha; `pyproject.toml`, `docs/adr/0002-arquitectura-como-prueba.md`, `docs/evidencias/lab2/` y el PR #19
- **Propósito (para qué lo necesitaba):** Rehacer yo mismo la Parte H que la IA había ejecutado sin mi consentimiento, para que la ejecución y la autoría sean mías
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante]
- **Evidencia de ejecución:** PR #19 y las evidencias E11a/E11b nuevas

<!--
Instrucciones para completar este borrador antes de entregar:
1. Sustituye el código de clase de la cabecera (nunca pongas tu nombre ni tu matrícula).
2. Rellena TODOS los campos "[PENDIENTE: ...]" con tus palabras. Un campo vacío convierte la entrada en incompleta.
3. Añade una entrada nueva cada vez que uses la IA para algo más (copia el bloque, numera: Entrada 3, 4...).
4. Si un día copias código de la IA, tienes que ejecutarlo, explicarlo, y poner el prompt y el código aquí, y la evidencia de ejecución.
5. Borra este comentario y los avisos entre corchetes cuando lo tengas todo.
6. El commit lo haces tú, no la IA.
-->

## Entrada 11

- **Herramienta:** OpenCode (DeepSeek V4.1 Flash Free)
- **Prompt (literal, copiado tal cual):**

  > Ya esta, seguimos

  > (La IA continuó con la Parte I: me dio los comandos de pre-commit, SonarQube, Semgrep, el workflow de G1/G2 y el borrador de la ADR-0003. Yo ejecuté los comandos y revisé el resultado.)

- **Código recibido (el fragmento, o la ruta del archivo donde está):** los comandos y archivos de la Parte I: `.pre-commit-config.yaml`, `sonar-project.properties`, `.semgrep/reservasalud.yml`, `.github/workflows/calidad.yml`, `.github/CODEOWNERS` y el borrador de `docs/adr/0003-eliminar-python-multipart.md`
- **Dónde lo usé (parte, archivo o pregunta):** Parte I, pasos I.1 a I.5; PR #20
- **Propósito (para qué lo necesitaba):** Configurar los gates G0, G1 y G2, capturar el rojo de Trivy, eliminar la dependencia vulnerable y preparar la regla de G3
- **Qué hace (con mis palabras; línea a línea si es corto):** [PENDIENTE: lo escribe el estudiante]
- **Evidencia de ejecución:** PR #20 y las evidencias E13a/E13b
