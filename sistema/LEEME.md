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
| `enlazar N`, `plan`, `anotar N ...` | Publicación |

## Frenos

- Un video sólo se aprueba con todas las pruebas en verde y las cinco respuestas del jurado. La aprobación queda atada a la huella del archivo: si cambia un byte, se pierde.
- El plan no sale si está en pausa, si no hay permiso o si no se leyó Buffer en las últimas 3 horas.
- Una corrida cortada a la mitad no duplica: al volver a leer Buffer reconoce lo que ya se envió.
- Una publicación por día y por red, y como mucho 3 en cola: lo que se aprende cambia rápido el orden, y la corrida diaria la rellena (el plan gratis admite 10).

## Pruebas

`python3 -m pytest -q pruebas`: investigación y métricas, guiones arruinados a propósito, videos rotos a propósito (negro, congelado, mudo, saturado, corrupto, de otro tamaño), la voz que falla, un video chico hecho de verdad con el motor, y seis semanas simuladas con cortes.
