# Guion de voz · v9 (frases completas)

**Por qué:** en la v8 la voz de ella se rápido, pero «no tiene lógica ni conexión y las pausas no son lógicas»
(Alan, 13 nov). Dos causas:
1. **El guion eran fragmentos sueltos.** «lo que ya había visto», «mis servicios» o «lo busco donde esté» no forman
   una idea completa.
2. **Al colocarla se partieron las frases para encajarlas en los compases,** lo que dejó silencios de 1 a 3 s a
   media oración.

**Regla nueva:** ella habla en oraciones completas. Su voz no se parte a media frase y solo hay pausas donde hay coma o
puntos suspensivos (máximo ~0.8 s). **La imagen sigue a la voz:** cada espacio aparece cuando ella lo nombra. La música
se sigue recortando en tiempos fuertes.

**Dónde:** AI Studio → Gemini 3.8 Flash TTS, con la misma voz de ella (Zuri). La voz de marca de la v8 se queda.
**Archivo:** `voz/ella-v9.wav`.

## Estilo

```text
Mexican Spanish, Mexico City accent. Upbeat and warm, smiling, natural conversational pace, a little fast, like telling a friend. Pause only at commas and periods, never in the middle of a sentence. Not a radio announcer.
```

## Texto

Son cuatro bloques. Cada uno es una idea completa, y la línea en blanco separa los bloques.

```text
Entre el trabajo y la casa, siempre me falta algo... hasta que encontré Totalplay Shop.

Busco lo que quiero y aparece al instante. Ahí encuentro ofertas de mis marcas favoritas, lo que ya tenía en mente, tiendas oficiales, mis series... ¡y hasta el súper en cuarenta y cinco minutos!

Y desde el celular, lo busco, lo comparo... ¡y lo compro en un clic!

Hoy ya la estamos estrenando en casa.
```

## Cómo se conecta con la imagen

| Bloque | Lo que dice | Lo que se ve |
|---|---|---|
| 1 | El problema y el descubrimiento | Ella en el auto; el logo entra en «Totalplay Shop» |
| 2 | Buscar y encontrar | Buscador de la laptop con sugerencias |
| 2 | Qué encuentra, en una enumeración | Cada espacio entra cuando lo nombra: ofertas (hero), «lo que ya tenía en mente» (la fila «¿Aún lo tienes en mente?», con los patrocinados), tiendas oficiales, series (servicios) y súper en 45 min (Entrega Express) |
| 3 | Buscar, comparar y comprar | Celular: búsqueda, producto patrocinado, ficha y clic justo en «en un clic» |
| 4 | El resultado | La familia estrena la pantalla |
| Marca | El cierre | Logo y los dos textos |

Se espera que el video quede en unos 40–44 s.
