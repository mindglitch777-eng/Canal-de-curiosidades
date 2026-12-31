"""Investigación de virales: importa reels de otras cuentas y saca qué explota y qué no.

La medida es cuántas veces superó a lo NORMAL DE ESA CUENTA. Un millón de vistas en una cuenta
que siempre hace un millón no enseña nada; 380 mil en una que hace 29 mil, sí.
"""
import math, re, statistics as st
from . import datos as D

EXPLOTA_VECES, EXPLOTA_VISTAS, MADURO_DIAS = 5, 50_000, 3
# Orden = prioridad. Es una clasificación por palabras: orienta, no reemplaza mirar el video.
MOTORES = [
    ("reto", r"\breto\b|prueba(lo|la)\b|puedes (girar|levantar|hacer|aguantar)|te atreves|haz (la|el) (prueba|reto)|cuanto aguant"),
    ("asco", r"\basco|insecto|bichos?\b|gusano|caca|\bpis\b|orina|moco|inodoro|saliva|pedo|bacteria|cucaracha|roedor"),
    ("miedo", r"peligr|sobrevivi|muert|mata\b|matar|aterrador|inquietante|veneno|cianuro|asfix|tapar? .{0,30}respir|radiactiv"),
    ("utilidad", r"como (evitar|cuidar|elegir|saber)|cuando cambiar|consejo|truco|\berror|nunca hagas|que si ayudan|cuanta hay que"),
    ("te_pasa", r"te ha pasado|alguna vez|te ha empezado|has sentido|has dado cuenta|te tiembla|te pica|que te vibra|se te olvida|no puedes dejar"),
    ("por_que", r"por que|sabias que|como es posible|para que (sirve|son)"),
]


def motor(texto):
    t = D.limpio(texto)
    return next((n for n, p in MOTORES if re.search(p, t)), "dato")


def importar(archivo):
    v = D.abrir_respuesta(archivo)
    cuerpo = v.get("json") or v
    reels = cuerpo.get("reels")
    if reels is None:
        raise ValueError(f"{archivo}: no es una respuesta de reels ({str(v)[:120]})")
    base, visto = D.leer("virales.json", {}), D.ahora().isoformat(timespec="seconds")
    nuevos = 0
    for r in reels:
        if not r.get("id") or r.get("playsCount") is None:
            continue
        nuevos += r["id"] not in base
        texto = re.sub(r"\s+", " ", r.get("caption") or "").strip()[:500]
        base[r["id"]] = dict(cuenta=r["ownerUsername"], url=r["url"], fecha=r["timestamp"], vistas=r["playsCount"],
                             me_gusta=max(0, r.get("likesCount") or 0), comentarios=r.get("commentsCount") or 0,
                             segundos=round(r.get("videoDuration") or 0), texto=texto, motor=motor(texto), visto=visto, anuncio=bool(r.get("promo")))
    D.guardar("virales.json", base)
    return dict(cuenta=reels[0]["ownerUsername"] if reels else None, leidos=len(reels), nuevos=nuevos)


def analizar(base=None):
    """Agrega a cada reel 'veces' (contra la mediana de los OTROS reels maduros de su cuenta) y 'explota'."""
    base = D.leer("virales.json", {}) if base is None else base
    grupos, salida = {}, []
    for i, r in base.items():
        if r.get("anuncio"):      # vistas pagadas: no enseñan qué gusta
            continue
        dias = (D.fecha(r["visto"]) - D.fecha(r["fecha"])).total_seconds() / 86400
        grupos.setdefault(r["cuenta"], []).append(dict(r, id=i, maduro=dias >= MADURO_DIAS))
    for rs in grupos.values():
        for r in rs:
            otros = [o["vistas"] for o in rs if o is not r and o["maduro"]]
            if len(otros) < 4:
                continue
            r["veces"] = r["vistas"] / max(1, st.median(otros))
            r["explota"] = r["veces"] >= EXPLOTA_VECES and r["vistas"] >= EXPLOTA_VISTAS
            salida.append(r)
    return sorted(salida, key=lambda r: -r["veces"])


def por_motor(reels):
    r = {}
    for m in dict.fromkeys([n for n, _ in MOTORES] + ["dato"]):
        g = [x for x in reels if x["motor"] == m and (x["maduro"] or x["explota"])]
        if g:
            r[m] = dict(n=len(g), explotan=sum(x["explota"] for x in g),
                        tipico=round(st.median(x["veces"] for x in g), 2),
                        # media geométrica con 5 observaciones neutras: pocos casos no mandan
                        peso=round(math.exp(sum(math.log(max(.05, min(50, x["veces"]))) for x in g) / (len(g) + 5)), 2))
    return r


def miles(n):
    return f"{n:,}".replace(",", ".")


def informe():
    rs = analizar()
    if not rs:
        return "Todavía no hay suficientes reels importados."
    m = por_motor(rs)
    L = [f"# Qué explota en el nicho ({D.local(D.ahora()):%d/%m/%Y})", "",
         f"{len(rs)} reels de {len({r['cuenta'] for r in rs})} cuentas. 'Veces' compara con lo normal de esa misma cuenta.", "",
         "| Motor | Reels | Explotaron | Resultado típico | Peso |", "|---|---|---|---|---|"]
    L += [f"| {k} | {v['n']} | {v['explotan']} | x{v['tipico']} | {v['peso']} |" for k, v in sorted(m.items(), key=lambda q: -q[1]["peso"])]
    L += ["", "El motor sale de las palabras del texto del reel: es una guía, no una medición del video.", "", "## Los que más rompieron"]
    L += [f"- **x{r['veces']:.0f}** ({miles(r['vistas'])} vistas, {r['segundos']} s, {r['motor']}) [{r['cuenta']}]({r['url']}): {r['texto'][:140]}" for r in rs if r["explota"]][:12]
    return "\n".join(L) + "\n"
