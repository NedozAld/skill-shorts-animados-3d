#!/usr/bin/env python
"""Puente VOZ ↔ MOTOR: conecta tu voz de ElevenLabs (voz.wav + palabras.json, del núcleo del kit) con el motor
de animación Remotion + three.js (caricatura 9:16), y hace la mezcla y el master con TU núcleo de audio.

El motor Remotion renderiza el video MUDO (vertical 1080×1920). Después este puente pone tu voz encima con
`nucleo/audio.py` (mezcla + música/SFX opcionales + master −14 LUFS / ≤ −1 dBTP) y monta el audio. Tu voz manda:
el audio del short NO sale de Remotion, sale de tu núcleo.

  python puente.py <proyecto> tiempos                 → lista palabra → cuadro (para pegar en story.ts) y revisa que la voz cubra el video
  python puente.py <proyecto> render                  → render mudo Remotion + tu voz + master → <proyecto>/final/<proyecto>.mp4 + qa
  python puente.py <proyecto> prueba 0 60 120         → cuadros sueltos del render (sin voz) → <proyecto>/revision/*.png
  python puente.py <proyecto> qa                       → QA del video final (audio con tu núcleo + hoja de cuadros)

<proyecto>/ (una carpeta por video, FUERA de la skill) contiene:
  voz.wav, palabras.json        → los deja el núcleo (voz_ia.py / voz_propia.py + nucleo/voz.py)
  video.json                    → {"composicion": "Alejandro", "fps": 30, "musica": null, "sfx": []}
      composicion = el id que registraste en motor/remotion/src/Root.tsx para este video
      musica (opcional) = cfg para nucleo.audio.musica_bajo_voz; sfx (opcional) = [{"f":cuadro,"sfx":"whoosh","vol":0.5}]
"""
import json, math, os, shutil, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REMOTION = AQUI / "remotion"
NUC = AQUI / "nucleo"
sys.path.insert(0, str(AQUI))
from nucleo import audio as A, qa as Q            # noqa: E402
from nucleo.rutas import FF, leer_texto           # noqa: E402

COLA = 0.40                                        # s tras la última palabra (regla del estilo: termina en la última palabra)


def _npx():
    """npx de Node; en Windows suele ser npx.cmd. Error claro si falta Node."""
    for exe in ("npx.cmd", "npx"):
        if shutil.which(exe):
            return exe
    raise SystemExit("No encuentro Node/npx. Instala Node (ver instalar/) antes de renderizar el motor Remotion.")


class Proyecto:
    def __init__(self, ruta):
        self.proy = Path(ruta).resolve()
        self.cfg = json.loads(leer_texto(self.proy / "video.json")) if (self.proy / "video.json").exists() else {}
        self.comp = self.cfg.get("composicion") or self.proy.name
        self.fps = int(self.cfg.get("fps", 30))
        pal = self.proy / "palabras.json"
        self.palabras = json.loads(leer_texto(pal)) if pal.exists() else None
        self.voz = self.proy / "voz.wav"
        self.tiene_voz = self.palabras is not None and self.voz.exists()
        if self.tiene_voz:
            self.fin_s = self.palabras[-1]["e"] + COLA
        else:
            self.fin_s = None

    def copiar_voz_al_motor(self):
        """Deja voz.wav donde el componente la lee: motor/remotion/public/voz/<composicion>.wav."""
        dst = REMOTION / "public" / "voz" / f"{self.comp}.wav"
        dst.parent.mkdir(parents=True, exist_ok=True)
        if self.voz.exists():
            shutil.copyfile(self.voz, dst)
        return dst


def cmd_tiempos(P):
    if not P.palabras:
        raise SystemExit("No hay palabras.json: primero genera la voz con el núcleo (nucleo/voz.py).")
    print(f"// palabras (cuadros a {P.fps} fps) — pégalas arriba de story.ts y pon cada reacción 0–3 cuadros antes de su palabra:")
    linea = []
    for w in P.palabras:
        linea.append(f"{w['w']} {int(round(w['s'] * P.fps))}")
        if len(linea) >= 6:
            print("//  " + " · ".join(linea)); linea = []
    if linea:
        print("//  " + " · ".join(linea))
    total = int(math.ceil(P.fin_s * P.fps))
    print(f"\nTOTAL sugerido en story.ts: export const TOTAL = {total};  // = ceil(({P.palabras[-1]['e']:.2f}s + {COLA}s) * {P.fps})")
    dst = P.copiar_voz_al_motor()
    print(f"voz copiada al motor: {dst.relative_to(REMOTION)}  → en el componente usa staticFile(\"voz/{P.comp}.wav\")")


