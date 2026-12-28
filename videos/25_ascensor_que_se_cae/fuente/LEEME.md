# Cómo se hace

`ascensor.py` tiene todas las escenas. Usa el motor de `videos/22_cocodrilo_zigzag/fuente/` (mismos pasos, ver su `LEEME.md`) y estos archivos, que van junto a él en `src/`: `arcilla.glsl` (corregido: ya no aparecen manchas negras) y `medico.glsl` (personas con brazos). La voz se corta con `cortes_ascensor.json`; el texto está en `guiones25.py` y las pausas se acortan con `aprieta.py`.

Reutilizable: `cabina()` con cables que se cortan, `hueco()` que pasa a toda velocidad, `resorte()`, velocímetro, Empire State con avión, persona acostada, persona aplastada como acordeón.
