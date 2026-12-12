# Instalar · Shorts animados 3D (caricatura)

Todo lo hace Claude por ti. Esto es solo la referencia de lo que ocurre.

## Un solo comando (la primera vez tarda 15–40 min; se puede repetir y sigue donde se quedó)
- **Windows:** `powershell -NoProfile -ExecutionPolicy Bypass -File "<carpeta de la skill>\instalar\instalar.ps1"`
- **Mac:** `bash "<carpeta de la skill>/instalar/instalar.sh"`

El instalador hace, sin pedir contraseña:
1. Copia la skill a `~/.claude/skills/shorts-animados-3d`.
2. Crea su Python 3.12 con las librerías de voz/audio (con uv, sin administrador): `~/.venvs/shorts-animados-3d`.
3. Baja el modelo de Whisper (verifica la voz y marca cada palabra) — ≈1.6 GB.
4. Instala **Node.js** (necesario para el motor Remotion). Si no puede solo, te dice que lo bajes de https://nodejs.org (versión **LTS**) y vuelvas a correr el instalador.
5. Instala las dependencias de **Remotion** (`npm install` en `motor/remotion`) — three.js, postprocessing, etc.
6. Deja `perfil.json` con valores por defecto.

Al final dice **LISTO**, la ruta de `PY` y la de la skill.

## Qué necesitas tener
- **Node.js LTS** (lo instala o te lo pide el instalador). Para el render 3D de Remotion.
- **GPU recomendada:** el render usa WebGL (three.js). Con GPU va mucho más rápido.
- **ffmpeg del sistema** (opcional): solo para el QA cuadro a cuadro `short_qa.py`. El audio del kit ya trae su propio ffmpeg.
- **Voz:** tu voz grabada con el celular (gratis) **o** ElevenLabs (tu voz clonada necesita plan Starter o superior).
- **Disco:** ~6 GB (librerías + Whisper + Node + dependencias de Remotion). Pon `TEMP`/`TMP` en un disco con espacio: cada render de Remotion copia `public/` a la carpeta temporal.

## Rutas
- `PY` (Windows, Git Bash): `"$HOME/.venvs/shorts-animados-3d/Scripts/python.exe"`
- `PY` (Mac): `~/.venvs/shorts-animados-3d/bin/python`
- Motor Remotion: `~/.claude/skills/shorts-animados-3d/motor/remotion` (ahí vive `package.json`; `npm run studio` abre la vista previa).

## Si algo falla
Lee el error y el registro que indica (`~/.club-videos/registro/instalar-shorts-animados-3d.log`), arréglalo y vuelve a correr el instalador: sigue donde se quedó.
