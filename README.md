<h1 align="center">Totalplay Shop</h1>

<p align="center">
  Trabajo del equipo de diseño sobre el ecosistema digital de Totalplay.<br>
  Foco actual: mejorar el portal web Marketplace (Totalplay Shop), ya publicado.
</p>

---

## ¿Qué es esto?

Este repositorio documenta el trabajo del equipo de diseño sobre el ecosistema digital de
Totalplay. **El foco actual (desde 2026-10-13) es el portal web Marketplace** (Totalplay Shop,
`totalplayshop.mx`), ya publicado y abierto al público. Lo construyó Sistemas con IA; el equipo
audita la usabilidad que bloquea la compra y le entrega fichas de mejora concretas, que dirección
prioriza en la revisión diaria. Prioridades y forma de trabajo: [`docs/roadmap.md`](./docs/roadmap.md).

**En pausa, conservados como contexto:**

- El **rediseño de la app** (foco del 5 al 13 de octubre): gaps en
  [`docs/gaps-rediseno.md`](./docs/gaps-rediseno.md) y perfilamiento en
  [`docs/perfilamiento-progresivo.md`](./docs/perfilamiento-progresivo.md).
- **Web Commerce**, la tienda que planteaba el PRD, con checkout con tarjeta y Préstamo Totalplay.
  No describe el portal publicado, que Sistemas construyó sin seguir el PRD. Contexto del
  ecosistema: [`docs/business.md`](./docs/business.md).

**Estado actual (9 de diciembre):**

- **Páginas de categoría:** hay plantilla predeterminada y ejemplos por categoría. La entrega a UX y
  TI va por Jira.
- **Siguiente:** los responsivos de la PLP.
- **En paralelo:**
  - login y registro, que se retomó;
  - el discovery del Préstamo Totalplay;
  - el taller de servicios de salud.
- **Sellers:** la landing y los correos están entregados a TI. El seguimiento está en
  [`docs/sellers.md`](./docs/sellers.md).
- **Contexto:** Jorge Castillo es el product owner de la célula de diseño desde el 24 nov: recibe lo
  que pide el negocio y organiza el plan semanal. El front de la web es del equipo de UX de
  Totalplay. Detalle en [`docs/roadmap.md`](./docs/roadmap.md) → «Quién coordina».

Este repositorio no contiene código de aplicación.

---

## Qué problema resuelve

El portal web ya está publicado, pero tiene problemas de usabilidad y fallos que impiden navegar y
comprar (registros y pagos que no se completan, datos que se piden varias veces). Tiene que
convertir antes de que lleguen las campañas de pago. A más largo plazo, la web abre a Totalplay un
canal público e indexable para captar clientes, más allá de una app que hoy es solo para clientes.
Planteamiento original en [`docs/prd.md`](./docs/prd.md).

---

## Documentación del proyecto

Antes de tocar código, lee `docs/`. Este repositorio sigue el protocolo definido en
[`CLAUDE.md`](./CLAUDE.md): cualquier sesión de trabajo (humana o con agente) empieza por ahí.

| Documento | Contenido |
|-----------|-----------|
| [`docs/estructura-del-repo.md`](./docs/estructura-del-repo.md) | **Léelo primero si eres nuevo:** la lógica del orden del repo, las reglas de nombres y a dónde fue cada carpeta antigua |
| [`docs/roadmap.md`](./docs/roadmap.md) | **Foco actual:** prioridades del portal web y forma de trabajo; después, lo que está en pausa |
| [`docs/sellers.md`](./docs/sellers.md) | **Foco actual:** alta de sellers: reglas de negocio, decisiones, propuestas rechazadas, pendientes y dónde vive cada pieza |
| [Dudas abiertas – Login y registro (web y app)](./portal-web/30-acceso-y-cuenta/dudas-abiertas-login-registro.md) | **Foco actual:** dudas de login y registro para Sistemas y DSI: 18 de 21 con respuesta, más las de Cristina del 7 dic |
| [`docs/gaps-rediseno.md`](./docs/gaps-rediseno.md) | (Rediseño de la app, en pausa) Gaps técnicos, de negocio y de diseño, con quién cierra cada uno |
| [`docs/perfilamiento-progresivo.md`](./docs/perfilamiento-progresivo.md) | (Rediseño de la app, en pausa) Seguimiento de la tarea de perfiles y registro progresivo |
| [`docs/prd.md`](./docs/prd.md) | (Web Commerce, en pausa) Qué se construye, funcionalidades MoSCoW con criterios de aceptación, alcance y fuera de alcance |
| [`docs/business.md`](./docs/business.md) | Contexto de negocio, propósito/misión de la célula, monetización, riesgos y restricciones |
| [`docs/architecture.md`](./docs/architecture.md) | Stack técnico (pendiente de decisión), integraciones, estrategia de autenticación |
| [`docs/data-model.md`](./docs/data-model.md) | Entidades conceptuales del dominio (usuario, contrato, carrito, pedido, autorización de pago) |
| [`docs/design-system.md`](./docs/design-system.md) | Sistema de diseño (reutilizado del Figma de la app), estados requeridos en todo flujo |
| [`docs/user-flows.md`](./docs/user-flows.md) | Flujos detallados: compra, identificación de cliente, Préstamo Totalplay, vinculación de contrato |
| [`docs/testing.md`](./docs/testing.md) | Filosofía de testing y qué se prueba con prioridad |
| [`docs/features/`](./docs/features/) | Fichas de features acordadas antes de construirlas (vacía por ahora) |

