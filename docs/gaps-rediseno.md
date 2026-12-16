# Gaps del rediseño de la app

<!-- Registro vivo de lagunas y gaps detectados entre el diseño entregado (Figma de Hibrids), la
     lógica de negocio y la viabilidad técnica. No es un backlog de trabajo: cada fila es algo que
     hay que cerrar ANTES de que desarrollo implemente. Actualizar cuando se resuelva uno (no
     borrar: pasarlo a "Resueltos" con la decisión y quién la tomó). -->

**Creado:** 2026-10-05. **Actualizado:** 2026-10-12 (T-14 y N-29 nuevos; N-12, N-13, N-15 y D-02 al
día con la revisión semanal del 9 oct y la planning del 12 oct. El 9 oct: N-12 y D-06 al día con la sesión del 8 oct;
el 7 oct se añadieron los gaps surgidos de las transcripciones de sesiones y del cruce entre el
diagrama de la app y el diagrama web de producto). **Estado:** primer barrido, a partir de lo ya documentado en este
repo y de las transcripciones de `fuentes/transcripciones/` (28 sep – 7 oct). No se ha auditado
el Figma del design system todavía.

**Para qué sirve:** el rediseño se va a implementar sin roadmap y con el rol de producto recién
llegando. Este documento junta lo que falta definir para que lo diseñado tenga sentido de negocio
y sea viable en tecnología. Lo detectado aquí viene de los documentos del repo y de transcripciones
automáticas (con errores de transcripción), no de una validación con negocio o técnica. Los
gaps con fuente "transcripción" reflejan lo que se dijo en la sesión, no una decisión.

**Quién cierra cada tipo:** negocio/producto (Alejandro) confirma significado, prioridad y reglas.
Técnica (Rafa) dice viabilidad, dependencias y esfuerzo. Diseño (el equipo) corrige el Figma.

---

## A. Gaps técnicos (viabilidad)

| ID | Gap | Fuente | Quién cierra | Estado |
|----|-----|--------|--------------|--------|
| T-01 | No existe **BFF**: la lógica se iría al front, con acoplamiento y poca escalabilidad. | `architecture.md` (assessment técnico) | Técnica | Abierto |
| T-02 | No existe **CIAM** (identidad de cliente): "en definición para desarrollo interno", sin proveedor. Condiciona login, vinculación de contratos y sesiones. | `architecture.md` | Técnica | Abierto |
| T-03 | No existe **CDP**; el Data Lake es parcial y en batch "a día vencido". Condiciona la personalización y el perfilamiento. | `architecture.md` | Técnica | Abierto |
| T-04 | No se sabe si hay servicios hoy, y con qué disponibilidad, para: contratos por teléfono, crédito (Préstamo Totalplay), push/SMS, correo, cobertura. | `archivo/rediseno-app/sesion-workshop/preguntas-rafa.md` §0 | Técnica | Abierto |
| T-05 | El backlog de 135 items casi no declara dependencias (18 de 135) y ninguna apunta a CIAM, BFF, crédito ni contratos. | `archivo/rediseno-app/sesion-workshop/README.md` §5 | Técnica + diseño | Abierto |
| T-06 | Sincronizar el resultado de la autorización de pago de la app con el checkout sin perderlo ni duplicar el cargo (idempotencia). | `preguntas-rafa.md` §5 | Técnica | Abierto |
| T-07 | Antifraude (3DS, Signifyd) y pasarelas (Mercado Pago, PayPal, Préstamo BAZ) aparecen en el diagrama de Marketplace sin saber si están contratados o integrados. | `preguntas-rafa.md` §5 | Técnica | Abierto |
| T-08 | Stack de la app: Hibrids recomendó Flutter + KMP (Shell + microapps). Con la agencia fuera, **no está decidido** que siga vigente. | `architecture.md` | Técnica | Abierto |
| T-09 | **Identificador del usuario:** el diseño se basa en el teléfono. Para la web podría ser el correo. Falta saber si el cambio es solo web o también app, y si es temporal o definitivo. Cambia el flujo completo de registro. | Transcripción 28 sep | Técnica (Rafa) | Abierto |
| T-10 | **Vinculación errónea de contratos:** en la beta web, un registro con correo vinculó el contrato de otra persona. Además, un cambio de correo hecho en la app no se reflejó en otro sistema interno. Se desconoce la causa. | Transcripción 2 oct | Técnica | Abierto |
| T-11 | **Usuario ya registrado:** la beta web dejó correr el flujo de registro en lugar de enviar a inicio de sesión. Falta definir cómo se detecta un usuario existente (por teléfono o correo) y cuándo. | Transcripción 2 oct | Técnica + diseño | Abierto |
| T-12 | **Teléfono distinto al registrado:** ¿cómo vincula su contrato quien cambió de teléfono, si el teléfono es la clave? | Transcripción 28 sep | Técnica + negocio | Abierto |
| T-13 | **La web ya tiene backend y un diseño propio** (beta prevista para el 6 oct). Riesgo de que el flujo diseñado por el equipo choque con lo ya construido. | Transcripción 2 oct | Líder + equipo web | Abierto |
| T-14 | **Analítica incompleta:** según el área de datos (Diego), no todo está etiquetado, así que habrá huecos en el comportamiento del usuario. Limita los KPI actuales por tipo de usuario que pidió el líder (por ejemplo, el % de clientes con Club WiFi) y los hallazgos de catálogo. | Transcripción 12 oct | Técnica (datos) | Abierto |

