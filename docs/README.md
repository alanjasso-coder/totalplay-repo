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
| [`figjam-scratchpad-fichas.md`](./figjam-scratchpad-fichas.md) | Fichas de lectura de las 69 secciones del FigJam «Scratchpad del sprint» (qué es, cómo se lee, estado, para qué sirve), el índice por preguntas y el «cuándo entrar» de cada zona. Ya están en el tablero (17 dic) con la marca «BORRADOR» hasta que Alan conteste las 40 preguntas del final; este archivo es la fuente de verdad | borrador |
| [`figjam-scratchpad-fichas-tarjetas.json`](./figjam-scratchpad-fichas-tarjetas.json) | IDs de las 69 tarjetas, del índice por preguntas y de los 10 avisos de zona en el FigJam, y dónde quedó cada tarjeta, para actualizarlas o quitarlas | referencia |
| [`figjam-scratchpad-orden-interno-respaldo.json`](./figjam-scratchpad-orden-interno-respaldo.json) | Posición antes y después de cada elemento que se movió al ordenar el interior de las secciones del FigJam (12 secciones), para deshacerlo | referencia |
| [`figjam-scratchpad-marcos-ajustados-respaldo.json`](./figjam-scratchpad-marcos-ajustados-respaldo.json) | Cómo se ajustó al contenido el marco de cada sección del FigJam (tamaño antes y después, cuánto se movió el contenido y las tarjetas), para deshacerlo | referencia |
| [`figjam-scratchpad-zonas-juntadas-respaldo.json`](./figjam-scratchpad-zonas-juntadas-respaldo.json) | Cuánto se movió cada bloque de cada zona del FigJam al juntarlos hacia la esquina superior izquierda, y el tamaño de cada zona antes y después, para deshacerlo | referencia |
| [`figjam-scratchpad-auditoria-y-financiamiento-respaldo.json`](./figjam-scratchpad-auditoria-y-financiamiento-respaldo.json) | Las dos secciones que se sumaron al FigJam el 17 dic por la tarde (la auditoría experta, movida a la zona 30, y la sesión de financiamiento, nueva en la 40): IDs, posición antes y después, textos cambiados del índice y de los avisos, y cómo deshacerlo | referencia |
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
