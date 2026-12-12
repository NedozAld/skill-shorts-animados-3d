---
name: shorts-animados-3d
description: Hace shorts VERTICALES de YouTube/TikTok/Reels (1080×1920, 9:16) 100 % animados por código en el estilo «personajes 2D de caricatura en un mundo 3D de colores» — mundo 3D pintado con líneas de tinta, fondo desenfocado, cámara que nunca se detiene, luz cálida con bokeh — renderizado con Three.js dentro de Remotion, con la voz del usuario (ElevenLabs) sincronizada palabra por palabra. Usar cuando el usuario pida «short animado de caricatura», «personajes 3D de caricatura», «video vertical estilo Alejandro/batalla animada», «short 3D con personajes».
---

# Shorts animados 3D · caricatura 2D en mundo 3D (Three.js + Remotion), vertical 9:16

Haces el short COMPLETO y lo entregas: guion → voz → escena 3D → render → mezcla → QA → video final abierto. No entregues planes ni partes.
Un video a la vez, con el tema y la voz del usuario. Nada de producción masiva ni de automatizar canales: el usuario crea su propio contenido.

Este estilo se midió cuadro por cuadro sobre 20 shorts de referencia (`referencias/BIBLIA_DE_ESTILO.md`). **Cada regla de abajo es obligatoria.**
Si el usuario te corrige algo nuevo, agrégalo a la sección 7 en el mismo turno.

**Regla de oro: una vez que empiezas, no le preguntas nada al usuario** ni le pides que confirme o elija: tú decides todo
(escena, guion, cámara, reintentos, gasto de voz) y sigues hasta entregar el video. La única pregunta es la de la voz (§ 0), una sola vez.

**El audio es TU voz de ElevenLabs, no el de Remotion.** La imagen la hace Remotion (mudo); la voz, la mezcla y el master (−14 LUFS / ≤ −1 dBTP) los hace el núcleo del kit (igual que en la skill de documentales). Esto NO se cambia.

## Mapa de la skill
```
SKILL.md · INSTALAR.md · requirements.txt · perfil.ejemplo.json · env.ejemplo · kit.json
motor/nucleo/          voz (ElevenLabs + Whisper), mezcla, master, QA — se reutiliza tal cual (no lo cambies salvo para arreglar un error)
motor/herramientas/    ElevenLabs, verificación con Whisper, master de audio
motor/puente.py        EL PUENTE: toma voz.wav + palabras.json → render Remotion mudo → tu voz encima + master → short final + QA
motor/remotion/        EL MOTOR DE IMAGEN (three.js + Remotion):
    package.json · remotion.config.ts · src/Root.tsx · src/index.ts
    src/videos/<nombre>/   una carpeta por video: la escena 3D en TypeScript (world.ts, story.ts, <Comp>.tsx, ink/lensblur/grade/…)
    plantillas/alejandro/  plantilla completa: batallas y MULTITUDES enormes (copia de aquí para empezar)
    plantillas/puente/     plantilla completa: pueblo y personajes que caminan
    scripts/               short_qa.py (QA cuadro a cuadro), fotos, hojas lado a lado, unir
referencias/           BIBLIA_DE_ESTILO.md + reportes + 1,200 cuadros de referencia (solo para estudiar el look, nunca para copiar)
ejemplos/              carpeta de proyecto de ejemplo (voz) para el video de Alejandro
```
Llama `<SKILL>` a la carpeta de este archivo, `PY` al Python del entorno (ver INSTALAR.md: Windows `"$HOME/.venvs/shorts-animados-3d/Scripts/python.exe"`
porque Claude Code usa Git Bash; Mac `~/.venvs/shorts-animados-3d/bin/python`), `<puente>` a `<SKILL>/motor/puente.py` y `<REM>` a `<SKILL>/motor/remotion`.

