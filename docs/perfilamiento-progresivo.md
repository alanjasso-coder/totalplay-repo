# Perfilamiento progresivo

<!-- Seguimiento de la tarea de principio a fin: empieza en entender los perfiles y cómo se conectan,
     y termina en el prototipo navegable validado. Al cerrar una fase: marcar sus casillas, cambiar
     su estado en la tabla de fases y añadir una línea a la bitácora. Una decisión resuelta no se
     borra: pasa a "Decisiones resueltas" con quién la tomó y cuándo. Los gaps nuevos se registran
     también en gaps-rediseno.md. -->

**Responsable:** Alan (product design).
**Lo revisan:** Iván López (lead designer), Jovani Ruiz (product owner: revisa la matriz de accesos,
define los usuarios clave del PRD, documenta el flujo y prioriza los requerimientos), Beto Montoya (DS
manager) y el resto del equipo de diseño.
**Creado:** 2026-10-09. **Actualizado:** 2026-10-12.
**Estado:** en curso, fase 2 de 7. La matriz de perfiles × momentos está armada; se revisa con Iván y
Jovani el martes 13 de octubre a la 1 pm.
**Entregable final:** prototipo navegable del perfilamiento progresivo.
**Fecha objetivo:** presentarlo a Producto a finales de la semana del 12 de octubre. Iván pidió que el
viernes 16 esté alineado con las foundations de Beto. El miércoles 14 Alan revisa con Iván si se llega
y qué escenarios entran.

---

## En una frase

Diseñar cómo una persona sin ninguna relación con Totalplay llega a tener su perfil completo, entre
por donde entre y sea el tipo de usuario que sea, pidiéndole cada dato solo cuando lo necesita. Y
probarlo en un prototipo.

## Contexto

- **Cambio de paradigma:** Totalplay pasa de una cuenta ligada al contrato (la del titular, con
  acceso a Mi Totalplay) a una cuenta digital por persona, sea o no cliente. Los nombres finales de
  las dos cuentas no están definidos (gap N-13).
- **Ecosistema abierto:** por primera vez cualquiera puede registrarse, no solo los clientes. Eso
  permite captar gente nueva con campañas como Buen Fin o Hot Sale. Iván lo señaló como lo más
  importante de esta etapa.
- **Todos pasan por el flujo:** hoy nadie tiene la cuenta digital nueva, así que los clientes
  actuales también tendrán que pasar por él.
- **No es lineal:** el perfil se completa por capas, y cada entrada pide primero lo que necesita. En
  una compra, la ubicación o la dirección. En un registro desde la app, la identidad.
- **App primero:** la app nueva es el destino. La web que prepara el equipo de sistemas es un punto
  intermedio.

Fuente: sesiones del 28 sep, 7 oct y 8 oct (transcripciones en `fuentes/transcripciones/`).

## Objetivo

Lo que pidió Iván en la sesión del 8 oct, en este orden:

1. **Cerrar el modelo:** tipos de usuario y modelo de perfilamiento, con sus entradas, salidas y
   triggers. Un trigger es un bloqueo que se convierte en un momento de conversión.
2. **Prototiparlo**, para comprobar que funciona y encontrar lo que falte.
3. **Documentarlo:** Jovani lo convierte en una épica con historias de usuario.
4. **Validarlo con negocio**, para cerrar el diseño final y pasar el requerimiento.

**Restricción:** no se diseñan diez flujos distintos. Se resuelve a nivel esquema y, en Figma, se
identifican las pantallas de cada subflujo y cómo se conectan. Se reutilizan las pantallas del
rediseño de Hibrids y se crean las menos posibles.

## Alcance

**Dentro:** la información que cambia o completa el perfil.
- **Quién es:** identidad (celular, código y datos personales).
- **Cómo se vincula:** contrato, rol de invitado o Kids.
- **Qué desbloquea:** dirección para comprar; biometría y datos financieros para el préstamo.
- **Contratación Telco:** solo los datos de la cuenta que hacen falta para contratar una vez elegido
  el producto (titular, domicilio, firma del contrato…). Si no cabe en la semana, pasa a una v1.1.