## B. Gaps de negocio y producto (lógica)

| ID | Gap | Fuente | Quién cierra | Estado |
|----|-----|--------|--------------|--------|
| N-01 | **Autenticación:** el negocio pide registro solo con OTP (`USR-FR-05`, `CTR-FR-08`) y el diagrama de Marketplace usa teléfono + OTP + contraseña. La estrategia del ecosistema y Seguridad de Información piden Passkeys y no depender solo de OTP. | `archivo/rediseno-app/sesion-workshop/README.md` §7; `project_web-desired-flow-diagrams`; transcripción 2 oct (la beta web usa teléfono + OTP + contraseña) | Negocio + Seguridad | Abierto — el más importante |
| N-02 | ¿Un **adeudo Telco vencido** bloquea o reduce el pago con Préstamo? `FIN-NR-07` lo sugiere; no está confirmado. | `prd.md` M-06; backlog | Negocio | Abierto |
| N-03 | ¿Los **reembolsos/devoluciones** de Marketplace entran en la primera entrega? `FIN-FR-02` los confirma en la app, sin flujo definido. | `prd.md` M-10 | Negocio | Abierto |
| N-04 | Autorización de pago: el diagrama usa $2,500 como corte (reconocimiento facial en app vs OTP) y aplica a todos los métodos; el PRD lo limitaba a Préstamo. ¿Exige geolocalización? | `prd.md` M-07; diagrama | Negocio + Técnica | Abierto |
| N-05 | **Multicaptura multi-seller** no aparece en el diagrama de Marketplace. ¿Cómo se cobra un carrito con varios sellers? | `preguntas-rafa.md` §5 | Negocio + Técnica | Abierto |
| N-06 | **"Multistore"** (tiendas express y delivery, radio de 4 km) no está definido en ningún documento. | `project_web-desired-flow-diagrams` | Negocio | Abierto |
| N-07 | ¿"Marketplace" en las reglas de T-Premia (pago con gemas, Fase 2) incluye la tienda web? | `prd.md` C-02 | Negocio | Abierto |
| N-08 | ¿El catálogo incluye productos propios de Totalplay (ej. WiFi Pass) o solo de sellers? | `prd.md` | Negocio | Abierto |
| N-09 | **85% del backlog está en "Fase 1 (MVP)"** (115 de 135): poco creíble para una sola entrega. 6 filas sin prioridad. | `archivo/rediseno-app/sesion-workshop/README.md` §7 | Negocio | Abierto |
| N-10 | Duplicados (`MPL-NR-05`/`MPL-NR-06`, `INV-NR-01`/`MPL-NR-03`) y posible contradicción `USR-FR-12` vs `USR-FR-15`. | `archivo/rediseno-app/sesion-workshop/README.md` §7 | Negocio | Abierto |
| N-11 | El backlog **no tiene universo de Compras/Marketplace**, aunque es uno de los 4 hubs de la app. | `archivo/rediseno-app/sesion-workshop/README.md` §5 | Negocio + diseño | Abierto |
| N-12 | No hay roadmap formal y la priorización es provisional. El product owner (Jovani Ruiz) se incorporó el 7 oct; el 8 oct el líder dijo que él documenta y valida el flujo de perfilamiento como épica con historias de usuario. El 12 oct, que Jovani prioriza los requerimientos y los negocia con las áreas, revisa la matriz de accesos y trabaja con el líder posibles MVP de toda la app (el primer alcance a entregar a sistemas) con una ruta de roadmap para cada uno, para presentarlos a Alejandro y Anabel. | Sesión del 2026-10-05; transcripciones 7, 8 y 12 oct | Líder del equipo | Abierto |
| N-13 | **Nombre y narrativa de las dos cuentas.** La cuenta Totalplay (ligada al titular y a Mi Totalplay) y la cuenta digital (identidad individual, sea o no cliente) se confunden en el onboarding. Los nombres finales y a dónde transita el usuario no están definidos. Opciones mencionadas: renombrar la del titular como "cuenta de cliente"; "pasaporte Totalplay". El nombre "ID Totalplay" viene de un borrador y no aparece en las sesiones. El 12 oct el líder pidió que el flujo de registro ya venga con la narrativa nueva, sin dejarla para el final, trabajada con Jovani. | Transcripciones 28 sep, 7 y 12 oct | Líder (Iván) + negocio | Abierto |
| N-14 | **Trigger del perfilamiento:** el flujo de perfilamiento es hoy una página aparte en Figma y no se sabe en qué momento del registro se activa. | Transcripción 28 sep | Diseño + negocio | Abierto |
| N-15 | **No hay una fuente canónica de tipos de usuario.** Conviven la tipología de cinco tipos, las columnas de la matriz (sin el cliente con contrato sin Club WiFi, con 2 y 3 servicios), un borrador de tres dimensiones y la "matriz de perfiles" que menciona el líder. Conflictos: Club WiFi como dimensión, el niño como tipo o como ajuste, el nombre del tipo registrado sin contrato. El 9 oct el líder dijo que la matriz de accesos de Hibrids tiene partes que rompen la lógica del usuario y trató Club WiFi como un tramo del funnel; desde el 12 oct la revisan Jovani y el líder. | Matriz de accesos; borrador; transcripciones 6, 9 y 12 oct | Negocio + líder | Abierto |
| N-16 | **Momento del registro para comprar, inconsistente en la matriz:** Supermercado, Restaurante y Carrito dicen "registro para compra"; Tienda permite comprar al explorador sin esa nota. En la beta web el registro se pide al continuar al checkout. | Matriz de accesos; transcripción 2 oct | Negocio | Abierto |
| N-17 | **Límite de gasto del invitado:** el borrador dice que no hay límite porque el titular autoriza cada compra; el backlog pide un límite de monto (`INV-FR-06`, sin prioridad). | Borrador de tipos de usuario; backlog | Negocio | Abierto |
| N-18 | **Copy por tipo de usuario:** el líder prefiere un mismo flujo para todos, con copy claro, y no una pantalla por tipo. Falta definir qué textos cambian y cuáles no. | Transcripción 28 sep | Diseño + negocio | Abierto |
| N-19 | **Historias de usuario de Hibrids:** podrían rehacerse porque estaban incompletas. No hay base validada de requerimientos. | Transcripción 6 oct | Producto | Abierto |
| N-20 | **Sin responsable de catálogo y taxonomía:** tres personas llevan el catálogo por áreas, sin reglas ni dueño. Impacta navegación, búsqueda, filtros, IA y SEO de las tiendas. | Transcripción 6 oct | Negocio (Cristina) | Abierto |
| N-21 | **Ubicación y dirección:** la app pide ubicación en el onboarding y no captura dirección en el registro; la web (Visio v3.0) captura la dirección antes de navegar, y en la v1.0 la captura en el login. ¿Cuándo se pide? | Cruce app/web (FigJam, 7 oct) | Negocio + diseño | Abierto |
| N-22 | **Orden de los pasos del registro y del login:** la app va código → datos → legales → contraseña opcional; la web v3.0, código → datos → contraseña; la web v1.0, contraseña → datos → código. En el login, la v1.0 pide contraseña y luego código; la v3.0, al revés. Falta fijar uno. | Cruce app/web (FigJam, 7 oct) | Negocio + Seguridad | Abierto |
| N-23 | **Dónde se activa el Préstamo Totalplay:** en la app se valida en el registro (selfie si el contrato lo tiene activo); en la web se elige al pagar y, si no está activo, se manda a un onboarding en la app (QR, push u otro método). | Cruce app/web (FigJam, 7 oct) | Negocio + Técnica | Abierto |
| N-24 | **Cuándo se pide reconocimiento facial:** al vincular contrato (web v3.0), con préstamo en el registro (app) y en compras mayores a $2,500 (web). No hay una regla única. Relacionado con N-04. | Cruce app/web (FigJam, 7 oct) | Negocio + Técnica | Abierto |
| N-25 | **Perfilamiento, invitados y Kids Link no existen en el diagrama web.** ¿La web los contempla o son solo de la app? | Cruce app/web (FigJam, 7 oct) | Negocio + producto | Abierto |
| N-26 | **Contrato Telco en la web:** el diagrama v3.0 lo incluye con una duda ("¿podemos quitar la sección de contrato TELCO?") y la v1.0 no lo tiene; la app lo mantiene en el registro y deja omitirlo. | Cruce app/web (FigJam, 7 oct) | Negocio | Abierto |
| N-27 | **Recuperación de contraseña:** existe en la app (enlace al correo) y falta en la web (marcado en el Visio). Debe definirse sin depender solo de OTP (requisito S-03 del PRD). | Cruce app/web (FigJam, 7 oct) | Seguridad + diseño | Abierto |
| N-28 | **Correo de confirmación o bienvenida:** abierto en ambos diagramas (la app tiene una nota sobre el sistema de mailings; la web, la duda de si se envía correo al crear la cuenta). | Cruce app/web (FigJam, 7 oct) | Negocio + Técnica | Abierto |
| N-29 | **Varios contratos por usuario:** cualquier usuario, también el que ya completó todo el funnel, puede contratar otro servicio; hay usuarios con tres a cinco contratos. El líder dijo que cada contrato nuevo empieza la captura desde cero, sin reutilizar los datos del existente. Falta confirmarlo con negocio y definir cómo se ven varios contratos en la cuenta digital. | Transcripción 9 oct | Negocio | Abierto |

