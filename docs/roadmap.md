# Roadmap

<!-- Planificación de fases de desarrollo. No es un calendario con fechas exactas,
     sino una guía de prioridades.
     Actualizar cuando algo pase de una fase a otra, o cuando se redefinan las prioridades. -->

## Foco actual (desde 2026-10-13): portal web Marketplace

**El rediseño de la app pasó a pausa y el equipo trabaja al 100 % en el portal web Marketplace**
(Totalplay Shop, `totalplayshop.mx`), ya publicado y abierto al público. Lo construyó Sistemas (TI)
con IA tomando Amazon como modelo; no parte de la app actual ni del rediseño de Hibrids. Lo que pide
dirección es arreglar la usabilidad que bloquea la conversión, "que cualquiera pueda navegar y
comprar", conservando la línea visual del portal (no se alinea al diseño de la app) y adaptándola a
Totalplay. Los bugs funcionales los prueba Sistemas; lo que está roto se reporta como incidente.

**Cómo se trabaja:** el equipo (lo lidera Iván López, con Beto, Jessica y Alan) recorre el portal y
documenta cada mejora como una ficha en Notion (base "Recomendaciones Diseño"): qué pasa y dónde,
qué debe pasar, qué no debe cambiar y criterios de aceptación, con capturas y sin enlaces, porque el
texto se copia a Jira. La ficha avanza de *Para revisión UX* (Iván) a *Para priorización* y a *Lista
para desarrollo*, y de ahí sale el ticket de Jira. Dirección (Anabel) prioriza y asigna dueños en la
revisión diaria de las 5 pm. Lo que impide comprar es hipercrítico: va a Notion con prioridad máxima
y se avisa a Cristian en el momento.

**Prioridades (revisión del 2026-10-22, Anabel):**

1. **Landing de sellers**, para cerrar esta semana. Siguen las rutas A y B (preferencia preliminar:
   B); la C, un formulario corto sin validación, se descartó por riesgo de registros falsos. El copy
   se cierra con Comercial y el CTA lleva, de momento, al registro de sellers que ya existe (su
   rediseño se revisa más adelante). Dueños: Jessica y el equipo de diseño, con Comercial.
2. **Navegación del marketplace y checkout:** categorías/PLP, PDP y tiendas oficiales, más el
   checkout, porque Anabel todavía no consigue completar una compra. Hay que comprobar también si
   Sistemas implementó los requerimientos del menú de tiendas y de los atributos de producto
   (fichas, filtros).
3. **Después: Mi cuenta y login/registro.** Base acordada el 2026-10-21: el flujo de login del
   rediseño de la app, paso a paso, vestido como la web actual. Lo que salga en la web aplicará
   también a la super app, y se valida con Seguridad de la Información (DSI) y Sistemas. Las dudas
   abiertas están en [Dudas abiertas – Login y registro (web y app)](<../Dudas abiertas – Login y registro (web y app).md>).

**Fechas conocidas:** las campañas de pago arrancan hacia el 2026-11-02, primero en Google y después
en Instagram/Facebook (Anabel pide evaluar Meta desde el inicio). No hay reparto por canal aprobado.

**Lo que NO se sabe (no inventar):** no hay product owner desde el 2026-10-13 (Iván pidió a Alex que
asigne uno), así que no está claro quién define los requerimientos de cada flujo. Fuera de la
landing de sellers no hay fechas de cierre: dirección habló de "el tiempo que tome". El stack del
portal publicado no está documentado en este repo ([architecture.md](./architecture.md) sigue
escrito para el PRD de Web Commerce).

**Frentes de Alan:** la minuta del 22 oct no le asigna ninguna acción. Quedan abiertos el
login/registro (diferido, punto 3) y el análisis del espacio de cuenta, que propone a Mi Totalplay
como la cuenta única para la app, el Shop y la web (deck "Una cuenta, cuatro puertas", 22 oct).

---

# Rediseño de la app — EN PAUSA desde 2026-10-13 (contexto, no es el foco)

