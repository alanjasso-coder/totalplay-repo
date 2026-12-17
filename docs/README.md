# Documentación del proyecto (`docs/`)

Aquí vive la **síntesis**: lo que sabemos y lo que se decidió. Lo que se está diseñando está en
[`../portal-web/`](../portal-web/README.md), lo que se grabó o recibió en [`../fuentes/`](../fuentes/README.md) y lo que se pausó
en [`../archivo/`](../archivo/README.md). La lógica completa del orden está en
[`estructura-del-repo.md`](./estructura-del-repo.md).

## Qué hace cada documento y en qué estado está

**Estado:** *vigente* = se usa a diario · *referencia* = contexto que se consulta · *en pausa* = de un proyecto detenido, se conserva sin cambios de alcance.

| Documento | Para qué sirve | Estado |
|---|---|---|
| [`estructura-del-repo.md`](./estructura-del-repo.md) | Cómo está ordenado el repo, dónde va lo nuevo y a dónde fue cada carpeta antigua | vigente |
| [`roadmap.md`](./roadmap.md) | Foco actual, prioridades, quién decide, forma de trabajo y frentes de cada persona | vigente |
| [`figjam-scratchpad-mapa.md`](./figjam-scratchpad-mapa.md) | Mapa del FigJam «Scratchpad del sprint»: a qué zona quedó cada una de sus 65 secciones, con qué nombre y cómo se deshace. Ya aplicado el 2026-12-16 | vigente |
| [`figjam-scratchpad-layout-original.json`](./figjam-scratchpad-layout-original.json) | Respaldo de las posiciones y nombres originales del FigJam, para deshacer el orden | referencia |
| [`sellers.md`](./sellers.md) | Alta de sellers: reglas de negocio, decisiones, propuestas rechazadas y pendientes | vigente |
| [`gaps-rediseno.md`](./gaps-rediseno.md) | Registro de gaps técnicos (T-), de negocio (N-) y de diseño (D-), con quién cierra cada uno. Nació en el rediseño de la app, pero login y registro del portal lo siguen citando | vigente |
| [`business.md`](./business.md) | Contexto de negocio del ecosistema: propósito de la célula, research, perfiles y monetización | referencia |
| [`design-system.md`](./design-system.md) | Tokens y componentes del sistema de diseño de la app (Hibrids). El del portal es la librería del equipo de UX de Totalplay; ver `roadmap.md` | referencia |
| [`perfilamiento-progresivo.md`](./perfilamiento-progresivo.md) | Seguimiento de perfiles y registro progresivo del rediseño de la app | en pausa |
| [`prd.md`](./prd.md) | Web Commerce: qué se construye, MoSCoW y criterios de aceptación | en pausa |
| [`user-flows.md`](./user-flows.md) | Flujos de Web Commerce: compra, identificación de cliente, Préstamo Totalplay, vinculación | en pausa |
| [`data-model.md`](./data-model.md) | Entidades conceptuales de Web Commerce | en pausa |
| [`architecture.md`](./architecture.md) | Stack y backend compartido. Escrito para Web Commerce; no describe el portal publicado | en pausa |
| [`testing.md`](./testing.md) | Estrategia de pruebas para cuando haya código | en pausa |
| [`features/`](./features/README.md) | Fichas de features acordadas antes de construirlas (hoy solo el formato) | en pausa |

## Para quién es cada uno

- **Quien da seguimiento al trabajo** empieza por `roadmap.md` y baja a la carpeta de la etapa en `portal-web/`.
- **Quien revisa reglas de sellers** va a `sellers.md`.
- **Quien necesita contexto de negocio** va a `business.md` y a los PDFs de [`../fuentes/documentacion-contextual/`](../fuentes/documentacion-contextual/).
- **Quien retome Web Commerce o el rediseño** lee primero los documentos *en pausa* y `archivo/`.

> Los cambios de este directorio se registran en [`../changelog/`](../changelog/), y una decisión nueva entra con fecha y quién la tomó.
