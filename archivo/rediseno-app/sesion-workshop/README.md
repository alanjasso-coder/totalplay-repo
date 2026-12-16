# Sesión de revisión del backlog de workshops — memoria de trabajo

Documento de trabajo para retomar rápido esta tarea (alanjasso + Claude). No es documentación de
producto: `docs/` sigue siendo la fuente de verdad del proyecto. Creado el 2026-09-29.

## 1. La tarea

Texto literal asignado:

> Requerimientos del workshop: revisar con el equipo de Alejandro Serrano los requerimientos del
> flujo, resolver dudas, documentar en Notion insights y posibles soluciones, evaluación de impacto
> y estimación de esfuerzo.
> **Entregable:** documentación de requerimientos con soluciones, evaluación de impacto y
> estimación de esfuerzo.

Cómo se decidió trabajarla: sesión de conversación con dos personas (negocio y técnica), apoyada en
un tablero FigJam, y con Notion como registro final.

## 2. Por qué existe cada pieza

| Pieza | Para qué sirve |
|---|---|
| **Backlog en Notion** | Lista de cambios que el negocio de Totalplay pidió sobre los diseños de la nueva app, recogidos en los workshops de abril 2026. Cada fila está clasificada y tiene fase. Sirve de base para decidir alcance (MVP vs roadmap). Las columnas "Comentarios análisis" y "Esfuerzo" están **vacías**: convertirlas en análisis es el objetivo de la tarea. |
| **FigJam** | Espacio de trabajo de la conversación: convierte la tabla en algo que se agrupa, se cuestiona y se decide en vivo. **No reemplaza al Notion**; lo acordado vuelve a Notion. |
| **Sesión con Alejandro y Rafa** | Salir con: (1) dudas resueltas sobre qué significa cada requerimiento, (2) viabilidad técnica y dependencias, (3) insumos para estimar esfuerzo e impacto, (4) decisiones de alcance o una lista clara de lo abierto y quién lo cierra. |

## 3. Personas (con lo que NO sé)

- **Alejandro:** según alanjasso (2026-09-30), es el **director de producto/marketplace** (perfil de
  negocio que decide alcance, prioridad y reglas). La tarea lo nombra "Alejandro **Serrano**"; ese
  apellido **no aparece en ningún documento del repo**. En el PDF de Acuerdos del workshop de
  Conectividad aparece otro Alejandro, **Alejandro Pérez Nájera ("Alex")**, que valida flujos del
  residencial y está a cargo de los desarrollos de la app: **probablemente es otra persona**, no
  confundirlos.
- **Rafa:** perfil **técnico** según alanjasso. En los correos aparece un Rafael Rocha Castellanos
  en copia, sin confirmar que sea él.
- Reparto acordado: Alejandro confirma significado y prioridad (negocio/producto). Rafa dice
  viabilidad, dependencias y criterio de esfuerzo.

## 4. Fuentes

- `fuentes/documentacion-contextual/Backlog Retroalimentación TP APP – Workshops Negoc b804aaed271c821fa50a81e08f059d16.csv`
  — export del Notion (mismo ID que el enlace `b804aaed…`). **135 filas.**
- `fuentes/documentacion-contextual/Documentos Workshhops Negocio/` — 15 PDFs: 14 de retroalimentación
  consolidada y 1 de Acuerdos de Conectividad (14/04/2026). El CSV coincide con ellos y añade 4
  filas: `INV-FR-06`, `INV-FR-07`, `INV-NR-01`, `USR-NR-06`.
- Contexto: `docs/prd.md`, `docs/architecture.md`, `docs/user-flows.md`, `docs/business.md`.

## 5. Qué contiene el backlog (cifras verificadas sobre el CSV)

- **Prioridad:** Fase 1 (MVP) 115 (85%), Fase 2 9, Fase 3 5, sin prioridad 6.
- **Clasificación:** 81 ajustes a flujos aprobados (FR), 44 requerimientos nuevos (NR), 10 deltas (DD).
- **Dependencias:** solo 18 de 135 filas tienen dependencia declarada; ninguna apunta a CIAM, BFF ni
  a servicios de crédito o contratos.
