# Cómo se hace este video
Plastilina dibujada por código: `src/vacio.py` (escenas, tiempos y sonidos) y `src/vacio_glsl.py` (pibe en pijama que se hincha, técnico con casco y manguera, pulmones con cara, boca por dentro, calorcitos, batería, cronómetro, claqueta, compuerta). El motor es `src/plm.py` con `src/arcilla.glsl`; los astronautas y la cabina salen de `src/espacio_glsl.py`.

Falta acá, por peso, la voz grabada: va en `build/nar_vacio.wav`.

Desde `src/`: `python vacio.py voz`, `python vacio.py prueba hoja.jpg 1 5 10`, `python vacio.py sonido`, `python vacio.py cuadros 0 9999` (unos 20 minutos) y `python vacio.py arma salida.mp4`.
