"""Métricas propias, leídas de Buffer (gratis), y veredicto por video."""
import statistics as st
from . import datos as D

HORAS_MADURO = 48
PISO_GANADOR = 1000      # con menos vistas, un x3 es casualidad


def importar(archivo):
    v = D.abrir_respuesta(archivo)
    if "edges" not in v:
        raise ValueError(f"{archivo}: no es una lista de publicaciones de Buffer")
    pubs, videos, ahora, sin = D.leer("publicaciones.json", {}), D.leer("videos.json", {}), D.ahora().isoformat(timespec="seconds"), []
    de = {p["id"]: n for n, x in videos.items() for p in x.get("redes", {}).values() if p.get("id")}
    for e in v["edges"]:
        n = e["node"]
        if n["status"] == "error":
            pubs.setdefault(n["id"], {})["error"] = str(n.get("error"))[:300]
        if n["status"] != "sent":
            continue
        m = {q["type"]: q["value"] for q in n.get("metrics") or []}
        p = pubs.setdefault(n["id"], {})
        p.update(red=n["channelService"], fecha=n["sentAt"], texto=(n.get("text") or "")[:120], medido=n.get("metricsUpdatedAt") or ahora)
        p["video"] = p.get("video") or de.get(n["id"])
        if not p["video"]:
            sin.append(f"{n['id']} ({p['red']}, {p['fecha'][:16]}): {p['texto'][:60]}")
        foto = dict(vistas=m.get("views", 0), me_gusta=m.get("reactions", 0), comentarios=m.get("comments", 0), compartidos=m.get("shares"),
                    guardados=m.get("saves"), segundos=m.get("averageTimeWatched"), cuando=p["medido"])
        h = p.setdefault("historia", [])
        if not h or h[-1]["cuando"] != foto["cuando"]:
            h.append(foto)
    D.guardar("publicaciones.json", pubs)
    return dict(publicaciones=len([p for p in pubs.values() if p.get("historia")]), sin_identificar=sin, con_error=[k for k, p in pubs.items() if p.get("error")])


def resultados():
    pubs, videos, r = D.leer("publicaciones.json", {}), D.leer("videos.json", {}), []
    for i, p in pubs.items():
        if not p.get("historia"):
            continue
        h, v = p["historia"][-1], videos.get(str(p.get("video")), {})
        horas = (D.fecha(h["cuando"]) - D.fecha(p["fecha"])).total_seconds() / 3600
        dur = p.get("duracion") or v.get("segundos")
        r.append(dict(id=i, red=p["red"], video=p.get("video"), titulo=v.get("titulo") or p["texto"][:50], motor=v.get("motor"), horas=round(horas), maduro=horas >= HORAS_MADURO,
                      vistas=h["vistas"], compartidos_mil=round(1000 * h["compartidos"] / h["vistas"], 1) if h["vistas"] and h["compartidos"] is not None else None,
                      guardados_mil=round(1000 * h["guardados"] / h["vistas"], 1) if h["vistas"] and h["guardados"] is not None else None,
                      segundos=h["segundos"], mirado=round(min(1.5, h["segundos"] / dur), 2) if h["segundos"] and dur else None))
    for x in r:
        # menos de 20 vistas es un video que la red no mostró: no dice nada del contenido
        otros = [o["vistas"] for o in r if o["red"] == x["red"] and o is not x and o["maduro"] and o["vistas"] >= 20]
        x["veces"] = round(x["vistas"] / st.median(otros), 2) if len(otros) >= 2 and x["vistas"] >= 20 else 1.0
        x["veredicto"] = veredicto(x)
    return sorted(r, key=lambda x: (x["red"], -x["vistas"]))


def veredicto(x):
    if x["vistas"] < 20 and x["maduro"]:
        return "no lo mostraron"
    if x["vistas"] >= PISO_GANADOR and (x["veces"] >= 3 or (x["compartidos_mil"] or 0) >= 10):
        return "GANADOR: hacer otro igual"
    if not x["maduro"]:
        return "esperar 48 h"
    return "flojo: no repetir" if x["veces"] < .6 else "normal"


def informe():
    from . import aprender
    r = resultados()
    if not r:
        return "Todavía no hay métricas propias."
    L = [f"# Cómo nos fue ({D.local(D.ahora()):%d/%m/%Y})", "", "| Red | Video | Vistas | Contra lo normal | Mirado | Comp. por mil | Veredicto |", "|---|---|---|---|---|---|---|"]
    L += [f"| {x['red']} | {x['titulo']} | {x['vistas']} | x{x['veces']} | {(str(x['segundos'])+' s'+(' ('+format(x['mirado'],'.0%')+')' if x['mirado'] else '')) if x['segundos'] else '-'} | {x['compartidos_mil'] if x['compartidos_mil'] is not None else '-'} | {x['veredicto']} |" for x in r]
    d, por = aprender.duracion_sugerida()
    L += ["", f"Próximos videos: **{d}** ({por}).", "Peso de cada motor: " + ", ".join(f"{k} {v}" for k, v in sorted(aprender.pesos().items(), key=lambda q: -q[1])) + "."]
    return "\n".join(L) + "\n"
