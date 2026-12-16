# Cambio de prioridad: de Web Commerce al rediseño de la app

**Fecha:** 2026-10-05 12:00
**Tipo:** Documentación
**Requisitos:** Ninguno (cambio de foco; no cambia el alcance de los requisitos del PRD)

## Qué se hizo

Se actualizó la documentación para reflejar que la prioridad del equipo pasó de Web Commerce
(Totalplay Shop) a **implementar el rediseño de la app de Totalplay**, localizando gaps de negocio y
de viabilidad técnica para que la implementación sea coherente. Web Commerce queda **en pausa**, no
descartado: su documentación se conserva como contexto. Se creó un registro de gaps.

## Qué se modificó

- `docs/gaps-rediseno.md` — **nuevo.** Gaps técnicos (T-01 a T-08), de negocio (N-01 a N-12) y de
  diseño (D-01 a D-07), con fuente, quién cierra cada uno y estado. Primer barrido a partir de lo
  ya documentado; no validado con negocio ni con técnica.
- `CLAUDE.md` — foco actual, estado, estructura de carpetas (añadidas las carpetas de contexto, el
  workshop, los flows y el repo maestro borrador).
- `README.md` — qué es el repo hoy, estado, y tabla de documentos con el nuevo.
- `docs/roadmap.md` — nueva sección "Foco actual" (fases provisionales, sin fechas); Web Commerce
  marcado "EN PAUSA"; el roadmap de Hibrids marcado como probablemente no vigente.
- `docs/prd.md`, `docs/business.md`, `docs/architecture.md` — aviso al inicio de cada uno. El
  contenido de Web Commerce no se tocó.

## Por qué

El 2026-10-02 el equipo cambió de ruta y el 2026-10-05 el líder aceptó el plan. Hibrids ya no
participa, no hay PO/PM, ni roadmap, ni devs asignados. Los documentos seguían diciendo que Web
Commerce era la prioridad con fecha de finales de octubre, lo que desorienta a cualquier persona
o agente que abra el repo.

Notas: no se verificó el año de las fechas de sprint del plan de Hibrids (el PDF no lo trae); se
marcaron como no vigentes. `docs/user-flows.md`, `data-model.md`, `testing.md` y
`design-system.md` no se modificaron.
