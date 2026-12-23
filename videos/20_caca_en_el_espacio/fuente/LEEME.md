# Cómo se hace este video
Plastilina dibujada por código: `src/espacio.py` (escenas, tiempos y sonidos) y `src/espacio_glsl.py` (caca con cara, tres astronautas, cabina, inodoro, bolsa, naves, planetas, fuego). El motor es `src/plm.py` con `src/arcilla.glsl`.

Falta acá, por peso, la voz grabada: va en `build/nar_espacio.wav`.

Desde `src/`: `python espacio.py voz`, `python espacio.py prueba hoja.jpg 1 5 10`, `python espacio.py sonido`, `python espacio.py cuadros 0 9999` (unos 25 minutos) y `python espacio.py arma salida.mp4`.
