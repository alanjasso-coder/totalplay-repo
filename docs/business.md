# Modelo de negocio

<!-- Contexto comercial del proyecto. Útil para que el agente entienda las restricciones
     y prioridades de negocio que afectan a las decisiones técnicas.
     Actualizar si cambia el modelo de monetización, el pricing o la estrategia. -->

---

## Alcance de este documento

**Actualización 2026-10-05:** el foco de este repositorio es **implementar el rediseño de la app de
Totalplay**, detectando gaps de negocio y de viabilidad técnica ([gaps-rediseno.md](./gaps-rediseno.md)).
**Web Commerce (Totalplay Shop) está en pausa** — ver [prd.md](./prd.md). La agencia **Hibrids**,
que hizo el research, la estrategia y el design system, **ya no participa**: el diseño es del
equipo, y no había PO/PM ni roadmap (desde el 24 nov, Jorge Castillo es el PO de la célula; ver
[roadmap.md](./roadmap.md)). Los datos de research y la visión de "Super App"
siguen siendo la base de negocio del rediseño; lo que dice de Web Commerce se conserva como
contexto.

Este documento cubre el contexto de ecosistema (que sustenta el rediseño) y el modelo de negocio
específico de Web Commerce.

---

## Propósito y misión de la célula

**Propósito:** transformar la interacción con el usuario de una relación transaccional a una
experiencia digital integrada, inteligente y orientada a su vida cotidiana, capturando su
"Share of Life" y convirtiendo cada punto de contacto en una vivencia fluida, coherente y sin
fricciones.

**Misión:** diseñar, construir y materializar el ecosistema digital omnicanal de Totalplay —un
entorno intuitivo, ágil y humano que unifique telecomunicaciones, entretenimiento, soluciones
financieras y comercio— siendo el motor de ejecución responsable de planificar, producir y
documentar flujos de experiencia e interfaz consistentes, escalables y multiplataforma.

Pilares: ecosistema omnicanal integrado (continuidad Web↔App), evolución transaccional →
relacional, escalabilidad y consistencia multiplataforma, transición de experiencia progresiva y
sin fricciones.

---

## Diagnóstico de negocio (research, ago-oct 2025)

Base: 6 focus groups (46 clientes, +450 min, CDMX, NSE medio-alto), datos reales de Google
Analytics (extracción sep-2025), evaluación heurística de usabilidad y benchmark de 32+14 fuentes
de mercado (McKinsey, Conviva, Sensor Tower, INEGI, Nielsen, Kantar). Metodología y hallazgos
completos en `changelog/` y en la carpeta `fuentes/documentacion-contextual/` (no se transcribe todo aquí
para no duplicar la fuente).

**Adopción real (Analytics):** de 5,067,257 cuentas Totalplay, 2,444,359 usan la app al menos una
vez al mes (48.24% de adopción). Pero el uso es **episódico, no habitual**: DAU/MAU ≈ 10-11% (vs.
31.3% de Rappi como referencia de super app), 73% de las cuentas entra solo 1-3 días al mes, y
92.6% de las interacciones se concentra en Pago (22.4%) y TV (20.9%).

**Barrera de confianza #1: percepción de lentitud.** Más del 50% de los participantes describe la
app como lenta/pesada. El acceso a pagos desde home toma 7 segundos y 5 pasos. Referencia de
mercado citada: cada +1% de degradación de velocidad se traduce en +1% de churn (Conviva); 1 de
cada 4 usuarios abandona una transacción que tarda más de 10 segundos.

**Módulos débiles:** Marketplace (7.6% de uso, 65% no le ve valor) y Club WiFi (55% no entiende
su propuesta de valor, 26% "lo probé y no supe cómo conectarme").

**Brecha de hábito, no de acceso, en pagos:** la app registra 874,716 pagos, por debajo de OXXO
(1.7M) y Banco Azteca (1.2M) — el usuario ya paga digitalmente, solo no elige hacerlo en la app.

**Multihoming:** el consumidor mexicano no es leal a una sola app (97.2% se conecta vía
smartphone — INEGI); Totalplay compite de facto contra fintechs, delivery y e-commerce, no solo
contra otras telcos.

Este diagnóstico es el que justifica tanto el rediseño de la app como la apertura de un canal web
público (Web Commerce): la app hoy es exclusiva para clientes registrados y no resuelve
adquisición de no-clientes.

---

## Visión de ecosistema: hacia una "Super App"

