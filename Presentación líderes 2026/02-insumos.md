# 02 · Insumos: storyboard y template

**Fecha:** 2026-11-11.
**Archivos:** [image.png](./image.png) (infografía del storyboard) y
[Template ppt Vallarta.pptx](<./Template ppt Vallarta.pptx>) (template de la reunión).
**Cómo se revisó:**
- La infografía, a resolución completa.
- El template, abriendo su XML: texto de cada slide, layouts, colores, tipografías, imágenes y
  animaciones.
- No se pudo renderizar el template slide por slide, porque PowerPoint no dejó exportarlo a PDF desde
  aquí. De lo visual se vio la portada (miniatura), el fondo y las imágenes que trae.

---

## 1. La infografía: storyboard v1 del video

Es la evolución del storyboard v0 de la sesión (ver [01-encargo.md](./01-encargo.md)). Ya no es una
lista de escenas: es una especificación de producción.

### Lo que define

| # | Escena | Tiempo | Mensaje en pantalla | Animación |
|---|---|---|---|---|
| 01 | The reveal | 0–3 s | «Una nueva forma de descubrir» | Fondo con línea de luz; logo con fundido y escala de 95 a 100 % |
| 02 | First impression | 3–9 s | «Todo comienza aquí» | Header, buscador y hero entran por capas; zoom ligero al hero |
| 03 | Explore | 9–15 s | «Explora nuevas posibilidades» | Carrusel horizontal de categorías y entrada escalonada de tarjetas |
| 04 | Discover | 15–22 s | «Más opciones. Más oportunidades» | Scroll simulado por los módulos comerciales; zoom a un producto |
| 05 | Connected | 22–27 s | «Conectamos experiencias con oportunidades» | Zoom out de la home e iconos del ecosistema (TV, Internet, App) con líneas de conexión |
| 06 | Brand ending | 27–30 s | «Totalplay Shop. Un ecosistema de oportunidades.» | Logo y línea de cierre |

- **Especificación técnica:** 30 s, 16:9, 1920 × 1080, 30 FPS.
- **Ajustes de animación:** cada movimiento tiene duración y curva. Por ejemplo, fade de 400 ms,
  scroll de 1.5 s lineal y zoom out de 700 ms.
- **Capas en Figma:** una carpeta por escena.
- **Checklist:** duplicar la home real, separarla en capas, animar, revisar que nada se deforme,
  exportar MP4 y probarlo en PowerPoint.

### Lo que está bien

- **Los tiempos suman exactamente 30 s,** y el formato coincide con el del template: el slide mide
  20 × 11.25 in, que equivale a 1920 × 1080.
- **Está pensado para animar la home real, no para generarla con IA.** Eso protege la fidelidad
  de las pantallas.
- **La escena 05 conecta el Marketplace con Telco** (TV, Internet, App). Es un acierto para una
  audiencia en la que normalmente presenta Telco.

### Lo que hay que corregir

1. **No casa con el template.** La infografía es morada y magenta neón. El template es azul marino
   que pasa a turquesa y lavanda, con acento dorado. Jessica dijo en la sesión que el video debía
   «hacer match».
2. **Falta lo que Rafa pidió destacar.** La escena 04 enseña «Ofertas que te conectan» y «Productos
   recomendados», pero ninguna etiqueta de **Patrocinado** ni espacios de **venta cruzada**.
3. **El contenido de muestra es inventado por la IA.** Hay que cambiarlo por las pantallas reales
   aprobadas:
   - el logo dice «TotalPlay», con P mayúscula, y el oficial es «Totalplay»;
   - la oferta «Hasta 40 % de descuento»;
   - el hero «Tecnología que te conecta con más»;
   - las laptops genéricas.
4. **Solo enseña la home.** La PDP y la página de tienda aprobadas no salen. En 30 s es lo correcto,
   así que esas pantallas van a las slides.
5. **No hay audio.** No dice si lleva música.

## 2. El template: «Líderes.26 · Estrategia y tecnología»

### Lo que tiene

