# Acuerdos de la revisión semanal y de la planning en el seguimiento del perfilamiento

**Fecha:** 2026-10-12 11:45
**Tipo:** Documentación
**Requisitos:** Ninguno (no cambia el alcance de los requisitos del PRD)

## Qué se hizo

Se pasaron a la documentación los acuerdos de dos sesiones: la revisión semanal del viernes 9 oct y
la planning del lunes 12 oct.

En `docs/perfilamiento-progresivo.md`:

- **Cabecera:** el papel de Jovani (revisa la matriz de accesos, define los usuarios clave del PRD y
  prioriza los requerimientos) y la fecha objetivo nueva: presentar a Producto a finales de la semana
  del 12 oct, con el prototipo alineado a las foundations de Beto el viernes 16.
- **Alcance:**
  - Entran la contratación Telco, limitada a los datos de la cuenta, y la narrativa de la cuenta
    nueva.
  - Queda fuera la selección de producto.
  - La revisión de la matriz de accesos pasa a Jovani e Iván.
- **Fases:**
  - Fase 2: matriz armada y sesión de revisión fijada (martes 13, 1 pm).
  - Fase 4: narrativa de la cuenta y pantallas de contratación que quedan fuera.
  - Fase 5: escenarios que estresan varios puntos de entrada, formato libre (Figma válido) y
    componentes homologados con Beto.
  - Fase 7: formato de las historias de usuario.
- **Modelo:** Club WiFi como tramo del funnel y varios contratos por usuario. La contratación deja de
  estar entre las entradas sin pantalla, porque sus pantallas están en `tp-app-sprint-03`.
- **Decisiones:**
  - Tres abiertas nuevas: narrativa (N-13), contrato nuevo desde cero (N-29) y escenarios y fecha del
    prototipo.
  - Cuatro resueltas por Iván: recorte de la contratación, formato del prototipo, DS homologado en
    una carpeta aparte y revisión de la matriz por Jovani.
- **Enlace y bitácora:** enlace a la sección «Matriz perfiles × momentos» del FigJam y bitácora del 9
  y 12 oct.

En `docs/gaps-rediseno.md`:

- **T-14 (nuevo):** analítica incompleta, que limita los KPI por tipo de usuario.
- **N-29 (nuevo):** varios contratos por usuario, cada contrato nuevo desde cero.
- **Al día:**
  - N-12: Jovani prioriza, negocia y trabaja los MVP con Iván.
  - N-13: narrativa sin dejarla para el final.
  - N-15: dudas sobre la matriz de Hibrids y Club WiFi como tramo.
  - D-02: carpeta aparte y quién aprueba los cambios al DS.

En `docs/roadmap.md`: Iván y Jovani trabajan posibles MVP de toda la app con su ruta de roadmap, y el
repositorio maestro pasa a ser secundario.

## Qué se modificó

- `docs/perfilamiento-progresivo.md`
- `docs/gaps-rediseno.md`
- `docs/roadmap.md`

## Por qué

El documento de seguimiento se quedó en el 9 oct por la mañana. En la revisión de ese viernes y en la
planning del lunes cambiaron el alcance del prototipo, quién lleva la matriz de accesos y el
calendario de la semana. Sin pasarlo a `docs/`, el equipo y Jovani trabajarían con un estado viejo
justo en la semana en que hay que presentar.

Fuente: transcripciones de las dos sesiones, pegadas en el chat (no están guardadas en
`transcripciones_sesiones/`). Lo que dijo Iván se registra como decisión del líder; lo que depende de
negocio sigue abierto.
