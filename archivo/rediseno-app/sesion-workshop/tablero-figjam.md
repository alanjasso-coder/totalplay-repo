# Tablero FigJam — Sesión de revisión del backlog de workshops

> Contenido listo para pasar al FigJam. Fuente: `fuentes/documentacion-contextual/Backlog Retroalimentación TP APP – Workshops Negoc….csv` (135 ítems). Detalle por ítem en [`clasificacion-135.csv`](./clasificacion-135.csv).

## 0. Bloque de apertura (sección "Objetivo y reglas")

**Qué es esto:** retroalimentación del negocio sobre los flujos de la nueva app, recogida en los workshops de abril 2026. 135 ítems: 81 ajustes a flujos aprobados, 44 requerimientos nuevos, 10 cambios de regla.

**Cómo se lee un ítem:** ID · tema · tipo (ajuste / nuevo / cambio de regla) · fase (MVP, 2, 3).

**Qué falta:** solución, impacto y esfuerzo de cada ítem. Hoy están vacíos.

**Qué se pide hoy:** Alejandro confirma significado y prioridad. Rafa dice viabilidad y dependencias. Entre los tres se decide alcance.

**Frase de apertura:** "Tenemos 135 cambios que pidió el negocio. Hoy decidimos cuáles importan, qué implican y cuánto cuestan."

**Dato que abre la conversación:** 115 de 135 (85%) están marcados como Fase 1 (MVP). ¿Es realista?

**Reglas:** 90 min · una duda que pasa de 5 min va al parking lot · toda decisión se escribe en la sección 6 con responsable.

## 1. Mapa de temas (solo contexto, no se discute)

| Tema | Ítems |
|---|---:|
| Finanzas, crédito y pagos | 22 |
| Acceso, registro y vinculación | 22 |
| Streaming y entretenimiento | 20 |
| Club WiFi | 17 |
| Contratación y planes Telco | 13 |
| Soporte, portabilidad y postventa | 11 |
| Invitados y referidos | 10 |
| Instalación y live tracking | 8 |
| Notificaciones, perfilado y asistente | 8 |
| Conectividad, plan y hogar | 4 |

## 2. Cómo se reparten los 135 (el embudo)

| Destino | Ítems | Qué se hace |
|---|---:|---|
| Solo confirmar | 56 | Ajustes claros (copy, UI). Se muestran como bloque; solo se pide señalar si alguno no es tan claro |
| En vivo | 25 | Se discuten en la sesión (sección 3) |
| Por escrito | 44 | Duda de negocio o técnica que no bloquea; se envía antes y se responde por escrito |
| Fuera de sesión | 10 | Fase 2 o 3, sin conflicto. Se quedan en Notion |

**Criterio "En vivo":** impacta a Web Commerce, o no tiene prioridad, o está duplicado. **Criterio de caja:** *Claro* = no hay pregunta abierta; *Duda de negocio* = falta una decisión o definición del negocio; *Duda técnica* = depende de un servicio, integración o dato que hay que verificar; *Otra fase* = Fase 2 o 3.

## 3. Ítems a discutir en vivo (sticky notes)

Color sugerido: 🟦 Alejandro · 🟩 Rafa · 🟨 Ambos · 🟥 Sin prioridad / duplicado.

### Acceso, registro y vinculación

- 🟦 **CTR-FR-08** — Validación solo por OTP en la contratación (Fase 1 (MVP)) → *Alejandro* · _Web Commerce; Dependencia pendiente_
  Validación solo por OTP en contratación está pendiente de validar por Totalplay. ¿Aplica también a compras en Shop?
- 🟦 **USR-FR-01** — Aclarar que los préstamos son solo para clientes Telco (Fase 1 (MVP)) → *Alejandro* · _Web Commerce_
  Préstamo solo para clientes Telco: ¿confirmas que Shop lo oculta a no clientes y a no elegibles? ¿Qué mensaje ven?
- 🟨 **USR-FR-05** — Registro solo con OTP; Face ID al vincular contrato con préstamo (Fase 1 (MVP)) → *Ambos* · _Web Commerce_
  La app pide registro solo con OTP; Web Commerce tiene Passkeys/FIDO2 como principal y no depender solo de OTP. ¿Misma regla en app y web? ¿Cuál gana?
- 🟩 **USR-FR-06** — Vinculación automática de contratos con match al 100% (Fase 1 (MVP)) → *Rafa* · _Web Commerce_
  Vincular contratos sin pedir más datos cuando el match es total: ¿hay servicio de contratos que lo permita hoy?