Fue el foco del 2026-10-05 al 2026-10-13, cuando dirección pasó al equipo al portal web. Las
historias de usuario de la app se rehacerán desde cero con el equipo de producto (Adrián), y Jovani
Ruiz ya no está en el proyecto. Lo que sigue se conserva tal cual estaba para poder retomarlo.

El equipo (solo diseño) preparaba el rediseño para que se implementara bien: detectando lagunas y
gaps de negocio y de viabilidad técnica (ver [gaps-rediseno.md](./gaps-rediseno.md)) y dejando el
design system usable por personas y por IA. El líder aceptó ese plan el 2026-10-05.

**Lo que NO se sabe (no inventar):** no hay fechas. Hibrids ya no participa, así que las fechas de
su plan (ver "Roadmap del ecosistema" abajo) probablemente ya no rigen. Desde el 2026-10-07 hay un
product owner (Jovani Ruiz), pero no hay roadmap formal ni devs asignados. Todo lo de aquí es
provisional. Desde el 2026-10-12, Iván y Jovani trabajan posibles MVP de toda la app (el primer alcance
que se entregaría a sistemas), cada uno con su ruta de roadmap, para presentarlos a Alejandro y Anabel.
Jovani prioriza los requerimientos y los negocia con las áreas.

**Fases del plan (borrador en FigJam `MuKqqDqaGZ2MtsIjwustzf`, sección "plan estratégico", no
aprobado en detalle):**

1. Decisiones y accesos — dónde vive el design system corregido, quién edita.
2. Auditoría del design system y de los flujos (gaps D-01, D-02).
3. Foundations (tokens).
4. Componentes.
5. Capa de IA — repositorio maestro (`repositorio-maestro-borrador/`) y reglas en Markdown.
6. Piloto de IA sobre un flujo, elegido después de la auditoría.

**Se considera "listo" cuando:** la auditoría sale limpia, el piloto con IA funciona y el líder
aprueba.

**Frentes en paralelo de Alan:** (1) perfilamiento progresivo: entender los perfiles de usuario y
cómo se pasa de uno a otro, hasta un prototipo navegable (seguimiento en
[perfilamiento-progresivo.md](./perfilamiento-progresivo.md)); (2) el repositorio maestro compartido, con un
"DS manager" que aprueba las actualizaciones. Desde el 9 oct el repositorio es secundario: avanza según
haya bloqueos en el frente 1, y deberían sumarse Jovani, Rafa y Diego. Y la sesión del backlog de workshops con Alejandro y
Rafa (24 items de Usuario, Invitar usuarios y Perfilamiento; ver `sesion-workshop/`).

---

# Web Commerce — EN PAUSA (contexto, no es el foco)

**Web Commerce (Totalplay Shop) deja de ser la prioridad.** Lo que sigue se conserva tal cual
estaba definido para poder retomarlo; el objetivo de "finales de octubre" **ya no rige**. Varias de
sus decisiones bloqueantes son también gaps del rediseño y se siguen en
[gaps-rediseno.md](./gaps-rediseno.md).

**Ojo con el nombre:** esto es el MVP que planteaba nuestro PRD. El portal publicado se llama igual,
Totalplay Shop, pero Sistemas no siguió este PRD (por ejemplo, se entra con teléfono, código por
WhatsApp y contraseña, no con Passkeys). Las fases de abajo no describen ese portal.

## Fase 1 — MVP (objetivo original: finales de octubre, previo al Buen Fin — suspendido)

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

## Roadmap del ecosistema — app Totalplay (plan original de Hibrids; probablemente no vigente)

Plan de la agencia, que ya no participa. Se conserva como referencia de qué estaba previsto y de
qué dependía (diseño, backend, identidad). **Las fechas del PDF fuente no traen año** (se lee
"Sprint 0: 18 sep – 15 oct", etc.) y no se ha confirmado a qué año corresponden; no usarlas como
compromiso. Ver detalle en [business.md](./business.md#visión-de-ecosistema-hacia-una-super-app).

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
