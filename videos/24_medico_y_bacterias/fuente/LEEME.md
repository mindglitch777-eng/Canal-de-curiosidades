# Cómo se hace
Usa la base de plastilina de los videos 19 a 24 (`base_plastilina`, en los archivos del proyecto): copiar `bacterias.py` y `medico.glsl` a su `src/` y correr desde ahí:

    python bacterias.py voz
    python bacterias.py prueba hoja.jpg 0 2.9 14.6 31.1
    python bacterias.py sonido
    python bacterias.py cuadros 0 9999
    python bacterias.py arma salida.mp4

La voz ya está grabada (`build/nar_bacterias.wav`); los cortes están en `cortes_bacterias.json`.

## Reutilizable, en `medico.glsl`
- `gente(...)`: personas con brazos que van adonde uno les diga. Tipos: 0 médico, 1 experto, 2 esposa, 3, 6 y 7 pacientes, 4 compañero con anteojos.
- `bicho` (bacteria con cara y colitas), `vaso` (con nivel de líquido), `raton`, `llama`, `sala`, `cuadrito`.
- En `bacterias.py`: microscopio, calendario, balde, olla con cuchara, estómago por dentro, cápsula gigante y podio.