- 🟩 **USR-FR-07** — Vincular varios contratos a la vez (Fase 1 (MVP)) → *Rafa* · _Web Commerce_
  Vincular varios contratos a la vez: ¿lo soporta el servicio de contratos y cómo se maneja un fallo parcial?
- 🟦 **USR-FR-08** — Definir la cuenta de navegación con varios contratos (Fase 1 (MVP)) → *Alejandro* · _Web Commerce_
  Con varios contratos, ¿con cuál se navega y se compra por defecto? ¿Regla de desambiguación en el login y en el checkout?
- 🟥 **USR-FR-09** — Revisar los copys de explorador (sin prioridad) → *Alejandro* · _Sin prioridad_
  Copys de explorador ('conéctate con Totalplay' no gusta): sin prioridad asignada. ¿Qué fase?
- 🟥 **USR-FR-12** — Datos personales no editables (sin prioridad) → *Alejandro* · _Sin prioridad_
  Datos personales no editables: sin prioridad asignada. ¿Qué fase? (choca con USR-FR-15, que sí permite editar algunos)
- 🟩 **USR-NR-01** — Nuevas reglas de vinculación según el nivel de match (Fase 1 (MVP)) → *Rafa* · _Web Commerce_
  Vinculación automática si el match es 100%: ¿qué servicio y qué datos hacen el match? ¿Se puede en web, donde no hay Face ID?
- 🟨 **USR-NR-04** — Número de sesiones activas por usuario (Fase 1 (MVP)) → *Ambos* · _Web Commerce_
  ¿Cuántas sesiones activas por usuario en distintos dispositivos? (pendiente de Totalplay) ¿Depende de CIAM?

### Finanzas, crédito y pagos

- 🟨 **CTR-DD-01** — Métodos de pago en línea en la contratación (Fase 2) → *Ambos* · _Web Commerce_
  Métodos de pago en línea en contratación (Fase 2): ¿usarán la misma pasarela que Shop?
- 🟨 **FIN-FR-02** — Reflejar reembolsos del Marketplace en el historial (Fase 1 (MVP)) → *Ambos* · _Web Commerce_
  ¿Los reembolsos del Marketplace entran al MVP de Shop o se atienden fuera (Atención a clientes)? Y ¿existe hoy un servicio de reembolso que Shop pueda consumir?
- 🟨 **FIN-FR-05** — Ubicación habilitada obligatoria para solicitar crédito (Fase 1 (MVP)) → *Ambos* · _Web Commerce_
  ¿Usar una línea ya aprobada en el checkout de Shop exige ubicación del dispositivo, o solo la solicitud de crédito nuevo?
- 🟦 **FIN-NR-07** — Priorizar el pago del estado de cuenta Telco vencido (Fase 1 (MVP)) → *Alejandro* · _Web Commerce_
  Si el cliente tiene adeudo Telco vencido, ¿pierde Préstamo Totalplay en Shop o solo baja su monto disponible?
- 🟥 **FIN-NR-08** — Aumentar la línea de crédito (sin prioridad) → *Alejandro* · _Sin prioridad_
  Aumentar línea de crédito: sin prioridad asignada. ¿Qué fase?
- 🟦 **TPR-DD-02** — Pago con gemas en Marketplace y Entretenimiento (Fase 2) → *Alejandro* · _Web Commerce_
  Pago con gemas (Fase 2): ¿'Marketplace' incluye Web Commerce o solo el de la app?

### Invitados y referidos

- 🟥 **INV-FR-06** — Límite de monto de gasto para invitados (sin prioridad) → *Alejandro* · _Sin prioridad_
  Límite de monto de gasto para invitados: sin prioridad asignada. ¿Qué fase?
- 🟥 **INV-FR-07** — Diferenciar el copy de invitar usuarios vs. "Recomienda y gana" (sin prioridad) → *Alejandro* · _Sin prioridad_
  Copy de 'invitar usuarios' vs 'Recomienda y gana': sin prioridad asignada. ¿Qué fase y quién define el copy?
- 🟥 **INV-NR-01** — Flujo "Recomienda y gana" (sin prioridad) → *Alejandro* · _Sin prioridad; Duplicado (duplica MPL-NR-03)_
  'Recomienda y gana': sin prioridad, y parece el mismo requerimiento que MPL-NR-03. ¿Son uno solo? ¿Qué fase?
- 🟥 **MPL-NR-03** — Flujo "Recomienda y Gana" desde la app (Fase 1 (MVP)) → *Alejandro* · _Duplicado (duplica INV-NR-01)_
  'Recomienda y Gana' aparece también como INV-NR-01. ¿Se unifican y en qué universo vive?

### Contratación y planes Telco

