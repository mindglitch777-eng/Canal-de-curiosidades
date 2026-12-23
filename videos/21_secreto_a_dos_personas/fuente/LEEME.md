# Cómo se arma
Usa la base común de los videos en plastilina (carpeta del proyecto `videos/base_plastilina/`; ahí también está la voz, `nar_secreto.wav`). Copiar `secreto.py` y `mapas_secreto.py` a su `src/`, y `cortes_secreto.json` y `mapas_secreto.npz` a su `build/`.

    python secreto.py voz
    python secreto.py prueba hoja.jpg 0 5 10
    python secreto.py sonido
    python secreto.py cuadros 0 9999      (unos 25 minutos)
    python secreto.py arma salida.mp4
`mapas_secreto.py` sólo hace falta para rehacer los mapas.

Reutilizable, dentro de `BASE`: `gente` (6 personajes con ropa, pelo y piel distintos, en gris o en color), `mini` y `multi` (multitudes infinitas), `globo` (planeta con cara y continentes reales), `globito` (globo de diálogo). Escenas: colectivo, cancha llena, Obelisco, mapa de la Argentina con cara, sillón.
