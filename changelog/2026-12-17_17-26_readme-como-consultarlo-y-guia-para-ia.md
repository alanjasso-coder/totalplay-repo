# Guía para consultar el repo y conectar la IA de los invitados

**Fecha:** 2026-12-17 17:26
**Tipo:** Documentación
**Requisitos:** Ninguno

## Qué se hizo

- **`COMO-CONSULTAR.md` (nuevo, en la raíz).** Es la guía paso a paso para los invitados y su IA:
  - Antes de empezar: aceptar la invitación.
  - Tres opciones:
    1. Leer el repo en el navegador, con la tecla `.` para abrir github.dev.
    2. Pedirle a la IA que lo lea. Para una IA que trabaja en la computadora (Claude Code, Codex,
       Cursor, Copilot): iniciar sesión una vez con `gh auth login` y pegarle un texto para que clone
       el repo y responda solo leyendo. Para una IA en el navegador (Claude.ai, ChatGPT): usar el ZIP o
       el conector de GitHub, con el aviso de que algunas solo ven repos donde su app está instalada.
    3. Tener una copia propia con GitHub Desktop, VS Code o Cursor, o la terminal.
  - Qué no trae el repo.
  - Una tabla de «Si algo falla».
  - La regla para quien quiera cambiar algo: rama propia y pull request, nunca directo en `main`.
  - Un aviso de que es material interno y se usa con la IA que la empresa de cada quien permita.
- **`AGENTS.md` (nuevo).** Codex, Cursor y la mayoría de las IA que no son Claude leen este archivo. Remite a
  `CLAUDE.md` como fuente de las instrucciones completas y repite las reglas para quien solo consulta.
- **`CLAUDE.md`, sección nueva «Si solo vienes a consultar»**, al principio. Fija las mismas reglas
  para la IA de quien solo consulta:
  - Solo lectura.
  - Por dónde empezar.
  - Citar la ruta de cada dato y no completar lo que falte.
  - No sacar datos personales del repo.
  - No hace falta seguir el arranque completo de los agentes que trabajan en el repo.
- **`README.md`:**
  - Bajo el título, una liga destacada: «¿Primera vez aquí? Cómo consultar el repo y conectar tu IA».
  - Sección «Cómo consultarlo» en corto: cuatro pasos y una liga a la guía.
  - La fila de transcripciones de «Estructura» aclara que en GitHub solo está el índice.
  - Se quitó un separador `---` duplicado antes de «Licencia».
- **Registro tardío:** esta entrada también cubre la portada nueva del README de esta tarde, que se
  subió sin entrada propia (commit `d126ffb`). La portada presenta el repo como el histórico de trabajo
  de Jeremy Jasso en Totalplay desde septiembre de 2026, con una tabla de diez frentes con su estado y
  sin las secciones de plantilla (requisitos, instalación, variables de entorno y cómo contribuir).

## Qué se modificó

- `COMO-CONSULTAR.md` (nuevo)
- `AGENTS.md` (nuevo)
- `README.md`
- `CLAUDE.md`

## Por qué

El 17 dic se invitó al repo a Jorge Castillo (PO), José Montoya (Manager Design System), J. Tavira
(Product Designer) y Alejandro Serrano (Director de Producto). Jeremy pidió, en la portada, una forma
fácil de clonar el repo y de conectarle su IA.

Como el repo está en una cuenta personal, los invitados tienen permiso de escritura. Las reglas de
solo lectura de `CLAUDE.md` y `AGENTS.md`, y la regla de la rama propia, evitan dos riesgos: que una IA
que solo consulta cambie `main`, y que se detenga la subida automática de los commits de Jeremy.
