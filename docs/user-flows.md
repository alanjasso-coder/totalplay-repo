# Flujos de usuario

<!-- Documentación detallada de los flujos de usuario principales.
     El PRD los describe narrativamente; este archivo entra en detalle con diagramas y estados.
     Actualizar cuando cambie un flujo existente o se añada uno nuevo. -->

---

## Convenciones de este documento

Los flujos se documentan con descripción narrativa, diagrama Mermaid y casos de error. Cada flujo
tiene un ID (`FLOW-XX`) referenciable desde [prd.md](./prd.md) o desde el código/tests.

---

## [FLOW-01] — Compra de usuario no Totalplay

**Actor:** Visitante no autenticado o cliente nuevo / no Totalplay.
**Trigger:** Llega a la tienda desde búsqueda, campaña o navegación directa.
**Resultado esperado:** Compra completada con tarjeta y confirmación de pedido.

### Pasos

1. El usuario llega a la tienda.
2. Explora categorías, búsqueda o recomendaciones.
3. Agrega uno o más productos al carrito.
4. Se registra o inicia sesión (ver [FLOW-05]).
5. Captura o selecciona dirección.
6. Selecciona tarjeta y condiciones de pago disponibles.
7. Confirma la compra.
8. Recibe confirmación y detalle del pedido.

### Diagrama

```mermaid
flowchart TD
  A[Llega a la tienda] --> B[Explora / busca productos]
  B --> C[Agrega al carrito]
  C --> D{Autenticado?}
  D -->|No| E[Registro / login]
  E --> F[Captura o selecciona dirección]
  D -->|Sí| F
  F --> G[Selecciona tarjeta y condiciones]
  G --> H[Confirma compra]
  H --> I[Confirmación de pedido]
```

### Casos de error

- Pago rechazado por la pasarela → mostrar motivo y permitir reintento sin duplicar el cargo
  (manejo exacto: por definir, ver [M-05] en [prd.md](./prd.md)).
- Dirección inválida o incompleta → bloquear avance con mensaje inline, no en confirmación.

---

## [FLOW-02] — Compra de cliente Totalplay con tarjeta

**Actor:** Cliente Totalplay titular.
**Trigger:** El usuario se identifica con su número telefónico.
**Resultado esperado:** Compra completada con tarjeta, usando el contrato correcto.

### Pasos

1. El usuario se identifica con su número telefónico.
2. El sistema recupera las cuentas o contratos asociados.
3. El usuario autentica su identidad con Passkey.
4. Selecciona contrato, dirección y productos.
5. Completa el checkout con tarjeta.
6. Recibe confirmación y detalle del pedido.

### Diagrama

```mermaid
flowchart TD
  A[Ingresa número telefónico] --> B[Sistema recupera contratos asociados]
  B --> C[Autenticación con Passkey]
  C --> D[Selecciona contrato, dirección y productos]
  D --> E[Checkout con tarjeta]
  E --> F[Confirmación de pedido]
```

### Casos de error

- Teléfono no reconocido como cliente Totalplay → continuar como Flujo A (usuario no Totalplay).
- Múltiples contratos asociados al mismo teléfono → el usuario debe poder elegir cuál usar (regla
  exacta de desambiguación: por definir, ver [data-model.md](./data-model.md)).
- Passkey no disponible en el dispositivo → fallback a autenticación cruzada por QR (ver
  [FLOW-05]).

---

## [FLOW-03] — Compra con Préstamo Totalplay

**Actor:** Cliente Totalplay identificado y elegible para crédito.
**Trigger:** El usuario selecciona Préstamo Totalplay como método de pago en el checkout web.
**Resultado esperado:** Autorización biométrica resuelta en la app y compra confirmada o
rechazada en la web según el resultado.

### Pasos

1. El usuario se identifica y autentica (ver [FLOW-02]).
2. El sistema valida contratos y elegibilidad de crédito.
3. El usuario selecciona Préstamo Totalplay.
4. La web envía una solicitud de autorización a la app (notificación push).
5. El usuario valida con biometría (montos bajos) o mecanismo reforzado (montos > $2,500, exacto
   por confirmar).
6. La app devuelve el resultado a la web.
7. La web confirma o rechaza la operación y muestra el siguiente paso.

### Diagrama

```mermaid
flowchart TD
  A[Selecciona Préstamo Totalplay] --> B[Web valida elegibilidad]
  B -->|No elegible| Z[No se muestra la opción]
  B -->|Elegible| C[Web envía push a la app]
  C --> D{Monto}
  D -->|Bajo| E[Biometría local en app]
  D -->|"> $2,500"| F[Validación reforzada en app]
  E --> G[App devuelve resultado]
  F --> G
  G -->|Aprobado| H[Checkout confirma compra]
  G -->|Rechazado| I[Checkout muestra rechazo]
  G -->|Timeout| J[Checkout muestra autorización vencida, permite reintentar]
```

### Casos de error

- El método Préstamo Totalplay nunca debe mostrarse a un cliente no identificado o no elegible
  (criterio de aceptación [M-06] en [prd.md](./prd.md)).
- Autorización vencida sin respuesta → estado "autorización vencida" con opción de reintentar
  (timeout exacto: por definir).
- Usuario sin la app instalada → experiencia alternativa, **por definir**.
- **Pendiente de confirmar con negocio (ver "Preguntas abiertas" en [prd.md](./prd.md)):** si un
  adeudo Telco vencido reduce o bloquea la elegibilidad evaluada en el paso 2, y si la validación
  reforzada de montos > $2,500 (paso 5) requiere geolocalización del dispositivo.