- **La narrativa de la cuenta nueva:** cómo se llama y cómo se le explica al usuario que crea una
  cuenta propia, distinta de la de su contrato (gap N-13). Iván pidió no dejarla para el final.

**En segundo plano:** las preferencias del perfilamiento (arquetipos e intereses). Personalizan la
experiencia, pero no cambian el perfil.

**Fuera:**
- Todo lo que puede hacer cada perfil: ya está en la matriz de accesos de Hibrids. Se consulta, no
  se rehace. Iván considera que tiene errores; la revisión la llevan Jovani e Iván (12 oct) y Alan la
  aplica en el flujo.
- La selección de producto dentro de la contratación (paquete, megas, extras). Es un módulo
  independiente (Iván, 9 oct).
- T-Premia.
- Web Commerce como producto (en pausa). Del diagrama web del equipo de producto solo se toman las
  reglas de la entrada por compra.

---

## Fases

| # | Fase | Estado | Hecha cuando |
|---|------|--------|--------------|
| 1 | Entender los perfiles y cómo se conectan | Hecha | Hay perfiles definidos, gaps registrados y el objetivo acordado con Iván. |
| 2 | Matriz de perfiles × momentos en que la app pide información | En curso | Cada cruce tiene contenido o "no aplica", e Iván la revisó. |
| 3 | Subflujos y perfil al 100% | Pendiente | Cada perfil tiene definido su perfil completo y los subflujos que lo componen. |
| 4 | Decisiones abiertas | En curso | Cada decisión tiene respuesta o un supuesto marcado para el prototipo. |
| 5 | Insumos del prototipo | Pendiente | Los seis insumos están listos. |
| 6 | Prototipo navegable | Pendiente | Los escenarios elegidos se recorren de punta a punta desde un celular. |
| 7 | Validación y documentación | Pendiente | Producto tiene la épica y negocio dio el visto bueno. |

### Fase 1 · Entender los perfiles y cómo se conectan (hecha)

- [x] Análisis del repositorio, de la matriz de accesos y de la documentación de Hibrids.
- [x] Transcripciones del 28 sep al 8 oct. Gaps registrados en [gaps-rediseno.md](./gaps-rediseno.md)
  (T-09 a T-13, N-13 a N-28, D-08 a D-10).
- [x] Flujo base de la app mapeado en FigJam con sus perfiles, y mapa de perfiles × áreas.
- [x] Diagrama web del equipo de producto (Visio v3.0) mapeado, y cruce de app contra web.
- [x] Investigación «Perfilamiento progresivo y fricción UX». No existe un estándar con ese nombre,
  pero sí guías, normas y evidencia que lo respaldan.
- [x] Borrador de propuesta por etapas, y flujo web ajustado por perfil con su job to be done.
- [x] Slide para Producto y diagrama fiel al Visio para el perfil con contrato.
- [x] Sesión del 8 oct con Iván y Jovani: se presentó el análisis y se fijó el objetivo.
- [x] Relectura del Base-flow (9 oct): roles del invitado, invitado temporal y «explorador con OS».

### Fase 2 · Matriz de perfiles × momentos (en curso)

- [x] Filas definidas (ver «Perfiles»).
- [x] Columnas definidas: los momentos en que la app pide información, más las entradas que todavía
  no tienen pantalla (ver «Momentos en que la app pide información»).
- [x] Armar la matriz en FigJam (9 oct). El invitado se abre en sus roles y se añade, por confirmar,
  el prospecto con contratación en curso. Las columnas van en orden de primer contacto y agrupadas por
  universo. Gris = no aplica; dorado = depende de una decisión abierta.
