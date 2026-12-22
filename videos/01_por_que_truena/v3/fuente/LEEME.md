Orden: `voz_corto.py` (narración, clave en GEMINI_API_KEY) -> `corto.py voz <wav>` -> `sonido_corto.py` -> `corto.py tramo <mp4> desde hasta` (cuatro en paralelo) -> unir con ffmpeg. Los .py van en `src/`, los .wav y .json en `build/` y las capas de NEO (`../../neo_capas/neo_cap.tar`) en `neo_cap/`. Render: 3 minutos en 4 núcleos, sin GPU.


Los WAV no están en el repositorio por peso: la voz se genera de nuevo con `voz_corto.py`, y la música y los efectos con `sonido_corto.py`.