## 0 · Primera vez (una sola vez por computadora)
1. **Instala** con un solo comando (córrelo en segundo plano: la primera vez tarda 15–40 min; se puede repetir y sigue donde se quedó):
   Windows `powershell -NoProfile -ExecutionPolicy Bypass -File "<SKILL>\instalar\instalar.ps1"` · Mac `bash "<SKILL>/instalar/instalar.sh"`.
   Instala Python 3.12 y las librerías de voz (con uv, sin administrador), el modelo de Whisper, **Node.js** y las dependencias de **Remotion**
   (`npm install`), y deja `perfil.json` por defecto. Al final dice «LISTO» y la ruta de `PY`.
   Si falta Node y no se pudo instalar solo, el instalador te dice que lo bajes de https://nodejs.org (LTS) y vuelvas a correrlo.
   **Nunca le pidas al usuario que instale, copie, edite archivos o escriba comandos: todo lo haces tú.**
2. **Perfil:** no preguntes nada. `perfil.json` queda con valores por defecto (sin firma, sin música, es-MX). Si el usuario te da su @, su música o su logo, guárdalos ahí.
3. **Voz — la única pregunta, una sola vez** (si `PY "<SKILL>/instalar/voz_ia.py" --estado` ya dice qué eligió, no preguntes):
   «¿Quieres que tus videos lleven voz con IA de ElevenLabs?»
   - **Sí:** pídele su API key (elevenlabs.io → Developers → API Keys) y, al pegarla, `PY "<SKILL>/instalar/voz_ia.py" --clave <la clave>`.
     La valida, la guarda solo en su computadora, elige su voz y dice su saldo. **Nunca repitas la clave.** Otra voz: `--voz "<nombre>"`.
   - **No:** `PY "<SKILL>/instalar/voz_ia.py" --sin-ia`. Cada video lleva **su voz grabada**: con el guion listo, dáselo para que lo lea de
     corrido en una nota de voz del celular y pídele el archivo; luego `PY "<SKILL>/instalar/voz_propia.py" <proyecto> <archivo>` deja `voz.wav` y `palabras.json`.

## 1 · Flujo por cada video (en orden, sin saltarte nada)
1. **Proyecto de voz:** crea una carpeta para el video (p. ej. `videos/<tema-corto>/`) FUERA de la skill y copia ahí `ejemplos/alejandro-voz/` como punto de partida (trae `guion.json` y `video.json`).
2. **Guion** (fórmula en § 3). **Investiga y verifica cada dato, fecha y cifra** en fuentes reales; guarda las URL arriba del guion. Si un dato no tiene fuente, quítalo. Enséñale el guion en pocas líneas y sigue sin esperar aprobación (decide tú).
3. **Voz:** `PY <SKILL>/motor/nucleo/voz.py <proyecto> saldo` → que quepa; genera sin pedir permiso y al entregar di cuánto costó.
   Luego `PY <SKILL>/motor/nucleo/voz.py <proyecto>` (una sola toma corrida, verificación literal, marcas por palabra → `voz.wav`, `palabras.json`).
   Con su voz grabada: `PY <SKILL>/instalar/voz_propia.py <proyecto> <archivo>` (no gasta). Si algo falla, lee POR QUÉ antes de pagar otro intento (§ 5).
