# 01 · Inventario del footer publicado

**Fecha:** 2026-11-11, sin sesión iniciada. **Fuente:** `https://www.totalplayshop.mx/`.
**Capturas:**
- [footer en escritorio](./capturas/footer-escritorio.jpg);
- [footer en móvil, parte 1](./capturas/footer-movil-1.jpg) y [parte 2](./capturas/footer-movil-2.jpg);
- [modal «Descargar app»](./capturas/modal-descargar-app.png).

---

## Estructura

- **Bloques:** tiene 6 bloques y una barra legal, con 23 enlaces.
- **Botones:** dos, uno que despliega («Más») y otro que abre un modal («Descargar app»).
- **Color:** fondo oscuro (`rgb(30, 31, 40)`) y texto blanco.

| Bloque | Elemento | Destino | Tipo | Cómo abre |
|---|---|---|---|---|
| **Explora Totalplay Shop** | Tecnología | `/categoria/SF_totalplaymall-tecnología` | Página del Shop | Misma pestaña |
| | Hogar | `/categoria/SF_totalplaymall-hogar` | Página del Shop | Misma pestaña |
| | Moda | `/categoria/SF_totalplaymall-moda` | Página del Shop | Misma pestaña |
| | Deportes | `/categoria/SF_totalplaymall-deportes` | Página del Shop | Misma pestaña |
| | Bebés | `/categoria/SF_totalplaymall-bebés` | Página del Shop | Misma pestaña |
| | Entretenimiento | `/categoria/SF_totalplaymall-servicios-entretenimiento` | Página del Shop | Misma pestaña |
| | Más › (botón) | Abre el menú lateral de categorías, el mismo del header | — | Panel lateral |
| **Servicio al cliente** | Preguntas frecuentes | `/documentos/preguntas-frecuentes.pdf` | PDF con texto, 3 págs., 59 KB | Pestaña nueva |
| | Envíos | `/documentos/envios.pdf` | PDF de una imagen, 163 KB | Pestaña nueva |
| | Métodos de pago | `/documentos/metodos-de-pago.pdf` | PDF de una imagen, 240 KB | Pestaña nueva |
| | Cambios y Devoluciones | `/documentos/cambios-y-devoluciones.pdf` | PDF con texto, 1 pág., 37 KB | Pestaña nueva |
| | Facturación | `/documentos/facturacion.pdf` | PDF de una imagen, 291 KB | Pestaña nueva |
| **Contacto** | 01-800-510-0510 | `tel:8005100510` | Llamada | — |
| | Icono de WhatsApp | Ninguno: no es enlace | — | — |
| **Vende con nosotros** | Vende en Totalplay Shop | `totalplay.com.mx/sociosrestaurantes` («Conoce el nuevo Delivery: Totalplay Restaurantes») | Sitio de Totalplay | Misma pestaña |
| | Soluciones para Negocios | `/documentos/soluciones-para-negocios.pdf` | PDF de una imagen, 376 KB | Pestaña nueva |
| **Conoce Totalplay** | Internet | `totalplay.com.mx/internet` | Sitio de Totalplay | Misma pestaña |
| | Totalplay TV | `totalplay.com.mx/totalplaytv` (lo primero que pide es validar cobertura) | Sitio de Totalplay | Misma pestaña |
| | App Móvil | `totalplay.com.mx/app` | Sitio de Totalplay | Misma pestaña |
| | Telefonía Digital | `totalplay.com.mx/telefonia` | Sitio de Totalplay | Misma pestaña |
| | Club Totalplay Wifi | `totalplay.com.mx/clubtotalplaywifi` | Sitio de Totalplay | Misma pestaña |
| | On Demand | `totalplay.com.mx/ondemand` (estrenos y conciertos en video) | Sitio de Totalplay | Misma pestaña |
| **Descarga la app Totalplay** | Código QR y botón «Descargar app» | El botón abre un modal: QR, selector iOS / Android, tres beneficios (consulta y paga tu servicio, administra tu cuenta, recibe soporte) e insignias de App Store y Google Play | Modal | — |
| **Barra legal** | © 2026 Totalplay | — | Texto | — |
| | Términos de uso | `/terminos` (la página se titula «Términos y condiciones») | Página del Shop | Misma pestaña |
| | Aviso de privacidad | `/aviso-de-privacidad` | Página del Shop | Misma pestaña |
| | Políticas de compra | `/politicas-de-compra` | Página del Shop | Misma pestaña |

