# FUERA DE ESCALA: guía de trabajo

Shorts de curiosidades, en español rioplatense, para todas las edades. Este repositorio es **público**: no subir datos personales, claves ni notas privadas. La clave de Gemini va solo en la variable de entorno `GEMINI_API_KEY`.

## Criterio para los videos
El primer piloto (`videos/01_por_que_truena/descartado_v1/`) fue rechazado. No tomarlo como modelo de estilo. Lo que se pidió a cambio:
- Voz de hombre.
- Un gancho que genere curiosidad desde el primer segundo.
- Movimientos interesantes, con visuales atractivos y científicamente correctos.
- Estilo menos realista: más dibujo animado, más lindo de ver y con más vida.
- Nada de 3D complicado que lleve horas por video.
- El fenómeno es el protagonista; NEO acompaña y no es totalmente principal.

## Marca
- Paleta: azul noche `#101B2B`, ámbar `#F4A940`, turquesa `#42D6D0`, marfil `#F3F0E8`.
- NEO y el logo están aprobados: no cambiar su diseño sin autorización.
- Formato: 1080x1920, 30 a 50 segundos, subtítulos integrados dentro de las zonas seguras de YouTube.
- Cada escena explica algo. Verificar los datos y anotar las fuentes en `publicacion.md`.

## Dónde está cada cosa
- `sistema/`: **lo vigente**. Todo video nuevo se hace acá: `sistema/RUTINA.md` dice los pasos y `sistema/LEEME.md` explica las piezas. Estilo «lámina viva», voz Iapetus en español neutro de «tú», gancho que nunca da la respuesta. Un video no está terminado hasta que `python3 -m canal aprobar` lo acepta. Si se toca el código, correr `python3 -m pytest -q pruebas` desde `sistema/`.
- Publicar está habilitado de forma permanente por la persona (2026-12-31): `permiso.modo` en `sistema/config.json`. Para frenar, `"pausado": true`. Sólo lo cambia la persona.
- `neo/LEEME.md`: cómo instalar, animar y renderizar a NEO.
- `logo/logo.py`: genera todas las versiones del logo.
- `videos/NN_nombre/`: una carpeta por video. Las versiones rechazadas van en `descartado_vN/`.
- `videos/01_por_que_truena/v3/`: video completo vigente, en revisión. Título, descripción y fuentes en `publicacion.md`; cómo se hace, en `fuente/LEEME.md`.
- `videos/03_pedo_adentro/`: video completo en revisión, con ritmo de gag (más viral, comparaciones locas, un chiste cada 2 segundos). Es la base para ese tono: personajes en `fuente/pedo.py`, tiempos en `fuente/guion.py`.
- `videos/01_por_que_truena/v2/`: ganchos de prueba con su código. El último es `gancho_v3_dibujo.mp4` (`fuente/dibujo.py` y `fuente/voz_gemini.py`); `gancho_v2.mp4` es el anterior, más realista.
- `videos/01_por_que_truena/descartado_v1/fuente/`: código del piloto. El motor de dibujo (`gl.py`) y el sonido (`sonido.py`) se pueden reutilizar.

## Archivos pesados
GitHub rechaza archivos de más de 100 MB y avisa desde 50 MB. No subir capas de render ni pistas WAV: del piloto quedaron afuera esas capas, las pistas de audio y el video en 1080x1920.
Al agregar un video, sumar su link de descarga a la tabla del README (`/raw/main/<ruta>`).
