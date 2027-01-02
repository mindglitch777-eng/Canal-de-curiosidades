# Rutina de cada corrida

La hace Claude, sin que la persona intervenga. Gastar poco: una pasada por día, sin releer lo que no cambió.

1. **Preparar.** En la rama de trabajo, traer lo último de git y correr `bash sistema/preparar.sh`. Después, `cd sistema && python3 -m canal hoy`.
2. **Hacer lo que dice `hoy`, en orden**, y volver a correrlo hasta que diga `nada`, `esperar_permiso`, o que lo que queda no entra en esta corrida. Como mucho **dos videos nuevos por corrida**, y el segundo sólo si pasa el mismo control.

| Tarea | Qué hacer |
|---|---|
| `medir` | Buffer `list_posts` (first 100, includeMetrics, la organización de `config.json`). Guardar la respuesta en un archivo y `python3 -m canal medir archivo`. |
| `investigar` | HasData, reels de las cuentas indicadas, **de a una** (en paralelo devuelve error 429). `python3 -m canal investigar archivos...` |
| virales por vidIQ | Desde el 1/1/2027 y mientras HasData no tenga créditos (vuelve el 24/1): reclamar los 20 gratis del día con `vidiq_daily_credits_claim` y mirar hasta 4 cuentas de `config.json` con `vidiq_ig_profile_reels` (5 créditos cada una), rotando. La primera vez, ver qué campos devuelve y pasarlos al formato que lee `investigar` (`id`, `ownerUsername`, `url`, `timestamp`, `playsCount`, `likesCount`, `commentsCount`, `videoDuration`, `caption`), con una prueba. Nunca gastar créditos pagos. |
| `temas` | Buscar temas con lo que está funcionando (`python3 -m canal informe`), cada uno con 2 fuentes abiertas de verdad. **Regla de la persona (1/1/2027): momentos de todos los días que casi cualquiera vivió y no entiende** (golpearse el meñique, el primer cigarrillo). Escribir en `pregunta` cómo lo preguntaría la gente, y en `vivido` cuántos lo pasaron (3 casi todos, 2 muchos). Además tiene que pasar algo: daño, asco o una consecuencia, no una explicación neutra. En `acto`: 2 si la persona lo hace y sospecha que está mal, 1 si sólo lo hace, 0 si el cuerpo lo hace solo; suma puntos pero no frena. Un accidente se cuenta desde lo que se hace después ("te golpeas el meñique y sigues caminando"). `python3 -m canal tema tema.json` |
| `secuela` | Un tema nuevo con el mismo motor y otra situación, con `"viene_de": "<publicacion>"`. No es repetir el video. |
| `crear` | `python3 -m canal nuevo N nombre --tema ID` y seguir con «Hacer un video». |
| `terminar` | Seguir el video desde el paso donde quedó. |
| `programar` | `python3 -m canal plan` da los pedidos exactos. Si falta el archivo: subirlo con `upload_asset(url)`, esperar a que esté listo y `anotar N --asset ID`. Enviar cada pedido **tal cual** con `create_post` y enseguida `anotar N --red RED --id ID --fecha FECHA`. |
| YouTube | Está en `redes_en_espera`: Buffer gratis no lo publica solo (error 400 del 31/12/2026). Va por vidIQ cuando la persona conecte el canal «En Escala». Mirarlo gratis con `vidiq_social_account_list`. **TinoBlox figura ahí y es de otro proyecto: jamás usarlo.** |
| `esperar_permiso` | Nada. No insistir: la persona ya sabe. |
| `avisar` | Contarle a la persona, en una línea, qué red falló y cómo se arregla. |

3. **Guardar.** Commit y push a la rama de trabajo. Los datos (métricas, calendario, temas) ya quedan solos en la carpeta privada del proyecto.
4. **Contar.** Escribirle a la persona sólo si hay un video nuevo aprobado, un ganador, un error que no se pudo resolver o una decisión suya. Si no, silencio.

## Hacer un video

