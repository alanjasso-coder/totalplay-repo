# Gaps nuevos en gaps-rediseno.md a partir de las transcripciones de sesiones

**Fecha:** 2026-10-07 13:02
**Tipo:** Documentación
**Requisitos:** Ninguno (no cambia el alcance de los requisitos del PRD)

## Qué se hizo

Se leyeron las cinco transcripciones distintas de `transcripciones_sesiones/` (28 sep – 7 oct) y se
añadieron a `docs/gaps-rediseno.md` los huecos que surgieron. Son transcripciones automáticas, con
errores; lo registrado refleja lo dicho en las sesiones, no decisiones.

## Qué se modificó

- `docs/gaps-rediseno.md`:
  - Técnicos nuevos: T-09 a T-13 (identificador del usuario, vinculación errónea, usuario ya
    registrado, teléfono distinto, backend web existente).
  - Negocio nuevos: N-13 a N-20 (nombre y narrativa de las dos cuentas, trigger del perfilamiento,
    fuente canónica de tipos de usuario, registro para comprar, límite de gasto del invitado, copy
    por tipo, historias de usuario de Hibrids, responsable de catálogo).
  - Diseño nuevos: D-08 a D-10 (flujo partido, validación de identidad, subprocesos en panel lateral).
  - N-01 y N-12 actualizados (la beta web usa teléfono + OTP + contraseña; un product owner estaba
    en incorporación el 7 oct).

## Por qué

La tarea de perfilamiento progresivo y los tipos de usuario depende de huecos que el líder nombró en
las sesiones y que no estaban registrados. Se anotaron aquí para que cada uno tenga fuente y dueño.

Nota: la carpeta `transcripciones_sesiones/` está sin versionar y contiene conversaciones internas;
revisar antes de hacer commit.