- 🟥 **MPL-NR-05** — Baja del plan desde la app (Fase 3) → *Alejandro* · _Duplicado (duplica MPL-NR-06); Dependencia pendiente_
  'Baja del plan desde la app' y 'Bajar de plan' (MPL-NR-06) parecen lo mismo. ¿Se unifican?
- 🟥 **MPL-NR-06** — Bajar de plan desde la app (Fase 3) → *Alejandro* · _Duplicado (duplica MPL-NR-05); Dependencia pendiente_
  Ver MPL-NR-05: ¿se unifican?

### Club WiFi

- 🟦 **CWF-DD-02** — Contratación de paquetes WiFi Pass (Fase 1 (MVP)) → *Alejandro* · _Web Commerce; Dependencia pendiente_
  WiFi Pass: ¿se vende también en Shop (producto propio de Totalplay) o solo en la app?

### Streaming y entretenimiento

- 🟩 **MPL-FR-04** — Flujo end-to-end para agregar una app de streaming (Fase 1 (MVP)) → *Rafa* · _Web Commerce_
  Carrito y checkout para agregar streaming: ¿es el mismo carrito multi-seller de Shop o uno aparte?

### Notificaciones, perfilado y asistente

- 🟩 **USR-NR-06** — Sistema de notificaciones SMS/WA/MAIL  (Fase 1 (MVP)) → *Rafa* · _Web Commerce_
  Notificaciones SMS/WA/mail (reset, tokens, invitaciones): ¿el servicio ya existe? ¿Sirve para recuperar acceso en Shop sin depender solo de OTP?

## 4. Preguntas transversales

**Para Alejandro**
- El 85% del backlog es MVP. ¿Qué es realmente indispensable para salir?
- ¿Qué es un "universo" en el negocio y por qué no hay uno de Compras/Marketplace en el backlog?
- ¿Qué dependencias pendientes de Totalplay siguen sin cerrarse? (hay 18 con dependencia declarada)

**Para Rafa**
- ¿CIAM y BFF son prerrequisito real para Web Commerce, o Shop puede consumir servicios que ya existen?
- ¿Qué criterio usa el equipo para decir que algo es chico, mediano o grande?
- ¿Qué servicios de contratos, crédito y notificaciones existen hoy y con qué SLA?

## 5. Matriz impacto vs. esfuerzo

Eje X: esfuerzo (S · M · L · XL). Eje Y: impacto (bajo · medio · alto). Cada sticky de la sección 3 se coloca en vivo. **Los valores los ponen Alejandro (impacto) y Rafa (esfuerzo); no se rellenan de antemano.**

## 6. Decisiones y siguientes pasos

| Decisión / acuerdo | ID(s) | Responsable | Fecha |
|---|---|---|---|
| | | | |

## 7. Parking lot

Lo que salga y no se resuelva hoy.

## 8. Agenda sugerida (90 min)

| Min | Bloque |
|---:|---|
| 10 | Apertura y contexto (sección 0-2) |
| 40 | Dudas en vivo (sección 3), agrupadas por persona |
| 25 | Matriz impacto vs. esfuerzo (sección 5) |
| 15 | Decisiones y siguientes pasos (sección 6) |

## Anexo — Por escrito (enviar antes de la sesión)

### Duda de negocio

