Orden: `voz_camaron.py <wav>` (narración, clave en GEMINI_API_KEY) -> `camaron.py voz <wav>` -> `hacer.sh <salida.mp4>` (sonido, imagen en cuatro procesos y unión). `camaron.py prueba <carpeta> t...` saca capturas.
Los .py y `hacer.sh` van en `src/`; los .wav, los .json y `m.ttf` (Montserrat de `marca/fuente`, pasada a TTF) en `build/`; las capas de NEO (`neo_cap.tar` del video 01) en `neo_cap/`. Render: 1 minuto y cuarto en 4 núcleos, sin GPU.
Los tiempos de todos los planos y los cortes de la voz están en `guion.py`. Si se graba otra voz, hay que actualizar ahí desde y hasta de cada frase.
Para reutilizar: `camaron` y `pinza`, `pez` (con gorra o mareado), `burbuja` (de fría a incandescente), `mar`, `sombrero`, `termometro`, `onda`, `fogonazo`. `personajes.py` son los cabezones del video 03 sin sus planos.
El video es un bucle: "Así que nunca te metas con..." / "Este camarón".