- [ ] Compartir con Jovani la matriz, el FigJam y el borrador de tipos de usuario de Iván.
- [ ] Revisarla con Iván y Jovani: martes 13 oct, 1 pm.

### Fase 3 · Subflujos y perfil al 100%

- [ ] Catálogo de subflujos, con el dato que captura cada uno.
- [ ] Definir el perfil al 100% de cada perfil: la suma de los subflujos que le aplican.
- [ ] Dibujar cómo se conectan los subflujos.

### Fase 4 · Decisiones abiertas

- [ ] Resolver o fijar un supuesto para cada fila de «Decisiones abiertas».
- [ ] Narrativa de la cuenta nueva, con Jovani, antes de construir el prototipo (gap N-13).
- [ ] Marcar con Iván qué pantallas de la contratación quedan fuera por ser selección de producto.
- [ ] Sesión con Rafa para lo técnico (identificador, match del contrato y biometría).

### Fase 5 · Insumos del prototipo

- [ ] **Escenarios:** 3 o 4 recorridos elegidos de la matriz. Tienen que probar varios puntos de
  entrada (home, onboarding, banner de Club WiFi, contratación, producto) y si distintos perfiles
  cambian el mismo flujo. Se priorizan los de Marketplace; se acuerdan con Iván el miércoles 14.
- [ ] **Mapa de subflujos a pantallas:** cada paso con su pantalla del Figma de Hibrids, y las
  pantallas que faltan marcadas.
- [ ] **Reglas por paso:** qué dato se pide, si es obligatorio u opcional, qué lo dispara, qué
  validación lleva y qué pasa si falla.
- [ ] **Supuestos** para las decisiones que sigan abiertas, marcados como tales.
- [ ] **Datos de prueba:** usuarios y contratos ficticios (cliente con uno o varios contratos, sin
  contrato, invitado y menor de edad).
- [ ] **Herramienta y formato:** Figma o código con IA, y cómo se abre desde el celular. Iván deja
  elegir a Alan; una secuencia de pantallas en Figma es válida (9 oct).
- [ ] **Componentes homologados:** Alan pasa a Beto el flujo base para que priorice y homologue sus
  componentes (sesión el miércoles 14). El prototipo va sobre las foundations de Beto, en una carpeta
  nueva separada de lo existente.

### Fase 6 · Prototipo navegable

- [ ] Construir los escenarios con interacción real (por ejemplo, capturar el número y recibir el
  código).
- [ ] Probarlo en un celular.

### Fase 7 · Validación y documentación

- [ ] Revisión con Iván.
- [ ] Presentación a Producto. Jovani documenta la épica y las historias de usuario con su
  plantilla; como referencia de formato, las historias aprobadas en el Jira de sistemas (vía Adrián
  Pulgarín).
- [ ] Validación con negocio, para cerrar el diseño final y pasar el requerimiento.
- [ ] Definir los puntos críticos para pruebas A/B, como pidió Iván. Por ejemplo, pedir el registro
  al agregar al carrito o al pagar.

---

## Modelo (resumen vivo)

### Perfiles

Son las filas de la matriz. Los nombres siguen los del Base-flow.

| Perfil | Quién es | Fuente |
|--------|----------|--------|
| **Explorador** | Entra sin cuenta ni sesión. Sus datos (ubicación, código postal, carrito) viven en la sesión del dispositivo o del navegador hasta que se registra. | Base-flow; sesión 8 oct |
| **Explorador registrado** | Tiene cuenta digital, pero no es cliente o no ha vinculado su contrato. | Base-flow |
| **Cliente titular** | Su cuenta está vinculada a un contrato del que es titular. Puede invitar, crear Kids Link y activar el préstamo. | Base-flow; sesión 8 oct |
| **Invitado** | Usa el servicio de un titular sin contrato propio. Ve las direcciones del titular y las suyas. Roles base: amigo o familiar, y rol personalizado. Puede ser temporal: 5, 15 o 30 días, o el periodo que elija el titular; al vencer, el acceso se revoca solo. | Base-flow; sesión 8 oct |
| **Menor de edad invitado** | Menor de 18 años con cuenta propia, invitado con rol restringido: contenido controlado, horarios y supervisión parental. | Base-flow; sesión 8 oct |
| **Kids** | Menor de 7 años. No tiene cuenta: el titular habilita su dispositivo con un QR. Es el único perfil sin registro. | Base-flow; sesión 8 oct |

