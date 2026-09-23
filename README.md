<h1 align="center">Totalplay Shop</h1>

<p align="center">
  Web commerce de Totalplay: tienda en línea abierta a clientes Totalplay y público general,<br>
  con checkout con tarjeta y pago vía Préstamo Totalplay con autorización biométrica en app.
</p>

---

## ¿Qué es esto?

Este repositorio es el proyecto de producto para **Totalplay Shop**, la tienda web del ecosistema
digital de Totalplay. Permite a cualquier visitante descubrir y comprar productos, y a clientes
Totalplay identificados pagar con tarjeta o con **Préstamo Totalplay** (autorizado por biometría
desde la app móvil).

Es un proyecto paralelo y complementario al rediseño de la app móvil de Totalplay: comparte
sistema de diseño, marca y objetivos de negocio, pero se documenta, prioriza y construye de forma
independiente. Ver el contexto completo del ecosistema en [`docs/business.md`](./docs/business.md).

**Estado actual:** En desarrollo — MVP en definición, objetivo de lanzamiento a finales de octubre
(previo al Buen Fin).

---

## Qué problema resuelve

Totalplay concentra hoy sus canales digitales en una app móvil de uso exclusivo para clientes
registrados. Web Commerce abre un canal público, indexable y optimizado para adquisición, que
además permite aprovechar Préstamo Totalplay como medio de pago exclusivo para clientes
elegibles. Ver el detalle completo en [`docs/prd.md`](./docs/prd.md).

---

## Documentación del proyecto

Antes de tocar código, lee `docs/`. Este repositorio sigue el protocolo definido en
[`CLAUDE.md`](./CLAUDE.md): cualquier sesión de trabajo (humana o con agente) empieza por ahí.

| Documento | Contenido |
|-----------|-----------|
| [`docs/prd.md`](./docs/prd.md) | Qué se construye, funcionalidades MoSCoW con criterios de aceptación, alcance y fuera de alcance |
| [`docs/business.md`](./docs/business.md) | Contexto de negocio, propósito/misión de la célula, monetización, riesgos y restricciones |
| [`docs/architecture.md`](./docs/architecture.md) | Stack técnico (pendiente de decisión), integraciones, estrategia de autenticación |
| [`docs/data-model.md`](./docs/data-model.md) | Entidades conceptuales del dominio (usuario, contrato, carrito, pedido, autorización de pago) |
| [`docs/design-system.md`](./docs/design-system.md) | Sistema de diseño (reutilizado del Figma de la app), estados requeridos en todo flujo |
| [`docs/roadmap.md`](./docs/roadmap.md) | Fases de desarrollo y decisiones bloqueantes antes de construir el MVP |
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
docs/               → Documentación viva del producto (leer antes de tocar código)
docs/features/      → Fichas de features acordadas, con su tabla de cobertura de tests
changelog/          → Registro de cambios importantes
mejoras/            → Backlog de ideas fuera del alcance actual
.claude/            → Configuración de Claude Code (permisos, slash commands)
scripts/            → Verificación de que cada requisito tenga su test prometido
.github/            → Plantillas de PR/issues y workflow de verificación en CI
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
