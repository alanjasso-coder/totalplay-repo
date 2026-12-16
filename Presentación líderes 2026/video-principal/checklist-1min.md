# Checklist · Video principal de 1 minuto

**Para qué:** llegar a la versión final del video principal (60 s, solo la tienda en línea) con
efecto wow. Parte del animatic v1 y de la retro del 12 nov.
**Fecha límite:** se presenta el martes 17 nov; el lunes 16 es festivo.
**Hecho:** 2026-11-12.

## El objetivo, según Anabel

Fuente: [la retro del 12 nov](<../transcripciones/Presentación para evento Totalplay Telco Transcript.txt>).

- **Qué tienen que sentir** (1:03:59): los asistentes tienen que salir «wow, impresionados» para que
  apoyen y difundan el proyecto, traigan comercios y clientes, se sientan orgullosos de que esto
  existe en Totalplay y lo usen como herramienta para sus ventas.
- **Qué tienen que entender** (1:01:19): qué hay en la tienda, para contárselo a marcas, changarros
  y conocidos. Eso significa:
  - la propuesta de valor **para las marcas**;
  - lo que encuentra **un cliente**: on demand, catálogo extendido y servicios.
- **Cómo hay que decirlo** (1:04:23): lenguaje muy básico, «como se lo cuento a mi papá», y poco
  texto.

## Ajustes al animatic que salen de ahí

- [ ] **Escena 02, de ocho iconos a tres modelos:** entrega en minutos, catálogo de marcas y
  servicios.
- [ ] **Escena 03, señalar los espacios de marca** al pasar el scroll, con etiquetas de dos o tres
  palabras:
  - Producto patrocinado;
  - Tiendas oficiales y marcas;
  - Entrega en minutos;
  - Servicios (el banner de HBO Max).
- [ ] **Escena 05, comprar el producto de «Promo exclusiva»,** para que lo patrocinado llegue hasta
  la compra.
- [ ] **Cierre con orgullo Totalplay:** añadir la firma «Una experiencia de Totalplay», que ya está
  en el footer del Figma, bajo el lema. *Proponerlo a Jess, porque el copy es suyo.*
- [ ] **Una idea por escena,** para que un director pueda repetirlo de memoria: «tiene de todo, llega
  rápido, las marcas se anuncian, se compra desde el celular, te llega a la puerta».
- [ ] **No meter el mensaje de que el Shop lleva clientes a Telco.** Rafa lo descartó para la
  presentación (33:47).
- [ ] **No meter datos ni sellers.** Lo decidieron Alan y Anabel.

## Pantallas (Figma `C3CXTEKITTvZQWXsqnwSg9`, revisado el 12 nov)

**Lo que está listo:** solo la home (página `08-home-prototype`), con imágenes reales, en escritorio
(1280 px), tablet y móvil (460 px).

**Lo que no está listo:** el listado (`05-PLP`), la categoría (`04-CLP`), la tienda (`03-Store page`),
la ficha y el carrito (`08-super-promo`) son plantillas.
- Tienen cajas grises en lugar de fotos y textos de relleno: «Marca 1», «Name category», «Title»,
  «N meses de $00.00».
- La ficha es de *GTA VI*, sin imagen.

No sirven tal cual para el video.

### Pantallas para el video, ya listas en el Figma (12 nov)

Son copias en la página `08-home-prototype`, a la derecha de las de Navidad. Los frames originales
no se tocaron.

| Frame | Nodo | Para qué escena |
|---|---|---|
| `video · home escritorio` | `3562:4279` | 03 |
| `video · home móvil` | `3562:4491` | 04 |
| `video · listado móvil (Pantallas)` | `3562:4662` | 05 |
| `video · ficha móvil (Promo exclusiva)` | `3562:5014` | 05 |

**El producto patrocinado es la pantalla Samsung 85" Neo QLED QN70H**, a $21,999 (antes $52,899).
- **Por qué no el PS5:** el plan era el PS5 Slim, pero el Figma no tiene ninguna foto suya. Su
  tarjeta enseñaba la foto de una pantalla.
- **Por qué la Samsung:** ya era «Promo exclusiva» en la home y cuadra con el hero «45% OFF en
  pantallas» y con «Samsung Week». En el video se ve una campaña de marca completa: hero, slot
  patrocinado, producto patrocinado primero en el listado y su ficha.