def _render_mudo(P, salida):
    """Renderiza el video MUDO con Remotion (mute:true salta el <Audio> del componente)."""
    P.copiar_voz_al_motor()
    npx = _npx()
    props = json.dumps({"mute": True})
    cmd = [npx, "remotion", "render", "src/index.ts", P.comp, str(salida),
           "--props", props, "--muted", "--log=error"]
    print("Render Remotion (mudo):", P.comp, "→", salida.name)
    r = subprocess.run(cmd, cwd=str(REMOTION))
    if r.returncode:
        raise SystemExit("Remotion falló. Revisa que hiciste `npm install` en motor/remotion y que la composición existe en src/Root.tsx.")


def _dur_s(video):
    try:
        return Q.duracion(video)
    except Exception:
        return None


def cmd_prueba(P, frames):
    """Cuadros sueltos del render para revisar el look antes de la voz (usa `remotion still`)."""
    P.copiar_voz_al_motor()
    npx = _npx(); rev = P.proy / "revision"; rev.mkdir(exist_ok=True)
    for f in frames:
        out = rev / f"still-{int(f)}.png"
        cmd = [npx, "remotion", "still", "src/index.ts", P.comp, str(out),
               "--frame", str(int(f)), "--props", json.dumps({"mute": True}), "--log=error"]
        subprocess.run(cmd, cwd=str(REMOTION), check=False)
        print(out)


def cmd_render(P):
    if not P.tiene_voz:
        print("OJO: sin voz.wav/palabras.json se renderiza el video MUDO (prueba). Genera la voz con el núcleo para el short final.")
    final_dir = P.proy / "final"; final_dir.mkdir(exist_ok=True)
    salida = final_dir / f"{P.proy.name}.mp4"
    T = P.proy / ".render"; T.mkdir(exist_ok=True); mudo = T / "mudo.mp4"
    _render_mudo(P, mudo)
    if not P.tiene_voz:
        shutil.copyfile(mudo, salida)
        print("Video mudo (prueba):", salida)
        return cmd_qa(P)
    fin_s = P.fin_s
    dv = _dur_s(mudo)
    if dv and abs(dv - fin_s) > 0.5:
        print(f"AVISO: el video dura {dv:.2f}s y la voz {fin_s:.2f}s. Ajusta TOTAL en story.ts para que coincidan (ver `tiempos`).")
    mezcla = T / "mezcla.wav"
    info = A.mezclar(mezcla, fin_s, voz=P.voz, palabras=P.palabras,
                     eventos=P.cfg.get("sfx", []), musica=P.cfg.get("musica"))
    lu, tp = A.montar(mudo, mezcla, salida)
    info.update(lufs=lu, dbtp=tp)
    (P.proy / "audio-info.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Master: {lu} LUFS, {tp} dBTP · {info.get('efectos')} efectos · música {info.get('musica')}")
    print("Short final:", salida)
    cmd_qa(P)


def cmd_qa(P):
    salida = P.proy / "final" / f"{P.proy.name}.mp4"
    if not salida.exists():
        raise SystemExit("No hay video final todavía: corre `render` primero.")
    out = P.proy / "qa"; out.mkdir(exist_ok=True)
    short_qa = REMOTION / "scripts" / "short_qa.py"
    subprocess.run([sys.executable, "-I", str(short_qa), str(salida), str(out)], check=False)
    rep = {"video": str(salida), "duracion_s": round(_dur_s(salida) or 0, 2)}
    if P.tiene_voz:
        rep["voz_cuadro_0"] = Q.voz_en_cuadro_0(P.voz, salida, P.palabras)
        rep["pausas"] = Q.pausas_y_cierre(P.voz, P.palabras, P.fin_s)
        rep["palabras_completas"] = Q.palabras_completas(P.voz, P.palabras)
    rep["ok"] = all(v.get("ok", True) for v in rep.values() if isinstance(v, dict))
    (P.proy / "qa.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print("QA:", P.proy / "qa.json", "· hoja de cuadros en", out)


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__); sys.exit(1)
    P = Proyecto(a[0]); cmd = a[1]
    if cmd == "tiempos":
        cmd_tiempos(P)
    elif cmd == "prueba":
        cmd_prueba(P, [float(x) for x in a[2:]] or [0])
    elif cmd == "render":
        cmd_render(P)
    elif cmd == "qa":
        cmd_qa(P)
    else:
        print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
