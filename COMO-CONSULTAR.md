# Cómo consultar el repo y conectar tu IA

Guía corta para quien recibió invitación al repo de trabajo de Jeremy Jasso en Totalplay. Elige una de
las tres opciones. Ninguna pide saber programar.

> **Antes de empezar: acepta la invitación.** Te llegó un correo de GitHub que dice que te invitaron a
> colaborar. Acéptala ahí o en <https://github.com/alanjasso-coder/totalplay-repo/invitations>. Si no
> tienes cuenta de GitHub, créala con ese mismo correo. El repo es privado: hasta que aceptes, GitHub
> dirá que no existe.

---

## Opción 1 · Leerlo en el navegador (lo más fácil)

1. Abre <https://github.com/alanjasso-coder/totalplay-repo>.
2. La portada tiene la tabla de frentes: login, registro, financiamiento, sellers, categorías y más.
   Cada fila lleva a su carpeta, y cada carpeta tiene un `README.md` que explica qué hay dentro.
3. Para buscar en todos los archivos, presiona la tecla `.` (punto) dentro del repo. Se abre el editor
   web de GitHub, con buscador y árbol de archivos, sin instalar nada.

---

## Opción 2 · Que tu IA lo lea por ti

### Si tu IA trabaja en tu computadora (Claude Code, Codex, Cursor, Copilot en VS Code…)

1. **Una sola vez, inicia sesión de GitHub en tu computadora.** Lo más fácil es instalar
   [GitHub CLI](https://cli.github.com/) y correr esto en la terminal:

   ```bash
   gh auth login
   ```

   Elige `GitHub.com` → `HTTPS` → `Login with a web browser` y confirma en el navegador. Si usas Cursor
   o VS Code, también sirve iniciar sesión de GitHub desde el editor.

2. **Pégale esto a tu IA:**

   > Clona el repo privado `alanjasso-coder/totalplay-repo` de GitHub; ya acepté la invitación. Usa
   > `gh repo clone alanjasso-coder/totalplay-repo` si tengo GitHub CLI con sesión; si no,
   > `git clone https://github.com/alanjasso-coder/totalplay-repo.git`. Si pide credenciales, dime cómo
   > iniciar sesión, pero no me pidas la contraseña ni el token en el chat. Después lee `README.md` y
   > `AGENTS.md`, y respóndeme solo leyendo: no cambies archivos ni hagas commit o push. Cita la ruta
   > de donde sacas cada dato.

3. **Pregúntale lo que necesites.** Por ejemplo:
   - «¿Qué quedó pendiente en login y registro?»
   - «Resume los hallazgos 🔴 y 🟡 de la auditoría del 17 dic.»
   - «¿Qué se le entregó a TI de sellers y cuándo?»
   - «¿En qué estado está el financiamiento con Préstamo Totalplay?»

Tu IA encuentra sola las reglas para consultar sin tocar nada. Claude las lee en `CLAUDE.md` y la
mayoría de las demás (Codex, Cursor…) en `AGENTS.md`.

### Si tu IA está en el navegador (Claude.ai, ChatGPT…)

- **Lo rápido:** descarga el ZIP con el botón verde **Code → Download ZIP**. Pesa cerca de 500 MB, así
  que descomprímelo y súbele a tu IA solo la carpeta del tema y el `README.md`. Por ejemplo, para login
  y registro: `portal-web/30-acceso-y-cuenta/`.
- **Con conector:** Claude.ai (botón «+» → GitHub) y ChatGPT (conector de GitHub) pueden leer repos
  después de conectar tu cuenta. Algunas solo muestran los repos de cuentas donde está instalada su app
  de GitHub. Si este no aparece, usa el ZIP o avísale a Jeremy.
- Agrega a tu pregunta: «Responde solo con lo que está en estos archivos y cita la ruta de cada dato».

> Es material interno de Totalplay: úsalo con la IA que tu empresa permita para ese tipo de
> información.

---

## Opción 3 · Tener tu propia copia

| Cómo | Para clonarlo | Para traer lo nuevo |
|---|---|---|
| [GitHub Desktop](https://desktop.github.com/), sin terminal | *File → Clone repository* → pestaña *GitHub.com* → `alanjasso-coder/totalplay-repo` → *Clone* | *Fetch origin* y luego *Pull origin* |
| VS Code o Cursor | `Cmd+Shift+P` (`Ctrl+Shift+P` en Windows) → *Git: Clone* → *Clone from GitHub* → elige el repo | Botón de sincronizar, abajo a la izquierda |
| Terminal | `gh repo clone alanjasso-coder/totalplay-repo` | `git pull` |

Con git a secas (`git clone https://github.com/alanjasso-coder/totalplay-repo.git`), GitHub ya no
acepta la contraseña de la cuenta. Inicia sesión antes con `gh auth login`.

---

## Qué no vas a encontrar

- **Los videos pesados** de `Presentación líderes 2026/`. Los 3 vigentes están en el
  [release «Videos vigentes»](https://github.com/alanjasso-coder/totalplay-repo/releases/tag/videos-2026-12-17), en la pestaña Releases del repo; las versiones intermedias no se subieron.
- **Los mismos archivos pesados, en el Drive del equipo.** Los 3 videos vigentes, 2 videos 4K y los 4 PDF de
  Hibrids están también en [Totalplay Marketplace · Drive del equipo](https://drive.google.com/drive/folders/1s8CXZNJuCamkxvNM3yvLXL5d0V-ztKBB),
  en la misma ruta que tendrían en el repo. Si el enlace no abre, pide acceso a Jorge Castillo.
- **Los PDFs de Hibrids de más de 100 MB.** Están en el Drive; el índice dice cuáles son:
  [`fuentes/documentacion-contextual/_indice.md`](./fuentes/documentacion-contextual/_indice.md).
- **Los diseños.** Viven en Figma; el repo guarda las notas, fichas, capturas y la liga a cada archivo.

Las **transcripciones de las sesiones sí están**, completas, en
[`fuentes/transcripciones/`](./fuentes/transcripciones/_indice.md). Son conversaciones internas: no las
copies a otros servicios. El índice dice de qué trata cada una y a qué frente alimenta.

---

## Si algo falla

| Ves | Qué hacer |
|---|---|
| «404» o «Repository not found» | Aún no aceptas la invitación, o entraste con otra cuenta de GitHub. |
| La terminal pide usuario y contraseña | Corre `gh auth login` y vuelve a clonar. |
| Tu IA quiere hacer commit o push | Dile que no: solo consulta. Si necesitas un cambio, lee el apartado siguiente. |
| No encuentras un archivo que alguien citó | Puede ser de los que no se suben (ver arriba: videos y PDFs grandes), o ser más nuevo que tu copia: trae lo nuevo. |

---

## Si vas a cambiar algo

Tu invitación permite escribir, pero el repo es el histórico de Jeremy. Avísale antes, trabaja en una
rama propia y abre un pull request. No subas directo a `main`.
