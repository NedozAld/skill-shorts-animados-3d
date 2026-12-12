"""Núcleo de audio/voz/QA reutilizado por el puente (puente.py).

Esta skill usa el motor de animación Remotion (three.js) para la imagen; del núcleo solo se reutiliza la voz
(ElevenLabs + Whisper), la mezcla + master −14 LUFS y el QA de audio. Los módulos de dibujo por canvas del kit
original NO están aquí.
"""
from . import tiempo, rutas, audio, qa   # noqa: F401
from .audio import RelojMusical, midi, acorde, mezclar, montar  # noqa: F401
