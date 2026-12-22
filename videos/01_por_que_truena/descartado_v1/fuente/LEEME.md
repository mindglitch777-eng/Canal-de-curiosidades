Código del piloto descartado. Las capas de NEO y la voz grabada no están en el repositorio: se generan de nuevo con estos pasos.

Orden: `voz.py <modelo.onnx>` → `neo_tomas.py <A|B|H|I|J> neo_cap` → `python -c "import escenas"` para llegan.json → `sonido.py` → `montaje.py tramo ...` (varios en paralelo) → `montaje.py unir ...`.
Carpetas junto a `fuente/`: `build/` (voz.wav, tiempos.json, llegan.json, m.ttf = Montserrat convertida de woff2), `neo_cap/` (lo genera neo_tomas.py), `asr/` (whisper small de sherpa-onnx).
Tiempos de cada plano y de cada golpe: `ritmo.py`. Motor de dibujo reutilizable: `gl.py`. Planos de este video: `escenas.py`.
pip: bpy==5.3.1 moderngl piper-tts sherpa-onnx onnx scipy pillow fonttools brotli. apt: libegl1 libegl-mesa0 libgl1-mesa-dri.