La visión declarada por Totalplay/Hibrids (documento a directores, marzo 2026) es explícita:
*"Esto no es el rediseño de una aplicación, es el reposicionamiento estratégico de la compañía."*
Modelo de referencia: telcos globales que migraron de autoservicio a **"everything apps"** —MyJio
(India), MyTelkomsel (Indonesia), M-Pesa/Safaricom, Etisalat→e&, y el caso interno de Grupo
Salinas, **Baz** (Banco Azteca + Elektra + contenido)— con un patrón común: **core + capa de
mini-apps/partners**, pagos como riel transversal, contenido como hábito diario.

Cuatro pilares sostienen la visión: (1) propuesta de valor clara y beneficios tangibles por
módulo, (2) transición de lo transaccional a lo relacional, (3) IA como motor de personalización
y asistencia proactiva (asistente **"Onna"**), (4) arquitectura modular y simplicidad radical.

La app se organiza en hubs — **Entretenimiento, Compras (Marketplace), Conectividad, Finanzas,
Soporte** — con Home distinto para Cliente Telco vs. Explorador/Usuario Digital, y tres niveles
de usuario (explorador → registrado → cliente Telco) que desbloquean funcionalidad
progresivamente. **Web Commerce es la puerta de entrada pública a ese ecosistema para quien no
tiene o no quiere instalar la app todavía** — de ahí que comparta sistema de diseño, marca y la
identificación por número telefónico de cliente Telco.

Roadmap del rediseño de app (contexto, no ejecutado desde este repo): Sprint 0-3 entre septiembre
y diciembre 2025, MVP funcional el 3 de noviembre, sistema de diseño el 30 de diciembre. Detalle
completo (por fuera del alcance operativo de Web Commerce) disponible en la documentación
original.

**Estado de aprobación:** los documentos de estrategia están marcados "Propuesta" /
"Confidential & Proprietary"; no se encontró en ellos un acta o sign-off formal de dirección — se
presenta como propuesta justificada, no como decisión cerrada y documentada como tal.

---

## Perfiles de usuario del ecosistema

Existen dos capas de personas, útiles para ambos productos pero especialmente la segunda para
Web Commerce (adquisición de no-clientes):

**Arquetipos de uso de la app** (comportamiento real + research): Natalia (Pagador pragmático —
quiere pagar en 2 toques), Nacho (Administrador multi-hogar — quiere accesos anclados y control
parental), Fernando (Explorador de valor — quiere beneficios/promos claras), Ricardo (Autogestor
técnico — quiere resolver fallas sin llamar a soporte).

