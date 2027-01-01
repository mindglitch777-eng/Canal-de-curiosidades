"""Calendario y pedidos para Buffer. Este archivo nunca publica: arma el pedido exacto y Claude lo envía.

Frenos: permiso de la persona, control de calidad atado a la huella del archivo, solo los tres canales
propios, los horarios de cada red, tope de cola, y nada se repite aunque una corrida se corte a la mitad.
"""
import datetime as dt, subprocess, urllib.request
from zoneinfo import ZoneInfo
from . import datos as D, aprender, control
from .producir import Freno

REDES = ("youtube", "tiktok", "instagram")
VIVO = ("borrador", "programado", "publicado")
FRESCO_HORAS = 3


def activas(cfg):
    """Redes por las que hoy se puede publicar solo. YouTube espera: Buffer gratis no lo deja automático."""
    return [r for r in REDES if r not in cfg.get("redes_en_espera", [])]


def permitido(numero, cfg):
    m = cfg["permiso"]["modo"]
    return not cfg["pausado"] and (m == "todo" or m == "borrador" or (m == "tanda" and int(numero) in cfg["permiso"]["tanda"]))


def texto(v, red):
    return v["textos"]["youtube_descripcion" if red == "youtube" else red].strip()


def conciliar(nodos, cfg=None):
    """Pone al día qué hay en Buffer según Buffer mismo. Es lo que evita duplicados tras un corte."""
    cfg = cfg or D.config(); vs = D.leer("videos.json", {}); canal = {i: r for r, i in cfg["buffer"]["canales"].items()}
    est = {"draft": "borrador", "scheduled": "programado", "sending": "programado", "needs_approval": "borrador", "sent": "publicado", "error": "error"}
    vistos = {n["id"] for n in nodos}
    for n in nodos:
        red = canal.get(n["channelId"])
        for v in vs.values():
            p = v.setdefault("redes", {}).get(red) if red else None
            if red and ((p and p.get("id") == n["id"]) or (not p and v.get("textos") and (n.get("text") or "").strip() == texto(v, red))):
                v["redes"][red] = dict(id=n["id"], estado=est.get(n["status"], n["status"]), fecha=n.get("sentAt") or n.get("dueAt"))
    for v in vs.values():       # borrado a mano en Buffer: vuelve a quedar libre
        for red, p in list(v.get("redes", {}).items()):
            if p.get("id") and p["estado"] in ("borrador", "programado") and p["id"] not in vistos:
                del v["redes"][red]
    D.guardar("videos.json", vs)
    D.guardar("estado.json", dict(D.leer("estado.json", {}), buffer=D.ahora().isoformat(timespec="seconds")))


def banco(red):
    """Videos aprobados que esa red todavía no tiene, alternando motores y con el más fuerte primero."""
    w = aprender.pesos()
    libres = [dict(v, numero=int(n)) for n, v in D.leer("videos.json", {}).items() if v.get("estado") == "aprobado" and red not in v.get("redes", {}) and v.get("textos")]
    libres.sort(key=lambda v: (v.get("orden", 999), -w.get(v["motor"], 1), v["numero"]))
    r, ultimo = [], None
    while libres:
        i = next((i for i, v in enumerate(libres) if v["motor"] != ultimo), 0)
        r.append(libres.pop(i)); ultimo = r[-1]["motor"]
    return r


def turnos(red, cfg, n):
    """Próximos n horarios libres, en hora argentina. Cada red tiene sus horarios del día en config.json."""
    z, ahora, horas = ZoneInfo(cfg["zona"]), D.ahora(), cfg["horarios"][red]
    puestas = [D.fecha(p["fecha"]).astimezone(z) for v in D.leer("videos.json", {}).values()
               for p in [v.get("redes", {}).get(red)] if p and p.get("fecha") and p["estado"] in VIVO]
    d = ahora.astimezone(z).date(); r = []
    while len(r) < n:
        hoy = sum(t.date() == d for t in puestas)
        for h, m in (map(int, x.split(":")) for x in horas):
            t = dt.datetime(d.year, d.month, d.day, h, m, tzinfo=z)
            if len(r) < n and hoy < len(horas) and t > ahora + dt.timedelta(hours=1) and all(abs(t - x) >= dt.timedelta(minutes=90) for x in puestas):
                r.append(t); hoy += 1
        d += dt.timedelta(days=1)
    return r


