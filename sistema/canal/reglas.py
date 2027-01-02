"""Las reglas del canal: qué tiene que pasar y qué no puede volver a pasar. Viven en reglas.json, cada una con su evidencia.

Frenan todo video desde 'desde_video'. Los anteriores se critican con las mismas reglas ('canal critica N'), sin perder su aprobación.
Se aprende así: cada video medido pide una lección ('canal leccion'); sin ella no se puede empezar otro. Una lección suma evidencia
a favor o en contra de una regla, o crea una nueva, que desde ese momento es una pregunta obligatoria del jurado.
"""
import json, re, statistics as st
from pathlib import Path
from . import datos as D

ARCHIVO = D.RAIZ / "reglas.json"
TIPOS = ("pasa", "explica", "pregunta", "cierre")
SEG_MAX, MINIMO = 4, 5          # segundos sin que pase nada; videos de cada lado para que nuestros números opinen
CORTAS = set("de la el los las un una y o que se te tu tus en no por con a al del es lo si su mas para esto esta ya".split())


def todas():
    return json.loads(ARCHIVO.read_text(encoding="utf-8"))


def rige(numero):
    return int(numero) >= todas()["desde_video"]


def _palabras(t):
    return re.findall(r"[\wáéíóúñü]+", t.lower())


def _guion(f, t):
    """{regla: (bien, dato)} con 'sucesos': el guion partido en orden, diciendo de cada parte qué se ve y de qué tipo es."""
    from .guion import PALABRAS_SEG
    S, ids = f.get("sucesos") or [], ("acto_primero", "siempre_pasa_algo", "sin_explicar", "lo_peor_se_ve", "corte_final")
    r = dict(tema_cotidiano=(f.get("vivido", 0) >= 2, f"vivido {f.get('vivido', 'sin anotar')}"))
    limpio = lambda x: " ".join(_palabras(x))
    mal = "falta 'sucesos' en la ficha" if not S else "los sucesos no cubren el guion entero y en orden" if limpio(" ".join(s.get("dice", "") for s in S)) != limpio(t) else \
        next((f"suceso sin tipo válido o sin 'se_ve': {s.get('dice')}" for s in S if s.get("tipo") not in TIPOS or len(s.get("se_ve", "").split()) < 4), "")
    vistos = [s.get("se_ve", "").strip().lower() for s in S if s.get("tipo") == "pasa"]
    if not mal and len(set(vistos)) < len(vistos):
        mal = "dos sucesos muestran lo mismo: eso no es algo nuevo"
    if mal:
        return dict(r, **{i: (False, mal) for i in ids})
    ini, n = [], 0
    for s in S:
        ini.append(n / PALABRAS_SEG); n += len(_palabras(s["dice"]))
    pasa = [a for a, s in zip(ini, S) if s["tipo"] == "pasa"]
    r["acto_primero"] = (S[0]["tipo"] == "pasa" and len(pasa) > 1 and pasa[1] <= SEG_MAX, f"empieza con «{S[0]['tipo']}»" + (f", lo siguiente pasa en el {pasa[1]:.1f}" if len(pasa) > 1 else ""))
    # lo que dura cada hueco: desde que empieza un suceso hasta que empieza el próximo. El cierre queda afuera.
    fin = next((a for a, s in zip(ini, S) if s["tipo"] == "cierre"), n / PALABRAS_SEG)
    # La única frase que explica (sin_explicar) puede estirar su hueco hasta 6 s: la costra, que explotó, lo hace.
    exp = [a for a, s in zip(ini, S) if s["tipo"] == "explica"]
    h = [(b - a, a, 6 if any(a <= x < b for x in exp) else SEG_MAX + .2) for a, b in zip([0] + pasa, pasa + [fin]) if b > a]
    peor = max(h, key=lambda x: x[0] - x[2], default=(99, 0, 0)); r["siempre_pasa_algo"] = (peor[0] <= peor[2], f"{peor[0]:.1f} s desde el {peor[1]:.1f}")
    ex = [s["dice"] for s in S if s["tipo"] == "explica"]
    r["sin_explicar"] = (len(ex) <= 1 and all(len(_palabras(x)) <= 15 for x in ex), " / ".join(ex) or "ninguna")
    g = f.get("giro", ""); en = next((i for i, s in enumerate(S) if g and limpio(s["dice"]) in limpio(g) or limpio(g) in limpio(s["dice"])), None)
    d = ini[en] / (n / PALABRAS_SEG) if en is not None else None
    r["lo_peor_se_ve"] = (d is not None and .45 <= d <= .9 and S[en]["tipo"] == "pasa", "el giro no coincide con un suceso" if d is None else f"en el {d:.0%}, tipo «{S[en]['tipo']}»")
    u = max((i for i, s in enumerate(S) if s.get("revela")), default=None)
    cola = None if u is None else sum(len(_palabras(s["dice"])) for s in S[u + 1:]) / PALABRAS_SEG
    r["corte_final"] = (cola is not None and cola <= 3.2 and S[u]["tipo"] == "pasa", "ningún suceso lleva 'revela': true" if cola is None else f"{cola:.1f} s después de «{S[u]['dice']}»")
    return r


