# Cómo se arma
Plastilina dibujada por código. `src/salto.py` tiene las escenas, los tiempos, los carteles y los sonidos de este video; `src/gente_glsl.py`, las personitas, el planeta con cara y los mapas (vienen del video 21). El resto es el motor común de los videos en plastilina.

La grabación de la voz (`build/nar_salto.wav`) no está en el repositorio por ser una pista WAV: está en los archivos del proyecto, en `videos/base_plastilina/build/`.

Instalar: `apt-get install -y libegl1 libgl1-mesa-dri ffmpeg` y `pip install moderngl numpy pillow scipy skia-python`.

Desde `src/`, en orden:
1. `python salto.py voz`
2. `python salto.py prueba hoja.jpg 1 5 10` (hoja de capturas)
3. `python salto.py sonido`
4. `python salto.py cuadros 0 9999` (unos 12 minutos con 4 núcleos; saltea los cuadros que ya están)
5. `python salto.py arma salida.mp4`

Para corregir una escena, borrar sólo sus cuadros de `build/cu_salto/` (12 por segundo) y repetir 4 y 5.

`CORTES` y `PARTES` dividen cada frase en sus pausas: así los subtítulos y los gags caen en la palabra justa. Sirve para cualquier video de la tanda.

Reutilizable: `masa` (multitud que salta y se agacha toda junta), `ronda` (gente parada alrededor del planeta), `cartelito`, y las escenas colectivo repleto, avión con gente colgada, flan con cara, baño con cola infinita, empanadas, personas que envejecen, átomo con cara y sube y baja con el planeta.