- **Universo:** la columna mezcla hubs (Conectividad, Entretenimiento, Finanzas) con temas
  (Usuario, Notificaciones, Addressable). **No hay universo de Compras/Marketplace ni ítem de Web
  Commerce.**
- "Universo" en el negocio = cada uno de los 4 hubs de la app (conectividad, entretenimiento,
  compras, finanzas), con su color (PDF de Acuerdos). Aparece también como componente
  `card grid universo` y variante `universo` del `button` en `docs/design-system.md`.

## 6. Método de clasificación (mi propuesta, a validar)

Embudo para no discutir los 135 uno por uno. Resultado en
[`clasificacion-135.csv`](./clasificacion-135.csv) (mismo formato que el Notion + columnas Tema,
Caja, Sesión, Flags, Pregunta, Para quién; "Comentarios análisis" y "Esfuerzo" siguen vacías a
propósito).

| Destino | Ítems | Qué se hace |
|---|---:|---|
| Solo confirmar | 56 | Ajustes claros de copy y UI |
| **En vivo** | 25 | Se discuten en la sesión |
| Por escrito | 44 | Dudas que no bloquean; se responden antes |
| Fuera de sesión | 10 | Fase 2 o 3 sin conflicto |

**"En vivo" =** impacta a Web Commerce (16), no tiene prioridad (6) o está duplicado (3).
Cajas: *Claro*, *Duda de negocio*, *Duda técnica*, *Otra fase*.

> Las cajas "duda de negocio / técnica / claro" son **criterio mío, no un dato del backlog**. Hay
> que revisarlas. La matriz de impacto y esfuerzo se deja vacía: la rellenan Alejandro (impacto) y
> Rafa (esfuerzo) en la sesión.

Contenido listo para pasar a FigJam: [`tablero-figjam.md`](./tablero-figjam.md).

## 7. Hallazgos que importan

1. **Conflicto de autenticación.** El negocio pide registro y contratación **solo con OTP**
   (`USR-FR-05`, `CTR-FR-08`; Face ID solo al vincular contrato con préstamo). Web Commerce tiene
   **Passkeys/FIDO2 como principal y no depender solo de OTP** (`docs/architecture.md`,
   `CLAUDE.md`). El PDF del flujo de login usa contraseña + OTP. Es la pregunta más importante.
2. **Adeudo Telco vencido.** `FIN-NR-07`: "no es posible pagar algo más si hay un estado de cuenta
   Telco pendiente". Es la respuesta probable a la duda abierta de M-06, **pero no está confirmado
   para Shop**.
3. **Reembolsos.** `FIN-FR-02` los confirma para Marketplace en la app; no aclara si entran al MVP
   de Shop (M-10).
4. **Duplicados:** `MPL-NR-05` con `MPL-NR-06` (baja de plan) e `INV-NR-01` con `MPL-NR-03`
   ("Recomienda y gana").
5. **Seis filas sin prioridad:** `FIN-NR-08`, `INV-FR-06`, `INV-FR-07`, `INV-NR-01`, `USR-FR-09`,
   `USR-FR-12`.
6. **85% en MVP** es poco creíble para una sola entrega.
7. Posible contradicción interna: `USR-FR-12` (datos personales no editables) frente a `USR-FR-15`
   (reglas de edición según tipo de usuario).
8. Items que tocan Web Commerce (16): `FIN-FR-02`, `FIN-NR-07`, `FIN-FR-05`, `USR-FR-05`,
   `CTR-FR-08`, `USR-NR-01`, `USR-FR-06`, `USR-FR-07`, `USR-FR-08`, `USR-NR-04`, `MPL-FR-04`,
   `TPR-DD-02`, `USR-FR-01`, `CWF-DD-02`, `CTR-DD-01`, `USR-NR-06`.

## 8. Glosario