---

## [FLOW-04] — Vinculación de usuario secundario

**Actor:** Usuario que quiere asociarse a un contrato existente (no titular).
**Trigger:** El usuario intenta asociarse a un contrato desde la web.
**Resultado esperado:** Cuenta secundaria vinculada al contrato, con confirmación para ambas
partes.

### Pasos

1. El usuario intenta asociarse a un contrato.
2. El sistema identifica el contrato y al titular.
3. Se envía una solicitud de autorización al teléfono del titular.
4. El titular aprueba mediante OTP (u otro mecanismo acordado).
5. El sistema vincula la cuenta secundaria y confirma el resultado a ambos usuarios.

### Diagrama

```mermaid
flowchart TD
  A[Solicita vincularse a un contrato] --> B[Sistema identifica contrato y titular]
  B --> C[Envía solicitud OTP al titular]
  C --> D{Titular aprueba?}
  D -->|Sí| E[Cuenta secundaria vinculada]
  D -->|No / expira| F[Solicitud rechazada o vencida]
```

### Casos de error

- El titular no responde → la solicitud debe expirar (tiempo exacto: por definir) en lugar de
  quedar pendiente indefinidamente.
- El titular rechaza explícitamente → notificar al solicitante sin exponer datos del contrato.

---

## [FLOW-05] — Autenticación (registro / login)

**Actor:** Cualquier usuario (nuevo, existente, cliente Totalplay).
**Trigger:** El usuario necesita autenticarse para continuar (compra, checkout, vinculación).
**Resultado esperado:** Usuario autenticado vía Passkey, o mediante fallback si no hay biometría
disponible.

### Pasos

1. El usuario inicia registro o login.
2. El sistema intenta autenticación con Passkeys/FIDO2 (biometría del dispositivo: Face ID, Touch
   ID, huella, o mecanismos del dispositivo si es computadora).
3. Si el dispositivo no tiene biometría disponible, se ofrece autenticación cruzada por QR hacia
   el celular.
4. Si el usuario no puede autenticarse, puede iniciar recuperación de acceso.

### Diagrama

```mermaid
flowchart TD
  A[Inicia registro / login] --> B{Dispositivo con biometría?}
  B -->|Sí| C[Passkey / FIDO2]
  B -->|No| D[QR hacia celular]
  C --> E[Autenticado]
  D --> E
  C -->|Falla| F[Recuperación de acceso]
  F --> E
```

### Casos de error

- Passkey no disponible y sin celular a mano para QR → mecanismo de respaldo, **por definir**.
- Recuperación de acceso no debe depender exclusivamente de OTP (riesgo de fraude señalado por
  Seguridad de Información).

---

## [FLOW-06] — Smart URL (continuidad campaña → app/web)

*No aplica al prototipo actual — documentado para no perder el contexto cuando se priorice.*

**Actor:** Usuario que abre un enlace de campaña.
**Trigger:** Clic en una liga de campaña (marketing, redes, etc.).
**Resultado esperado:** Se abre el destino correcto (app o web) conservando atribución.

### Pasos

1. El usuario abre una liga de campaña.
2. El sistema detecta plataforma y disponibilidad de la app.
3. Si la app está disponible, abre el destino correspondiente dentro de ella.
4. Si no está disponible, abre la página equivalente en web.
5. Conserva los parámetros de atribución y contexto.

### Diagrama

```mermaid
flowchart TD
  A[Abre liga de campaña] --> B{App instalada?}
  B -->|Sí| C[Abre destino en app]
  B -->|No| D[Abre página equivalente en web]
  C --> E[Conserva atribución]
  D --> E
```

### Casos de error

- Tecnología de deep linking / universal links y fallback por plataforma — por definir.

---

## [FLOW-07] — Historial y estado de pedidos

*Flujo añadido en la revisión del PRD que introdujo [M-10] — no viene de un requisito de negocio
explícito para Web Commerce, sino de un vacío detectado al comparar el PRD contra la matriz de
accesos de la app y el workshop de Finanzas. Reembolsos/devoluciones quedan fuera hasta que
negocio confirme si entran al MVP (ver "Preguntas abiertas" en [prd.md](./prd.md)).*

**Actor:** Usuario autenticado con al menos una compra previa.
**Trigger:** Accede a "Mis pedidos" desde su cuenta.
**Resultado esperado:** Ve el listado de sus pedidos, con estado y detalle de cada uno,
desglosado por seller si el pedido tuvo multicaptura.

### Pasos

1. El usuario autenticado accede a "Mis pedidos".
2. El sistema muestra el listado de pedidos, más reciente primero.
3. El usuario selecciona un pedido para ver el detalle.
4. Si el pedido tuvo productos de varios sellers, el detalle muestra el estado de cada parte por
   separado.

### Diagrama

```mermaid
flowchart TD
  A[Accede a Mis pedidos] --> B[Lista de pedidos]
  B --> C[Selecciona un pedido]
  C --> D{Multi-seller?}
  D -->|Sí| E[Estado por seller]
  D -->|No| F[Estado único del pedido]
```

### Casos de error

- Pedido con estado "reembolso solicitado" o similar → **sin flujo definido todavía** (ver M-10 en
  [prd.md](./prd.md)); tratar como bloqueante hasta que negocio confirme el alcance de
  reembolsos/devoluciones para el MVP.
