"""Sube a YouTube los videos de cola.json y los deja programados.

Sólo usa la biblioteca estándar. Las claves llegan por variables de entorno
(secretos de GitHub) y nunca se imprimen. Ver LEEME.md.

El avance queda en estado.json, que se guarda en el repositorio ANTES y DESPUÉS
de cada subida: si algo se corta en el medio, el video queda "subiendo" y no se
vuelve a subir solo. Preferimos un video trabado a uno publicado dos veces.
"""
import base64
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
URL_TOKEN = "https://oauth2.googleapis.com/token"
URL_SUBIDA = "https://www.googleapis.com/upload/youtube/v3/videos"
URL_GITHUB = "https://api.github.com"
CLAVES = ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")
MARGEN = timedelta(minutes=30)  # no programar para dentro de menos que esto
ESPERA = 5  # segundos entre reintentos; crece en cada uno


class Problema(Exception):
    """Error explicado para la persona."""


class Rechazado(Problema):
    """YouTube no aceptó empezar la subida: el video no quedó en el canal."""


def pedir(url, metodo="GET", cuerpo=None, cabeceras=None, espera=60):
    """Devuelve (código, cabeceras, cuerpo), también cuando el código es de error."""
    pedido = urllib.request.Request(url, data=cuerpo, method=metodo, headers=cabeceras or {})
    try:
        with urllib.request.urlopen(pedido, timeout=espera) as r:
            return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read()


def motivo(cuerpo):
    """El motivo de un error de Google, sin volcar la respuesta entera."""
    try:
        error = json.loads(cuerpo)["error"]
        if isinstance(error, str):
            return error
        detalles = error.get("errors") or [{}]
        return f'{detalles[0].get("reason", "")}: {error.get("message", "")}'.strip(": ")
    except (ValueError, KeyError, TypeError, AttributeError):
        return "respuesta sin detalle"


# --- Google -----------------------------------------------------------------

def sacar_acceso():
    faltan = [c for c in CLAVES if not os.environ.get(c, "").strip()]
    if faltan:
        raise Problema("Faltan cargar estos secretos en el repositorio: " + ", ".join(faltan))
    datos = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"].strip(),
        "client_secret": os.environ["YT_CLIENT_SECRET"].strip(),
        "refresh_token": os.environ["YT_REFRESH_TOKEN"].strip(),
        "grant_type": "refresh_token",
    }).encode()
    codigo, _, cuerpo = pedir(URL_TOKEN, "POST", datos)
    if codigo != 200:
        porque = motivo(cuerpo)
        ayuda = {
            "invalid_grant": "el refresh token venció o se revocó: hay que sacar uno nuevo",
            "invalid_client": "el ID o el secreto de cliente están mal copiados",
            "unauthorized_client": "el refresh token se sacó con otra credencial",
        }.get(porque, "revisar los tres secretos")
        raise Problema(f"Google no aceptó las claves ({porque}): {ayuda}.")
    respuesta = json.loads(cuerpo)
    if "youtube" not in respuesta.get("scope", "youtube"):
        raise Problema("El permiso no incluye subir videos: falta el alcance youtube.upload.")
    acceso = respuesta["access_token"]
    if os.environ.get("GITHUB_ACTIONS"):
        print(f"::add-mask::{acceso}")
    return acceso


def ficha(video, config, publica):
    """publica: fecha en la que YouTube lo hace público, o None para ya mismo."""
    estado = {"privacyStatus": "public", "selfDeclaredMadeForKids": False}
    if publica:
        estado["privacyStatus"] = "private"  # YouTube lo exige para programar
        estado["publishAt"] = a_texto(publica)
    return {
        "snippet": {
            "title": video["titulo"],
            "description": video["descripcion"],
            "categoryId": config["categoria"],
            "defaultLanguage": config["idioma"],
            "defaultAudioLanguage": config["idioma"],
        },
        "status": estado,
    }


