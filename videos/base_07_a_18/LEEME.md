# Base para producir los videos 07 a 18
Estructura de trabajo (disco local, no acá): `src/` con los .py, `build/` con los .wav, .json y `m.ttf`, `neo_cap/` con los PNG de `videos/01_por_que_truena/neo_capas/neo_cap.tar` (sólo si aparece NEO).
Instalar: `apt-get update; apt-get install -y libegl1 libgl1-mesa-dri` y `pip install --break-system-packages moderngl numpy pillow scipy`.

**Las 12 voces ya están grabadas: no volver a pedirlas a Gemini** (la cuota gratis es de unos 10 pedidos por día por modelo). `build/nar_<nombre>.wav` es la grabación y `build/cortes_<nombre>.json` dice de dónde a dónde va cada frase. El corte automático falla en las frases marcadas abajo: arreglar esos números a mano con `silencedetect` antes de animar.
- paises: índices 1 a 6 corridos (hay frases pegadas). dedos: "Estirás" y "se separan de golpe" están en tramos distintos. manos: "Viena..." y "En una sala" pegadas; "Hoy, cada vez" y "Y todo empezó" corridas.

Un video = un archivo `src/<nombre>.py`: `import motor; VOZ, T, F, FIN = motor.encadena("<nombre>", VEL)` da los tiempos (T[i] y F[i]: cuándo empieza y termina la frase i), después los planos con `from piezas import *`, los efectos de sonido y `motor.correr(...)`. Ejemplo completo: `src/bebe.py`.
`python <nombre>.py voz`, `prueba hoja.jpg t1 t2 ...` (hoja de capturas), `hacer salida.mp4` (todo, 75 segundos con 4 núcleos).
Coordenadas del dibujo: (0, 0) es el centro de la pantalla, y crece hacia abajo; piso cerca de y=330; de 400 para abajo van los subtítulos. Carteles con `letra(texto, tamaño, x, y)` en píxeles de pantalla, después de `cerrar()`; arriba, y entre 300 y 480.

Textos de los guiones: `src/voces.py` (07 a 09) y `src/guiones9.py` (10 a 18). Fuentes de cada dato: tabla del documento de investigación.
`persona(..., largo=2.3)` dibuja a la persona entera, con piernas (pies en y + 3.15 r); sin eso la ropa sigue hasta abajo y sólo sirve para planos cortados. `letra` se achica sola si no entra.

En el repositorio no están las grabaciones (`nar_*.wav`) por peso: quedan en los archivos del proyecto. El `.py` de cada video está en su carpeta `fuente/`.