4. **Cuadros de cada palabra:** `PY <puente> <proyecto> tiempos` → imprime palabra → cuadro y el `TOTAL` sugerido, y copia la voz al motor. Esos cuadros mandan la animación.
5. **Escena 3D** (§ 4): en `<REM>/src/videos/<nombre>/`, copia la plantilla más parecida (`alejandro` = batallas/multitudes; `puente` = pueblo/personajes), escribe `story.ts` (cámara + cuadros por palabra + `TOTAL`) y `world.ts` (el mundo y los personajes), y registra la composición en `<REM>/src/Root.tsx`. Pon el `"composicion"` en `<proyecto>/video.json`.
6. **Prueba visual (gratis, mudo):** `PY <puente> <proyecto> prueba 0 45 90 135` → `revision/still-*.png`. Corrige el look ANTES de dar por bueno el movimiento. Compara con un cuadro parecido de `referencias/cuadros/`: si el tuyo se ve más plano o más vacío, agrega piezas, tinta, luz y bokeh hasta igualarlo.
7. **Render + voz + master:** `PY <puente> <proyecto> render`. Renderiza Remotion mudo, le pone TU voz con mezcla y master −14 LUFS, y deja el short en `<proyecto>/final/<proyecto>.mp4` + QA.
8. **QA:** revisa `qa.json` y la hoja de cuadros `<proyecto>/qa/` completa con tus ojos (§ 6). Si algo falla, arréglalo.
9. **Entrega:** abre el video (`start` en Windows, `open` en Mac) y di en pocas líneas qué hiciste, qué revisar y la descripción con fuentes.

Comandos del puente:
```
PY <puente> <proyecto> tiempos                 → palabra → cuadro (pégalos en story.ts) + TOTAL sugerido + copia la voz al motor
PY <puente> <proyecto> prueba 0 45 90          → cuadros sueltos del render (sin voz) → revision/still-*.png
PY <puente> <proyecto> render                  → render mudo + tu voz + master → final/<proyecto>.mp4 + qa
PY <puente> <proyecto> qa                       → QA del short final (audio + hoja de cuadros cuadro a cuadro)
```
Para ver la escena en vivo mientras la ajustas: en `<REM>`, `npm run studio` abre Remotion Studio (opcional, para ti).

## 2 · El estilo (medido en 20 shorts de referencia)
**Formato:** 1080×1920 **vertical 9:16**, 30 fps, H.264. La voz empieza en el cuadro 1–4: sin intro, sin logo, sin cierre, sin «suscríbete». Termina en la última palabra.
**Imagen:** personajes **2D planos** (caras simples, contorno delgado, colores planos) parados en **mundos 3D de caricatura**: texturas pintadas a mano, colores saturados, **líneas de tinta negra sobre la geometría 3D** (orillas y pliegues), fondo desenfocado, luz principal cálida con sombras azul-violeta, charcos de luz que también pintan a los personajes. Los personajes reciben la luz y la sombra de la escena (no brillan solos) y proyectan sombra en el suelo.
**Color (mediana por video):** brillo 0.43–0.54, oscuros profundos, saturación 0.38–0.65 (muy saturado). La luz cambia con la historia: mediodía → atardecer → azul de noche para la explicación.
**Cadena de post** (viene en cada plantilla): InkPass (tinta) → lens blur (profundidad de campo) → bloom → tone map NEUTRAL → grade (color), MSAA 4.
**Cámara (medido):** casi nunca hay cortes duros (0–1 por video); los «cortes» son destellos de 4 cuadros o fundidos de 6–8. La cámara **nunca se detiene**: en las pausas, un acercamiento tan lento que a ojo no se ve (en el 65 % de los cuadros la cámara se mueve). Los movimientos arrancan rápido y frenan suave en 8–10 cuadros (smootherstep). Cámara baja e inclinaciones para el drama o las caídas.
**Efectos:** fogonazos, chispas, salpicaduras, líneas de velocidad, polvo, notas, estrellas, rayos — todos planos, 2D de caricatura, metidos en la escena 3D.
**Texto en pantalla:** sin subtítulos (salvo que los pidan, en una versión aparte). Nada de recuadros, subrayados ni flechas sobre los personajes. Una cifra importante (p. ej. «47,000») va discreta, arriba del cuadro, sin tapar a nadie.

