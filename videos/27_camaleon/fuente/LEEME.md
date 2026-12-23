# Cómo se hace

`camaleon.py` tiene las escenas y los tiempos; `camaleon.glsl`, el camaleón, sus colores, las hojas y las flores; `plm.py` es el motor de plastilina y `arcilla.glsl`, los personajes y materiales de siempre. Necesita `moderngl`, `skia-python`, `numpy`, `scipy`, `pillow` y `ffmpeg`; anda sin placa de video.

En una carpeta `src/` van estos archivos y, al lado, en `build/`, la voz grabada (`nar_camaleon.wav`), sus cortes (`cortes_camaleon.json`), `llegan.json` y la tipografía de `marca/fuente/` como `m.ttf`.

```
python3 camaleon.py voz
python3 camaleon.py prueba hoja.jpg 1 5 10     # capturas para revisar
python3 camaleon.py sonido
python3 camaleon.py cuadros 0 284 & python3 camaleon.py cuadros 284 9999 & wait     # unos 17 minutos; si se corta, sigue donde quedó
python3 camaleon.py arma salida.mp4
```

Reutilizable:
- `cama()`: el camaleón. En Python, `cha(x, y, z, escala, giro, boca, párpado, inflado, mirada de cada ojo, paso, lengua, guantes)`.
- `pal(viejo, nuevo, avance)`: cambio de color que recorre el cuerpo de la cabeza a la cola; `cuadros` lo pone a cuadritos.
- `follaje()`, `hoja()`, `flor()`, `rama()`, `espi()` (espiral), `equis()` (la X de error).
- Escenas: letrero de neón, tablero con peones, ring con campana, pista de luces, barras con corona, cristales, ondas de grito.
