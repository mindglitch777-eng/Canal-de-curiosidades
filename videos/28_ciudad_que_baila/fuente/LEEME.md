# Cómo se hace
Usa la base de plastilina (`base_plastilina`, en los archivos del proyecto): copiar `baile.py` y `baile.glsl` a su `src/` y correr desde ahí:

    python baile.py voz
    python baile.py prueba hoja.jpg 0.5 13.7 28.9 39.5
    python baile.py sonido
    python baile.py cuadros 0 9999
    python baile.py arma salida.mp4

La voz ya está grabada (`build/nar_baile.wav`); los cortes están en `cortes_baile.json`.

## Reutilizable, en `baile.glsl`
- `bai(...)`: persona que baila sola, con brazos y piernas. Se le pasa la fase del ritmo, la energía (0 quieta), el estilo (0 brazos arriba, 1 molino, 2 pollito, 3 manos juntas) y cuánto se cae. `GY` la gira y `ZA=1.` le pone zapatos rojos. Tipos: 0 Frau Troffea, 1 capucha, 2 rubia, 3 fraile, 4 médico antiguo, 5 músico, 6 gobierno, 7 vecina mayor, 8 estatua.
- `multi(...)`: multitud que baila, con el tamaño de la grilla.
- `calle` (casas con entramado, empedrado, catedral; `noc=1` la hace de noche), `casa`, `cate`.
- `parla` (parlante), `notam` (nota musical), `prohi` (cartel de prohibido), `vela`, `gota`, `zapa`.
- En `baile.py`: escenario con banda, carro con buey, termómetro, pergamino, zapatilla, fantasma, cuenco con cara.