## C. Gaps del diseño (Figma y design system)

| ID | Gap | Fuente | Quién cierra | Estado |
|----|-----|--------|--------------|--------|
| D-01 | Se reporta que los componentes del design system están mal construidos: valores sueltos (sin tokens) y problemas de nombres y estructura. **No auditado con números.** | Sesión del 2026-10-02 | Diseño | Por auditar |
| D-02 | No está definido dónde vive la versión corregida (editar el original, copia propia o librería nueva). El 9 oct el líder pidió una carpeta nueva, separada, para los flujos homologados al DS nuevo. El 12 oct Beto preguntó quién aprueba los cambios a las librerías (él o el líder); sin respuesta todavía. | Sesiones del 2 oct, 9 oct y 12 oct | Diseño + líder | Abierto |
| D-03 | Sin type-ramp semántico (H1, body, caption): solo existe la escala cruda de valores. | `design-system.md` | Diseño | Abierto |
| D-04 | Sin mapeo de color por servicio (Asistente, Conexiones, Pagos, Entretenimiento, Shop). | `design-system.md` | Diseño | Abierto |
| D-05 | No existe componente de drawer/bottom sheet en `tp-design-system`. | `archivo/rediseno-app/flujos-figma/prompt-agente-figma-login-drawer.md` | Diseño | Abierto |
| D-06 | No hay documentación de perfiles de usuario y de cómo se pasa de uno a otro, para el perfil "registrado". Fuente: matriz de accesos. Seguimiento en [perfilamiento-progresivo.md](./perfilamiento-progresivo.md). | Sesión del 2026-10-05 | Alan | En curso |
| D-07 | Variables de Figma (`file_variables:read`) sin acceso por API; probablemente requiere plan Enterprise, no confirmado. | `architecture.md` | Diseño | Abierto |
| D-08 | **Flujo partido en cachitos:** login, registro, vinculación, perfilamiento, invitaciones y Kids Link viven en páginas separadas de Figma. Falta una página única con todo el flujo conectado. | Transcripción 28 sep | Alan | En curso |
| D-09 | **Validación de identidad (reconocimiento facial):** el líder no sabe en qué parte del Figma está ni en qué momento ocurre. Se usa al vincular contrato y para el préstamo. | Transcripciones 28 sep y 2 oct | Diseño + líder | Abierto |
| D-10 | Los subprocesos (login, ubicación, cupones) se abrirán como panel lateral o sheet, con una X para cerrar y botones abajo. Coincide con la ausencia de un componente drawer (D-05). | Transcripción 28 sep | Diseño | Abierto |

---

## Resueltos

| ID | Decisión | Quién | Fecha |
|----|----------|-------|-------|
| — | Ninguno todavía | — | — |
