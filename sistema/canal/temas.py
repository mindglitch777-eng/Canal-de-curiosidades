"""Banco de temas con puntaje. Claude propone; el puntaje ordena y los filtros descartan.

Lo que más pesa es 'vivido': ¿cuánta gente ya pasó por ese momento y se quedó con la pregunta?
  3 = casi todos, seguido (golpearse el meñique)   2 = mucha gente, alguna vez (el primer cigarrillo)
  1 = hay que proponérselo (un truco o un reto)     0 = le pasa a pocos
'acto' sólo suma, nunca frena (sale de una sola cuenta: hipótesis a probar):
  2 = lo hace la persona y sospecha que está mal   1 = lo hace, sin duda ni culpa   0 = el cuerpo lo hace solo
"""
from . import datos as D, aprender

OBLIGATORIOS = ["titulo", "gancho", "motor", "destinatario", "sorpresa", "fuentes", "pregunta", "vivido"]
VACIAS = set("de la el los las un una y o que se te tu tus en no por con a al del es lo si su mas cuando como para esto esta".split())


def claves(t):
    return {p[:6] for p in D.limpio(t).split() if len(p) > 2 and p not in VACIAS}


def parecido(a, b):
    a, b = claves(a), claves(b)
    return len(a & b) / max(1, min(len(a), len(b)))


def repetido(tema):
    ya = [(f"video {n}", v["titulo"]) for n, v in D.leer("videos.json", {}).items()]
    ya += [(f"tema {k}", v["titulo"]) for k, v in D.leer("temas.json", {}).items() if k != tema.get("id")]
    return [(q, t) for q, t in ya if len(claves(t)) > 1 and parecido(tema["titulo"], t) >= .6]


def puntaje(t):
    """0 a 100. Pesa el motor (con lo que aprendimos), a quién se lo mandan y si ya explotó en otra cuenta."""
    p = 30 * min(1.5, aprender.pesos().get(t["motor"], 1)) / 1.5
    p += 35 * t.get("vivido", 1) / 3
    p += 10 if len(t["destinatario"].split()) >= 3 else 4
    p += 10 * min(1, t.get("referencia_veces", 0) / 10)
    p += 10 * t.get("acto", 1 if t.get("se_hace_con_el_cuerpo") else 0) / 2
    p += 5 if len(t["sorpresa"].split()) >= 6 else 1
    return round(p, 1)


def agregar(t):
    falta = [k for k in OBLIGATORIOS if t.get(k) in (None, "", [])]
    if falta:
        raise ValueError("faltan datos: " + ", ".join(falta))
    if len(t["fuentes"]) < 2:
        raise ValueError("hacen falta 2 fuentes para que un tema entre")
    if t["vivido"] not in (0, 1, 2, 3):
        raise ValueError("'vivido' va de 0 a 3")
    if t.get("acto", 0) not in (0, 1, 2):
        raise ValueError("'acto' va de 0 a 2")
    if t["vivido"] < 2 and not t.get("viene_de"):
        raise ValueError("no es un momento cotidiano: sólo entra si es la secuela de un ganador nuestro")
    r = repetido(t)
    if r and not t.get("version_nueva"):
        raise ValueError(f"se parece demasiado a {r[0][0]}: {r[0][1]}")
    base = D.leer("temas.json", {})
    i = t.get("id") or str(max([int(k) for k in base] or [0]) + 1)
    base[i] = dict({k: v for k, v in t.items() if k != "id"}, estado="libre", desde=D.ahora().date().isoformat())
    D.guardar("temas.json", base)
    return i


def ranking():
    return sorted([dict(t, id=i, puntaje=puntaje(t)) for i, t in D.leer("temas.json", {}).items() if t["estado"] == "libre"], key=lambda t: -t["puntaje"])