def lugar(red, cfg, vs=None):
    """Cuántos más entran en la cola: unos días por delante, sin pasar el tope de Buffer."""
    vs = D.leer("videos.json", {}) if vs is None else vs
    cola = sum(v.get("redes", {}).get(red, {}).get("estado") in ("borrador", "programado") for v in vs.values())
    return max(0, min(cfg["buffer"]["maximo_en_cola"], cfg["buffer"]["dias_en_cola"] * len(cfg["horarios"][red])) - cola)


def pedido(v, red, cuando, cfg):
    q = dict(channelId=cfg["buffer"]["canales"][red], schedulingType="automatic", mode="customScheduled", dueAt=cuando.isoformat(timespec="seconds"),
             text=texto(v, red), assets=[dict(video=dict(id=v.get("asset")))])
    q["metadata"] = {"youtube": dict(youtube=dict(type="short", title=v["textos"]["youtube_titulo"], categoryId="27", privacy="public", madeForKids=False, isAiGenerated=True)),
                     "tiktok": dict(tiktok=dict(isAiGenerated=True)),
                     "instagram": dict(instagram=dict(type="reel", shouldShareToFeed=True, isAiGenerated=True))}[red]
    if cfg["permiso"]["modo"] == "borrador":
        q["saveToDraft"] = True
    return q


def plan(cfg=None):
    cfg = cfg or D.config()
    if cfg["pausado"]:
        raise Freno("el sistema está en pausa")
    if cfg["permiso"]["modo"] == "apagado":
        raise Freno("la publicación está apagada: falta que la persona dé permiso")
    s = D.leer("estado.json", {}).get("buffer")
    if not s or D.ahora() - D.fecha(s) > dt.timedelta(hours=FRESCO_HORAS):
        raise Freno("primero hay que leer Buffer (importar list_posts), para no repetir publicaciones")
    r, vs = [], D.leer("videos.json", {})
    for red in activas(cfg):
        elegidos = [v for v in banco(red) if permitido(v["numero"], cfg)][:lugar(red, cfg, vs)]
        for v, t in zip(elegidos, turnos(red, cfg, len(elegidos))):
            r.append(dict(numero=v["numero"], red=red, titulo=v["titulo"], cuando=t.isoformat(timespec="minutes"), falta="subir el archivo a Buffer" if not v.get("asset") else None, url=v.get("url"), pedido=pedido(v, red, t, cfg)))
    return r


def enlazar(numero, cfg=None):
    """Comprueba que el archivo subido al repositorio es el mismo que pasó el control y guarda su enlace."""
    cfg = cfg or D.config(); vs = D.leer("videos.json", {}); v = vs[str(numero)]
    f = D.RAIZ / "videos" / v["nombre"] / f"{v['nombre']}.mp4"
    if control.huella(f) != v["huella"]:
        raise Freno("el video cambió después del control: hay que volver a controlarlo")
    git = lambda *a: subprocess.run(["git", "-C", str(D.RAIZ), *a], capture_output=True, text=True, check=True).stdout.strip()
    rel = str(f.relative_to(git("rev-parse", "--show-toplevel")))
    if git("status", "--porcelain", "--", str(f)):
        raise Freno("falta guardar el video en el repositorio")
    sha = git("log", "-1", "--format=%H", "--", str(f))
    url = f"https://raw.githubusercontent.com/{cfg['repo']}/{sha}/{rel}"
    with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60) as q:
        if int(q.headers["Content-Length"]) != f.stat().st_size:
            raise Freno("el archivo en línea no es igual al local")
    v["url"] = url; v.pop("asset", None); D.guardar("videos.json", vs)
    return url


def anotar(numero, red=None, asset=None, id=None, fecha=None, estado="programado"):
    vs = D.leer("videos.json", {}); v = vs[str(numero)]
    if asset:
        v["asset"] = asset
    if red:
        if red not in REDES:
            raise Freno(f"red desconocida: {red}")
        ya = v["redes"].get(red)
        if ya and ya.get("id") not in (None, id):
            raise Freno(f"el video {numero} ya está en {red} ({ya['id']})")
        v["redes"][red] = dict(id=id, estado=estado, fecha=fecha)
    D.guardar("videos.json", vs)
