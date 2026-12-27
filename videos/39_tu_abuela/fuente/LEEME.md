# Cómo se hace
Copiar los `.py` y `.glsl` de esta carpeta a `src/`; `cortes_abuela.json`, la voz (como `nar_abuela.wav`) y, de la base de plastilina, `m.ttf` y `llegan.json` a `build/`. Correr desde `src/`:

    python abuela.py voz
    python abuela.py prueba hoja.jpg 0 3 14 25 33
    python abuela.py sonido
    python abuela.py cuadros 0 9999
    python abuela.py arma salida.mp4

Para renderizar con 4 núcleos: 4 procesos con `LP_NUM_THREADS=1`, cada uno con un tramo de cuadros.

## Reutilizable, en `abuela.glsl`
- `panzona(...)` con `DENTRO(...)`: cualquier mujer con una ventana redonda en la panza y alguien adentro. Tipos nuevos de `gente`: 8 abuela con rodete y anteojos, 9 abuela de rulos celestes.
- `ovulo(...)`: óvulo con gestos, brazos, pelos del pibe y barba que crece. `ovi(...)`: versión barata para multitudes.
- `feto(...)`: beba con moño, chupete y ventana en la panza. `banana`, `pocho` (pochoclo), `fantasma`, `lavarropas`, `renac` (espermatozoide con flequillo), `corazon`, `humos`, `mazo`.
- En `abuela.py`: subte lleno, cementerio de noche, caja de zoom de muñeca rusa (`MUNECA`), personaje mitad y mitad (`MITAD`), sillón con telaraña y reloj, calendario, cuenta larguísima.
- `cadena()` arma los tiempos con cada frase cortada en pedacitos, así los chistes caen justo con la palabra.
