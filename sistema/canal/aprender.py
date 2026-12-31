"""Aprendizaje: mezcla lo que explota afuera con nuestros resultados. Con pocos datos propios manda lo de afuera."""
import math, statistics as st
from . import datos as D

PREVIO = 6      # cuántos videos propios hacen falta para pesar lo mismo que la investigación


def pesos():
    from . import investigar, medir
    fuera = {m: v["peso"] for m, v in investigar.por_motor(investigar.analizar()).items()}
    propios = {}
    for r in medir.resultados():
        if r["maduro"] and r.get("motor"):
            propios.setdefault(r["motor"], []).append(math.log(max(.05, r["veces"])))
    todos = set(fuera) | set(propios) | {"reto", "asco", "miedo", "utilidad", "te_pasa", "por_que", "dato"}
    base = {m: max(.4, min(2.5, fuera.get(m, 1))) for m in todos}
    return {m: round(math.exp((math.log(base[m]) * PREVIO + sum(propios.get(m, []))) / (PREVIO + len(propios.get(m, [])))), 2) for m in sorted(todos)}


def duracion_sugerida():
    """Si la gente mira menos de la mitad, el próximo video va corto."""
    from . import medir
    r = [x["mirado"] for x in medir.resultados() if x.get("mirado") and x["maduro"]]
    if len(r) < 3:
        return "corto", "pocos datos: se arranca por corto"
    m = st.median(r)
    return ("largo" if m >= .6 else "corto"), f"se mira el {m:.0%} de cada video"