**Buyer personas de decisión de compra** (más relevantes para Web Commerce): Andrea Ramírez
(Profesionista Multitask), Miguel Ángel Cruz (Joven Independiente, quiere paquetes flexibles
digital-first), Javier Gómez (Padre Familiar Responsable), Mariana Torres (Madre Emprendedora
Digital), Ricardo Pedrosa (mismo perfil autogestor), y sobre todo **Luis Fernández (Explorador
Digital)** — no-cliente que compara antes de contratar, JTBD: "explorar la app/oferta sin ser
cliente, comparar costos/beneficios, contratar online sin fricción". Es el perfil que más se
alinea con el visitante no autenticado de [prd.md](./prd.md#usuario-objetivo).

---

## Propuesta de valor

**Web Commerce (Totalplay Shop):** una tienda en línea abierta tanto a clientes Totalplay como a
público general, que permite comprar productos y contratar servicios del ecosistema Totalplay sin
necesidad de tener la app instalada — y que, para clientes Totalplay elegibles, ofrece un medio de
pago exclusivo (Préstamo Totalplay) no disponible en ningún otro canal de compra.

**App Totalplay (contexto, fuera del alcance operativo de este repo):** evolucionar de
herramienta de autoservicio a super app que reúna entretenimiento, gestión de servicios
telco/hogar, wallet y servicios financieros (alianza Banco Azteca/Grupo Salinas), programa de
lealtad (T-Premia) y marketplace.

---

## Modelo de monetización

- **Ventas en Marketplace / Web Commerce:** transacciones directas de productos y contratación de
  servicios on-demand.
- **Colocación de crédito:** impulsar la adopción de Préstamo Totalplay como método de pago —
  objetivo de negocio explícito, no solo conveniencia de UX.
- **Monetización publicitaria** (a nivel ecosistema): espacios estratégicos para publicidad o
  promociones cruzadas, sin dañar la experiencia.

Pasarela de pago del web commerce: **por definir**.

---

## Competidores y diferenciación

| Competidor / referencia | Qué hace | Diferencia nuestra |
|--------------------------|----------|---------------------|
| Baz (Grupo Salinas) | Super app que integra banca, retail (Elektra) y contenido | Totalplay parte de una base de clientes telco/entretenimiento existente y suma Préstamo Totalplay como medio de pago exclusivo vía biometría cruzada web↔app |
| Amazon / Rappi (benchmark de uso, no competencia directa) | Referencia de engagement y personalización (recomendaciones, checkout ágil) | Totalplay Shop debe alcanzar un nivel de fricción de compra comparable para no perder al comprador multihoming |
| Mercado Pago | 64M MAU, primer método de pago digital para 54.4% de sus usuarios | Preferencia mexicana citada por métodos de pago fuera del ecosistema Totalplay — Web Commerce compite por ese hábito |

---

## Métricas de éxito

**Nivel ecosistema (research):** aumentar DAU/MAU más allá del 10-11% actual; elevar el 48.24% de
adopción mensual de la app; mejorar la percepción de velocidad (hoy >50% la ve lenta); dar valor
percibido a Marketplace (hoy 65% no lo ve) y Club WiFi (hoy 55% no lo entiende).

**Nivel Web Commerce (MVP, ver [prd.md](./prd.md)):**
- Un visitante puede descubrir productos y completar una compra con tarjeta de principio a fin.
- Préstamo Totalplay solo aparece para clientes elegibles, y la autorización biométrica
  iniciada en web concluye en app con un resultado inequívoco.
- El carrito soporta múltiples sellers sin cobros duplicados.
- Los eventos críticos del embudo quedan registrados en analytics.

Ninguna métrica trae todavía un valor numérico objetivo específico para Web Commerce (conversión,
AOV, retención); deben validarse con negocio antes de tratarse como compromiso.

---

## Riesgos identificados

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|-------------|---------|------------|
| Carrito universal multi-seller no listo a tiempo | Media-Alta (marcado "En riesgo" en el documento fuente) | Alto — es requisito MUST del MVP | Implementar multicaptura antes de liberar el carrito universal; escalar bloqueo cuanto antes |
| Dependencia de biometría en la app para Préstamo Totalplay | Media | Alto — sin ella no hay pago con crédito | Definir experiencia alternativa cuando el usuario no tenga la app instalada (pendiente) |
| Riesgo de fraude / SIM swapping si se depende de OTP | Media | Alto | Passkeys/FIDO2 como mecanismo principal; evitar depender exclusivamente de OTP (señalado por Seguridad de Información) |
| Indexación del sitio principal de Totalplay afectada por el nuevo dominio/subdominio | Baja-Media | Medio | Definir con el equipo de Google las mejores prácticas antes del lanzamiento |
| Fecha límite ajustada (Buen Fin, fin de octubre) con múltiples "por definir" abiertos | Alta | Alto | Priorizar cierre de decisiones pendientes (ver listas "Por definir" en prd.md) antes de construir sobre ellas |
| Ausencia de BFF/CIAM/CDP en el backend de Totalplay (ver [architecture.md](./architecture.md)) | Alta | Alto — condiciona identidad de cliente, personalización y escalabilidad de ambos productos | Confirmar con el equipo técnico de Totalplay qué de esto es prerequisito real para Web Commerce vs. solo para la app |
| Inconsistencia de marca/diseño si Web Commerce no sincroniza tokens con el sistema de diseño de la app (aún en desarrollo, ver [design-system.md](./design-system.md)) | Media | Medio | Validar tokens de color/tipografía contra el Figma fuente antes de construir UI final |

---

## Restricciones

- **Fecha límite dura de Web Commerce:** lanzar el MVP funcional para finales de octubre, antes
  del Buen Fin.
- **Revisión de seguridad obligatoria:** Seguridad de Información debe aprobar los flujos de
  autenticación y pago antes del lanzamiento.
- **Tecnología de storefront sujeta a decisión:** "Storefront Next o la tecnología acordada Amazon
  AWS" sin cerrar — ver [architecture.md](./architecture.md).
- **Reutilización obligatoria del sistema de diseño de la app** para mantener consistencia
  omnicanal — no se diseña un sistema visual nuevo desde cero para la web. Ese sistema de diseño
  está, a su vez, en construcción (entrega prevista 30 de diciembre según el roadmap del
  rediseño de app) — Web Commerce puede tener que avanzar con tokens provisionales.
- **El equipo de diseño/producto no construye código ni hace integración técnica** del portal web
  del Marketplace; guía y alinea la implementación, pero el desarrollo backend/frontend
  corresponde al equipo técnico.
- **Backend compartido incompleto:** el rediseño de la app depende de infraestructura (BFF, CIAM,
  CDP) que hoy no existe (ver [architecture.md](./architecture.md)); si Web Commerce depende de
  los mismos servicios de identidad/contratos, hereda ese mismo riesgo de disponibilidad.
