# Sistema del canal

Investiga, elige temas, controla guiones, produce videos, los revisa, arma el calendario, mide y aprende. Claude hace la parte creativa (guion, dibujo, mirar el resultado); el código hace el resto y frena lo que no está bien.

```
investigar ─► temas con puntaje ─► guion ─► voz ─► dibujo ─► video
     ▲                               │                        │
     │                          control del guion      control del archivo
     │                                                 + jurado de 5 preguntas
     │                                                        │
 aprender ◄── medir ◄── Buffer (YouTube, TikTok, Instagram) ◄─┘ sólo con permiso
```

- **Cómo se corre cada día:** `RUTINA.md`.
- **Qué se puede ajustar:** `config.json` (horarios, cuentas que se miran, duración, permiso para publicar, pausa).
- **Datos:** en la carpeta privada del proyecto, no acá.

| Orden | Para qué |
|---|---|
| `python3 -m canal hoy` | Qué toca hacer, en orden |
| `informe` | Cómo les fue a nuestros videos y qué funciona afuera |
| `investigar archivos` / `medir archivos` | Cargar lo que devolvieron HasData o Buffer |
| `tema [archivo]` | Ver el ranking de temas o sumar uno |
| `nuevo N nombre --tema ID` | Empezar un video |
| `guion N`, `hoja N`, `exportar N`, `control N` | Los pasos de un video |
| `aprobar N jurado.json` | Cerrar el control |
| `reglas` | Qué es obligatorio y qué está prohibido, con su evidencia (`reglas.json`) |
| `critica N` | Autocrítica de cualquier video contra las reglas, también los viejos |
| `leccion l.json` | Sumar evidencia a una regla o crear una nueva |
| `enlazar N`, `plan`, `anotar N ...` | Publicación |

## Frenos

- Un video sólo se aprueba con todas las pruebas en verde y las respuestas del jurado: cinco fijas y una por cada regla que se comprueba mirando (desde el video 52). La aprobación queda atada a la huella del archivo: si cambia un byte, se pierde.
- El plan no sale si está en pausa, si no hay permiso o si no se leyó Buffer en las últimas 3 horas.
- Una corrida cortada a la mitad no duplica: al volver a leer Buffer reconoce lo que ya se envió.
- Instagram, tres por día (12:00, 18:00 y 21:30); TikTok, una (20:00). La cola cubre tres días y nunca pasa de 10 por red, el tope del plan gratis.

## Pruebas

`python3 -m pytest -q pruebas`: investigación y métricas, guiones arruinados a propósito, videos rotos a propósito (negro, congelado, mudo, saturado, corrupto, de otro tamaño), la voz que falla, un video chico hecho de verdad con el motor, y seis semanas simuladas con cortes.
