"""Países con cara: siluetas reales, pintadas con su bandera, todas en la misma escala (kilómetros)."""
import json, os, functools, mapbox_earcut as ec, moderngl
from shapely.geometry import Polygon, MultiPolygon, box, LineString, Point
from shapely.ops import unary_union
from shapely import affinity

from piezas import *
import dibujo as D
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")
_J = json.load(open(f"{B}/paises.json")); GEO = {k: unary_union([Polygon(p).buffer(0) for p in v]) for k, v in _J.items()}
SUP = dict(AR=2780400, ES=505992, FR=551695, DE=357114, IT=301336, UK=242900, JP=377930, PT=92090, GR=131990, UY=181034, CH=41284, BR=8515767)   # km2, Worldometers
RJ, AM, AZU, VD, NE, BL, CE = map(hx, ("#F0384F", "#FFCB2E", "#2B55C9", "#2FA866", "#3A3048", "#FFFDF4", "#79C8F2"))


def partes(g): return [] if g.is_empty else [p for p in (g.geoms if hasattr(g, "geoms") else [g]) if p.geom_type == "Polygon" and p.area > 1]
def bandera(k, g):
    """Reparte la geometría g en los colores de la bandera: [(color, geometría)]."""
    x0, y0, x1, y1 = g.bounds; w, h = x1 - x0, y1 - y0; H_ = lambda a, b: box(x0 - 9, y0 + h * a, x1 + 9, y0 + h * b); Ve = lambda a, b: box(x0 + w * a, y0 - 9, x0 + w * b, y1 + 9); cx, cy, m = (x0 + x1) / 2, (y0 + y1) / 2, min(w, h); T = box(x0 - 9, y0 - 9, x1 + 9, y1 + 9)
    if k == "ES": L = [(RJ, T), (AM, H_(.27, .73))]
    elif k == "FR": L = [(BL, T), (AZU, Ve(-.1, .34)), (RJ, Ve(.66, 1.1))]
    elif k == "IT": L = [(BL, T), (VD, Ve(-.1, .34)), (RJ, Ve(.60, 1.1))]
    elif k == "DE": L = [(RJ, T), (NE, H_(-.1, .33)), (AM, H_(.67, 1.1))]
    elif k == "PT": L = [(RJ, T), (VD, Ve(-.1, .42))]
    elif k == "GR": L = [(BL, T)] + [(AZU, H_(i / 9, (i + 1) / 9)) for i in range(0, 9, 2)]
    elif k == "UY": L = [(BL, T)] + [(hx("#4E8FE8"), H_(i / 9, (i + 1) / 9)) for i in range(1, 9, 2)]
    elif k == "JP": L = [(BL, T), (RJ, Point(cx, cy).buffer(m * .30))]
    elif k == "CH": L = [(RJ, T)]
    elif k == "BR": L = [(VD, T), (AM, Polygon([(cx - w * .43, cy), (cx, cy - h * .36), (cx + w * .43, cy), (cx, cy + h * .36)])), (AZU, Point(cx, cy).buffer(m * .20))]
    elif k == "AR": L = [(CE, T), (BL, H_(.30, .60))]
    elif k == "UK":
        a, b = LineString([(x0, y0), (x1, y1)]), LineString([(x0, y1), (x1, y0)]); c = unary_union([LineString([(cx, y0), (cx, y1)]), LineString([(x0, cy), (x1, cy)])]); X = unary_union([a, b]); L = [(AZU, T), (BL, X.buffer(m * .10)), (RJ, X.buffer(m * .04)), (BL, c.buffer(m * .15)), (RJ, c.buffer(m * .085))]
    return [(col, g.intersection(z)) for col, z in L]
def tri(g):
    """Triángulos y contornos de una geometría."""
    T, C = [], []
    for p in partes(g):
        R = [np.array(p.exterior.coords)[:-1]] + [np.array(q.coords)[:-1] for q in p.interiors]; v = np.vstack(R).astype("f4"); T.append(v[ec.triangulate_float32(v, np.cumsum([len(r) for r in R]).astype("u4"))]); C += R
    return (np.vstack(T) if T else np.zeros((0, 2))), C
def pinta(c, T, col, f=lambda P: P):
    if not len(T): return
    b = gl.ctx.buffer(c(f(T)).astype("f4").tobytes()); va = gl.ctx.vertex_array(D._pol, [(b, "2f", "p")]); lz.use(); D._pol["col"].value = (*col, 1.); D._alfa(); va.render(moderngl.TRIANGLES); gl.ctx.disable(moderngl.BLEND); va.release(); b.release()
