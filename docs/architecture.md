# Arquitectura técnica

<!-- Documento vivo. Actualizar cada vez que cambie el stack, la estructura de carpetas
     o cualquier decisión técnica relevante.
     Los cambios deben registrarse también en changelog/. -->

> **Nota 2026-10-05:** el foco pasó a implementar el rediseño de la app y Web Commerce está en
> pausa. La sección "Estado del backend compartido" (sin BFF, CIAM ni CDP) es la más relevante
> ahora: sus huecos son gaps técnicos del rediseño (T-01 a T-08 en
> [gaps-rediseno.md](./gaps-rediseno.md)). La recomendación Flutter + KMP la hizo Hibrids, que ya
> no participa: **no está decidida**. El resto de este documento es de Web Commerce y queda en pausa.

---

## Stack seleccionado

**No hay stack técnico cerrado todavía.** El documento de negocio fuente menciona la tienda
construida "sobre Storefront Next o la tecnología acordada Amazon AWS", sin resolver cuál. Esta
decisión debe tomarse con el equipo técnico antes de iniciar implementación — no se debe asumir
ninguna de las dos.

| Capa | Tecnología | Justificación |
|------|-----------|---------------|
| Storefront / e-commerce | Storefront Next **o** stack sobre AWS — por decidir | Pendiente de decisión con equipo técnico |
| Recomendaciones de producto | Einstein (Salesforce), si el storefront es Salesforce Commerce | Mencionado en el alcance del MVP como "cuando esté disponible" |
| Autenticación | Passkeys/FIDO2 como mecanismo principal | Evitar dependencia exclusiva de OTP por riesgo de fraude/SIM swapping (señalado por Seguridad de Información) |
| Pasarela de pagos | Por definir | Documento fuente: "integrar la pasarela de pagos acordada", sin nombrar proveedor |
| Analytics | Google Analytics | Instrumentación del embudo completo (adquisición → compra) |
| Despliegue | Por definir | — |

---

## Estado del backend compartido del ecosistema (assessment técnico, oct 2025)

Este es contexto de infraestructura **a nivel Totalplay**, no del código de Web Commerce, pero
condiciona qué es realmente viable en el MVP: si Web Commerce consume los mismos servicios de
identidad/contratos que la app, hereda estos mismos huecos.

El assessment es un entregable de Hibrids (60 páginas) y no está en el repo por su peso (más de 100 MB): se
consulta en el Drive, con el enlace en [`fuentes/documentacion-contextual/_indice.md`](../fuentes/documentacion-contextual/_indice.md).

- **No existe BFF (Backend for Frontend) hoy.** Es el punto identificado como más frágil de la
  arquitectura actual: sin él, la lógica se traslada al front (apps más pesadas), hay
  acoplamiento front-backend, y se pierde escalabilidad hacia nuevas interfaces.
- **CIAM (gestión de identidad de cliente) y CDP (Customer Data Platform) no existen** — CIAM está
  "en definición para desarrollo interno"; CDP requiere integrar una plataforma nueva (se evalúan
  Segment, Salesforce Data Cloud o desarrollo interno; para CIAM, Salesforce Identity, Auth0/Okta
  o AWS Cognito — sin proveedor decidido en ninguno de los dos casos). **Esto es directamente
  relevante para Web Commerce:** M-02/M-03 (login y detección de cliente Totalplay, ver
  [prd.md](./prd.md)) dependen de que exista una gestión de identidad real.
- **Data Lake parcial**, alimentado en batch "a día vencido", no en tiempo real.
- Backend, motor de recomendaciones, feature store y testing A/B están marcados como "desarrollo
  desde cero" en el assessment.
- Cinco desafíos técnicos documentados explícitamente: lentitud/riesgo en despliegues, falta de
  observabilidad, problemas de rendimiento, baja escalabilidad ante picos, vulnerabilidades de
  seguridad por gestión de identidad inconsistente.

**Stack recomendado para la app móvil** (no aplica directamente al storefront web, pero es el
contexto de plataforma del resto del ecosistema): **Flutter + KMP** (Kotlin Multiplatform),
arquitectura de superapp *Shell + microapps*, puntuación más alta (9.05) frente a 100% nativo
(7.9-9.05 según lectura de la tabla original — hay ambigüedad de columnas en el documento fuente,
confirmar contra el PDF original antes de citar como definitivo) y 100% Ionic (7.25).

**Roadmap de personalización del ecosistema** (aplica a ambos productos si comparten datos de
cliente): one-to-many (actual) → one-to-some (segmentos, MVP deseable) → data-driven (scoring,
propensión, contexto en tiempo real) → orquestación inteligente → agentes de IA autónomos. Motor
de decisión objetivo: latencia P95 < 200ms.

**Implicación directa para Web Commerce:** antes de comprometerse con fechas de M-03, M-06 y M-07
(identificación de cliente Totalplay, elegibilidad y autorización biométrica de Préstamo
Totalplay), confirmar con el equipo técnico si estos flujos dependen de CIAM/CDP aún no
construidos o si Web Commerce puede consumir un servicio de contratos/identidad ya existente de
forma independiente.

---

## Diagrama de componentes

<!-- Reemplazar con el diagrama real una vez se cierre el stack. El diagrama siguiente
     documenta únicamente los flujos de integración ya descritos en el PRD (web ↔ app para
     autorización biométrica de Préstamo Totalplay), no una arquitectura de sistema completa. -->