Notas:
- **Préstamo Totalplay no es un perfil.** Es una capacidad del cliente titular elegible, y quizá del
  invitado con permiso (ver «Decisiones abiertas»).
- **Por confirmar:** el Base-flow menciona un «explorador con OS» y un «explorador sin OS» sin
  definir «OS». Si significa orden de servicio, sería un perfil más: un prospecto con la contratación
  en curso.
- **Variantes por contrato** (2 o 3 servicios, Club WiFi): no se sabe si son perfiles o atributos
  del contrato (gap N-15). El 9 oct Iván habló de Club WiFi como un tramo del funnel que un cliente
  puede no haber cruzado, con sus propios triggers de activación.
- **Varios contratos:** cualquier usuario, también el que ya completó todo el funnel, puede contratar
  otro servicio; hay usuarios con tres a cinco contratos. Según Iván, cada contrato nuevo empieza la
  captura desde cero, sin reutilizar los datos del existente (gap N-29, falta negocio).
- **Base para documentar:** el borrador de tipos de usuario de Iván, todavía en proceso. Jovani lo usa
  para definir los usuarios clave del PRD (sesión con Iván, 12 oct).

### Momentos en que la app pide información

Son las columnas de la matriz. Salen del Base-flow, salvo la contratación y las entradas sin pantalla.

- **Permisos del onboarding:** ubicación y notificaciones.
- **Registro:** celular, código, datos personales, legales y contraseña (opcional en el Figma).
- **Bloqueos «Solo para usuarios registrados»:** por ejemplo, editar los accesos directos.
- **Vinculación de contrato:** número y alias, o «Mi contrato no aparece». Se puede vincular después
  desde ajustes.
- **Validación de identidad:** selfie cuando el contrato tiene préstamo. Solo el titular.
- **Club WiFi:** términos y contraseña. Sin contraseña no hay Club WiFi.
- **Compra:** ubicación o código postal, dirección, correo, pago, y RFC o CURP si es internacional
  (reglas del diagrama web).
- **Invitar:** contacto, rol, permisos y vigencia.
- **Kids Link:** perfil infantil y QR.
- **Perfilamiento:** arquetipos, intereses, ocupación y con quién vive (segundo plano).
- **Contratación Telco:** cobertura, datos personales, creación de cuenta y contrato con firma
  digital (Figma `tp-app-sprint-03`). La selección de plan queda fuera.
- **Entradas sin pantalla todavía:** campañas de marketing y paso de la app actual a la nueva.

### Reglas conocidas

| Regla | Fuente |
|-------|--------|
| Sin ubicación se muestran solo las tiendas Multistore (nacionales). Con ubicación o dirección, también las Express y Delivery a 4 km. | Sesión 8 oct |
| Los datos del explorador se guardan en la sesión y pasan a su cuenta al registrarse. | Sesión 8 oct |
| No hay compra sin cuenta. Es regla de negocio. | Sesión 8 oct |
| La persona se vincula con un contrato de tres formas: titular, invitado o Kids. | Sesión 8 oct |
| Solo el titular puede activar el préstamo. | Base-flow |
| No mostrar el Préstamo a quien no sea cliente identificado y elegible (M-06). | `prd.md` |
| No depender solo de OTP para el login (riesgo de fraude señalado por Seguridad). | `CLAUDE.md`, gap N-01 |

---

