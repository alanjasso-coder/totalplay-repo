# Estrategia de testing

<!-- Documento vivo. Actualizar cuando cambie el stack o las convenciones de testing.
     Los cambios deben registrarse también en changelog/. -->

---

## Filosofía

Priorizamos tests de integración y e2e sobre los flujos críticos de dinero e identidad —
autenticación, vinculación de contrato, carrito multi-seller, checkout con tarjeta y checkout con
Préstamo Totalplay— porque ahí es donde un fallo cuesta caro (cobro duplicado, autorización
biométrica que no cierra el ciclo, método de pago mostrado a quien no es elegible). El resto del
storefront (catálogo, navegación, recomendaciones) puede cubrirse con menos exhaustividad.

Todo requisito MUST de [prd.md](./prd.md) con criterio de aceptación "Dado/cuando/entonces" debe
tener su caso positivo y su caso negativo cubiertos — es la regla que hace cumplir el script de
`scripts/` en cada PR.

---

## Cuándo se escriben los tests

**Después de implementar, en una pasada propia.** No durante la planificación, y no a la vez que
el código.

El compromiso de que un requisito se va a validar se adquiere antes: es la tercera columna de la
tabla de cobertura de `docs/features/`. Pero el test en sí se escribe cuando el código ya existe,
leyéndolo. Es una diferencia de calendario pequeña con una consecuencia grande: un test escrito
antes que el código apunta a selectores, rutas y respuestas *imaginados*. Cuando luego no
coinciden con la realidad, casi nadie reescribe el test — se le van quitando aserciones hasta que
pasa, y acaba siendo un test que no comprueba nada pero que da luz verde. Escrito después, apunta
a lo que hay.

Reglas que se derivan de eso:

- **Antes de escribir una aserción, verifica que el selector existe en el código.** No lo
  supongas por el nombre del componente.
- **Si un elemento no tiene selector estable, añádele uno.** Meter un `data-testid` en el código
  es un cambio mínimo aceptable y preferible a colgar el test de una clase de estilos o de un
  texto que cambiará con el próximo ajuste de copy.
- **Cada "entonces" del criterio de aceptación necesita al menos una aserción.** Si el criterio
  define caso negativo, va su propio test.
- **Un test que falla no se arregla quitándole aserciones.** Si falla, o el código está mal o el
  criterio estaba mal escrito. Ambas cosas se corrigen donde toca; degradar el test para forzar el
  verde convierte la suite en decoración.
- **Los datos que crea un test los borra ese test.** Prefija lo que insertes para poder
  identificarlo y limpia al terminar, aunque el test falle a mitad.

---

## Stack de testing

<!-- Herramientas utilizadas por tipo de test.
     Ejemplo:
     | Tipo | Herramienta |
     |------|-------------|
     | Unitario | Vitest |
     | Integración | Vitest + Testing Library |
     | E2E | Playwright | -->

| Tipo | Herramienta |
|------|-------------|
| Unitario | Por definir (depende del stack — ver [architecture.md](./architecture.md)) |
| Integración | Por definir |
| E2E | Por definir |

---

## Qué testear

<!-- Distingue explícitamente qué merece test y qué no, para no perder tiempo.
     Ejemplo:
     SÍ → lógica de negocio, transformaciones de datos, componentes con estado complejo
     NO → componentes puramente visuales, integraciones con terceros (mockear en su lugar) -->

### Sí testear
- Elegibilidad de Préstamo Totalplay: nunca debe mostrarse a un cliente no identificado o no
  elegible ([M-06]).
- Ciclo completo de autorización biométrica web → app → web, incluyendo timeout y rechazo ([M-07]).
- Carrito multi-seller: totales, promociones, envío e impuestos calculados sin cobros duplicados
  ([M-04]).
- Selección de contrato cuando un teléfono tiene múltiples contratos asociados ([M-03]).
- Vinculación de usuario secundario, incluyendo expiración de la solicitud OTP ([M-08]).
- Fallback de autenticación (QR cruzado) cuando no hay biometría disponible ([M-02]).

### No testear (o mockear)
- Recomendaciones de producto vía Einstein — mockear la respuesta, no probar el motor de
  recomendación de terceros.
- Pasarela de pago real — usar sandbox/mocks del proveedor una vez esté definido.
- Envío real de notificaciones push — mockear la entrega, probar solo el manejo del resultado.

---

## Convenciones

<!-- Naming, ubicación de archivos, estructura interna de los tests.
     Ejemplo:
     - Archivos: `nombre.test.ts` junto al archivo que testa
     - Describe en presente: "calcula el total con descuento"
     - Un assert por test cuando sea posible -->

---

## Cobertura objetivo

<!-- Porcentaje objetivo y cómo medirlo.
     Ejemplo: ≥ 80% en lógica de negocio. Ignorar archivos de configuración y tipos. -->

---

## Cómo correr los tests

```bash
# Todos los tests
pnpm test

# Modo watch
pnpm test:watch

# Con cobertura
pnpm test:coverage

# E2E
pnpm test:e2e
```

<!-- Ajusta los comandos al stack elegido una vez relleno architecture.md. -->
