# Revisar PRD de Web Commerce contra la matriz de accesos y los workshops de negocio

**Fecha:** 2026-09-24 11:29
**Tipo:** Documentación
**Requisitos:** M-01, M-06, M-07, M-09, M-10 (nuevo), C-02 (nuevo)

## Qué se hizo

Se cruzó `docs/prd.md` contra la matriz de accesos real de la app (`Matriz acceso TP APP -
Tipología usuarios.xlsx`) y la síntesis de los 15 workshops de negocio, para detectar huecos,
validaciones y decisiones pendientes que no estaban reflejadas en el PRD. El resultado se aplicó
directamente a `prd.md`, `roadmap.md` y `user-flows.md`.

## Qué se modificó

- `docs/prd.md`:
  - M-01: se añadió la validación de que TP 2P y TP 3P no difieren en accesos de Compras/Tienda,
    confirmando que agruparlos en un solo segmento es correcto para este producto.
  - M-06: se acotó el alcance explícito (asume línea de crédito ya aprobada, no incluye
    onboarding) y se marcó como pendiente de confirmar si un adeudo Telco vencido afecta la
    elegibilidad.
  - M-07: se añadió pregunta abierta sobre si la autorización de montos > $2,500 requiere
    geolocalización.
  - M-09: se priorizó la instrumentación de login→checkout→pago sobre el resto del embudo.
  - **M-10 (nuevo):** historial y estado de pedidos — vacío detectado, no un requisito de negocio
    explícito. Reembolsos quedan como pregunta abierta, no como ausencia deliberada.
  - **C-02 (nuevo):** pago con gemas T-Premia, condicionado a confirmación de negocio.
  - Nueva sección "Preguntas abiertas / decisiones pendientes con negocio" con las 5 preguntas
    detectadas en esta revisión.
  - Nueva sección "Riesgos y dependencias críticas de calendario", elevando desde `business.md`
    el conflicto de fechas (Web Commerce en octubre vs. sistema de diseño de la app en diciembre)
    y la dependencia de CIAM/CDP inexistentes.
  - Fuera de alcance: se añadió explícitamente que la solicitud/aprobación de crédito nuevo no es
    parte de Web Commerce.
- `docs/roadmap.md`: se añadieron M-10 y C-02 a sus fases correspondientes, y las nuevas
  decisiones bloqueantes (elegibilidad por adeudo, reembolsos, conflicto de calendario,
  dependencia de CIAM/CDP) a la lista de bloqueos de Fase 1.
- `docs/user-flows.md`: se añadió [FLOW-07] (historial y estado de pedidos) y se anotaron las
  preguntas abiertas de elegibilidad/geolocalización en los casos de error de [FLOW-03].

## Por qué

El usuario pidió una revisión explícita del PRD contra toda la documentación recopilada, con la
expectativa de que las decisiones que se escriban aquí probablemente cambien cuando se confirmen
con negocio. Por eso cada punto añadido se marcó explícitamente como pregunta abierta o hallazgo
de esta revisión (no como decisión ya tomada), para que sea fácil de identificar y actualizar
cuando llegue la confirmación real, en vez de mezclarse con los requisitos ya validados por los
documentos fuente.
