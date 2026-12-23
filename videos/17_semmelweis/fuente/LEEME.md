# Cómo se arma
La base común (motor, dibujo, sonido, voces grabadas) está en `videos/base_07_a_18/`: ver su `LEEME.md`.
- `viena.py`: médicos, gérmenes, manos gigantes, cama y esqueleto. Los PNG de NEO van en `neo_cap/`, como explica la base.
1. Copiar los `.py` de esta carpeta al `src/` de la base y `cortes_manos.json` a su `build/` (reemplaza al automático: los cortes están corregidos a mano).
2. `python manos.py voz` y después `python manos.py hacer salida.mp4` (cerca de un minuto). Para ver capturas: `python manos.py prueba hoja.jpg 1 5 10`.
