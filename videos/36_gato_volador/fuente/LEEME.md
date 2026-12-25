# Cómo se hace
Usa la base de plastilina (`base_plastilina`, en los archivos del proyecto). Copiar a su `src/` todo lo de esta carpeta (incluye `arcilla.glsl`, que ahora deja inclinar los carteles con `tl`), y `cortes_gato.json` y `nar_gato.mp3` (convertida a wav) a su `build/`. Después:

    python gato.py voz
    python gato.py prueba hoja.jpg 0 2.1 17.4 31.7
    python gato.py sonido
    python gato.py cuadros 0 9999
    python gato.py arma salida.mp4

Voz: Puck (`gemini-3.8-flash-tts`), texto en `guiones36.py`. Se corta con `alinea.py gato <carpeta de Whisper> guiones36`.

## Reutilizable
- `gato.glsl`: `gato(p, GA)` y `gato(p, GB)`, dos gatos a la vez en cualquier pose. Desde Python, `gat("A", x, y, z, escala, pose=SENT | PARA | ABRE | CUATRO | CUELGA, ...)`, con diente roto, vendas, membranas de ardilla, lentes, corona, aureola, ojos en cruz y 6 pelajes (naranja, fantasma, oro, gris, violeta, milanesa).
- También en `gato.glsl`: paloma, pelota-gato, nubes, fachada de rascacielos, engranajes, resorte, polvo, viento.
- En `gato.py`, escenas: caída vista desde arriba con la calle al fondo, plato de puré con ojos, perchero, auto en la ruta, azotea del piso 100, trampa para ratones, sala de espera del veterinario, mostrador, barras que se dan vuelta, ventana que se cierra.
- Las piezas de personas salen de `medico.glsl` (video 24).
