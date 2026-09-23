# Modelo de negocio

<!-- Contexto comercial del proyecto. Útil para que el agente entienda las restricciones
     y prioridades de negocio que afectan a las decisiones técnicas.
     Actualizar si cambia el modelo de monetización, el pricing o la estrategia. -->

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

Pilares:
- **Ecosistema omnicanal integrado:** continuidad e interoperabilidad fluida entre Web y App.
- **Evolución transaccional → relacional:** que la plataforma digital sea el aliado principal del
  usuario, con interacción diaria de alto valor.
- **Escalabilidad y consistencia:** arquitecturas y sistemas de diseño multiplataforma que
  permitan incorporar nuevos negocios y funcionalidades ágilmente.
- **Transición de experiencia:** cambio progresivo y sin fricciones entre la experiencia actual y
  la futura.

---

## Propuesta de valor

**Web Commerce (Totalplay Shop):** una tienda en línea abierta tanto a clientes Totalplay como a
público general, que permite comprar productos y contratar servicios del ecosistema Totalplay sin
necesidad de tener la app instalada — y que, para clientes Totalplay elegibles, ofrece un medio de
pago exclusivo (Préstamo Totalplay) no disponible en ningún otro canal de compra.

Este producto es parte de una visión mayor: evolucionar la app de Totalplay de una herramienta de
autoservicio a una **"Super App"** que reúna en un solo ecosistema entretenimiento, gestión de
servicios telco/hogar, wallet y servicios financieros (vía la alianza con Banco Azteca / Grupo
Salinas), programa de lealtad y marketplace — de forma que "Totalplay te acompaña en todas tus
necesidades digitales: te conecta, te entretiene, te financia y te premia, todo en un mismo
lugar".

---

## Contexto de negocio

Totalplay es uno de los principales proveedores de telecomunicaciones y entretenimiento en
México: internet de alta velocidad, TV por suscripción y telefonía. Al cierre de 2024 superó los
5 millones de suscriptores residenciales.

Estado actual de la app (a febrero de 2025):
- 9M de descargas acumuladas, 4.4M usuarios registrados.
- 2.1M usuarios activos mensuales (~42% de la base total de clientes).
- Frecuencia de uso baja: 1-2 veces al mes, mayormente para pagos, consulta de estado de cuenta o
  streaming.
- 28 minutos promedio por sesión, sesiones breves orientadas a tareas puntuales.

El Marketplace dentro de la app existe pero su adopción ha sido moderada — es uno de los
problemas concretos que motivan tanto el rediseño de la app como la creación de un canal web
abierto (este proyecto).

---

## Modelo de monetización

El proyecto no vende una suscripción propia; genera valor de negocio para Totalplay a través de:

- **Ventas en Marketplace / Web Commerce:** transacciones directas de productos y contratación de
  servicios on-demand a través de la tienda.
- **Colocación de crédito:** impulsar la adopción de Préstamo Totalplay como método de pago,
  aprovechando la alianza con Banco Azteca — objetivo de negocio explícito, no solo una
  conveniencia de UX.
- **Monetización publicitaria** (a nivel ecosistema app+web): espacios estratégicos para
  publicidad o promociones cruzadas, sin dañar la experiencia.

Pasarela de pago del web commerce: **por definir** (documento fuente indica "integrar la pasarela
de pagos acordada", sin nombrarla).

---

## Competidores y diferenciación

No se han documentado competidores directos evaluados formalmente. La referencia estratégica
citada es la de **super apps** que integran servicios diversos en un solo ecosistema — mencionada
explícitamente **Baz** (Banco Azteca + Elektra + contenido multimedia, dentro del propio Grupo
Salinas) como iniciativa comparable dentro del grupo empresarial.

| Competidor / referencia | Qué hace | Diferencia nuestra |
|--------------------------|----------|---------------------|
| Baz (Grupo Salinas) | Super app que integra banca, retail (Elektra) y contenido | Totalplay parte de una base de clientes telco/entretenimiento existente y suma Préstamo Totalplay como medio de pago exclusivo vía biometría cruzada web↔app |

---

## Métricas de éxito

Del documento de negocio de la app (aplican al ecosistema, no todas son medibles solo desde el
web commerce):

- Aumentar la adopción de la app/ecosistema digital (descarga, registro, uso) — valor objetivo
  **por definir**.
- Incrementar el engagement y frecuencia de uso (meta cualitativa: uso diario o semanal, no solo
  1-2 veces al mes).
- Elevar el volumen de transacciones en Marketplace / Web Commerce.
- Incrementar la proporción de usuarios que adoptan Préstamo Totalplay u otros productos
  financieros.

Del MVP de Web Commerce (criterios de aceptación de alto nivel, ver [prd.md](./prd.md)):
- Un visitante puede descubrir productos y completar una compra con tarjeta de principio a fin.
- Préstamo Totalplay solo aparece para clientes elegibles, y la autorización biométrica
  iniciada en web concluye en app con un resultado inequívoco.
- El carrito soporta múltiples sellers sin cobros duplicados.
- Los eventos críticos del embudo quedan registrados en analytics.

Ninguna métrica trae todavía un valor numérico objetivo (usuarios, conversión, retención); deben
validarse con negocio antes de tratarse como compromiso.

---

## Riesgos identificados

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|-------------|---------|------------|
| Carrito universal multi-seller no listo a tiempo | Media-Alta (marcado "En riesgo" en el documento fuente) | Alto — es requisito MUST del MVP | Implementar multicaptura antes de liberar el carrito universal; escalar bloqueo cuanto antes |
| Dependencia de biometría en la app para Préstamo Totalplay | Media | Alto — sin ella no hay pago con crédito | Definir experiencia alternativa cuando el usuario no tenga la app instalada (pendiente) |
| Riesgo de fraude / SIM swapping si se depende de OTP | Media | Alto | Passkeys/FIDO2 como mecanismo principal; evitar depender exclusivamente de OTP (señalado por Seguridad de Información) |
| Indexación del sitio principal de Totalplay afectada por el nuevo dominio/subdominio | Baja-Media | Medio | Definir con el equipo de Google las mejores prácticas antes del lanzamiento |
| Fecha límite ajustada (Buen Fin, fin de octubre) con múltiples "por definir" abiertos | Alta | Alto | Priorizar cierre de decisiones pendientes (ver listas "Por definir" en prd.md) antes de construir sobre ellas |

---

## Restricciones

- **Fecha límite dura:** lanzar el MVP funcional para finales de octubre, antes del Buen Fin.
- **Revisión de seguridad obligatoria:** Seguridad de Información debe aprobar los flujos de
  autenticación y pago antes del lanzamiento.
- **Tecnología de storefront sujeta a decisión:** el documento fuente menciona "Storefront Next o
  la tecnología acordada Amazon AWS" sin cerrar la decisión — ver [architecture.md](./architecture.md).
- **Reutilización obligatoria del sistema de diseño de la nueva app** para mantener consistencia
  omnicanal — no se diseña un sistema visual nuevo desde cero para la web.
- **El equipo de diseño/producto no construye código ni hace integración técnica** del portal web
  del Marketplace; guía y alinea la implementación, pero el desarrollo backend/frontend
  corresponde al equipo técnico.