def contorno(c, C, w, f=lambda P: P, col=TINTA): [linea(c, f(np.vstack([r, r[:1]])), w, col) for r in C]
@functools.lru_cache(None)
def listo(k): return [(col, tri(g)[0]) for col, g in bandera(k, GEO[k])], tri(GEO[k])[1]


# cara: dónde va (km desde el centro) y de qué tamaño
CARA = dict(ES=(30, -20, 270), FR=(60, -60, 300), DE=(0, -30, 230), IT=(-190, -330, 170), UK=(90, 270, 170), JP=(140, 180, 190), PT=(0, -20, 125), GR=(-120, -120, 170), UY=(-10, 0, 200), CH=(-20, -5, 118), BR=(300, -350, 900), AR=(-190, -820, 420))
def pais(c, k, x, y, s, t, giro=0., sx=1., sy=1., boca=0., mx=0., my=0., ab=1., enojo=0., triste=0., pup=.5, w=None, cara=True, patas=0., brazos=None, sonrisa=True, cejas=True, corre=0.):
    """(x, y): centro; s: unidades de dibujo por km. patas: largo de las piernas. brazos: [(x, y) o None, (x, y) o None], puntos de las manos. Devuelve la función que lleva km a dibujo."""
    f = lambda P: rot(np.asarray(P, float) * (s * sx, s * sy), giro) + (x, y); L, C = listo(k); x0, y0, x1, y1 = GEO[k].bounds; u = min(1.4, s * CARA[k][2] / 75); w = w or max(4, 9 * min(1, u))
    if patas:
        for q in (-1, 1): a = .7 * sen(t * 17 + (q > 0) * pi) * corre; p0 = f(V((q * CARA[k][2] * .42 + CARA[k][0] * .6, CARA[k][1] + CARA[k][2] * .7)))[0]; pe = V((p0[0] + patas * sen(a), f(V((0, y1)))[0][1] + patas * cos(a) - (patas * .25 * max(0, cos(t * 17 + (q > 0) * pi)) * corre)))[0]; linea(c, V(p0, pe), 20 * u + 2 * w); linea(c, V(p0, pe), 20 * u, hx("#FFE3C2")); pieza(c, circ(pe[0] + 9 * u, pe[1], 24 * u, 16, ry=14 * u), hx("#5B3FA8"), w)
    if brazos:
        for q, m in zip((-1, 1), brazos):
            if m is None: continue
            p0 = f(V((CARA[k][0] + q * CARA[k][2] * .95, CARA[k][1] + CARA[k][2] * .35)))[0]; m = np.array(m, float); n = (p0 + m) / 2 + (0, 26 * u); P = curva(V(p0, n, m)); linea(c, P, 18 * u + 2 * w); linea(c, P, 18 * u, hx("#FFE3C2")); pieza(c, circ(*m, 20 * u, 18), BLA, w)
    contorno(c, C, 1.45 * w, f); [pinta(c, T, col, f) for col, T in L]
    if k == "CH": a, b = 40, 13; pieza(c, f(V((-b, -a), (b, -a), (b, -b), (a, -b), (a, b), (b, b), (b, a), (-b, a), (-b, b), (-a, b), (-a, -b), (-b, -b)) + (100, 20)), BL, 0)
    if k == "UY": pieza(c, f(estrella((-170, -150), 60, 10, 2, t * .5, .6)), AMA, w * .6)
    if cara: cx, cy, r = CARA[k]; rostro(c, lambda P: f(np.asarray(P, float) * r + (cx, cy)), r * s, t, giro, boca, mx, my, ab, enojo, triste, pup, sonrisa, cejas, w)
    return f
def rostro(c, f, r, t, giro=0., boca=0., mx=0., my=0., ab=1., enojo=0., triste=0., pup=.5, sonrisa=True, cejas=True, w=6):
    w = max(3, min(w, r * .09)); par_ojos(c, f, r, w, sep=.42, y=-.18, tam=.36, mx=mx, my=my, ab=ab, pup=pup, enojo=enojo, giro=giro, cejas=cejas, triste=triste); boca_(c, f, w * 1.2, .48, boca, .24, triste=0 if sonrisa else 1)
