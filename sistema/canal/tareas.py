"""El cerebro de la rutina: mira en qué estado está todo y dice qué hacer hoy, en orden."""
import datetime as dt
from . import datos as D, investigar, medir, publicar, temas, aprender, reglas


def hoy(cfg=None):
    cfg, T, ahora, est = cfg or D.config(), [], D.ahora(), D.leer("estado.json", {})
    if cfg["pausado"]:
        return [dict(hacer="nada", por="el sistema está en pausa")]
    vieja = lambda k, h: not est.get(k) or ahora - D.fecha(est[k]) > dt.timedelta(hours=h)
    if vieja("buffer", publicar.FRESCO_HORAS):
        T.append(dict(hacer="medir", por="leer Buffer: métricas y qué hay en cola"))
    base = D.leer("virales.json", {}); visto = {}
    for r in base.values():
        visto[r["cuenta"]] = max(visto.get(r["cuenta"], ""), r["visto"])
    atras = [c for c in cfg["cuentas"] if c not in visto or ahora - D.fecha(visto[c]) > dt.timedelta(days=cfg["investigar_cada_dias"] * 2)]
    if atras and D.local(ahora).date().isoformat() >= cfg.get("investigar_desde", ""):
        T.append(dict(hacer="investigar", por="cuentas sin mirar hace rato", cuentas=atras[:4]))
    err = [k for k, p in D.leer("publicaciones.json", {}).items() if p.get("error") and not p.get("avisado")]
    if err:
        T.append(dict(hacer="avisar", por="Buffer no pudo publicar", publicaciones=err))
    for x in medir.resultados():
        if x["veredicto"].startswith("GANADOR") and not any(t.get("viene_de") == x["id"] for t in D.leer("temas.json", {}).values()):
            T.append(dict(hacer="secuela", por=f"{x['titulo']} rindió x{x['veces']} en {x['red']}", publicacion=x["id"]))
    if reglas.pendientes():
        T.append(dict(hacer="aprender", por="videos ya medidos sin lección: hasta anotarla no se puede empezar otro", videos=reglas.pendientes()))
    duda = [k for k, b in reglas.balance().items() if b["dice"] == "en duda"]
    if duda:
        T.append(dict(hacer="revisar_reglas", por="a nuestros videos que las rompen les va igual o mejor", reglas=duda))
    vs = D.leer("videos.json", {})
    B = {r: len(publicar.banco(r)) for r in publicar.REDES}
    medio = [v["nombre"] for v in vs.values() if v.get("estado") == "en_proceso"]
    semana = sum(1 for v in vs.values() if v.get("creado") and ahora - D.fecha(v["creado"]) < dt.timedelta(days=7))
    if len([1 for t in D.leer("temas.json", {}).values() if t["estado"] == "libre"]) < 6:
        T.append(dict(hacer="temas", por="quedan menos de 6 temas en reserva"))
    if medio:
        T.append(dict(hacer="terminar", por="quedaron a medio hacer", videos=medio))
    elif min(B.values()) < cfg["banco_minimo"] and semana < cfg["videos_nuevos_por_semana"]:
        q = temas.ranking()
        T.append(dict(hacer="crear", por=f"hay {min(B.values())} videos en reserva y el mínimo es {cfg['banco_minimo']}", tema=q[0] if q else None, formato=aprender.duracion_sugerida()[0]))
    if any(B.values()):
        if cfg["permiso"]["modo"] == "apagado":
            T.append(dict(hacer="esperar_permiso", por="hay videos listos y la publicación está apagada", reserva=B))
        elif any(B[r] and publicar.lugar(r, cfg) for r in publicar.activas(cfg)):
            T.append(dict(hacer="programar", por="hay videos aprobados sin fecha", reserva=B))
    return T or [dict(hacer="nada", por="todo al día")]
