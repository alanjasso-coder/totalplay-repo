# Modelo de datos

<!-- Actualizar este archivo cada vez que se añada, modifique o elimine una tabla o relación.
     El agente de codificación debe consultar este archivo antes de hacer cualquier migración. -->

---

## Estado de este documento

No existe todavía un modelo de datos técnico (motor, esquema, tipos) porque el stack no está
decidido (ver [architecture.md](./architecture.md)). Lo que sigue son las **entidades
conceptuales** que se derivan de los flujos y requisitos del MVP descritos en
[prd.md](./prd.md) y [user-flows.md](./user-flows.md); sirven para razonar sobre el dominio, no
como esquema final.

---

## Entidades principales (conceptuales)

### Usuario
Persona que navega o compra en la tienda. Puede ser visitante no autenticado, cliente nuevo /
no Totalplay, cliente Totalplay titular, o usuario secundario del hogar (ver
[prd.md](./prd.md#usuario-objetivo)). Requiere una **llave única de identidad** que evite
duplicidad de clientes — regla exacta **por definir con arquitectura y datos**.

### Contrato / Cuenta Totalplay
Contrato de servicios asociado a un número telefónico. Un mismo teléfono puede tener múltiples
contratos asociados — reglas de selección y desambiguación **por definir**. Determina la
elegibilidad de un cliente para Préstamo Totalplay.

### Carrito
Contenedor de productos de uno o más sellers ("carrito universal"). Necesita soportar
multicaptura (una captura de pago/entrega por seller dentro de un mismo carrito). Manejo de
inventario, expiración/reserva de producto y división de pedidos por seller — **por definir**.

### Pedido
Resultado de un checkout confirmado. Incluye dirección, método de pago (tarjeta o Préstamo
Totalplay), totales, promociones, envío e impuestos aplicados por seller.

### Autorización de pago (Préstamo Totalplay)
Registro del ciclo de vida de una autorización biométrica solicitada desde el checkout web y
resuelta en la app: pendiente → aprobada / rechazada / vencida. Necesita quedar sincronizada
entre web, app y los servicios de crédito.

### Vinculación de usuario secundario
Solicitud de un usuario para asociarse a un contrato existente, sujeta a aprobación OTP (u otro
mecanismo aprobado) del titular del contrato.

---

## Relaciones entre entidades

```mermaid
erDiagram
  USUARIO ||--o{ CONTRATO : "puede tener (si es titular)"
  USUARIO ||--o{ VINCULACION_SECUNDARIO : "solicita"
  CONTRATO ||--o{ VINCULACION_SECUNDARIO : "autoriza"
  USUARIO ||--o{ CARRITO : "posee"
  CARRITO ||--o{ PEDIDO : "genera al confirmar"
  CONTRATO ||--o{ AUTORIZACION_PAGO : "habilita Préstamo Totalplay"
  PEDIDO ||--o| AUTORIZACION_PAGO : "requiere si es Préstamo Totalplay"
```

---

## Políticas de acceso (RLS)

No aplica todavía — depende del motor/backend elegido (ver [architecture.md](./architecture.md)).

---

## Migraciones

| Fecha | Archivo | Descripción |
|-------|---------|-------------|
| <!-- --> | <!-- --> | <!-- --> |

---

## Datos seed

Sin definir. Dependerá del catálogo real de categorías y sellers una vez se decida el storefront.
