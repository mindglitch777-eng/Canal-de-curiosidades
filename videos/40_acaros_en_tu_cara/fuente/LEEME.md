# Cómo se hace
Usa la base de plastilina (`base_plastilina`, en los archivos del proyecto): copiar los `.py` y `.glsl` de esta carpeta a su `src/`, y `cortes_acaros.json` y la voz a su `build/` (la voz como `nar_acaros.wav`). Correr desde `src/`:

    python acaros.py voz
    python acaros.py prueba hoja.jpg 0 3 8 12 20 30
    python acaros.py sonido
    python acaros.py cuadros 0 9999
    python acaros.py arma salida.mp4

Para renderizar con 4 núcleos: 4 procesos con `LP_NUM_THREADS=1`, cada uno con un tramo de cuadros. Son unos 20 minutos.

`cortes_acaros.json` está partido por oración, no por renglón: así los carteles y subtítulos caen justo. Los cortes se corrigieron a mano, porque `alinea.py` había mandado "¡y arranca la JODA!" al renglón siguiente.

## Reutilizable, en `acaros.glsl`
- `acaro(...)`: ácaro con ocho patas, gestos y disfraces (novia, galera, bebé con chupete, jopo, lentes de fiesta, abuela). Hasta 10 a la vez: `b=[ac(x, y, z, escala, giro, perfil, fase, disfraz, boca, enojo), ...]` en `dibuja`.
- `corte`: piel cortada con tres poros y pelos. `loma`: la cara como paisaje. `cama`: almohada y acolchado para una cara gigante.
- `babosa` con casco, `bebe` con chupete, `corazon`, `huevo`.
- En `acaros.py`: `ella(...)` es la mamá o la abuela; `SOMBRA`, el sospechoso; también bola de boliche, espejo con lupa, interrogatorio, regalo que se abre y planeta con cara.