## Decisiones abiertas

Las marcadas como «nueva» todavía no están registradas en [gaps-rediseno.md](./gaps-rediseno.md).

| Decisión | Quién decide | Gap |
|----------|--------------|-----|
| Dato mínimo por entrada. En la sesión del 8 oct Iván habló de nombre, correo y género para el registro en la app; la propuesta de flujo usa un registro ligero (celular, código y alias) en la compra. | Iván + negocio | Nueva |
| Pedir el registro al agregar al carrito o al pagar. Jovani propuso probarlo con A/B. | Negocio + PO | N-16 |
| Identificador del usuario: teléfono o correo, y si es igual en app y web. | Rafa | T-09 |
| Método de acceso: código, contraseña o passkey. | Seguridad + negocio | N-01 |
| Qué datos compara el match con el contrato y qué campos trae el contrato para precargar. | Rafa | Nueva |
| Qué significa «OS» en el Base-flow. | Beto o Iván | Nueva |
| Si el invitado puede comprar con el préstamo del titular. El Base-flow lo permite como permiso; la regla M-06 lo limita al titular elegible. | Negocio + Seguridad | Nueva |
| Kids y Menor de edad comparten el mismo selector de rol en el Base-flow, pero Iván dijo que son distintos. | Iván + diseño | Nueva |
| Regulación infantil que mencionó Jovani («KitSafe»; nombre sin verificar). | PO + Legal | Nueva |
| Club WiFi y paquetes de 2 o 3 servicios: perfiles o atributos del contrato. | Negocio | N-15 |
| Qué pasa con un invitado temporal cuando vence su acceso. | Producto | Nueva |
| Dónde se activa el préstamo y cuándo se pide reconocimiento facial. | Negocio + Rafa | N-23, N-24 |
| Nombre y narrativa de la cuenta nueva (cuenta digital u otra propuesta). Iván pidió no dejarla para el final. | Iván + Jovani + negocio | N-13 |
| Contrato nuevo de quien ya tiene uno: Iván dijo que empieza desde cero, sin reutilizar datos. | Negocio | N-29 |
| Escenarios que entran al prototipo y fecha de presentación a Producto. Se revisa con Iván el miércoles 14. | Iván + Alan | Nueva |

## Decisiones resueltas

| Decisión | Quién | Fecha |
|----------|-------|-------|
| Las filas de la matriz son los seis perfiles de la tabla «Perfiles». | Alan | 2026-10-09 |
| Las columnas de la matriz son los momentos en que la app pide información; la matriz de accesos de Hibrids se consulta, no se rehace. | Alan | 2026-10-09 |
| Se prioriza la información que cambia o completa el perfil; las preferencias quedan en segundo plano. | Alan | 2026-10-09 |
| La selección de producto queda fuera del flujo de contratación del prototipo; solo entran los datos de la cuenta para contratar. Si no cabe, la contratación pasa a una v1.1. | Iván | 2026-10-09 |
| El prototipo puede ser una secuencia de pantallas en Figma si no se llega a HTML navegable; el nivel lo decide Alan. | Iván | 2026-10-09 |
| El prototipo va sobre las foundations y los componentes homologados de Beto, en una carpeta nueva separada de lo existente. | Iván | 2026-10-09, reiterado el 12 oct |
| La revisión de la matriz de accesos de Hibrids la llevan Jovani e Iván; Alan la aplica en el flujo. | Iván | 2026-10-12 |

---

## Dónde vive el trabajo

**FigJam del equipo** ([tablero](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK)):

