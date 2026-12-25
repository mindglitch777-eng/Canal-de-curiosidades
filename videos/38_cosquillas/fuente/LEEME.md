# Cómo se hace
Usa la base de plastilina (`base_plastilina`, en los archivos del proyecto): copiar los `.py` y `.glsl` de esta carpeta a su `src/`, y `cortes_cosquillas.json` y la voz a su `build/` (la voz como `nar_cosquillas.wav`). Correr desde `src/`:

    python cosquillas.py voz
    python cosquillas.py prueba hoja.jpg 0 3.2 9 20.9 31.2
    python cosquillas.py sonido
    python cosquillas.py cuadros 0 9999
    python cosquillas.py arma salida.mp4

Para renderizar con 4 núcleos: 4 procesos con `LP_NUM_THREADS=1`, cada uno con un tramo de cuadros. Son unos 30 minutos.

## Reutilizable, en `cosquillas.glsl`
- `seso(...)`: cerebro rosa (tipo 0) o cerebelo buchón con sombrero (tipo 1), con gestos, párpados, manos que van adonde uno indique y orejas de burro.
- `cosq(...)`: la cosquilla, bolita peluda con patitas; también aplastada y fantasmita. Aguanta 12 a la vez.
- `robot`, `pluma`, `pie`, `megafono` con `ondas`, `mazo`, `ninja` y `chancho` (se ponen sobre la cabeza de `gente`), `mate_`, `arbusto`.
- En `cosquillas.py`: cabeza que se abre como tapa, puertita en la nuca, ficha policial, pantalla con mapa, cronómetro y brazos que se estiran (`bz`). `cie=1` cierra los ojos del pibe.
