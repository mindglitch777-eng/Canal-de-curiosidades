"""Control del guion ANTES de gastar en voz y dibujo. 'falla' frena; 'aviso' obliga a mirar."""
import json, re
from pathlib import Path
from . import datos as D, reglas

PALABRAS_SEG = 2.75        # ritmo medido en los 11 videos con la voz Iapetus
TU = r"\b(te|ti|tu|tus|tuyo|tuya|contigo|tú)\b"
ORDENES = r"\b(haz|prueba|pru[ée]balo|mira|m[íi]rate|pon|gira|dibuja|empuja|cierra|abre|levanta|toca|aguanta|cu[ée]ntame|env[íi]a\w*|etiqueta|m[áa]nda\w*|intenta\w*|sigue|suelta|para|preg[úu]nta\w*|imagina|su[ée]lta\w*|tapa|aprieta|cuenta|\w+[aei]s|\w+(aste|iste))\b"
VOSEO = r"\b(vos|sos|tenés|podés|querés|sabés|hacés|sentís|ponés|movés|mirá|probá|andá|hacé|poné|contame|mandale|mandalo)\b"
PLANTILLA = r"sab[íi]as que|hola|bienvenid|en este video|hoy te|hoy vamos|no vas a creer|datos? curios"
TIBIAS = r"muchas veces|generalmente|algunos expertos|seg[úu]n estudios|resulta que|curiosamente|es importante|cabe destacar|b[áa]sicamente"
RELLENO = r"suscr[íi]b|dale like|s[íi]gueme para"
COMPARTE = r"\b(env[íi]a\w*|m[áa]nda\w*|comparte\w*|etiqueta\w*|preg[úu]nta\w*selo|hazle|mu[ée]stra\w*)\b"
CAMPOS = ["numero", "nombre", "titulo", "motor", "formato", "destinatario", "respuesta", "giro", "fuentes", "afirmaciones", "textos"]
TEXTOS = {"youtube_titulo": 100, "youtube_descripcion": 4500, "tiktok": 2200, "instagram": 2200, "comentario": 500}


def frases(t):
    return [f.strip() for f in re.split(r"(?<=[.?!])\s+", t.replace("...", "…")) if re.search(r"\w", f)]


def palabras(t):
    return re.findall(r"[\wáéíóúñü]+", t.lower())


