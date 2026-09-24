# Enriquecer docs/ con la documentación completa del ecosistema (research, estrategia, tech, marca)

**Fecha:** 2026-09-24 11:20
**Tipo:** Documentación
**Requisitos:** Ninguno (actualización de contexto, no de alcance funcional del MVP)

## Qué se hizo

Se procesaron los 30 PDFs de `Documentación contextual/` (workshops de negocio por módulo,
research/buyer personas, assessment técnico y catálogo de personalización, estrategia de producto
y visión, voz/tono y look&feel) mediante extracción de texto y síntesis en paralelo (5 agentes),
y se incorporó lo relevante a `docs/`. Los `.md` anteriores solo se habían poblado con los 2 `.docx`
originales (rediseño de app y web commerce a alto nivel); esta actualización añade el contexto
real de research, estrategia, tecnología y marca del ecosistema completo, priorizando Web Commerce
como producto operativo de este repo.

## Qué se modificó

- `docs/business.md` — se añadió diagnóstico de negocio con datos reales de Analytics/research
  (adopción, DAU/MAU, percepción de lentitud), visión de "Super App" del ecosistema, perfiles de
  usuario (arquetipos de uso + buyer personas de compra), riesgos y restricciones ampliados.
- `docs/design-system.md` — se pobló con paleta de color real (hex por token), tipografías
  (Manrope/Montserrat), reglas de voz y tono con ejemplos de copy, principios de dark mode,
  ilustración isométrica y el naming del asistente de IA ("Onna"). Se marcaron explícitamente las
  ambigüedades del documento fuente (dos blancos, dos negros, dos lecturas del balance de tono).
- `docs/architecture.md` — se añadió el estado real del backend compartido del ecosistema (sin
  BFF, sin CIAM/CDP, Data Lake parcial) y su implicación directa sobre los requisitos M-02/M-03/
  M-06/M-07 de Web Commerce si comparten servicios de identidad con la app.
- `docs/roadmap.md` — se añadió el roadmap del rediseño de app como sección de contexto
  (sprints, fechas, bloqueos), dejando explícito que la prioridad de ejecución de este repo es
  Web Commerce.
- `docs/prd.md` — se conectó el problema/usuario objetivo con la persona de research real (Luis
  Fernández, Explorador Digital), con datos concretos de adopción/uso de Marketplace, y con la
  matriz de accesos real de la app (`Matriz acceso TP APP - Tipología usuarios.xlsx`, hallada tras
  el primer barrido de PDFs) que confirma que el Explorador puede navegar y agregar al carrito sin
  registrarse, validando el orden de pasos de [FLOW-01].

## Por qué

La documentación de contexto que llegó después de la inicialización del repo es sustancialmente
más rica que los `.docx` originales: incluye research cuantitativo real (focus groups + Analytics),
un assessment técnico honesto del estado del backend, y guías de marca con valores concretos
(hex, tipografías, reglas de copy) que antes estaban marcados como "por definir". Dejarlo sin
incorporar habría significado seguir trabajando con documentos desactualizados frente a lo que el
propio negocio ya documentó. Se prioriza Web Commerce en el detalle operativo por instrucción
explícita del usuario, pero el contexto de ecosistema se documenta porque Web Commerce depende de
decisiones que se toman a ese nivel (sistema de diseño, identidad de cliente, backend).
