# ADR-0003: Eliminar python-multipart en lugar de actualizarla

- **Estado:** aceptada
- **Fecha:** 2026-12-03
- **Decisores:** Responsable de calidad

## Contexto

Trivy bloquea el PR #20 por cuatro vulnerabilidades altas en `python-multipart==0.0.17`; la más antigua es CVE-2024-53981. La dependencia se añadió para subir justificantes médicos, una funcionalidad aplazada. `grep -rn "multipart\|Form(\|UploadFile" src/` no encuentra usos y `pip show python-multipart` no muestra ningún paquete que la requiera. Dependabot propone actualizarla.

## Opciones consideradas

1. **Actualizarla** a la versión corregida de Dependabot: resuelve las CVE, pero mantiene una dependencia sin uso.
2. **Eliminarla** de `requirements.in`, regenerar `requirements.txt` y desinstalarla: reduce la superficie de ataque y el mantenimiento.
3. **Aceptar el riesgo** y documentarlo: deja cuatro vulnerabilidades altas y obliga a revisar la excepción.

## Decisión

Elegimos la opción 2. No se usa, no es transitiva y la funcionalidad que la motivó está aplazada. Se regenera el lockfile con `pip-compile --strip-extras`, se desinstala del entorno y se ejecuta la suite. El PR de Dependabot se cierra sin fusionar, enlazando esta ADR.

## Consecuencias

- **Positivas:** Trivy deja de bloquear el pipeline; menos superficie de ataque y menos mantenimiento.
- **Negativas:** si se retoma la subida de justificantes, habrá que volver a añadir la dependencia o una alternativa.
- **Indicador:** si aparece un `Form(...)` o `UploadFile` en `src/` y la aplicación falla por falta del paquete. Mientras no haya uso, la decisión sigue siendo válida.
