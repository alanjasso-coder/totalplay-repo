# 13 · Facturación: texto literal del PDF

**Fuente:** `https://www.totalplayshop.mx/documentos/facturacion.pdf`, revisado el 2026-11-19 desde el
navegador, sin descargarlo.
- **Formato:** es **una sola imagen JPG** de 1024 × 1536 px dentro del PDF; no tiene texto.
- **Archivo:** 298,328 bytes, huella SHA-256 `c0412a72b7128dfe…`. Es el mismo archivo del 11 nov.
- **Transcripción:** se hizo viendo la imagen completa en el navegador; las capturas
  [pdf-facturacion-1.png](./capturas/pdf-facturacion-1.png) y
  [pdf-facturacion-2.png](./capturas/pdf-facturacion-2.png) cubren todo el contenido.

**Cómo está transcrito:** el texto es **literal**. Los comentarios entre corchetes y en cursiva son
nuestros.

---

## Facturación

Solicita la factura de tu compra en Totalplay Shop de forma sencilla.

Para generar tu factura, ten a la mano los datos fiscales de tu compra y sigue el proceso de
solicitud.

### ¿Qué necesito para solicitar mi factura?

Ten a la mano los siguientes datos para realizar tu solicitud:

- Número de pedido
- RFC
- Código Postal
- Régimen fiscal
- Uso de CFDI
- Correo electrónico (Opcional)

**Tip**
Verifica que tus datos fiscales sean correctos antes de realizar la solicitud para evitar
inconvenientes en la emisión de tu factura.

**Tiempo de emisión y entrega**
El tiempo de emisión y entrega de la factura por parte del seller es de aproximadamente 48 horas
hábiles.

**Envío por correo electrónico**
La factura se enviará al correo electrónico proporcionado una vez que haya sido emitida.

### ¿Cómo solicito mi factura?

Puedes solicitar tu factura por medio de los siguientes canales:

**Por teléfono**
Llama al
**800 510 0510**
Ten a la mano tu número de pedido y datos fiscales para realizar tu solicitud.
*[Botón dibujado: «Llamar ahora»]*

**Por WhatsApp**
Solicita tu factura por WhatsApp
Utiliza el flujo actual de atención de Totalplay Shop y sigue las instrucciones para realizar tu
solicitud.
*[Botón dibujado: «Solicitar por WhatsApp»]*

### Información importante

Una vez realizada tu solicitud, la factura será gestionada conforme al proceso de facturación de
Totalplay Shop.

Asegúrate de proporcionar información fiscal correcta y completa para evitar retrasos o
inconvenientes en la generación de tu factura.

*[Arriba a la derecha hay una «X» de cerrar dibujada: es la captura de un modal. Debajo de la tarjeta de
WhatsApp queda un hueco vacío.]*

---

## Lo que el diseño tiene que resolver

| Tema | Qué pasa | Quién decide |
|---|---|---|
| **Quién emite la factura** | Facturación dice que se pide a Totalplay Shop, por teléfono o WhatsApp, y que la gestiona «el proceso de facturación de Totalplay Shop», aunque la emite «el seller». Preguntas frecuentes dice que se pide **directo al vendedor** o en su web | Negocio |
| **El correo** | Es «opcional», pero la factura «se enviará al correo electrónico proporcionado». Sin correo no queda claro cómo llega | Negocio y TI |
| **WhatsApp** | No da número ni horario, solo «el flujo actual de atención». El footer muestra «000 567 3456», que parece un número de relleno. Preguntas frecuentes da WhatsApp desde la app, de 9:00 a 22:00 h | Negocio |
| **Teléfono** | «800 510 0510»; el footer publicado dice «01-800-510-0510» | Diseño unifica el formato |
| **Datos para el CFDI** | El CFDI 4.0 suele pedir también el **nombre o la razón social** del receptor, tal como aparece en la constancia de situación fiscal, y el código postal del **domicilio fiscal**. El PDF no pide el nombre. Es una lectura de la referencia legal, no una opinión jurídica | Jurídico o área fiscal |
| **Plazo para pedirla** | No dice hasta cuándo se puede pedir, por ejemplo si tiene que ser en el mismo mes de la compra | Negocio y área fiscal |
| **Palabras** | Dice «seller»; Preguntas frecuentes dice «vendedor» | Diseño propone «vendedor» |
| **Solicitud en línea** | `/facturacion` da 404 (F-17) y no hay formulario. Falta saber si TI piensa hacer uno | TI |
| **Botones** | «Llamar ahora» y «Solicitar por WhatsApp» están dibujados en la imagen: no funcionan | En la web serán enlaces (`tel:` y WhatsApp) |
