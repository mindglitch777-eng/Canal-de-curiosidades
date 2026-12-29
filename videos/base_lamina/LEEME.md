# Lámina viva: motor de los 11 videos rehechos (2026-12-29)
Dibujo animado por código (canvas 2D en Chromium con Playwright), 1080x1920 a 30 cuadros. Un video de 55 s se exporta en 1 a 2 minutos con 4 procesos.

## Archivos
- `lib.js`: motor. `toma('frase', (t,u,d)=>{…}, {tr,z,tb,dentro})` abre un plano cuando la voz dice esa frase; `K('frase')` da el segundo en que se dice otra. Rótulos, sellos, flechas, cuenta regresiva y fondos.
- `gente.js`: personas con cara y brazos (`persona`, `busto`), cuerpo de rayos X (`rx:1` + `organos`), cabeza de perfil por dentro (`perfil`), manos (`mano`, `dedo`).
- `partes.js`: boca y ojo gigantes, piel con poros, tripa que se aprieta, ácaro, bacterias, celular, reloj.
- `cosas.js`: hamburguesa, escoba, inodoro, chicle, estómago, articulación, yema del dedo, electrones, puerta, auto, robot, manómetro, grasa, etc.
- `r.js` (cuadros), `tiempos.py` (alinear voz), `mezcla.py` (música y efectos), `hacer.sh NN nombre` (todo), `hoja.sh NN 40` (hoja de control). Las rutas apuntan a `/tmp/v`: copiar esta carpeta a `/tmp/v/k` y cada `NN` a `/tmp/v/NN`.
- `voz/`: generador de la voz (necesita `GEMINI_API_KEY` en el entorno), alineación y control por transcripción.

## Cada video
`videos/NN_nombre/v2/fuente/`: `escena.js` (dibujo), `g.txt` (guion), `cfg.json` (pausas, cuenta, efectos), `w.json` (tiempos), `voz.mp3`.

## Aprendido
- Los colores se escriben con 6 cifras.
- Manos a la boca: `mI:[-64,-695], mD:[64,-695], cI:1, cD:-1`. Más arriba los codos se cruzan.
- Hombros encogidos: `mI:[-215,-700], cI:-1, gI:-2.4` y lo mismo del otro lado con `cD:1, gD:-.7`.
- Una frase que se repite engaña a `toma`: usar una más larga.
- Mirar siempre la hoja de 40 cuadros antes de exportar.
