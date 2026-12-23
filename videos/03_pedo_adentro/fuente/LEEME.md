Orden: `voz_pedo.py <wav>` (narración, clave en GEMINI_API_KEY) -> `pedo.py voz <wav>` -> `hacer.sh <salida.mp4>` (sonido, imagen en cuatro procesos y unión). `pedo.py prueba <carpeta> t...` saca capturas.
Los .py y `hacer.sh` van en `src/`; los .wav, los .json y `m.ttf` (Montserrat de `marca/fuente`, pasada a TTF) en `build/`; las capas de NEO (`neo_cap.tar` del video 01) en `neo_cap/`. Render: alrededor de un minuto en 4 núcleos, sin GPU.
Los tiempos de todos los planos y los cortes de la voz están en `guion.py`. Si se graba otra voz, hay que actualizar ahí desde y hasta de cada frase.
Para reutilizar: `persona` (cabezones con nariz y gestos), `nube` (el pedo), `mole` (molécula con brazos y lentes), `narizota` (nariz detective), `cabina` (ascensor), `pileta`, `plano_tunel`.
El video es un bucle: el último cuadro engancha con el primero, tanto en la imagen como en la frase ("Porque..." / "Si lo oliste").
