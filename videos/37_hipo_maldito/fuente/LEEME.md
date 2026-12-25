# Cómo se hace
Usa la base de plastilina (`base_plastilina`, en los archivos del proyecto): copiar `hipo.py`, `hipo.glsl` y `gente.glsl` a su `src/`, la voz `nar_hipo.wav` a su `build/`, y correr desde `src/`:

    python hipo.py voz
    python hipo.py prueba hoja.jpg 0.4 5.9 12.05 17.2 28.9 32.5
    python hipo.py sonido
    python hipo.py cuadros 0 9999        (o en 4 procesos: 0 128, 128 256, 256 384, 384 512)
    python hipo.py arma salida.mp4

La voz es Puck (`gemini-3.8-flash-tts`). Los cortes de cada frase, con la pausa que la sigue, están en `CORTES`, al principio de `hipo.py`.

## Reutilizable, en `hipo.glsl`
- `tipo`: granjero de bigote que envejece (`vi`: canas, barba, verde, ojos saltones), se estira y se aplasta, con gorro de dormir opcional.
- `chancho`, `monstruo` (boca, lentes, valija), `hipito` y `lluvia` para multitudes, `fantasma`.
- Decorados: granja (`campo`), interior del cuerpo con diafragma elástico (`panza`), cama, montaña de cartas, tubo de gas con máscara, licuadora, pollo asado con cara, lápida, confeti, escopeta, humo.
- En `hipo.py`: `hip(e)` da el salto, el estirón y la boca de cada hipo; `D` achica solo los carteles que no entran.