```mermaid
graph TD
  Visitor[Visitante / Cliente] --> Web[Totalplay Shop - Web Storefront]
  Web --> Auth[Passkeys / FIDO2]
  Web --> Contracts[Servicio de contratos - por integrar]
  Web --> Cart[Carrito unificado multi-seller]
  Cart --> Checkout[Checkout]
  Checkout --> CardGateway[Pasarela de pago con tarjeta - por definir]
  Checkout -->|Préstamo Totalplay| Push[Notificación push]
  Push --> App[App Totalplay]
  App -->|autorización biométrica| Checkout
  Web --> GA[Google Analytics]
```

---

## Estructura de carpetas

<!-- Sin decisión de stack, no existe estructura de carpetas real todavía. Documentar aquí en
     cuanto el proyecto de código arranque. -->

---

## Estrategia de autenticación

- **Mecanismo principal:** Passkeys/FIDO2, tanto en web como en app. Soporta biometría del
  dispositivo (Face ID, Touch ID, huella u opciones equivalentes) y autenticación desde
  computadora mediante los mecanismos propios del dispositivo.
- **Fallback:** autenticación cruzada por QR hacia el celular cuando el dispositivo no tenga
  biometría disponible.
- **Recuperación de acceso:** debe existir un flujo de recuperación de contraseña/acceso.
  Mecanismo de respaldo cuando Passkeys no esté disponible — **por definir**.
- **Identificación de clientes Totalplay:** inicialmente por número telefónico de 10 dígitos, que
  se usa para consultar los contratos/cuentas asociados.
- **Restricción explícita de seguridad:** evitar depender exclusivamente de OTP, por los riesgos
  de fraude (SIM swapping) señalados por el área de Seguridad de Información. OTP sigue usándose
  puntualmente para autorizar la vinculación de un usuario secundario a un contrato (ver
  [FLOW-04] en [user-flows.md](./user-flows.md)).
- **Autorización biométrica cruzada (Préstamo Totalplay):** el checkout web envía una solicitud a
  la app vía notificación push; el usuario autoriza en la app (biometría local para montos bajos,
  validación reforzada para montos mayores a $2,500 — mecanismo exacto por confirmar); el
  resultado se devuelve al checkout web de forma inequívoca.

---

## Integraciones externas

- **Servicio de contratos Totalplay** — consulta contratos/cuentas asociados a un número
  telefónico. Integración por especificar.
- **App Totalplay** — recibe la solicitud de autorización biométrica (push) y devuelve el
  resultado al checkout web. Requiere definir experiencia alternativa cuando el usuario no tenga
  la app instalada.
- **Pasarela de pagos** — soporta tarjeta, con posibilidad de plazos fijos y meses sin intereses.
  Proveedor por acordar.
- **Einstein (Salesforce)** — recomendaciones de producto, condicionado a que el storefront final
  sea sobre Salesforce Commerce.
- **Google Analytics** — instrumentación de todo el embudo (adquisición, navegación, búsqueda,
  producto, carrito, login, checkout, autorización, compra). Eventos, propiedades, nomenclatura y
  consentimiento — por definir.
- **Deep linking / Universal Links (Smart URL)** — continuidad entre campaña, web y app,
  preservando contexto de producto/carrito/checkout cuando sea técnicamente posible. Tecnología
  exacta y fallback por plataforma — por definir. *No aplica al prototipo actual.*
- **Figma API REST** (lectura, no MCP) — usada para consultar `tp-foundations` y
  `tp-design-system` directamente vía `curl` con un token personal de solo lectura, cuando el MCP
  de Figma está bloqueado por límite de asiento/plan (ver más abajo). Token en `FIGMA_TOKEN`
  (`.env.local`, nunca en `.mcp.json`). Scopes necesarios: `file_content:read`,
  `library_content:read`, `team_library_content:read`. El endpoint de Variables
  (`/v1/files/:key/variables/local`) requiere el scope `file_variables:read` y probablemente plan
  Enterprise — no confirmado, sin acceso todavía.

---

## MCPs del proyecto

| Servidor | Alcance | Para qué se usa | Variables necesarias |
|----------|---------|-----------------|----------------------|
| Figma (plugin MCP) | user (OAuth, cuenta personal) | Leer/escribir FigJam y archivos de diseño (`use_figma`, `get_figjam`, `get_metadata`) | — (OAuth) |

**Estado conocido (2026-09):** el MCP de Figma está limitado por **asiento de equipo + tier de
plan**, no por archivo compartido — un archivo con "puede editar" no basta si el asiento en ese
equipo es View/Collab (ver tabla de límites en la documentación oficial de Figma). Mientras no se
resuelva, se usa el **API REST de Figma con token personal** como alternativa de solo lectura —
ver "Integraciones externas" arriba.

---

## Estrategia de despliegue

Sin definir. Depende de la decisión de stack (Storefront Next vs. stack sobre AWS) y del
proveedor de hosting/CDN asociado.

---

## Decisiones técnicas relevantes

### [Pendiente] — Storefront: Storefront Next vs. stack propio sobre AWS

**Contexto:** el documento de negocio deja abiertas ambas opciones sin resolver cuál se usará
para construir Totalplay Shop.
**Opciones consideradas:** Storefront Next (con Einstein/recomendaciones nativas si el ecosistema
es Salesforce Commerce); stack propio desplegado en Amazon AWS.
**Decisión:** pendiente — debe tomarse con el equipo técnico antes de iniciar implementación.
**Consecuencias:** condiciona catálogo, recomendaciones de producto, integraciones y estrategia de
despliegue completas de este documento.
