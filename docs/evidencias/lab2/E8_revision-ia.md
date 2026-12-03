Herramienta: OpenCode (DeepSeek V4.1 Flash Free) · Fecha: 2026-12-03 · Modo: chat (no PR)

Prompt: Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica: línea, principio o regla que incumple, gravedad (alta, media, baja) y una propuesta concreta de cambio. Incluye diseño (SOLID), seguridad, pruebas y estilo.

Archivo revisado: src/citas_api/servicio_citas.py (201 líneas, tag lab2-inicio).

C1. Líneas 29-201 — SRP — Alta. La clase ServicioCitas tiene cinco motivos para cambiar: valida la solicitud, crea el esquema, elige profesional, persiste, envía el SMS y traduce errores a HTTP. Propuesta: separar dominio, casos de uso y adaptadores (ADR-0001).

C2. Líneas 30-38, 131-133, 153-155, 172-174 — DIP — Alta. El servicio crea sus dependencias (create_engine, smtplib.SMTP) y llama a datetime.now() directamente. No se puede probar sin PostgreSQL, Mailpit y el reloj real. Propuesta: inyectar repositorio, notificador y reloj por el constructor.

C3. Líneas 100-106 — Seguridad — Alta. La consulta de profesionales de reservar concatena la especialidad en el SQL, así que es vulnerable a inyección. Propuesta: usar parámetros.

C4. Línea 182 — Seguridad — Alta. El historial interpola el teléfono en el SQL con una f-string; es la inyección SQL real. Propuesta: consulta parametrizada con :t.

C5. Líneas 44 y 51 — Fiabilidad — Media. crear_tablas no usa IF NOT EXISTS, así que falla al arrancar por segunda vez. Propuesta: añadir IF NOT EXISTS.

C6. Líneas 131-133 y 172-174 — Recursos — Media. smtplib.SMTP se usa sin with ni try/finally; si send_message falla, la conexión queda abierta. Propuesta: with smtplib.SMTP(...) as s.

C7. Líneas 144-174 — Consistencia — Media. cancelar envía el SMS antes de actualizar la base de datos; si el SMS falla, la cita queda activa pero el paciente ha recibido el aviso. Propuesta: actualizar primero y enviar después, o usar una cola.

C8. Línea 78 — Errores — Baja. El except captura Exception de forma genérica y oculta la causa. Propuesta: capturar solo ValueError y encadenar con raise ... from exc.

C9. Líneas 15 y 88-91 — OCP/DRY — Media. La duración está en DURACIONES y también en el if/else de reservar; añadir una especialidad de 60 minutos obliga a tocar dos sitios. Propuesta: una única fuente de verdad.

C10. Línea 78 — Estilo — Baja. Usa raise ... from exc para no perder la traza. Es una mejora, no un fallo funcional.

C11. Líneas 93-119 — Seguridad — Media. Sustituye SQLAlchemy Core por el ORM para evitar la inyección. El ORM no es la causa del problema; la inyección viene de la f-string de C4.

C12. Líneas 186-190 — Rendimiento — Baja. El historial hace una consulta por cada cita para obtener el nombre del profesional (N+1). Propuesta: JOIN.

C13. Líneas 70-111, 150-158 — Acoplamiento — Media. El servicio lanza HTTPException; la lógica de negocio conoce FastAPI. Propuesta: errores de dominio y traducción en la API.

C14. Archivo completo — Pruebas — Alta. No hay pruebas del servicio; solo una de ejemplo. Propuesta: caracterización antes de refactorizar y pruebas unitarias con dobles después.
