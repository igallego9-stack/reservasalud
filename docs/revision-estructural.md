# Revisión estructural de `ServicioCitas`

**Alumno:** E017 · **Fecha:** 2026-12-03 · **Archivo revisado:** `src/citas_api/servicio_citas.py`, 201 líneas (recuperado con `git show lab2-inicio:src/citas_api/servicio_citas.py`; en `main` ya se retiró en la Parte G) · **Referencias:** Tema 2, §2.5 (SOLID y code smells), Conventional Comments y ADR-0001.

## 1. Revisión propia

| # | Smell o principio | Dónde | Severidad | Comentario (Conventional Comments) |
|---|---|---|---|---|
| 1 | SRP | 29-201 | Alta | `issue (blocking):` `ServicioCitas` tiene cinco motivos para cambiar: valida, crea el esquema, elige profesional, persiste, envía SMS y traduce errores a HTTP. Propongo separar dominio, casos de uso y adaptadores (ADR-0001). |
| 2 | DIP | 30-38, 80, 131-133, 153-155, 172-174 | Alta | `issue (blocking):` el servicio crea sus dependencias (`create_engine`, `smtplib.SMTP`) y llama a `datetime.now()` directamente. No se puede probar sin PostgreSQL, Mailpit y el reloj real. Propongo inyectar repositorio, notificador y reloj por constructor. |
| 3 | Inyección SQL | 182 | Alta | `issue (blocking):` `historial` interpola `tel` en la consulta con una f-string. La prueba `tests/caracterizacion/test_seguridad.py` lo reproduce y el PR #12 lo corrige con `:t`. |
| 4 | OCP / DRY | 15, 88-91, 121-133, 163-174 | Media | `issue (non-blocking):` la duración está en `DURACIONES` y en el `if/else` de `reservar`; añadir una especialidad de 60 minutos obliga a tocar dos sitios. El envío de SMS también está duplicado en `reservar` y `cancelar`. Propongo una única fuente de verdad y un adaptador `Notificador`. |
| 5 | Acoplamiento a HTTP | 70-111, 150-158 | Media | `issue (non-blocking):` la lógica de negocio lanza `HTTPException`; el dominio conoce FastAPI. Propongo errores de dominio y traducción en la capa API. |
| 6 | N+1 | 186-190 | Baja | `suggestion (non-blocking):` `historial` hace una consulta por cada cita para obtener el nombre del profesional. Propongo un `JOIN` o una consulta única. |
| 7 | Consistencia | 112-133, 159-174 | Media | `question (non-blocking):` la cita se guarda/actualiza y después se envía el SMS. Si el SMTP falla, la cita queda confirmada/cancelada pero el paciente no recibe el aviso. ¿Aceptamos ese riesgo o hace falta un outbox/reintento? |
| 8 | Concurrencia | 99-119 | Media | `thought (non-blocking):` entre el `SELECT count(*)` y el `INSERT` no hay una restricción única ni un lock; dos peticiones simultáneas podrían elegir el mismo profesional. Una `UNIQUE (profesional_id, inicio)` o un `SELECT ... FOR UPDATE` lo evitaría. |
| 9 | Pruebas | archivo completo | Alta | `issue (blocking):` no hay pruebas del servicio; solo una de ejemplo. Sin caracterización, cualquier refactor es una apuesta. Propongo fijar el comportamiento antes de tocar el código (Parte E). |

## 2. Revisión de la IA

**Herramienta:** OpenCode (DeepSeek V4.1 Flash Free) · **Fecha:** 2026-12-03 · **Modo:** chat, no PR.
**Prompt:** el de la guía (Paso F.2).
**Texto completo, sin retocar:** [`docs/evidencias/lab2/E8_revision-ia.md`](evidencias/lab2/E8_revision-ia.md).

La IA devolvió 14 comentarios. Los resumo y clasifico en la tabla siguiente.

## 3. Auditoría de la revisión de la IA