def subir(acceso, archivo, datos):
    """Subida reanudable. Devuelve la respuesta de YouTube con el video creado."""
    largo = archivo.stat().st_size
    permiso = {"Authorization": f"Bearer {acceso}"}
    codigo, cabeceras, cuerpo = pedir(
        URL_SUBIDA + "?uploadType=resumable&part=snippet,status", "POST",
        json.dumps(datos).encode(),
        {**permiso, "Content-Type": "application/json; charset=UTF-8",
         "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(largo)})
    if codigo != 200:
        raise Rechazado(f"YouTube rechazó la subida ({codigo}, {motivo(cuerpo)}).")
    destino = cabeceras["Location"]

    desde = 0
    for intento in range(6):
        if intento:
            time.sleep(ESPERA * 2 ** (intento - 1))
        try:
            if intento:  # preguntar cuánto llegó antes de seguir
                codigo, cabeceras, cuerpo = pedir(
                    destino, "PUT", b"", {**permiso, "Content-Range": f"bytes */{largo}"})
                if codigo in (200, 201):
                    return json.loads(cuerpo)
                if codigo == 308:
                    rango = cabeceras.get("Range")
                    desde = int(rango.rsplit("-", 1)[1]) + 1 if rango else 0
                elif codigo < 500:
                    break
                else:
                    continue
            with archivo.open("rb") as f:
                f.seek(desde)
                codigo, cabeceras, cuerpo = pedir(
                    destino, "PUT", f,
                    {**permiso, "Content-Type": "video/mp4",
                     "Content-Length": str(largo - desde),
                     "Content-Range": f"bytes {desde}-{largo - 1}/{largo}"}, 600)
            if codigo in (200, 201):
                return json.loads(cuerpo)
            if codigo != 308 and codigo < 500:
                break
        except OSError as e:
            print(f"  Se cortó la conexión ({type(e).__name__}); reintento.")
    raise Problema(f"La subida no terminó ({codigo}, {motivo(cuerpo)}).")


# --- Repositorio ------------------------------------------------------------

def anotar(numero, dato):
    """Guarda en estado.json del repositorio cómo quedó un video (None lo borra)."""
    url = f'{URL_GITHUB}/repos/{os.environ["GITHUB_REPOSITORY"]}/contents/publicar/estado.json'
    rama = os.environ["RAMA"]
    cabeceras = {"Authorization": f'Bearer {os.environ["GITHUB_TOKEN"]}',
                 "Accept": "application/vnd.github+json"}
    for intento in range(5):
        if intento:
            time.sleep(ESPERA * intento)
        try:
            codigo, _, cuerpo = pedir(f"{url}?ref={urllib.parse.quote(rama)}", cabeceras=cabeceras)
            if codigo != 200:
                continue
            actual = json.loads(cuerpo)
            estado = json.loads(base64.b64decode(actual["content"]))
            if dato is None:
                estado.pop(str(numero), None)
            else:
                estado[str(numero)] = dato
            texto = json.dumps(estado, ensure_ascii=False, indent=2) + "\n"
            como = dato["estado"] if dato else "vuelve a la cola"
            codigo, _, cuerpo = pedir(url, "PUT", json.dumps({
                "message": f"Video {numero}: {como} [skip ci]",
                "content": base64.b64encode(texto.encode()).decode(),
                "sha": actual["sha"], "branch": rama}).encode(), cabeceras)
            if codigo in (200, 201):
                return estado
        except OSError:
            pass  # reintentar: repetir la misma anotación no cambia nada
    raise Problema(f"No pude guardar el avance en el repositorio ({codigo}).")


# --- Cola y horarios ----------------------------------------------------------

def a_texto(fecha):
    return fecha.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def lindo(texto, zona):
    fecha = datetime.fromisoformat(texto.replace("Z", "+00:00"))
    return fecha.astimezone(ZoneInfo(zona)).strftime("%d/%m a las %H:%M")


def revisar_ficha(v):
    if not v["titulo"].strip() or len(v["titulo"]) > 100:
        raise Problema(f'Video {v["n"]}: el título está vacío o pasa los 100 caracteres.')
    if len(v["descripcion"].encode()) > 5000:
        raise Problema(f'Video {v["n"]}: la descripción es demasiado larga.')
    if set("<>") & set(v["titulo"] + v["descripcion"]):
        raise Problema(f'Video {v["n"]}: YouTube no acepta los signos < ni > en los textos.')


def pendientes(cola, estado):
    return [v for v in cola if v["aprobado"] and str(v["n"]) not in estado]


def lugares_libres(config, estado, ahora):
    """Próximos horarios que todavía no tienen un video programado."""
    zona = ZoneInfo(config["zona"])
    ocupados = {d.get("publica") for d in estado.values()}
    hasta = ahora + timedelta(hours=config["adelanto_horas"])
    dia, libres = ahora.astimezone(zona).date(), []
    while dia <= hasta.astimezone(zona).date():
        for h in sorted(config["horarios"]):
            hora, minuto = map(int, h.split(":"))
            fecha = datetime(dia.year, dia.month, dia.day, hora, minuto, tzinfo=zona)
            if ahora + MARGEN <= fecha <= hasta and a_texto(fecha) not in ocupados:
                libres.append(fecha)
        dia += timedelta(days=1)
    return libres


def bajar(video, carpeta):
    archivo = Path(carpeta) / f'{video["n"]}.mp4'
    for intento in range(4):
        if intento:
            time.sleep(ESPERA * intento)
        try:
            with urllib.request.urlopen(video["archivo"], timeout=120) as r, archivo.open("wb") as f:
                esperado = int(r.headers.get("Content-Length") or 0)
                while parte := r.read(1 << 20):
                    f.write(parte)
        except OSError:
            continue
        with archivo.open("rb") as f:
            es_mp4 = f.read(12)[4:8] == b"ftyp"
        if es_mp4 and (not esperado or archivo.stat().st_size == esperado):
            return archivo
    raise Problema(f'Video {video["n"]}: no pude bajar el archivo {video["archivo"]}')


def publicar_uno(acceso, video, config, publica):
    n = video["n"]
    revisar_ficha(video)
    cuando = {"publica": a_texto(publica)} if publica else {}
    with tempfile.TemporaryDirectory() as carpeta:
        archivo = bajar(video, carpeta)
        anotar(n, {"estado": "subiendo", **cuando})
        try:
            hecho = subir(acceso, archivo, ficha(video, config, publica))
        except Rechazado:
            anotar(n, None)  # nunca llegó al canal: puede volver a intentarse
            raise
    link = f'https://youtube.com/shorts/{hecho["id"]}'
    print(f'Video {n} subido al canal "{hecho.get("snippet", {}).get("channelTitle", "?")}": {link}')
    if not publica:
        cuando = {"publica": a_texto(datetime.now(timezone.utc))}
    return anotar(n, {"estado": "programado" if publica else "publicado", **cuando, "link": link})


# --- Acciones -----------------------------------------------------------------

def resumen(config, cola, estado, ahora):
    lineas = ["Publicación automática: " + ("ENCENDIDA" if config["activo"] else "APAGADA"),
              "Horarios: " + ", ".join(config["horarios"]) + f' ({config["zona"]})']
    for n, d in estado.items():
        cuando = " el " + lindo(d["publica"], config["zona"]) if "publica" in d else ""
        lineas.append(f'- Video {n}: {d["estado"]}{cuando} {d.get("link", "")}'.rstrip())
    faltan = pendientes(cola, estado)
    lineas.append(f"Quedan {len(faltan)} videos aprobados en la cola. Los próximos lugares:")
    for fecha, v in zip(lugares_libres(config, estado, ahora), faltan):
        lineas.append(f'- {fecha.strftime("%d/%m %H:%M")}: {v["n"]}, {v["titulo"]}')
    sin_ok = [str(v["n"]) for v in cola if not v["aprobado"] and str(v["n"]) not in estado]
    if sin_ok:
        lineas.append("Esperan aprobación: " + ", ".join(sin_ok))
    return "\n".join(lineas)


def avisar_trabados(estado):
    trabados = [n for n, d in estado.items() if d["estado"] == "subiendo"]
    if trabados:
        raise Problema(
            f'Los videos {", ".join(trabados)} quedaron a medio subir. Mirá en YouTube Studio si '
            "están: si no están, borrá su entrada de publicar/estado.json para que vuelvan a la cola.")


def main():
    config, cola, estado = (json.loads((AQUI / f"{x}.json").read_text(encoding="utf-8"))
                            for x in ("config", "cola", "estado"))
    accion = os.environ.get("ACCION") or "programar"
    ahora = datetime.now(timezone.utc)

    if accion == "programar" and not config["activo"]:
        print("La publicación automática está apagada (activo: false en publicar/config.json).")
        return

    if accion == "revisar":
        print(resumen(config, cola, estado, ahora))
        for v in cola:
            revisar_ficha(v)
        sacar_acceso()
        print("Las claves de YouTube funcionan. No se subió nada.")

    elif accion == "publicar_ahora":
        numero = os.environ.get("NUMERO", "").strip()
        video = next((v for v in cola if str(v["n"]) == numero), None)
        if not video:
            raise Problema(f'No hay ningún video con el número "{numero}" en la cola.')
        if numero in estado:
            raise Problema(f'El video {numero} ya figura como {estado[numero]["estado"]}.')
        publicar_uno(sacar_acceso(), video, config, None)

    elif accion == "programar":
        lugares = lugares_libres(config, estado, ahora)
        for fecha, video in zip(lugares, pendientes(cola, estado)):
            # Un acceso dura una hora: se pide uno nuevo para cada video.
            estado = publicar_uno(sacar_acceso(), video, config, fecha)
        print(resumen(config, cola, estado, ahora))

    else:
        raise Problema(f"No conozco la acción {accion}.")

    avisar_trabados(estado)


if __name__ == "__main__":
    try:
        main()
    except Problema as e:
        print(f"::error::{e}" if os.environ.get("GITHUB_ACTIONS") else f"ERROR: {e}")
        sys.exit(1)