0. **Leer las reglas.** `python3 -m canal reglas`. Son las de la persona (2/1/2027): lo que hacen los virales es obligatorio y lo que hacen los que fallan **frena**, sin excepción. Cada una guarda su evidencia. `nuevo` las muestra y no deja empezar si falta una lección.
1. **Guion.** La primera frase es general y rompe una idea que todos tienen; quien mira es el protagonista, y las preguntas que se abren se contestan recién en el último tramo. Completar `ficha.json` y `g.txt`. En `afirmaciones`, cada dato con su fuente **abierta en esta corrida** y la cita textual. Si la fuente dice menos que el guion, cambia el guion. `python3 -m canal guion N` hasta que diga PASA. En `sucesos`, partir el guion entero en orden: `dice`, `se_ve` (qué ocurre en pantalla) y `tipo` (`pasa`, `explica`, `pregunta`, `cierre`), con honestidad: si no ocurre nada nuevo, no es `pasa`. `"revela": true` va en lo que contesta algo que se quería saber: después de la última, 3 segundos y se corta. El consuelo («casi siempre se pasa») va antes de lo peor, no al final. El acto, en las primeras palabras (1,5 s). Si hay un caso real fuerte, entra temprano. Ejemplos: `52_menique_y_sigues` y `53_caida_al_dormirte`. Los avisos «indicio» salen de pocos pares de reels: cumplirlos cuando no fuercen el tema.
   **Que pase, no que se explique** (tres pares de reels, 2/1/2027): el acto se ve en el segundo 1 y su consecuencia antes del 4; la primera frase puede contarlo y dejar la pregunta para el título. Cada 2 o 3 segundos le pasa algo nuevo a la persona o al objeto. Un dato entra como un hecho: «le acabas de arrancar el techo», no «la costra protege la piel nueva». Lo peor va en la segunda mitad y se ve. El mito es opcional. Modelos de ritmo, sin copiar frases ni personajes: la espina y la costra, al final de `/mnt/project-files/analisis_virales/notas_grabaciones.md`.
2. **Voz.** Sale sola con la clave en `GEMINI_API_KEY`, sólo para ese comando. Nunca escribirla en un archivo. Si se agotó el cupo del día, dejarlo para la próxima corrida.
   **Duración:** la que pide `tareas` (hoy «corto»: apuntar a 32 s, entre 80 y 90 palabras). No pasar a «largo» porque el tema dé para más: se recorta el tema. Los 50 s de la primera tanda no son el modelo.
3. **Dibujo.** `escena.js`: una toma por idea, ninguna de más de 9 segundos, la primera con el hecho en pantalla, y mejor un acto que un estado (arrancar la cana, no alguien ya dormido). Lugares con fondo y profundidad, no fondos vacíos; el objeto o las células son personajes que actúan. Nada de carteles que repitan la voz, medidores ni esquemas sueltos: un cartel sólo si dice algo que no se oye ni se ve. Piezas en `motor/`.
4. **Mirar.** `python3 -m canal hoja N` y **abrir la imagen**. Arreglar lo que se vea mal y repetir.
5. **Exportar** con `python3 -m canal exportar N` y **controlar** con `python3 -m canal control N`.
6. **Jurado.** `python3 -m canal mirar N`, abrir la imagen y contestar las cinco preguntas de `canal/control.py` (`JURADO`) en un json: `{"dibujo": {"bien": true, "que_vi": "..."}, ...}`. Escribir lo que se vio, no lo que se esperaba. Si algo no está bien, va `false` y se arregla. Además, una respuesta por cada regla que se comprueba mirando (`sin_esquemas`, `lugar_con_fondo`, `objeto_personaje`, las que se agreguen, y `eventos_en_pantalla` con `"eventos": [[segundo, "qué pasa"], ...]` hasta el final). `python3 -m canal aprobar N jurado.json`.
7. Commit, push y `python3 -m canal enlazar N`.

## Aprender de cada video

`hoy` pide `aprender` cuando un video cumple 48 h medido. Mirar en este orden: omisiones, compartidos y recién después me gusta (así ordena Instagram lo que pesa para el alcance). Las omisiones y la curva sólo se ven en la app: pedirle a la persona una grabación de las estadísticas a las 48 h, una sola vez y por los primeros cotidianos (52 y 53). Mirar también dónde se fue la gente (`retencion.json` en los datos privados, si hay) y qué regla explica el resultado. Anotarlo con `python3 -m canal leccion l.json`:
- `{"video": 52, "que_paso": "...", "regla": "acto_primero", "a_favor": true}` suma evidencia a favor o en contra;
- con `"nueva": {"id": "...", "tipo": "prohibido", "texto": "..."}` crea una regla que frena desde ese momento.
Un error encontrado al mirar también se anota así. `reglas.json` es público: ahí no van nuestros números. Si `hoy` pide `revisar_reglas`, nuestros videos la contradicen (5 o más de cada lado): corregirla en `reglas.json` con la evidencia al lado y contárselo a la persona. Ojo: los que rompen las reglas son todos anteriores, así que la época también puede explicar la diferencia.

## Lo que no se hace nunca

- Publicar o programar sin permiso. `permiso.modo` en `config.json` lo cambia sólo la persona.
- Usar un canal que no esté en `config.json`.
- Apagar una prueba, bajar un umbral o contestar el jurado sin mirar para que un video pase.
- Subir claves, métricas o datos personales al repositorio, que es público.