def revisar(carpeta, cfg=None):
    cfg, c, P = cfg or D.config(), Path(carpeta), []
    def p(nivel, nombre, bien, dato=""):
        P.append(dict(nivel="bien" if bien else nivel, prueba=nombre, dato=str(dato)))
    try:
        f = json.loads((c / "ficha.json").read_text(encoding="utf-8"))
        t = (c / "g.txt").read_text(encoding="utf-8").strip()
    except (OSError, ValueError) as e:
        return [dict(nivel="falla", prueba="ficha.json y g.txt se pueden leer", dato=str(e))]
    falta = [k for k in CAMPOS if not f.get(k) and not (k == "afirmaciones" and f.get("heredado"))]
    p("falla", "la ficha está completa", not falta, ", ".join(falta))
    if falta:
        return P
    F, W = frases(t), palabras(t)
    cuenta = sum(q[2] for q in json.loads((c / "cfg.json").read_text(encoding="utf-8")).get("cuenta", [])) if (c / "cfg.json").exists() else 0
    lo, hi = cfg["duracion"][f["formato"]]
    seg = len(W) / PALABRAS_SEG + cuenta * .6
    n0 = len(palabras(F[0]))
    p("falla", "gancho de 14 palabras o menos", n0 <= 14, f"{n0}: {F[0]}")
    dos = " ".join(F[:2]).lower()
    p("falla", "el gancho le habla a quien mira", re.search(TU, dos) or re.search(ORDENES, dos), F[0])
    p("falla", "sin arranque de plantilla", not re.search(PLANTILLA, dos))
    rk = {q[:5] for q in palabras(f["respuesta"]) if len(q) > 3}
    dichas = {q[:5] for q in palabras(F[0])}
    p("falla", "el gancho no regala la respuesta", len(rk & dichas) < 2, ", ".join(rk & dichas))
    donde = lambda s: (len(palabras(t[:t.find(s)])) / len(W)) if s in t else None
    r, g = donde(f["respuesta"]), donde(f["giro"])
    p("falla", "la respuesta está textual en el guion y no llega temprano", r is not None and r >= (.3 if f["motor"] == "reto" else .4), "no aparece" if r is None else f"{r:.0%}")
    p("falla", "hay un segundo gancho entre el 30 % y el 85 %", g is not None and .3 <= g <= .85, "no aparece" if g is None else f"{g:.0%}")
    # Indicios de un solo par de reels de una cuenta (36,2 M contra 21 mil): avisan, no frenan.
    if r is not None and g is not None:
        p("aviso", "indicio: la respuesta llega entre el 55 % y el 80 %", .55 <= r <= .8, f"{r:.0%}")
        p("aviso", "indicio: después de la respuesta aparece algo peor o más raro", g > r, f"respuesta {r:.0%}, giro {g:.0%}")
    p("aviso", "indicio: el cierre pide mandárselo a alguien", re.search(COMPARTE, " ".join(F[-3:]).lower()), F[-1])
    con = sum(bool(re.search(TU, x.lower()) or re.search(ORDENES, x.lower())) for x in F)
    p("falla", "quien mira está en 1 de cada 3 frases o más", con / len(F) >= .35, f"{con} de {len(F)}")
    largo = max(F, key=lambda x: len(palabras(x)))
    p("falla", "ninguna frase pasa de 20 palabras", len(palabras(largo)) <= 20, largo if len(palabras(largo)) > 20 else "")
    p("falla", f"dura lo pedido ({f['formato']}: {lo} a {hi} s)", lo * .85 <= seg <= hi * 1.08, f"{seg:.0f} s estimados, {len(W)} palabras")
    p("falla", "español neutro, sin voseo", not re.search(VOSEO, t.lower()), ", ".join(re.findall(VOSEO, t.lower())))
    p("falla", "sin frases tibias ni pedidos de like", not re.search(TIBIAS + "|" + RELLENO, t.lower()))
    p("falla", "2 fuentes o más, todas con enlace", len(f["fuentes"]) >= 2 and all(str(x).startswith("https://") for x in f["fuentes"]), len(f["fuentes"]))
    mal = [a.get("dice", "?") for a in f.get("afirmaciones", []) if not (a.get("dice") and a["dice"] in t and a.get("fuente") in f["fuentes"] and a.get("cita"))] or (["sin citas (video anterior al sistema)"] if f.get("heredado") else [])
    # los 11 anteriores al sistema traen sus fuentes en la ficha, sin cita textual frase por frase
    p("aviso" if f.get("heredado") else "falla", "cada afirmación está en el guion, con su fuente y la cita que la respalda", not mal, "; ".join(mal))
    dudosos = [x for x in F if re.search(r"\d|\b(cien|mil|millones|siempre|nunca|todos|nadie|por ciento|cada diez)\b", x.lower()) and not any(a["dice"] in x or x in a["dice"] for a in f.get("afirmaciones", []))]
    p("aviso", "los números y absolutos tienen respaldo", not dudosos, " / ".join(dudosos))
    tx = f["textos"]
    mal = [k for k, m in TEXTOS.items() if not tx.get(k) or len(tx[k]) > m]
    p("falla", "textos listos para las tres redes", not mal, ", ".join(mal))
    p("aviso", "el título no regala la respuesta", len(rk & {q[:5] for q in palabras(tx.get("youtube_titulo", ""))}) < 2)
    ya = [n for n, v in D.leer("videos.json", {}).items() if int(n) != int(f["numero"]) and v["titulo"] == f["titulo"]]
    p("falla", "no repite un video hecho", not ya, ", ".join(ya))
    return P + reglas.pruebas(c)


def aprobado(P):
    return not any(x["nivel"] == "falla" for x in P)


def mostrar(P):
    return "\n".join(f"  {x['nivel']:<5}  {x['prueba']}{': ' + x['dato'] if x['dato'] else ''}" for x in P)