- **CIAM:** gestión de identidad y acceso de clientes (registro, login, sesiones, consentimiento).
  **No existe hoy en Totalplay**; se barajan Salesforce Identity, Auth0/Okta y AWS Cognito.
- **BFF (Backend for Frontend):** capa entre el front y los servicios de backend. **Tampoco existe
  hoy**; el assessment técnico lo marca como el punto más frágil.
- **FR / NR / DD:** ajuste a flujo aprobado / requerimiento nuevo / delta que cambia una regla.
- Pregunta técnica clave para Rafa: ¿CIAM y BFF son prerrequisito real para Web Commerce, o Shop
  puede consumir servicios que ya existen?

## 9. Estado a 2026-09-29

- **Hecho:** clasificación de los 135 y contenido del tablero (`clasificacion-135.csv`,
  `tablero-figjam.md`). Sin commit.
- **FigJam, en construcción por alanjasso (revisado 2026-09-30 vía API REST de solo lectura, el MCP
  seguía con límite).** Tablero `MuKqqDqaGZ2MtsIjwustzf`, sección "NOTION backlog" (`5013:743`).
  El alcance pasó de 135 a **24 ítems** (Fase 1 de Usuario, Invitar usuarios y Perfilamiento).
  alanjasso editó mis 3 tarjetas (`5024:771/774/777`) al nuevo alcance y armó su propia estructura
  debajo: una columna por universo, cada ítem como sticky corto (título del Notion) unido por conector
  a un sticky con la descripción original, etiquetas de aplicabilidad (`Si App`, `Si App/Web`,
  `No Web/app`, `1/2 app`, `???`, `Considerado en Flujo deseable`) y encabezados "Técnicamente
  viable?" y "Redituable" aún sin rellenar. Mi plan de stickies por color, preguntas, matriz y agenda
  **no se bajó al tablero**: quedó superado por esa estructura. Observaciones pendientes: falta el
  sticky de `USR-FR-07` (Vincular varios contratos a la vez), `USR-NR-03` (cobertura al cambiar de
  domicilio) está duplicado, y el significado exacto de "No Web/app" está por confirmar.
- **Notion: sin escribir.** El conector de Notion no está autorizado en esta sesión; el análisis
  final tendrá que pasarse a mano o autorizando el conector (con la cuenta de Claude
  alanjeremy0@gmail.com).
- **Sin hacer:** llenar "Comentarios análisis" y "Esfuerzo" (necesita a Alejandro y Rafa; falta
  unidad de estimación: T-shirt, story points o días, y equipo de referencia).
- **Sin confirmar:** identidad de Alejandro y de Rafa (sección 3).

## 10. Trampas de herramientas (para no repetirlas)

- El MCP de Figma está conectado como **alanjeremy0@gmail.com** (asiento Full en 2 equipos, View en
  2, guest en TP Go), no como alanjasso@multiplica.com. Si se necesita la cuenta de Multiplica,
  reconectar el conector en claude.ai con la cuenta de Claude alanjeremy0 y elegir la de Multiplica
  en el login de Figma; si el navegador tiene sesión de Claude con Multiplica sale "Discrepancia de
  cuenta".
- `FIGMA_TOKEN` (`.env.local`) es de solo lectura y sirve para consultar archivos por API REST, no
  para escribir.
- Límite de llamadas del MCP de Figma en plan Starter: agrupar el trabajo en pocas llamadas.
- Los PDFs se leen con `pdftotext -layout` (macOS no trae `timeout`). Las imágenes de los PDFs de
  flujos no salen en texto.

## 11. Archivos de esta carpeta

| Archivo | Qué es |
|---|---|
| `README.md` | Esta memoria de trabajo |
| `clasificacion-135.csv` | Los 135 ítems con tema, caja, destino, flags y preguntas |
| `tablero-figjam.md` | Contenido del tablero por secciones, agenda y anexo "por escrito" (pensado para 135 ítems; superado por el alcance de 24) |
| `preguntas-rafa.md` | Preguntas de viabilidad técnica para web, por ítem de los 24 y por diagrama de Marketplace |
