Orden: `voz_terron.py <wav>` (narración, clave en GEMINI_API_KEY) -> `terron.py voz <wav>` -> `sonido_terron.py` -> `terron.py tramo <mp4> desde hasta` (cuatro en paralelo: 0, 11.4, 22.8, 34.2, 45.6) -> unir con ffmpeg. `terron.py prueba <carpeta> t...` saca capturas.
Los .py van en `src/`, los .wav, los .json y `m.ttf` (Montserrat de `marca/fuente`, pasada a TTF) en `build/`, y las capas de NEO (`neo_cap.tar` del video 01) en `neo_cap/`. Render: un minuto y medio en 4 núcleos, sin GPU.
Si se graba otra voz, hay que actualizar en `terron.py` los cortes de `VOZ` (desde y hasta de cada frase).
Para reutilizar: `gente` (personitas), `bolas` (átomos, células, arveja, nube de electrones), `globo`, `cubo`, `iris` (entrar en el plano siguiente).
