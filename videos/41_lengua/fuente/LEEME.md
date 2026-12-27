# Cómo se hace
Usa la base de plastilina (`base_plastilina`, en los archivos del proyecto): copiar los `.py` y `.glsl` de esta carpeta a su `src/`; a su `build/`, `cortes_lengua.json`, `m.ttf` (Montserrat), `llegan.json` y la voz como `nar_lengua.wav`. Correr desde `src/`:

    python lengua.py voz
    python lengua.py prueba hoja.jpg 0 2.9 5 13.9
    python lengua.py sonido
    python lengua.py cuadros 0 9999
    python lengua.py arma salida.mp4

Para renderizar con 4 núcleos: 4 procesos con `LP_NUM_THREADS=1`, cada uno con un tramo de cuadros. Los sonidos están en `sonidos_lengua.py`. `PARTES`, en `lengua.py`, ajusta los subtítulos a los silencios de la voz.

## Reutilizable, en `lengua.glsl`
- `lengua(...)`: la babosa, con gestos, párpados, manos, baba, curita y estirada o aplastada. Aguanta 6 a la vez. Desde Python, `len_(...)`.
- `boca`: boca por dentro que se abre y se cierra, con dientes, campanilla y saliva que sube.
- `dedo`: mano que señala, también hacia la cámara. `media` y `silla` con cara, `telon` que se abre, `valija`, `boton`.
- `ojazos` y `bocota`: cara para pegarle a cualquier objeto.