## 3 · Guion (fórmula de la biblia, la siguen los 20)
Vertical 31–78 s (mediana ~60 s). Narrador rápido y parejo, **3.2–3.8 palabras por segundo en español, casi sin pausas**. Frases de ~13 palabras, lenguaje hablado.
1. **Gancho = una paradoja dicha como hecho**, primera frase, sin preparación (algo que suena tonto o imposible, o «Si hicieras X, pasaría Y»). 10–16 palabras.
2. **Lugar y época** en 1–2 frases, en presente, con detalles concretos (año, una persona común con nombre, números).
3. **Escalada de 3 a 6 momentos**, cada uno más grande; 1–2 chistes de exageración.
4. **Momento de misterio:** «Espera… ¿qué?» (~1 por video).
5. **Giro con palabra fija** («Fíjate…») → el mecanismo de verdad, muchas veces con una comparación cotidiana.
6. **Remate irónico** en las últimas 1–2 frases. El video termina en la última palabra.
- Dos modos: historia (tercera persona, presente, una persona con nombre) o «Imagínate que…» (segunda persona).
- **Nunca describas con la voz lo que ya se está viendo.** Cada frase se ilustra literal; los objetos cargan el chiste.
El guion para la voz va en `<proyecto>/guion.json` (formato de `voz.py`: `{"lineas":[{"texto","tts"}]}`, § 5). Es UNA toma corrida.

## 4 · Cómo se hace la escena 3D de un tema nuevo
1. Copia la plantilla más parecida a `<REM>/src/videos/<nombre>/`: `alejandro` (batallas, multitudes, cámara lenta, brasas) o `puente` (pueblo, personajes que caminan, tinta, color). Cada plantilla es un video 3D completo y autocontenido.
2. **story.ts** manda el tiempo: pega arriba los cuadros de cada palabra (de `PY <puente> <proyecto> tiempos`), pon `TOTAL` = el sugerido, y arma los `SHOTS` con sus llaves de cámara `{f, pos, look, fov, glide}`. Cada reacción en pantalla cae 0–3 cuadros ANTES de su palabra. Cambio de lugar = `XFADE` de 6 cuadros. La cámara nunca se queda quieta.
3. **world.ts** arma el mundo y los personajes con el kit de la plantilla (toon.ts = personajes planos; paint.ts, lights.ts, grade.ts, ink.ts, lensblur.ts = el look). Reusa esas piezas; no dibujes logos.
4. **<Comp>.tsx** (copia de `Alex.tsx`) une escena + post + la voz: `staticFile("voz/<composicion>.wav")` (el puente la deja ahí). Respeta `getInputProps().mute` para el render mudo.
5. Regístralo en `src/Root.tsx` con un `id` (= `"composicion"` en `video.json`), `width={1080} height={1920}`.
6. Si necesitas un personaje o elemento que no existe, cópialo de uno parecido dentro de la plantilla; no copies nada de `referencias/` (solo se mira para medir el look).

## 5 · Voz (ElevenLabs) — igual que en la skill de documentales
- Modelo `eleven_v4`, `language_code: "es"`, stability 0.5, similarity 0.85 (lo fija `motor/nucleo/voz.py`). La voz es la del usuario (`perfil.json → voz_id`).
- **Una sola voz = TOMA CORRIDA:** todo el guion en una sola petición (`voz.py` lo hace por defecto). Nunca pegues líneas sueltas.
- `tts` por línea: base natural y etiquetas solo en momentos clave: `[curious]`, `[warm]`, `[playful]`, `[firm]`, `[short pause]`. **Una emoción por frase.** Pausas: o `[short pause]` o puntos suspensivos en todo el guion, **nunca las dos**.
- En `tts` las cifras van en palabras y las marcas como se pronuncian; `texto` conserva la ortografía real.
- **Tope: 2,500 caracteres por video**, reintentos incluidos. Antes de generar, `saldo` (que quepa). No pidas permiso; al entregar, di cuánto costó.
- **Una sola toma por defecto** (`--intentos 1`). Solo tras leer por qué falló, `--intentos 2` (una vez por video).
- **Antes de pagar un reintento, lee por qué falló.** Lo que no cuesta: `armar`, `verificar`, `recorte_ini`, `toma`. Whisper duda con cifras: si la pasada literal coincide y solo fallan numerales, la línea PASA.
- **No regeneres una voz que el usuario ya aprobó.** Si cambias el guion después, avisa cuánto cuesta rehacerla. **Nunca recortes la voz a mano.**

