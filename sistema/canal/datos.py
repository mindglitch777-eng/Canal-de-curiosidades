"""Lectura y escritura de todo lo que el sistema recuerda (carpeta datos/)."""
import datetime as dt, glob, json, os, re, tempfile, unicodedata
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent


def carpeta():
    """El repositorio es público: métricas y calendario viven en la carpeta privada del proyecto."""
    privada = Path("/mnt/project-files/canal/datos")
    return Path(os.environ.get("CANAL_DATOS") or (privada if privada.exists() else RAIZ / "datos"))


def config():
    return json.loads(Path(os.environ.get("CANAL_CONFIG", RAIZ / "config.json")).read_text(encoding="utf-8"))


def leer(nombre, vacio):
    f = carpeta() / nombre
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else vacio


def guardar(nombre, valor):
    """Escribe entero o no escribe: un corte a mitad de camino no rompe los datos."""
    f = carpeta() / nombre
    f.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=f.parent, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as h:
        json.dump(valor, h, ensure_ascii=False, indent=1, sort_keys=False)
    os.replace(tmp, f)


def ahora():
    fijo = os.environ.get("CANAL_AHORA")
    return dt.datetime.fromisoformat(fijo) if fijo else dt.datetime.now(dt.timezone.utc)


def fecha(texto):
    f = dt.datetime.fromisoformat(texto.replace("Z", "+00:00"))
    return f if f.tzinfo else f.replace(tzinfo=dt.timezone.utc)


def local(f, cfg=None):
    return f.astimezone(ZoneInfo((cfg or config())["zona"]))


def limpio(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", t)).strip()


def _json_en(texto):
    dec = json.JSONDecoder()
    for m in re.finditer(r"[\[{]", texto):
        try:
            return dec.raw_decode(texto[m.start():])[0]
        except json.JSONDecodeError:
            continue
    raise ValueError("no hay datos legibles en el archivo")


def abrir_respuesta(archivo):
    """Respuesta de un conector guardada en disco, con o sin envoltorio de texto."""
    v = _json_en(Path(archivo).read_text(encoding="utf-8"))
    while True:
        if isinstance(v, list) and v and isinstance(v[0], dict) and v[0].get("type") == "text" and "text" in v[0]:
            v = _json_en(v[0]["text"])
        elif isinstance(v, dict) and set(v) == {"type", "text"}:
            v = _json_en(v["text"])
        else:
            return v


def archivos(patrones):
    r = []
    for p in patrones:
        r += sorted(glob.glob(p)) or [p]
    return r
