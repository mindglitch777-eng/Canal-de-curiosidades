# Cómo se hace este video
Plastilina dibujada por código. `src/pozo.py` tiene todo lo propio del video: el taladro con cara, el perforador (persona tipo 2 en `arcilla.glsl`), los bichitos fósiles, las escenas, los tiempos y los sonidos. El resto es el motor común de los videos en plastilina.

La grabación de la voz (`build/nar_pozo.wav`) no está en el repositorio por ser una pista WAV; está en los archivos del proyecto, en `videos/19_pozo_mas_profundo/fuente/build/`.

Instalar: `apt-get install -y libegl1 libgl1-mesa-dri ffmpeg` y `pip install moderngl numpy pillow scipy skia-python`.

Desde `src/`, en orden:
1. `python pozo.py voz`
2. `python pozo.py prueba hoja.jpg 1 5 10` (hoja de capturas)
3. `python pozo.py sonido`
4. `python pozo.py cuadros 0 9999` (unos 20 minutos con 4 núcleos; saltea los cuadros que ya están)
5. `python pozo.py arma salida.mp4`

Para corregir una escena, borrar sólo sus cuadros de `build/cu_pozo/` (12 por segundo) y repetir 4 y 5.