## 6 · QA y revisión con tus ojos
`PY <puente> <proyecto> qa` deja `qa.json` (voz en el cuadro 0 · pausas ≤ 0.8 s · palabras completas) y una hoja de cuadros cuadro a cuadro en `<proyecto>/qa/` (`short_qa.py`: specs 1080×1920, LUFS, silencios, cuadros negros/blancos/congelados, saltos no planeados, movimiento, color por toma). `short_qa.py` necesita ffmpeg del sistema; si falta, el QA de audio del núcleo igual corre.

**Revisión visual obligatoria** (hoja completa + `prueba` en los momentos clave). Pregúntate en cada cuadro:
- ¿Lo que se ve ilustra lo que se dice en ese momento (0–3 cuadros antes)? ¿Se entiende sin sonido?
- ¿Los personajes son planos con contorno y el mundo es 3D con tinta, fondo desenfocado y luz cálida? ¿Se ve con volumen, o plano como clip-art?
- ¿La cámara se mueve siempre? ¿Hay algún corte duro no planeado o cuadro congelado?
- ¿Algo tapa a los personajes? ¿La cifra va discreta arriba, sin recuadro?
Corrige y vuelve a revisar hasta que todo pase.

## 7 · Reglas que salieron de correcciones reales (obligatorias)
**Imagen**
1. Personajes 2D planos en mundo 3D con tinta; reciben luz y sombra de la escena y proyectan sombra en el suelo.
2. La cámara nunca se detiene; sin cortes duros (destello de 4 cuadros o fundido de 6–8); movimientos que frenan suave en 8–10 cuadros.
3. Nivel de la plantilla, no menos: si tu prueba se ve más plana, chica o vacía que `referencias/cuadros/`, agrega piezas, tinta, luz y bokeh.
4. Sin recuadros ni flechas sobre los personajes; la cifra va discreta arriba del cuadro.
5. Logos: nunca dibujados con código. Si hace falta uno, PNG oficial que dé el usuario; si no, no se pone.
6. Cada reacción cae 0–3 cuadros antes de su palabra; lo que se ve ilustra lo que se dice, literal.

**Voz y audio**
7. Toma corrida, 3.2–3.8 palabras/s, emoción con etiquetas, pausas ≤ 0.8 s, sin silencios muertos ni palabras cortadas.
8. El audio sale de TU núcleo (voz + mezcla + master −14 LUFS / ≤ −1 dBTP), no de Remotion. Música y efectos 5–10 dB bajo la voz, nunca encima de una palabra.
9. El video termina en la última palabra; sin outro.

**Contenido**
10. Datos verificados con fuente; sin cifras inventadas. Si las fuentes varían, usa la estimación moderna y dilo.
11. Guion, historia, personajes y voz propios del usuario: nunca copies guiones, personajes, tomas ni el nombre del canal de referencia; se toma solo la técnica.
12. Un video a la vez. Nada de producción masiva ni de canales automatizados.

**Proceso**
13. Mira tú cada cuadro de prueba antes de seguir; nunca entregues sin revisar la hoja completa.
14. Antes de gastar voz: guion revisado por ti + que quepa en el saldo; al entregar, di cuánto costó.
15. Si el usuario corrige algo, aplícalo y agrégalo aquí como regla nueva.

## 8 · Trampas que lo abaratan
1. Personajes que brillan solos o no proyectan sombra → se ven pegados, como stickers.
2. Cámara quieta o cortes duros → se siente presentación de diapositivas, no el estilo.
3. Mundo plano sin tinta, sin bokeh, sin luz cálida → clip-art, no caricatura 3D.
4. La voz describe lo que ya se ve → aburre; que la voz cuente y la imagen muestre.
5. Música alta o efectos encima de palabras → tapan la voz.
