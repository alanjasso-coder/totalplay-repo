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

**Estado actual:** la landing de sellers se cierra esta semana; después vienen categorías/PLP, PDP,
tiendas oficiales y checkout, y al final login/registro y Mi cuenta. Las campañas de pago arrancan
hacia el 2 de noviembre. No hay product owner. Este repositorio no contiene código de aplicación.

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
| [`docs/roadmap.md`](./docs/roadmap.md) | **Foco actual:** prioridades del portal web y forma de trabajo; después, lo que está en pausa |
| [Dudas abiertas – Login y registro (web y app)](<./Dudas abiertas – Login y registro (web y app).md>) | **Foco actual:** dudas de login y registro para Sistemas y DSI, con las respuestas que ya llegaron |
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

```
docs/                       → Documentación viva del producto (leer antes de tocar código)
docs/features/              → Fichas de features acordadas, con su tabla de cobertura de tests
changelog/                  → Registro de cambios importantes
mejoras/                    → Backlog de ideas fuera del alcance actual
portal-web/                 → Pantallas de referencia que acompañan las fichas de mejora del portal
transcripciones web/        → Sesiones del portal web (desde el 13 oct)
transcripciones_sesiones/   → Sesiones del rediseño de la app (28 sep – 12 oct)
.claude/                    → Configuración de Claude Code (permisos, slash commands, skills)
scripts/                    → Verificación de que cada requisito tenga su test prometido
.github/                    → Plantillas de PR/issues y workflow de verificación en CI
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