**Lo que se corrigió en las copias:**
- [x] **Homes de escritorio y móvil:**
  - «Recíbelo en **45** min»;
  - Disfraz e Inflable (Halloween) → Cascanueces y Corona navideña, con fotos de la sección navideña;
  - placeholder gris del header oculto;
  - «N meses de $00.00» → mensualidades reales (precio ÷ 9), y corregidas las que no cuadraban con
    su precio;
  - la tarjeta «PS5 Slim» con foto de pantalla → Samsung 85";
  - cada pantalla Samsung con la foto de su modelo: antes la «Neo QLED» enseñaba «Mini LED» y la
    «OLED» enseñaba «Neo QLED»;
  - sin puntos de color en las pantallas;
  - acentos: «¡Prepárate», «Árbol», «Cañón», «Lo mejor de deportes».
- [x] **Listado móvil:**
  - título «Pantallas»;
  - 53 tarjetas con pantallas Samsung reales: foto, precio, precio anterior, descuento y
    mensualidad;
  - el primer resultado es el patrocinado.
- [x] **Ficha móvil:**
  - foto y miniatura de la Samsung 85";
  - título en dos líneas;
  - «Visita la tienda de Samsung»;
  - descripción del producto;
  - «Llega mañana a tu domicilio» y «Envío gratis»;
  - cantidad 1;
  - íconos de pago y entrega, tomados del footer.
- [x] **Sin cambios:** la home de tablet, la categoría, la tienda oficial y el carrito, porque no
  salen en el video.

**Lo que falta en el video:**
- [ ] **Escena 04 (móvil):** home móvil, con swipe por el bento, categorías, carrusel y zoom a la
  tarjeta patrocinada.
- [ ] **Escena 05 (compra):** categorías → listado con el patrocinado señalado → ficha → «Comprar
  ahora».
- [ ] **Logo:** exportarlo del Figma en alta resolución.

## Insumos de otros

| Hecho | Qué | Quién |
|---|---|---|
| [x] | Tiempo de Entrega Express: **45 min** (dicho en la retro) | — |
| [x] | **Versión de Navidad:** Alan confirmó el 12 nov que es el frame `3541:10827`. La Navidad está en la sección «Navidad en Totalplay Shop» y el hero se queda con Samsung. En el video, el recorrido de la home termina en la sección navideña | — |
| [ ] | El GIF de «Samsung Week», si existe. No está en el Figma | Beto o Jess |
| [ ] | Visto bueno de los textos nuevos, que no están en su storyboard: los nombres de los tres modelos de la escena 02, las etiquetas de los espacios de marca y la firma «Una experiencia de Totalplay» | Jess |

## Personas (Flow)

- [x] **Él con la laptop, de noche** (clip H1). Ya está. Se le sustituye la pantalla por la home de
  Navidad siguiendo sus esquinas, sin gastar créditos.
- [ ] **Ella con su celular, de camino.** Clip nuevo: Alan da el prompt y lo ejecuta el agente de la
  extensión.
- [ ] **Alguien recibe su pedido en la puerta y sonríe.** Clip nuevo, igual que el anterior.
- [ ] **Revisar que se vean reales:** manos, caras y que no haya texto inventado en pantallas o
  cajas.

## Audio

- [ ] **Música de 60 s en Vids,** con el prompt del [README](./README.md). Cortes en 6, 13, 26, 40 y
  51 s, a 120 BPM.
- [ ] **Efectos sutiles** (opcional): un whoosh al entrar a cada dispositivo, un clic en Comprar y un
  golpe en el logo.

## Construcción

- [ ] Nueva línea de tiempo de 60 s con las personas:

  | Tiempo | Escena |
  |---|---|
  | 0–6 s | Él |
  | 6–13 s | Tres modelos |
  | 13–26 s | Home |
  | 26–40 s | Ella y los celulares |
  | 40–51 s | Compra |
  | 51–60 s | Entrega y logo |

- [ ] Las cintas de luz envuelven a cada persona, como en el PDF de Anabel.
- [ ] Un plano continuo: la cámara entra y sale de los dispositivos, sin huecos negros entre escenas.
- [ ] Cambiar todas las pantallas provisionales por las del Figma y quitar la etiqueta «Pantallas
  provisionales».
- [ ] Revisar los fotogramas de cada transición en el MP4 final.

## Prueba y entrega

- [ ] Revisión del ritmo y los textos con Jess, y después con Rafa y Anabel.
- [ ] MP4 a 1080p y 30 fps, de menos de 40 MB.
- [ ] **Probarlo incrustado en PowerPoint**, en Windows y en Mac: Anabel quizá no lleve su Mac.
- [ ] Llevar una copia del MP4 aparte, en USB o Drive, por si falla el incrustado.

## Criterios del wow

Antes de entregar, el video tiene que cumplir esto:
- **Personas creíbles:** no deben parecer IA.
- **Ningún texto inventado** en ninguna pantalla.
- **Look del PDF de Anabel:** el video se ve igual que su presentación.
- **Ritmo:** los cortes caen en la música.
- **Final:** un golpe limpio y memorable.
