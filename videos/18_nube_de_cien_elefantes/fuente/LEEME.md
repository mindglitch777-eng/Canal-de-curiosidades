# Cómo se arma
La base común (motor, dibujo, sonido, voces grabadas) está en `videos/base_07_a_18/`: ver su `LEEME.md`.
- `nube.py` trae elefante, nube, gotitas y paraguas; `estampas.py` guarda un dibujo como textura para repetirlo cientos de veces. Los PNG de NEO van en `neo_cap/`, como explica la base.
1. Copiar los `.py` de esta carpeta al `src/` de la base y `cortes_nube.json` a su `build/` (reemplaza al automático: los cortes están corregidos a mano).
2. `python nube.py voz` y después `python nube.py hacer salida.mp4` (cerca de un minuto). Para ver capturas: `python nube.py prueba hoja.jpg 1 5 10`.
