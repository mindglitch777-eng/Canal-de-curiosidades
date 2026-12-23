# Cómo se arma
La base común (motor, dibujo, sonido, voces grabadas) está en `videos/base_07_a_18/`: ver su `LEEME.md`.
- `estampas.py` guarda un dibujo como textura para repetirlo cientos de veces; `tropa.py`, emú, soldado, camión y trigo.
1. Copiar los `.py` de esta carpeta al `src/` de la base y `cortes_emu.json` a su `build/` (reemplaza al automático: los cortes están corregidos a mano).
2. `python emu.py voz` y después `python emu.py hacer salida.mp4` (cerca de un minuto). Para ver capturas: `python emu.py prueba hoja.jpg 1 5 10`.