**Respuesta de los enlaces:** todos responden. Las páginas y PDF del Shop dan 200, y las páginas de
totalplay.com.mx cargan bien.

---

## Detalles que no se ven en la tabla

- **«Más»** no muestra más enlaces en el footer: abre el menú lateral de categorías, el mismo del
  header.
- **Icono de WhatsApp:** está junto al teléfono, pero no es un enlace.
- **Modal «Descargar app»:**
  - Las insignias de App Store y Google Play no son enlaces.
  - El modal no se declara como diálogo (`role="dialog"`).
  - Promociona la **app Totalplay** de servicios, no una app del Shop.

---

## Móvil (375 px)

- Los bloques van en dos columnas, sin acordeones, así que el footer mide unos **1,100 px** de alto.
- Se muestran el QR y el botón «Descargar app». El botón abre el mismo modal con el QR, no la tienda
  de apps.

---

## Verificación del 17 nov

Se repitió la revisión el 2026-11-17, y la estructura, los enlaces y los destinos son idénticos a
los de esta tabla.

**Huellas de los PDF**, para saber si cambian. Se tomaron pidiendo cada archivo al servidor sin
caché:

| PDF | Bytes | SHA-256 (inicio) | Última modificación en el servidor |
|---|---|---|---|
| preguntas-frecuentes.pdf | 60,432 | `5a31815ba4724b04` | 31 oct 2026 |
| envios.pdf | 166,818 | `1a2154ec0b236364` | 31 oct 2026 |
| metodos-de-pago.pdf | 245,606 | `0c6a514287765670` | 31 oct 2026 |
| cambios-y-devoluciones.pdf | 37,717 | `f5d802e19f2a53d9` | 11 nov 2026 |
| facturacion.pdf | 298,328 | `c0412a72b7128dfe` | 11 nov 2026 |
| soluciones-para-negocios.pdf | 384,589 | `9b5cd235bd1891fb` | 4 nov 2026 |

**Rutas que el footer no enlaza** (ver F-17 en [03-hallazgos.md](./03-hallazgos.md)):

| Ruta | Respuesta | Qué tiene |
|---|---|---|
| `/ayuda` | 200, «Centro de ayuda» | «Nuestro centro de ayuda está en construcción», y manda a Contacto |
| `/contacto` | 200, «Contacto» | «Estamos preparando nuestros canales de contacto» |
| `/preguntas-frecuentes` | 200, «Preguntas frecuentes» | «Estamos preparando las preguntas frecuentes» |
| `/centro-de-ayuda`, `/help`, `/metodos-de-pago`, `/envios`, `/facturacion`, `/vende-con-nosotros`, `/sellers`, `/vender` | 404 | — |

**Sitemap:** `sitemap.xml` solo lista la página de inicio.

---

## Fechas de los PDF

- **Creación:** los seis se crearon el 13 oct, todos desde una Mac.
- **Última modificación en el servidor:**
  - Preguntas frecuentes, Envíos y Métodos de pago: 31 oct.
  - Soluciones para Negocios: 4 nov.
  - Cambios y Devoluciones y Facturación: **hoy, 11 nov**, así que alguien los está editando.

---

## Verificación del 19 nov

Revisado el 2026-11-19 a las 17:00, sin sesión iniciada.
- **Estructura:** es la misma de la tabla, con los mismos seis PDF, y ahora tiene **24 enlaces**.
- **El enlace nuevo:** el icono de WhatsApp de Contacto lleva a `wa.me/5215566110060`, con el mensaje
  «Hola, Asistente Virtual Totalplay Shop», y abre en una pestaña nueva.
- **Los seis PDF:** pesan lo mismo que el 17 nov. Su fecha en el servidor cambió al 19 nov, 05:13 UTC,
  porque se volvieron a publicar.
- **El detalle de la búsqueda** de otros PDF está en [03-hallazgos.md](./03-hallazgos.md).