---

## Requisitos

- **pnpm v11**
- Stack de aplicación: **por decidir** (ver [`docs/architecture.md`](./docs/architecture.md) —
  pendiente elegir entre Storefront Next y un stack propio sobre AWS)

---

## Variables de entorno

Ver [`.env.example`](./.env.example). Se completará una vez se cierre la decisión de stack,
pasarela de pago y proveedor de analytics/autenticación.

---

## Instalación

```bash
pnpm install
```

*(Comandos de desarrollo, build y test se documentarán aquí en cuanto exista código y stack
decidido.)*

---

## Estructura

El repo se ordena por **qué es cada cosa** y, dentro del trabajo de diseño, por **etapa del recorrido
de compra**. Si buscas algo, empieza por la tabla; las reglas completas están en
[`docs/estructura-del-repo.md`](./docs/estructura-del-repo.md).

| Si buscas… | Ve a |
|---|---|
| El estado, las prioridades y quién decide | [`docs/roadmap.md`](./docs/roadmap.md) |
| Qué hace cada documento y si está vigente o en pausa | [`docs/README.md`](./docs/README.md) |
| El trabajo de diseño del portal, por etapa | [`portal-web/`](./portal-web/README.md) |
| Una sesión grabada (transcripción) | [`fuentes/transcripciones/`](./fuentes/transcripciones/_indice.md) |
| Los PDFs y Excel de los workshops y de Hibrids | [`fuentes/documentacion-contextual/`](./fuentes/documentacion-contextual/) |
| El rediseño de la app o Web Commerce (en pausa) | [`archivo/`](./archivo/README.md) y `docs/prd.md` |
| El video y las slides de la reunión de líderes | [`Presentación líderes 2026/`](<./Presentación líderes 2026/README.md>) |
| Qué se hizo y cuándo | [`changelog/`](./changelog/) (los nombres empiezan por fecha) |

```
docs/                        → síntesis y referencia (estado por documento en docs/README.md)
portal-web/                  → el trabajo de diseño del portal, una carpeta por etapa
  10-catalogo-y-categorias/  → páginas de categoría (CLP), PLP, imágenes del Shop
  30-acceso-y-cuenta/        → login, registro, Mi cuenta, direcciones
  40-checkout-y-pago/        → checkout, Préstamo Totalplay, plazos fijos
  50-footer-y-ayuda/         → footer y páginas de ayuda (empieza por su README)
  60-sellers/                → registro y onboarding de sellers
  70-experiencias-y-salud/   → Experiencias (Sportium) y taller de salud
fuentes/                     → material de entrada, solo lectura (transcripciones, workshops)
archivo/                     → en pausa: rediseño de la app y repo maestro borrador
changelog/  mejoras/         → registro de cambios y backlog de ideas
scripts/  .github/  .claude/ → verificación de cobertura, plantillas de PR/issues, comandos y skills
Presentación líderes 2026/   → video y slides de la reunión de líderes (se queda en la raíz a propósito)
```

---

## Cómo contribuir

1. Cualquier feature nueva empieza por su ficha en `docs/features/` (`/feature`), con la tabla de
   cobertura de requisitos.
2. Los tests se escriben después de implementar, leyendo el código real (ver
   [`docs/testing.md`](./docs/testing.md)).
3. Cada cambio importante se registra en `changelog/` (`/changelog`).
4. Si el cambio afecta algo documentado, el doc correspondiente se actualiza en la misma sesión.
5. Antes de mergear a producción, se ejecuta `/security-review` — obligatorio dado que el
   checkout maneja pagos y autorizaciones biométricas.
6. El PR se cierra con evidencia real pegada (salida de comandos), no con casillas marcadas.

`/doctor` revisa en cualquier momento el estado de documentación, fichas a medias, entorno,
variables, MCPs y tests.

---

## Licencia

Ver [`LICENSE`](./LICENSE).
