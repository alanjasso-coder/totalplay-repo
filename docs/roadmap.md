# Roadmap

<!-- Planificación de fases de desarrollo. No es un calendario con fechas exactas,
     sino una guía de prioridades.
     Actualizar cuando algo pase de una fase a otra, o cuando se redefinan las prioridades. -->

**Prioridad actual del repo: Web Commerce (Fase 1 abajo).** El roadmap del rediseño de la app
(sección "Roadmap del ecosistema — app Totalplay" al final de este documento) es contexto para
entender dependencias compartidas (sistema de diseño, backend, identidad), no trabajo que se
ejecute desde aquí.

---

## Fase 1 — MVP (objetivo: finales de octubre, previo al Buen Fin)

- [ ] [M-01] Navegación y descubrimiento de catálogo
- [ ] [M-02] Registro e inicio de sesión (Passkeys/FIDO2 + fallback QR)
- [ ] [M-03] Identificación de cliente Totalplay por teléfono
- [ ] [M-04] Carrito unificado multi-seller con multicaptura
- [ ] [M-05] Checkout con tarjeta
- [ ] [M-06] Checkout con Préstamo Totalplay (solo clientes elegibles)
- [ ] [M-07] Autorización biométrica cruzada web → app
- [ ] [M-08] Vinculación de usuario secundario a contrato existente
- [ ] [M-09] Instrumentación de analytics del embudo completo
- [ ] [M-10] Historial y estado de pedidos (añadido en revisión de PRD; sin reembolsos/devoluciones
  hasta que negocio confirme si entran al MVP — ver "Preguntas abiertas" en [prd.md](./prd.md))
- [ ] [S-01] Recomendaciones de producto (Einstein, si aplica al storefront elegido)
- [ ] [S-02] Smart URL / continuidad web-app
- [ ] [S-03] Recuperación de acceso sin depender exclusivamente de OTP

**Objetivo de validación:** confirmar que un visitante público y un cliente Totalplay pueden
completar una compra de principio a fin (con tarjeta, y con Préstamo Totalplay en el caso
elegible) sin cobros duplicados, con el embudo instrumentado y con la aprobación de Seguridad de
Información sobre los flujos de autenticación y pago.

**Decisiones bloqueantes antes de poder ejecutar esta fase con confianza** (ver "por definir" en
[architecture.md](./architecture.md) y "Preguntas abiertas" en [prd.md](./prd.md)):
- Stack del storefront (Storefront Next vs. stack propio sobre AWS).
- Pasarela de pagos con tarjeta.
- Mecanismo de respaldo cuando Passkeys no está disponible.
- Manejo de fallas parciales de pago/captura por seller.
- Reglas de elegibilidad y validación reforzada de Préstamo Totalplay para montos > $2,500,
  incluyendo si un adeudo Telco vencido afecta la elegibilidad (M-06).
- Si reembolsos/devoluciones entran al MVP de Buen Fin (M-10).
- Conflicto de fecha entre el lanzamiento de Web Commerce (finales de octubre) y la entrega del
  sistema de diseño de la app (30 de diciembre) — ver [prd.md](./prd.md#riesgos-y-dependencias-críticas-de-calendario).
- Si Web Commerce depende de CIAM/CDP del ecosistema (hoy inexistentes) para M-02/M-03.

---

## Fase 2 — Mejora sobre validación

<!-- No planificar en detalle hasta cerrar la Fase 1. Candidatas mencionadas por negocio: -->

- [ ] Promociones diferenciadas para clientes Totalplay frente a público general (MVP 2.0).
- [ ] Ratings y reviews de producto, si se priorizan.
- [ ] Ratings/reviews y campañas dinámicas y avanzadas.
- [ ] [C-02] Pago con gemas T-Premia — condicionado a que negocio confirme que "Marketplace" en
  las reglas de T-Premia incluye Web Commerce (ver "Preguntas abiertas" en [prd.md](./prd.md)).

---

## Fase 3 — Escalado

<!-- Vinculado a la visión de "Super App" del ecosistema completo (ver business.md), no exclusivo
     de Web Commerce: -->

- [ ] Mayor integración con wallet / servicios financieros del ecosistema Totalplay.
- [ ] Programa de beneficios y lealtad aplicado también al canal web.
- [ ] Personalización del catálogo y ofertas por perfil de usuario.

---

## Descartado (con motivo)

| Funcionalidad | Motivo del descarte |
|---------------|---------------------|
| Pago mediante QR como nuevo desarrollo | Decisión explícita de negocio de no implementarlo por el momento |
| Ratings y reviews en el MVP | Fuera de alcance salvo que se priorice explícitamente |
| Promociones diferenciadas por segmento en el MVP | Se consideran para una versión posterior (MVP 2.0), no bloquean el lanzamiento del Buen Fin |

---

## Roadmap del ecosistema — app Totalplay (contexto, no ejecutado desde este repo)

Referencia para entender de qué depende Web Commerce (diseño, backend, identidad) y cuándo. Ver
detalle completo en [business.md](./business.md#visión-de-ecosistema-hacia-una-super-app).

**Sprints (documento maestro de estrategia, Hibrids):**
- Sprint 0 (sep-oct): Look & Feel + Home + 1 servicio — **15 octubre**.
- Sprint 1 (oct-nov): **MVP funcional de la app** — **3 noviembre**.
- Sprint 2: entrega **20 noviembre**.
- Sprint 3: entrega **19 diciembre**.
- **Sistema de diseño completo: 30 diciembre** — Web Commerce depende de esta entrega para tener
  tokens definitivos (ver [design-system.md](./design-system.md)).

**Bloqueos de MVP de la app señalados por el propio documento:** implementación de CIAM,
integración de CDP, integración de Parrilla de contenido en backend, categorización de productos
en Marketplace, vinculación de cuenta Telco, convenios con plataformas de streaming (Netflix,
Disney, etc.). Varios de estos son compartidos con Web Commerce si consume los mismos servicios
de identidad/contratos (ver [architecture.md](./architecture.md)).

**Roadmap de personalización (ecosistema):** One-to-Many (actual) → One-to-Some (MVP, segmentos)
→ One-to-One (evolución, IA).
