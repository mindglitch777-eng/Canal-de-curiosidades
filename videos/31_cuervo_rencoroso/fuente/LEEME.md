# Cómo se hace
Usa la base de plastilina (`base_plastilina`, en los archivos del proyecto): copiar `cuervo.py`, `cuervo.glsl` y `medico.glsl` a su `src/` y correr desde ahí:

    python cuervo.py voz
    python cuervo.py prueba hoja.jpg 0.4 2.4 10.6 16.8 31.6
    python cuervo.py sonido
    python cuervo.py cuadros 0 9999
    python cuervo.py arma salida.mp4

La voz ya está grabada (`build/nar_cuervo.wav`); los cortes están en `cortes_cuervo.json`.
Para renderizar más rápido con 4 núcleos: 4 procesos con `LP_NUM_THREADS=1`, cada uno con un tramo distinto de cuadros.

## Reutilizable, en `cuervo.glsl`
- `cuervo(...)`: cuervo con cejas, párpados, pico que se abre, alas que vuelan o señalan. Tipos: 0 común, 1 con gorro de cumpleaños, 2 angelito, 3 pichón.
- `cuervin(...)`: versión liviana para multitudes (`GRILLA` en `cuervo.py` pone 53).
- `mascara(...)`: 1 fea, 2 político inventado; van sobre la cabeza de `gente`. `parque`, `arbol`, `cable`, `red_` (jaula de red).
- En `cuervo.py`: cartel de "se busca", aula con nido, torta de cumpleaños y cielo con nubes.
