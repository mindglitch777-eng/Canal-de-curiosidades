# Cómo se hace (estilo radiografía)
- `v.py`: voz con Gemini (la clave va en la variable GEMINI_API_KEY): `python3 v.py Iapetus gemini-3.8-flash-tts g.txt Iapetus.wav`
- `a.py`: corta la voz por frases, las ubica en el tiempo, suma efectos y música; deja `mix.wav` y `w.json` (palabras con tiempos).
- `p.html`: escenas y personajes (three.js). `frame(t)` dibuja el instante t; cada escena es un tramo de tiempo.
- `r.js`: `npm i three`, copiar `three.module.js` y `three.core.js` de `node_modules/three/build/` a esta carpeta, y `node r.js 4` (unos 4 minutos y medio los 43 s). Con segundos al final (`node r.js 4 3.5 12`) saca sólo esos cuadros.
- Final: `ffmpeg -framerate 30 -i f/%04d.jpg -i mix.wav -c:v libx264 -crf 21 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart salida.mp4`

Reutilizable: cuerpo transparente en cualquier pose, pelo que se eriza, partículas con cara (contentas, enojadas, tercas), puerta y enchufe con cara, ciudad con tormenta, llave, rayos.
