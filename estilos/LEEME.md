# Pruebas de estilo visual

La misma escena (los primeros 7 segundos del video de la mosca) hecha de tres maneras, para elegir el estilo de los próximos videos. Todo es código, sin GPU.

| Estilo | Archivo | Cómo se hace |
|---|---|---|
| Plastilina | `1_plastilina.mp4` | 3D de verdad por distancias (SDF) en `plasti.glsl`: luz, sombras, desenfoque, huellas de dedos. 12 cuadros por segundo, como el stop-motion |
| Papel iluminado | `2_papel.mp4` | Capas de papel recortado con sombra y fibra propias (`plano.py papel`) |
| Historieta viva | `3_historieta.mp4` | Tinta, trama de puntos, contraluz y colores corridos (`plano.py cromo`) |

`comparacion.mp4` muestra el estilo actual y después los tres.

## Usarlo
`apt install libegl1 libgl1-mesa-dri` y `pip install moderngl skia-python scipy pillow numpy`. Desde `fuente/`:
- Captura: `python plasti.py prueba hoja.jpg 0.5 2.9` o `python plano.py papel prueba hoja.jpg 0.5 2.9`
- Video sin sonido: `python plasti.py tramo salida.mp4 0 1` (los dos últimos números son parte y cantidad de partes)

`coreo.py` tiene la actuación (poses y tiempos) y la comparten los tres estilos.
