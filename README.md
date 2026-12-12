# Shorts animados 3D (caricatura) · con tu voz de ElevenLabs

Skill para **Claude Code** que hace **shorts verticales 9:16** (1080×1920) en el estilo
**«personajes 2D de caricatura en un mundo 3D de colores»**: mundo 3D pintado con líneas de tinta, fondo
desenfocado, cámara que nunca se detiene y luz cálida con bokeh. La imagen se renderiza con **Three.js dentro de
Remotion**; la **voz es la tuya, de ElevenLabs**, sincronizada palabra por palabra.

> Haces el short COMPLETO y lo entregas: guion → voz → escena 3D → render → mezcla → QA → video final.
> Un video a la vez, con tu tema y tu voz.

## Cómo está armada
- **Imagen:** motor Remotion + three.js (`motor/remotion/`), renderiza el video **mudo**.
- **Voz / mezcla / master −14 LUFS:** núcleo de audio del kit (`motor/nucleo/`), con ElevenLabs + Whisper.
- **Puente:** `motor/puente.py` une todo (render mudo → tu voz encima → short final + QA).

```
SKILL.md              las reglas que sigue Claude (léelo primero)
motor/nucleo/         voz (ElevenLabs + Whisper), mezcla, master, QA
motor/herramientas/   ElevenLabs, verificación con Whisper, master de audio
motor/puente.py       voz.wav + palabras.json → render Remotion → tu voz + master → short final
motor/remotion/       motor de imagen (three.js + Remotion)
   src/videos/<n>/     una carpeta por video: la escena 3D en TypeScript
   plantillas/         alejandro (batallas/multitudes) · puente (pueblo/personajes)
referencias/          biblia de estilo + 1.200 cuadros medidos (solo para estudiar el look)
ejemplos/             proyecto de voz de ejemplo (Alejandro Magno)
```

## Requisitos
- **Claude Code** con un plan de pago (recomendado Max).
- **Windows 10/11** o **Mac**. 16 GB de RAM recomendados; **GPU** recomendada (el render usa WebGL/three.js).
- **Node.js LTS** (lo instala el instalador). **Python 3.12** (lo instala el instalador, con `uv`).
- **Voz:** tu voz grabada con el celular (gratis) **o** ElevenLabs (tu voz clonada necesita plan Starter o superior).
- ~6 GB de disco (librerías + Whisper + Node + dependencias de Remotion). Deja espacio en `TEMP`.

## Instalación
1. Descarga esta skill (botón verde **Code → Download ZIP**, o `git clone`), y deja junta toda la carpeta.
2. Abre **Claude Code** y selecciona la carpeta como carpeta de trabajo.
3. Pega esto en el chat:
   > Lee `SKILL.md` de esta carpeta e instálala. Soy principiante: guíame paso a paso.

Claude corre el instalador por ti (no tienes que escribir comandos). Si prefieres hacerlo a mano:

**Windows (PowerShell):**
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "<carpeta>\instalar\instalar.ps1"
```
**Mac:**
```bash
bash "<carpeta>/instalar/instalar.sh"
```

El instalador (15–40 min la primera vez; se puede repetir y sigue donde se quedó): copia la skill a
`~/.claude/skills/shorts-animados-3d`, crea su Python, baja el modelo de Whisper, instala **Node** y las dependencias
de **Remotion** (`npm install`), y deja el perfil por defecto. Al final dice **LISTO** y la ruta de tu Python.
Más detalle en [`INSTALAR.md`](INSTALAR.md).

## Uso
La primera vez, Claude te hace **una sola pregunta**: si quieres voz con IA (ElevenLabs) o tu voz grabada.
Después, para cada video solo dile el tema:

> Hazme un short animado de caricatura sobre **[tu tema]**.

Claude hace todo el flujo (ver `SKILL.md § 1`):
1. Escribe y verifica el **guion** (datos con fuente) y te lo enseña.
2. Genera tu **voz** (ElevenLabs o tu grabación) → `voz.wav` + `palabras.json`.
3. Saca los **cuadros de cada palabra** (`puente.py tiempos`) y escribe la **escena 3D** copiando una plantilla.
4. **Prueba** cuadros sueltos (gratis, mudo) y corrige el look.
5. **Render + voz + master** (`puente.py render`) → `final/<proyecto>.mp4`.
6. **QA** cuadro a cuadro y te entrega el video.

Comandos del puente (los corre Claude; `PY` = el Python que imprime el instalador):
```
PY motor/puente.py <proyecto> tiempos    palabra → cuadro (para la animación) + copia la voz al motor
PY motor/puente.py <proyecto> prueba 0 45 90    cuadros sueltos del render (sin voz)
PY motor/puente.py <proyecto> render     render mudo + tu voz + master → final/<proyecto>.mp4 + QA
PY motor/puente.py <proyecto> qa         QA del short final
```
Para ver la escena en vivo mientras se ajusta: en `motor/remotion/`, `npm run studio`.

## Reglas del estilo (resumen)
- Vertical 9:16, 30 fps. La voz empieza en el cuadro 1–4; el video termina en la última palabra. **Sin intro ni outro.**
- Personajes 2D planos con contorno, en mundo 3D con tinta, fondo desenfocado y luz cálida. Reciben luz/sombra de la escena.
- La **cámara nunca se detiene**; casi sin cortes duros.
- **Sin subtítulos** (salvo que los pidas). La cifra importante va discreta arriba, sin recuadro.
- Datos verificados con fuente. Guion, historia, personajes y voz **siempre tuyos**.
- Un video a la vez. Nada de producción masiva ni canales automatizados.

## Créditos y licencia
El motor de animación (caricatura 2D en mundo 3D con Three.js + Remotion), las plantillas y los cuadros de referencia
provienen de **[claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts)** de Mr omi y de la versión
en español de **Crea con LuisPa**
([shorts-animados-claude](https://github.com/luispablovillasenor-afk/shorts-animados-claude)), licencia **MIT**
(ver [`LICENSE-remotion-mromi`](LICENSE-remotion-mromi)). Los cuadros de `referencias/` son **solo para estudiar el
estilo**: no se copian guiones, personajes ni tomas.

El núcleo de voz/audio/QA (`motor/nucleo/`, `motor/herramientas/`) y el puente (`motor/puente.py`) provienen del kit de
documentales animados del mismo autor.
