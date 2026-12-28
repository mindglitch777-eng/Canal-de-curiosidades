# Cómo se hace

`cocodrilo.py` tiene todas las escenas; `plm.py` es el motor de plastilina y `arcilla.glsl` los personajes y materiales. Necesita `moderngl`, `skia-python`, `numpy`, `scipy`, `pillow` y `ffmpeg`; anda sin placa de video.

En una carpeta `src/` van estos archivos y, al lado, en `build/`, la voz grabada (`nar_cocodrilo.wav`), sus cortes (`cortes_cocodrilo.json`) y la tipografía de `marca/fuente/` como `m.ttf`.

```
python3 cocodrilo.py voz
python3 cocodrilo.py prueba hoja.jpg 1 5 10     # capturas para revisar
python3 cocodrilo.py sonido
python3 cocodrilo.py cuadros 0 9999             # unos 20 minutos; si se corta, sigue donde quedó
python3 cocodrilo.py arma salida.mp4
```

Reutilizable: `coco()` (boca, párpados, mirada, patas y cola), `campo()` (camino que corre hacia la cámara), `palma()` y `persona()` con `PASO`, que la hace correr.