| Sección | Nodo |
|---------|------|
| Flujo de la app con perfiles | [2:1714](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=2-1714) |
| Mapa de perfiles × áreas de la app | [6:2119](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=6-2119) |
| Diagrama web del equipo de producto (Visio) | [9:2362](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=9-2362) |
| Cruce de app contra web | [10:2831](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=10-2831) |
| Propuesta de flujo progresivo (borrador) | [12:3082](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=12-3082) |
| Flujo web ajustado: cambios y job to be done | [13:3302](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=13-3302) |
| Flujo ajustado por perfil: explorador, sin contrato, con contrato y préstamo | [14:3460](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=14-3460), [15:3557](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=15-3557), [15:3739](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=15-3739), [15:3941](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=15-3941) |
| Slide para Producto | [33:4007](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=33-4007) |
| Flujo fiel al Visio web: registrado con contrato | [44:4409](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=44-4409) |
| Matriz perfiles × momentos | [1019:15227](https://www.figma.com/board/xdXZPedLkF2EelrSyUwPVK?node-id=1019-15227) |

**Figma del rediseño:** página
[Base-flow](https://www.figma.com/design/5OjCjUutYclXyc7PZ5DZKn/tp-web-sprint-04?node-id=73-6921)
de `tp-web-sprint-04`, con el flujo consolidado de la app.

**En el repositorio:**
- [gaps-rediseno.md](./gaps-rediseno.md): registro de gaps.
- [Matriz de accesos de Hibrids](../fuentes/documentacion-contextual/documentos-estrategicos/vision-estrategica/hibrids_entregable_matriz-acceso-tp-app-tipologia-usuarios.xlsx):
  qué ve y hace cada perfil.
- [Diagrama web del equipo de producto](../fuentes/documentacion-contextual/2026-09-07_log-in-marketplace-web_v2-pre-revisado-ilg.pdf).
- [Informe «Perfilamiento progresivo y fricción UX»](../archivo/rediseno-app/reports/perfilamiento-progresivo-y-friccion-ux.md)
  (todavía sin versionar).
- `fuentes/transcripciones/`: transcripciones de las sesiones (versionadas desde el 17 dic; son
  conversaciones internas, el repo es privado).

---

## Bitácora

- **2026-09-28** · Iván pide un solo Figma con todo el flujo base de la app, para encontrar gaps y
  llevarlo a Rafa.
- **2026-10-05** · El perfilamiento progresivo pasa a ser prioridad: tipos de usuario, conversión de
  visitante a usuario y triggers.
- **2026-10-06** · Planeación del sprint: Iván pide cerrar con un entregable de valor para Producto,
  un prototipo documentado.
- **2026-10-07** · Análisis de transcripciones y gaps. Mapeo de los diagramas de app y web en
  FigJam. Investigación de UX. Borrador de propuesta por etapas y flujo web ajustado por perfil.
- **2026-10-08** · Slide para Producto. Ajustes a los diagramas por perfil (datos de entrega y datos
  del cliente) y diagrama fiel al Visio. Sesión con Iván y Jovani: objetivo del prototipo,
  diferencia entre Kids y Menor de edad, vínculo titular, invitado o Kids, regla de catálogo y no hay
  compra sin cuenta.
- **2026-10-09** · Relectura del Base-flow. Filas y columnas de la matriz definidas. Se crea este
  documento. Matriz armada en FigJam.
- **2026-10-09** · Revisión semanal: Iván desconfía de la matriz de accesos de Hibrids y pide
  formalizar los tipos de usuario con Jovani (objetivo de negocio, triggers, KPI actual). Recorte: la
  contratación sin selección de producto, y cada contrato nuevo desde cero. El prototipo tiene que
  estresar varios puntos de entrada y usar el DS homologado de Beto.
- **2026-10-12** · Planning: revisión de la matriz y del flujo con Iván y Jovani el martes 13 a la
  1 pm; el miércoles 14, si se llega y qué escenarios entran (Marketplace primero) y sesión con Beto
  para los componentes; presentación a Producto a finales de semana. Iván pide trabajar ya la
  narrativa de la cuenta nueva con Jovani, y la revisión de la matriz de accesos pasa a Jovani con
  Iván. Día presencial de Alan: jueves 15.