def carteles(escena):
    """[(toma, texto)] de cada rótulo escrito en escena.js, también los que eligen entre dos textos."""
    r = []
    for i, toma in enumerate(re.split(r"^toma\(", escena, flags=re.M)[1:]):
        for m in re.finditer(r"\b(?:rotulo|grande)\((.*?)(?=,\s*-?[\d(]|$)", toma, flags=re.M):
            for a in re.findall(r"'((?:[^'\\]|\\.)*)'", re.sub(r"K\('[^']*'\)", "", m[1])) or ["(variable)"]:
                r.append((i, a))
    return r, len(re.findall(r"^toma\(", escena, flags=re.M))


def _escena(escena, t):
    C, n = carteles(escena)
    dichas = {D.limpio(w)[:5] for w in _palabras(t)}
    rep = [x for _, x in C if (q := [w for w in D.limpio(x).split() if w not in CORTAS]) and all(w[:5] in dichas for w in q)]
    con = len({i for i, _ in C})
    return dict(cartel_que_repite=(not rep, ", ".join(rep)), pocos_carteles=(con <= max(1, n // 4), f"{con} de {n} tomas"),
                arranque_sin_cartel=(not [x for i, x in C if i == 0], ", ".join(x for i, x in C if i == 0)))


def automaticas(carpeta):
    """{regla: (bien, dato)} para todo lo que se puede comprobar leyendo la carpeta."""
    c = Path(carpeta); f = json.loads((c / "ficha.json").read_text(encoding="utf-8")); t = (c / "g.txt").read_text(encoding="utf-8")
    r = _guion(f, t)
    if (c / "escena.js").exists():
        r.update(_escena((c / "escena.js").read_text(encoding="utf-8"), t))
    return r


def pruebas(carpeta):
    """Para el control: las reglas automáticas, como fallas. Los videos anteriores a las reglas no las llevan."""
    c = Path(carpeta); f = json.loads((c / "ficha.json").read_text(encoding="utf-8"))
    if not rige(f["numero"]):
        return []
    A = automaticas(c)
    return [dict(nivel="bien" if A[r["id"]][0] else "falla", prueba=f"regla {r['id']}: {r['texto']}", dato=str(A[r["id"]][1])) for r in todas()["reglas"] if r["id"] in A]


def _eventos(v, dur=None):
    E = v.get("eventos") or []
    if len(E) < 3 or any(len(str(x[1]).split()) < 3 for x in E):
        return False
    s = [float(x[0]) for x in E]
    return s[0] <= 1 and s[1] <= SEG_MAX and s == sorted(s) and len({str(x[1]).lower() for x in E}) == len(E) and max(b - a for a, b in zip(s, s[1:] + [dur or s[-1]])) <= SEG_MAX + .5


def jurado_falta(numero, respuestas, dur=None):
    """Reglas que se comprueban mirando y que el jurado no contestó, contestó mal o no explicó."""
    if not rige(numero):
        return []
    mal = []
    for r in todas()["reglas"]:
        v = respuestas.get(r["id"], {})
        if r["control"] in ("mirar", "eventos") and not (v.get("bien") is True and len(v.get("que_vi", "").split()) >= 8 and (r["control"] == "mirar" or _eventos(v, dur))):
            mal.append(r["id"])
    return mal


def critica(carpeta):
    """Autocrítica de cualquier video, también los viejos. Lo que se juzga mirando sale de la auditoría guardada."""
    c = Path(carpeta); n = str(json.loads((c / "ficha.json").read_text(encoding="utf-8"))["numero"])
    A, M = automaticas(c), D.leer("auditoria.json", {}).get(n, {})
    return {r["id"]: (M[r["id"]]["bien"], M[r["id"]]["que_vi"]) if r["id"] in M else A.get(r["id"], (None, "falta mirarlo")) for r in todas()["reglas"]}


# ---------- aprender ----------
def balance():
    """Por regla: cómo les fue a los videos que la cumplen contra los que la rompen. Hasta MINIMO de cada lado, no opina."""
    from . import medir
    M, V = D.leer("auditoria.json", {}), {}
    for x in medir.resultados():
        if x["maduro"] and x.get("video") and x["vistas"] >= 20:
            V.setdefault(str(x["video"]), []).append(x["veces"])
    r = {}
    for g in todas()["reglas"]:
        si, no = ([st.median(V[n]) for n, a in M.items() if n in V and a.get(g["id"], {}).get("bien") is b] for b in (True, False))
        dice = "faltan datos" if min(len(si), len(no)) < MINIMO else "confirmada" if st.median(si) > st.median(no) * 1.2 else "en duda"
        r[g["id"]] = dict(cumplen=len(si), rompen=len(no), dice=dice, **(dict(va=round(st.median(si), 2), sin=round(st.median(no), 2)) if si and no else {}))
    return r


def pendientes():
    """Videos propios ya medidos (48 h) que todavía no dejaron una lección."""
    from . import medir
    L = {str(x["video"]) for x in D.leer("lecciones.json", [])}
    return sorted({str(x["video"]) for x in medir.resultados() if x["maduro"] and x.get("video") and rige(x["video"])} - L, key=int)


def _validar(r):
    falta = [k for k in ("id", "texto", "tipo", "evidencia") if not r.get(k)]
    if falta or r["tipo"] not in ("obligatorio", "prohibido") or not all(e.get("dice") and "a_favor" in e for e in r["evidencia"]):
        raise ValueError("regla incompleta: lleva id, texto, tipo (obligatorio o prohibido) y evidencia" + (f"; falta {', '.join(falta)}" if falta else ""))


def leccion(x):
    """{que_paso, regla, a_favor, video?} suma evidencia; con 'nueva': {id, tipo, texto} crea la regla. En reglas.json (público) no van nuestros números."""
    R = todas()
    if not x.get("que_paso") or len(x["que_paso"].split()) < 6:
        raise ValueError("la lección tiene que contar qué pasó")
    ev = dict(fecha=D.ahora().date().isoformat(), dice=x.get("publico") or "Lección de un video propio; el detalle es privado.", a_favor=bool(x.get("a_favor", True)))
    if x.get("nueva"):
        n = dict(x["nueva"], control="mirar", evidencia=[ev]); _validar(n)
        if any(r["id"] == n["id"] for r in R["reglas"]):
            raise ValueError("esa regla ya existe: sumar evidencia en lugar de repetirla")
        R["reglas"].append(n); x["regla"] = n["id"]
    else:
        g = next((r for r in R["reglas"] if r["id"] == x.get("regla")), None)
        if not g:
            raise ValueError("decir qué regla confirma o contradice, o crear una con 'nueva'")
        g["evidencia"].append(ev)
    ARCHIVO.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    D.guardar("lecciones.json", D.leer("lecciones.json", []) + [dict(x, cuando=D.ahora().isoformat(timespec="seconds"))])


def informe():
    B, L = balance(), ["# Reglas que frenan (leer antes de escribir)"]
    for r in todas()["reglas"]:
        b = B[r["id"]]; f = sum(e["a_favor"] for e in r["evidencia"])
        L.append(f"- [{r['tipo'].upper()}] {r['id']}: {r['texto']}. Evidencia: {f} a favor, {len(r['evidencia']) - f} en contra. Nuestros videos: {b['dice']} ({b['cumplen']} la cumplen, {b['rompen']} la rompen)")
    u = D.leer("lecciones.json", [])[-8:]
    return "\n".join(L + (["", "# Últimas lecciones"] + [f"- video {x.get('video', '-')}: {x['que_paso']} ({x['regla']})" for x in u] if u else []))