- **24 slides**, en 16:9, de 20 × 11.25 in.
- **Solo la portada es del evento:**
  - el lockup «Líderes.26 · Estrategia y tecnología · Totalplay», que es una imagen;
  - las etiquetas TECNOLOGÍA · POLÍTICA · INNOVACIÓN · LIDERAZGO;
  - la frase «Las grandes ideas transforman el futuro»;
  - el hashtag #CUMPLETUSSUEÑOENTOTALPLAY.
- **Las slides 2 a 24 son un kit genérico**, en inglés y con lorem ipsum: «Our Service»,
  «PORTFOLIO», «Olivia Wilson». No traen contenido, solo maquetas.
- **Paleta:**
  - fondo de aurora azul marino, turquesa y lavanda (`image1.jpeg`, 1920 × 1080), en 20 de las 24
    slides;
  - acento dorado `EFB84E`, el color más usado, con amarillo `FACA27`;
  - lavanda `6174F5` y blanco.
- **Tipografías:** Lato, Roboto, Aldrich y Philosopher.
  - **Ninguna va incrustada en el archivo, y ninguna está instalada en este Mac.**
  - Además, muchas referencias dicen «Lato » con un espacio al final.
- **Tema de Office sin personalizar.** Los colores van puestos a mano. Una slide nueva saldrá con el
  azul por defecto de Office (`4472C4`), que ya aparece 17 veces.
- **Sin transiciones ni animaciones.**
- **Recursos aprovechables:**
  - slide 8, cifras grandes (350+, 50M+, 100k+);
  - slide 9, tres puntos numerados (01–03);
  - slide 10, dos pasos;
  - slide 19, «Breakslide», un separador;
  - slide 21, porcentajes;
  - slide 24, dos maquetas de celular vacías.

### Riesgos

- **Fuentes.** Si la laptop del evento no tiene Lato, Roboto ni Aldrich, PowerPoint las sustituye y
  el texto puede cambiar de tamaño o desbordarse. Hay que incrustar las fuentes al guardar o
  presentar desde una máquina que las tenga.
- **Hashtag.** «#CumpleTusSueñoEnTotalplay» mezcla un plural («tus») con un singular («sueño»).
  Conviene confirmar con Rafa si así es el oficial antes de repetirlo.

## 3. Cómo usarlos

### El video, dentro del template

- **Recolorear el storyboard con la paleta del template.** Fondo de aurora azul marino y turquesa,
  acento dorado, textos en blanco. Las pantallas reales del Shop conservan sus colores.
- **Empezar y terminar el video con el fondo del template** (`image1.jpeg`). Así el paso de la slide
  al video y de vuelta no se nota.
- **Quemar los textos en el video,** con la tipografía de la línea del evento. Así no dependen de las
  fuentes de la laptop.
- **Escena 04: mostrar la etiqueta Patrocinado y un carrusel de venta cruzada.** Es el mensaje que
  Rafa quiere para los líderes.
- **Escena 05 como clímax:** el Marketplace dentro del ecosistema Totalplay. Encaja con «Estrategia y
  tecnología».
- **Música instrumental, sin voz.** No hay copy validado para una locución.

### La presentación (es de Jessica; esto es una propuesta)

| # | Slide | Layout del template | Contenido |
|---|---|---|---|
| 1 | Portada | 1, tal cual | — |
| 2 | Separador | 19, «Breakslide» | «Totalplay Shop: el marketplace del ecosistema» |
| 3 | Dónde estamos | 8, cifras grandes | Cifras **reales** de la presentación anterior, validadas por Rafa. No inventar ninguna |
| 4 | Hacia dónde vamos | Slide a sangre con el video | El video de 30 s |
| 5 | Pantallas clave | 24, celulares, u otro de imagen | La PDP y la página de tienda aprobadas, que no salen en el video |
| 6 | Cómo genera negocio | 9, tres puntos | Espacios patrocinados, venta cruzada, sellers y tiendas oficiales |
| 7 | Cierre | 21 o 14 | «Un ecosistema de oportunidades» y el siguiente paso |

- **Borrar las slides de lorem que no se usen.** Para un público ejecutivo, mejor pocas slides y muy
  visuales.
- **Etiquetar lo que no está publicado.** La slide del video puede llamarse «Hacia dónde vamos». Así
  queda claro que es lo aprobado, no lo publicado.
- **Probar el video incrustado** en la laptop del evento, si se puede, y llevar el MP4 aparte como
  respaldo.
