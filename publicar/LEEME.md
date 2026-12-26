# Subida automática a YouTube

GitHub corre `publicar.py` una vez por día. Toma los próximos videos de la cola, los sube en privado y los deja programados: YouTube los hace públicos a la hora exacta.

## Para usarlo
- **Encender o apagar**: `activo` en `config.json`. Ahí también están los `horarios`, en hora de Argentina. Apagar no cancela lo que ya quedó programado en YouTube.
- **Probar o subir uno suelto**: en [Actions, "Publicar en YouTube"](https://github.com/mindglitch777-eng/canal-de-curiosidades/actions/workflows/publicar.yml), botón "Run workflow":
  - `revisar`: prueba las claves y muestra el calendario. No sube nada.
  - `programar`: llena ya los horarios libres de las próximas 48 horas (sólo si está encendido).
  - `publicar_ahora`: sube el video de ese número y lo hace público en el momento, aunque esté apagado o sin aprobar.

## Archivos
- `cola.json`: los videos, en el orden en que salen. `aprobado: false` los saltea.
- `estado.json`: lo escribe el robot. Un video que figura ahí no se vuelve a subir. Para saltear uno que ya se subió a mano: `"7": {"estado": "subido a mano"}`.
- `sumar.py`: pasa a la cola los videos nuevos de la galería. `prueba.py`: prueba todo sin tocar YouTube.

## Claves
Van sólo en los [secretos del repositorio](https://github.com/mindglitch777-eng/canal-de-curiosidades/settings/secrets/actions): `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`. Nunca en archivos: este repositorio es público.

## Si algo falla
- La corrida queda en rojo con el motivo.
- Un video en `subiendo` quedó a medias. Mirar en YouTube Studio: si no está, borrar su entrada de `estado.json`; si está, dejarla.
- GitHub apaga las tareas programadas de un repositorio público tras 60 días sin actividad. Se vuelve a encender desde la misma página de Actions.
- El comentario fijado y TikTok no están incluidos.
