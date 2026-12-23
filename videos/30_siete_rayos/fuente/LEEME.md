# Cómo se hace
Usa la base de plastilina (`base_plastilina`, en los archivos del proyecto): copiar `rayos.py`, `rayos.glsl` y `gente.glsl` a su `src/` y correr desde ahí:

    python rayos.py voz
    python rayos.py prueba hoja.jpg 0.7 10.8 12.75 26.7 36 37.8
    python rayos.py sonido
    python rayos.py cuadros 0 9999
    python rayos.py arma salida.mp4

La voz ya está grabada (`build/nar_rayos.wav`); los cortes están en `cortes_rayos.json`.

## Reutilizable, en `rayos.glsl`
- `roy`: guardaparques con brazos que van adonde uno les diga, sombrero que vuela, pelo chamuscado, hollín, cejas que se sacan y esqueleto (`ray=1`).
- `nube` (con cara), `rayo` (de un punto a otro), `oso`, `trucha`, `camion`, `casa` con puerta que se abre, `pino`, `bosque` que se desplaza, `bidon` y `chorro`, `palo`, `flor`, `humo`, `llama`, `iconito` de rayo.
- En `rayos.py`: `golpe(e, desde, hasta)` arma el rayo, el esqueleto y el destello; decorados de garita, jardín, río, ruta, montaña y zapato gigante.
