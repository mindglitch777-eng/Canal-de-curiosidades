# Cómo se hacen los videos 43, 44 y 45 (radiografía)
`base/` es común a los tres. El motor (cuerpo, luces, piel) es `p.html` del video 42.

1. Carpeta de trabajo `/tmp/v/` con `base/` y una carpeta por video (`43/`, con lo que hay en `fuente/`). En `/tmp/w/`, el contenido de `42_patada_de_la_puerta/fuente/` más `three.module.js` y `three.core.js` (de `npm i three`). `base/arma.py` lee de ahí el motor.
2. Voz: `v.py` del 42 (clave en GEMINI_API_KEY). `alinea.py` corta por frases y deja `seg.json`.
3. `python3 base/mezcla.py 43`: ubica frases, música y los efectos de `fx.py`; deja `mix.wav` y `w.json` (F[i] = comienzo de la frase i).
4. `python3 base/arma.py 43`: junta motor + `base/comun.js` + `43/escena.js` en `43/p.html`.
5. `node base/r.js 43 4` dibuja todo (unos 4 minutos); con segundos al final saca sólo esos cuadros en `43/t/`.
6. ffmpeg como en el 42. `python3 base/oir.py video.mp4` transcribe el audio para controlar.

Reutilizable: 43, mano con venas y nervios que se arruga y pasa de piel a radiografía, cerebro con tablero, esponja. 44, ascensor con gente que mira, intestino en radiografía, túnel con ola, escoba con cara, bacterias, hamburguesa. 45, balanza, cuerpo con panza que crece y baja, bolita de grasa, vaso sanguíneo, pulmones, gas que se sopla, inodoro con cara, segunda persona.

Desde el video 46 `arma.py` suma también `base/comun2.js`: `persona(color, [camisa, pantalón, zapatos])`, `animal(cápsulas…)` con `.rx(0 a 1)` para volverlo transparente, `granja(x)`, `domo(x)` (cielo), `llama()`, `placa`, `equis`, `tilde`. Pollo en el 47, buitres y carne en el 46, murciélagos, bomba, avión, auto y base en el 48. El motor y `escena.js` comparten nombres: si el navegador avisa "already been declared", cambiar el nombre.