| # | Comentario de la IA (resumido) | Clasificación | Prueba que lo demuestra |
|---|---|---|---|
| C1 | La clase mezcla validación, persistencia, asignación, SMS y errores HTTP (SRP). | **Correcto** | Líneas 29-201: `crear_tablas`, `reservar`, `cancelar` e `historial` cubren esas cinco responsabilidades. La ADR-0001 las separa en dominio, aplicación y adaptadores. |
| C2 | El servicio crea el motor, el cliente SMTP y llama a `datetime.now()` (DIP). | **Correcto** | Líneas 30-38 (`create_engine` y configuración SMTP), 131-133 y 172-174 (`smtplib.SMTP`), 80, 153 y 155 (`datetime.now()`). El refactor inyecta `RepositorioCitas`, `Notificador` y `Reloj`. |
| C3 | La consulta de profesionales de `reservar` (100-106) es vulnerable porque concatena la especialidad. | **Alucinación** | Las líneas 100-106 usan `WHERE especialidad = :e` y un diccionario de parámetros. La inyección real está en `historial` (línea 182); `test_seguridad.py` ataca `/pacientes/{telefono}/citas`, no `/citas`. |
| C4 | `historial` interpola el teléfono en el SQL (línea 182). | **Correcto** | La línea 182 es `f" WHERE telefono = '{tel}' ORDER BY inicio"`. `test_seguridad.py` devuelve todas las citas antes del PR #12 y `[]` después. |
| C5 | `crear_tablas` no usa `IF NOT EXISTS`, así que falla al reiniciar. | **Alucinación** | Las líneas 44 y 51 usan `CREATE TABLE IF NOT EXISTS`. `crear_tablas` se ejecuta en cada arranque y en las pruebas sin error. |
| C6 | `smtplib.SMTP` se usa sin `with` ni `try/finally`; si falla el envío, la conexión queda abierta. | **Correcto** | Líneas 131-133 y 172-174: se crea `s`, se llama a `send_message` y a `quit`, pero no hay `try/finally`. El adaptador nuevo usa `with smtplib.SMTP(...) as smtp`. |
| C7 | `cancelar` envía el SMS antes de actualizar la base de datos; si el SMS falla, la cita queda activa. | **Alucinación** | El `UPDATE citas SET estado = 'cancelada'` está dentro de `with self.engine.begin()` (159-161) y el SMS se envía después (163-174). El riesgo real es el contrario: si falla el SMTP, la cita queda cancelada pero el paciente no recibe el aviso. |
| C8 | El `except` captura `Exception` de forma genérica y oculta la causa. | **Alucinación** | El único `except` es `except ValueError` en la línea 78. No hay `except Exception` en el archivo. |
| C9 | La duración está en `DURACIONES` y en el `if/else` de `reservar` (OCP/DRY). | **Correcto** | Línea 15 (`DURACIONES`) y líneas 88-91 (`if esp == "cardiologia"`). Añadir una especialidad de 60 minutos obliga a tocar ambos sitios. |
| C10 | Usa `raise ... from exc` en el `except ValueError`. | **Discutible** | Es una buena práctica (ruff B904) y el refactor la aplica en `modelos.py`, pero no cambia el comportamiento: la API sigue devolviendo 422. Es una mejora de estilo y de traza, no un fallo funcional. |
| C11 | Sustituye SQLAlchemy Core por el ORM para evitar la inyección. | **Discutible** | La inyección viene de la f-string de la línea 182, no de SQLAlchemy Core. Una consulta Core parametrizada con `:t` es segura; el ORM sería un cambio de arquitectura sin beneficio de seguridad adicional. |
| C12 | `historial` hace una consulta por cada cita para obtener el nombre del profesional (N+1). | **Correcto** | Líneas 186-190: dentro del bucle se ejecuta un `SELECT nombre FROM profesionales WHERE id = :id` por cada fila. El adaptador nuevo mantiene el mismo patrón en `repositorio_sql.py` (147-150), así que sigue siendo una mejora pendiente. |
| C13 | El servicio lanza `HTTPException`; la lógica de negocio conoce FastAPI. | **Correcto** | Líneas 70, 72, 75, 79, 81, 83, 85, 87, 111, 150, 152, 154 y 157. El refactor mueve los errores a `dominio/errores.py` y los traduce en `api/app.py`. |
| C14 | No hay pruebas del servicio; solo una de ejemplo. | **Correcto** | En el tag `lab2-inicio`, `tests/caracterizacion/` solo contenía `test_ejemplo_reservar.py`. La suite de caracterización se añadió en la Parte E. |

## 4. Comparación de las dos revisiones

- **Qué encontré yo que la IA no vio:** la consistencia entre la base de datos y el SMS (la IA confundió el orden y afirmó lo contrario), la carrera entre el `SELECT count(*)` y el `INSERT` (dos peticiones pueden elegir el mismo profesional) y las tres llamadas a `datetime.now()` (80, 153, 155), que pueden cruzar un límite de 24 h entre una comprobación y otra.
- **Qué vio la IA que yo no había anotado:** la fuga de la conexión SMTP cuando `send_message` falla y el N+1 del historial. También el detalle de `raise ... from exc`, que es una mejora discutible pero razonable.
- **¿Detectó la inyección SQL?** Sí, pero primero la situó en `reservar` (líneas 100-106), que está parametrizada. La inyección real está en `historial` (línea 182). La prueba de caracterización `test_seguridad.py` lo confirmó en segundos: antes del PR #12 devolvía todas las citas y después devuelve `[]`. Es un buen ejemplo de afirmación segura pero falsa.
- **¿Cuánto costaría comprobar todas sus afirmaciones sin las pruebas de caracterización?** Mucho más: la IA hizo cuatro afirmaciones falsas (C3, C5, C7 y C8) y dos discutibles (C10 y C11). Sin un oráculo automático habría que leer cada consulta y ejecutar la API a mano para distinguir lo correcto de lo inventado. Las pruebas de caracterización y las unitarias permiten rechazar las falsas en segundos y conservar las que señalan un problema real.

## 5. Conclusión

La IA es útil como primer filtro: encontró la inyección, el N+1, la fuga SMTP y el acoplamiento a HTTP. Pero no es un oráculo: 4 de sus 14 comentarios eran alucinaciones y 2 eran opinables. La revisión humana y las pruebas son las que deciden. El refactor de la Parte G (ADR-0001) corrige los hallazgos bloqueantes: SRP, DIP, inyección SQL, acoplamiento a HTTP y falta de pruebas.