- **ADD-FR-01** — Integrar espacios publicitarios en TV en vivo (Fase 1 (MVP))
- **ATC-FR-01** — Mapear los 27 casos de uso del asistente IA actual (Fase 1 (MVP))
- **ATC-NR-03** — Flujo de cesión de derechos del contrato (Fase 1 (MVP))
- **CON-FR-03** — Alinear la definición de Smart Home con Totalplay (Fase 1 (MVP)) · dep.: Totalplay envia la definición actual para alinear perspectivas en un junio se define si se mantiene en pase 1 o pasa a una posterior
- **CTR-FR-11** — Comunicar pago en efectivo al técnico en la confirmación de la cita (Fase 1 (MVP)) · dep.: PENDIENTE TOTALPLAY COMPARTIR LOS METODOS DE PAGO DISPONIBLES PARA PAGAR EN LA INSTALACIÓN
- **CTR-NR-02** — Comunicación usuario–instalador en el live tracking (Fase 1 (MVP)) · dep.: TOTAL PLAY ENVIA EL PROCESO ACTUAL (confirmar si el usuario detona o no la conversación)
- **CWF-DD-01** — Progreso de perfil y beneficios pendientes de activar en Mi Perfil (Fase 1 (MVP))
- **CWF-NR-06** — Espacio publicitario en la pantalla de conexión exitosa (Fase 1 (MVP))
- **ENT-FR-11** — Mapear escenarios por tipo de usuario (Fase 1 (MVP))
- **ENT-FR-13** — Lista de canales abiertos por tipo de usuario (Fase 1 (MVP)) · dep.: Totalplay envía la lista de canales
- **ENT-NR-01** — Impulsar trivias y dinámicas con el asistente (Fase 1 (MVP)) · dep.: Totalplay envía información de trivias y dinámicas actual
- **ENT-NR-04** — Reglas de entrega de push de perfilado progresivo (Fase 1 (MVP))
- **FIN-FR-03** — Campos completos en el onboarding de préstamo (Fase 1 (MVP))
- **FIN-NR-01** — Reportar movimientos no reconocidos desde el historial (Fase 1 (MVP))
- **FIN-NR-06** — Selección de todos los documentos con un solo clic (Fase 1 (MVP)) · dep.: Totalplay confirma que legalmente no hay impacto
- **INV-FR-03** — Definir el canal de envío de la invitación (Fase 1 (MVP))
- **MPL-FR-05** — Venta de adicionales o dispositivos desde Mi Plan (Fase 1 (MVP))
- **MPL-NR-04** — Compartir lista de contactos (coordinar con Geografía) (Fase 1 (MVP)) · dep.: Contactar al equipo de Geografía para definir el alcance, las reglas y la experiencia correspondiente
- **PRF-FR-01** — Evaluar el proceso actual de preguntas de Addressable (Fase 1 (MVP))

### Duda técnica

- **ATC-NR-01** — Solicitudes de visita técnica, cambio de domicilio y reubicación de equipo (Fase 1 (MVP)) · dep.: Documentación del flujo actual
- **ATC-NR-02** — Mostrar nombre y placas del técnico en el tracking (Fase 1 (MVP))
- **CON-NR-01** — Integrar el mapa de ubicación del técnico en el live tracking (Fase 1 (MVP)) · dep.: Totalplay comparte el flujo y diseño de la APP actual
- **CON-NR-02** — Confirmación de domicilio vía asistente durante la instalación (Fase 1 (MVP)) · dep.: Totalplay comparte el flujo y diseño de la APP actual
- **CTR-FR-06** — Reglas de precios: pronto pago, promoción y regular (Fase 1 (MVP))
- **CTR-FR-12** — Estatus de instalación fijo en el Home (Fase 1 (MVP))
- **CTR-FR-13** — Selección de fecha de instalación por día y franja sugeridos (Fase 1 (MVP))
- **CWF-NR-03** — Validación de identidad por OTP y Karalundi en la activación (Fase 1 (MVP))
- **CWF-NR-04** — Acción rápida para obtener el BSSID para soporte (Fase 1 (MVP))
- **CWF-NR-05** — Indicar en el mapa dónde moverse para mejor cobertura (Fase 1 (MVP))
- **CWF-NR-07** — Indicador de calidad de conexión en el mapa (Fase 1 (MVP))
- **ENT-FR-02** — Resultados relacionados cuando no hay coincidencia exacta (Fase 1 (MVP))
- **ENT-FR-06** — Oferta de apps de streaming no contratadas donde está el contenido (Fase 1 (MVP))
- **ENT-FR-08** — Estados de reproducción: retomar, desde el inicio y Anytime (Fase 1 (MVP))
- **ENT-NR-03** — Búsqueda integral en TV en vivo, On Demand y apps (Fase 1 (MVP))
- **ENT-NR-06** — Journey de reproducción en apps de streaming externas (Fase 1 (MVP))
- **FIN-FR-06** — Carga de INE en la solicitud de préstamo (Fase 1 (MVP))
- **FIN-FR-08** — Pago de préstamo por un monto mayor al de corte (Fase 1 (MVP))
- **FIN-NR-03** — Identificación del Beneficiario Controlador (Fase 1 (MVP))
- **FIN-NR-04** — Flujo de vigencia de documentos y mensajes de error (Fase 1 (MVP)) · dep.: Totalplay envía la validación de los campos en el formulario
- **FIN-NR-05** — Mostrar el monto de crédito disponible "hasta X" (Fase 1 (MVP))
- **MPL-FR-01** — Baja de plan configurable, sin botón por ahora (Fase 1 (MVP))
- **MPL-NR-01** — Contratación de streaming en la app externa del proveedor (Fase 1 (MVP))
- **USR-NR-03** — Validación de cobertura al cambiar de domicilio (Fase 1 (MVP))
- **USR-NR-05** — Selección y validación de dispositivo principal (Fase 1 (MVP))
