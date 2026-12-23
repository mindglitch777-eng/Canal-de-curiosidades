# Cómo se arma
Usa la base común de los videos 07 a 18 (`videos/base_07_a_18/`). Copiar `paises.py`, `atlas.py` y `paises_datos.py` a su `src/`, y `cortes_paises.json` y `paises.json` a su `build/`. La grabación de la voz (`nar_paises.wav`) no está en el repositorio por peso.

    python paises.py voz
    python paises.py prueba hoja.jpg 0 5 10
    python paises.py hacer salida.mp4
Además de lo que pide la base, instalar `shapely` y `mapbox_earcut`. `paises_datos.py` sólo hace falta para rehacer `paises.json` desde Natural Earth.
