"""Herramientas de dibujo y cabezones del video 03 (pedo.py), sin sus planos."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import terron as Q, corto as K, escenas as E, gl
from gl import W, H
from PIL import Image
from corto import ss, hx, mez, pop, sale, rebote, trazo, forma, estrella, TINTA, lz, ORO, AMA, ROJO, NAR, TUR, VIO, BLA, fondo, cerrar, destello, Cam, pieza, linea, circ, letra, neo
from terron import gente, bolas, iris
PEDO, PEDO2, PEDO3, MOC, CARNE, OSC = hx("#A6DB4F"), hx("#D3F28A"), hx("#6FA82E"), hx("#E8D24E"), hx("#FF9FA8"), hx("#5A1838")
V = lambda *p: np.array(p, float); sen, cos, pi = math.sin, math.cos, math.pi


def rot(P, a): k, s = cos(a), sen(a); return np.asarray(P, float) @ np.array([[k, s], [-s, k]])
def caja(x0, y0, x1, y1, r=0.):
    if not r: return V((x0, y0), (x1, y0), (x1, y1), (x0, y1))
    return np.vstack([circ(x1 - r, y1 - r, r, 8, 0, pi / 2), circ(x0 + r, y1 - r, r, 8, pi / 2, pi), circ(x0 + r, y0 + r, r, 8, pi, 1.5 * pi), circ(x1 - r, y0 + r, r, 8, 1.5 * pi, 2 * pi)])
def curva(P, n=14):
    """Curva suave que pasa por los puntos."""
    P = np.asarray(P, float); q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); u = np.linspace(0, 1, n, endpoint=False)[:, None]; o = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]): o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3))
    return np.vstack(o + [P[-1:]])
def tubo(c, P, w, col, borde=8.): P = curva(P); linea(c, P, w + 2 * borde); linea(c, P, w, col)


# ------------------------------------------------------------ personajes
_NAR = np.array([(-.13, -1.05), (-.24, -.55), (-.34, -.15), (-.62, .05), (-.74, .38), (-.56, .66), (-.28, .66), (0, .80), (.28, .66), (.56, .66), (.74, .38), (.62, .05), (.34, -.15), (.24, -.55), (.13, -1.05)])
def nariz(c, x, y, r, piel, ab=1., giro=0., sx=1., sy=1., w=8, dentro=OSC, alas=True):
    """Nariz de frente; `ab` abre los agujeros."""
    f = lambda P: rot(np.asarray(P) * (r * sx, r * sy), giro) + (x, y); som = mez(piel, hx("#B0446A"), .35)
    P = curva(np.vstack([_NAR, _NAR[:1]])); pieza(c, f(P), piel, w, centro=tuple(f(V((0, .2)))[0])); pieza(c, f(circ(-.10, -.02, .11, 20, ry=.30)), mez(piel, BLA, .65), 0)
    for s in (-1, 1): pieza(c, f(circ(s * .32, .42, .165 * ab ** .5, 26, ry=.125 * ab)), dentro, w * .6)
    for s in (-1, 1): alas and linea(c, f(curva(V((s * .50, .04), (s * .41, .12), (s * .40, .22)))), w * .6, som)


def ceja(c, x, y, l, a, w): linea(c, rot(V((-l, 0), (l, 0)), a) + (x, y), w)


# piel, pelo, ropa
TIPO = [(hx("#FFD2AE"), hx("#D9482F"), hx("#7D5BE0")), (hx("#E9A878"), hx("#3A2440"), hx("#3FA9F0")), (hx("#9A6344"), hx("#2B1B2E"), hx("#FF9A3C")), (hx("#FFC59A"), hx("#5B3426"), hx("#46507A")), (hx("#6E4330"), hx("#241528"), hx("#FF5F8A")), (hx("#FFDDBE"), hx("#FF8A3C"), hx("#2FB88A"))]
def persona(c, x, y, r, tipo, t, verde=0., boca=0., mx=0., my=0., ab=1., enojo=0., nz=1., brazo=None, sx=1., sy=1., giro=0., infla=0., pup=.5, largo=4.5, cuerpo=True):
    """Cabezón con nariz. (x, y): centro de la cabeza. boca: -1 cerrada con asco, 0 neutra, 0 a 1 abierta. brazo: punto al que señala. largo: hasta dónde baja la ropa; con 2.3 tiene piernas y los pies quedan en y + 3.15 r. cuerpo=False: sólo la cabeza."""
    pi_, pe, ro = TIPO[tipo]; pl = mez(pi_, hx("#9BD35A"), .75 * verde); f = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y); w = max(5, r * .045); g = lambda px, py: tuple(f(V((px, py)))[0])
    
    if largo < 4 and cuerpo:
        for s in (-1, 1): pieza(c, f(caja(s * .48 - .26, largo - .3, s * .48 + .26, largo + .7, .08)), hx("#3A3F78"), w); pieza(c, f(caja(s * .56 - .36, largo + .55, s * .56 + .36, largo + .85, .14)), TINTA, w)
    cu = curva(V((-.35, .75), (-.95, 1.05), (-1.12, 1.9 if largo > 4 else 1.6), (-1.1 if largo > 4 else -1.0, largo), (1.1 if largo > 4 else 1.0, largo), (1.12, 1.9 if largo > 4 else 1.6), (.95, 1.05), (.35, .75), (-.35, .75)), 8); cuerpo and pieza(c, f(cu), ro, w, centro=g(0, 2))
    if tipo == 3 and cuerpo: pieza(c, f(V((-.35, .85), (0, 1.35), (.35, .85))), BLA, w * .7); pieza(c, f(V((-.10, 1.1), (.10, 1.1), (.17, 2.1), (0, 2.35), (-.17, 2.1))), ROJO, w * .7)
    if tipo == 5 and cuerpo: pieza(c, f(V((-.12, 1.05), (.12, 1.05), (.12, largo - .1), (-.12, largo - .1))), BLA, w * .5)
    if tipo == 0: pieza(c, f(circ(0, -1.22, .40, 30)), pe, w); pieza(c, f(curva(V((-.92, .35), (-1.02, -.4), (-.6, -1.05), (0, -1.2), (.6, -1.05), (1.02, -.4), (.92, .35), (0, .6), (-.92, .35)), 8)), pe, w)
    if tipo == 4: a = np.linspace(0, 2 * pi, 90, endpoint=False); q = 1.22 + .13 * np.abs(np.sin(a * 5.5)); pieza(c, f(np.stack([q * np.cos(a) * .98, q * np.sin(a) * .95 - .28], 1)), pe, w, centro=g(0, -.3))
    for s in (-1, 1):
        pieza(c, f(circ(s * .84, .02, .20, 22)), pl, w)
        if tipo in (0, 4): pieza(c, f(circ(s * .90, .33, .10, 16)), ORO, w * .6)
    a = np.linspace(0, 2 * pi, 56, endpoint=False); cb = np.stack([(.82 + .16 * infla * np.exp(-((np.sin(a) - .45) / .4) ** 2)) * np.cos(a), .96 * np.sin(a)], 1); pieza(c, f(cb), pl, w)
    for s in (-1, 1): pieza(c, f(circ(s * (.56 + .1 * infla), .36, .17, 20, ry=.12)), mez(pl, hx("#FF5F7A"), .5 * (1 - .8 * verde)), 0)
    if tipo == 0: pieza(c, f(curva(V((-.80, -.22), (-.62, -.80), (0, -1.0), (.62, -.80), (.80, -.22), (.35, -.62), (-.1, -.60), (-.5, -.42), (-.80, -.22)), 8)), pe, w, centro=g(0, -.8))
    if tipo == 3: pieza(c, f(curva(V((-.84, -.12), (-.88, -.70), (-.3, -1.12), (.5, -1.06), (.88, -.6), (.84, -.12), (.62, -.52), (-.35, -.66), (-.62, -.45), (-.84, -.12)), 8)), pe, w, centro=g(.05, -.85))
    if tipo == 2: pieza(c, f(np.vstack([circ(0, -.42, .86, 26, pi, 2 * pi, ry=.72)])), ROJO, w, centro=g(0, -.7)); pieza(c, f(caja(-.95, -.56, .95, -.36, .1)), hx("#C22F4F"), w)
    if tipo == 5: pieza(c, f(V((-.80, -.25), (-.98, -.95), (-.55, -.86), (-.38, -1.38), (-.02, -.98), (.30, -1.42), (.50, -.90), (.96, -1.0), (.80, -.25), (.45, -.55), (.1, -.42), (-.3, -.60))), pe, w, centro=g(0, -.78))
    # ojos, cejas, nariz y boca
    for s in (-1, 1):
        ry = .23 * max(.10, ab); pieza(c, f(circ(s * .30, -.18, .21, 26, ry=ry)), BLA, w * .75)
        if ab > .25: q = (s * .30 + mx * .085, -.18 + my * .085 * ab); pieza(c, f(circ(*q, .21 * pup, 18)), TINTA, 0); pieza(c, f(circ(q[0] - .03, q[1] - .04, .035, 10)), BLA, 0)
        ceja(c, *g(s * .31, -.50 - .10 * (ab > 1.1) + .05 * enojo), .17 * r, giro + s * (-.42 * enojo if enojo else .22 * (ab > 1.1) - .0), w * 1.5)
    if tipo == 3:
        for s in (-1, 1): P = f(circ(s * .31, -.18, .285, 28)); linea(c, np.vstack([P, P[:1]]), w * .8)
        linea(c, f(V((-.05, -.18), (.05, -.18))), w * .8)
    nx = .24 * nz; nariz(c, *g(0, .15), r * nx, mez(pl, hx("#FF7F7F"), .30), 1 + .4 * (nz > 1.2), giro, w=max(4, r * nx * .08), alas=False)
    yb = .60 + .05 * (nz - 1)
    if tipo == 1:
        for s in (-1, 1): pieza(c, f(curva(V((0, .44), (s * .25, .38), (s * .52, .56), (s * .58, .44), (s * .42, .66), (s * .18, .60), (0, .54), (0, .44)), 6)), pe, w * .6, centro=g(s * .25, .5))
        yb += .10
    if boca < 0: P = np.linspace(-.24, .24, 26); linea(c, f(np.stack([P, yb + .035 * np.sin(P * 38 + t * 22) * -boca], 1)), w)
    elif boca < .06: linea(c, f(V((-.13, yb), (.13, yb))), w)
    else: pieza(c, f(circ(0, yb + .05 * boca, .10 + .15 * boca, 26, ry=.03 + .24 * boca)), OSC, w * .7); boca > .4 and pieza(c, f(circ(0, yb + .16 * boca, .15 * boca, 18, ry=.09 * boca)), hx("#FF6F86"), 0)
    if brazo is not None: dedazo(c, g(.72 if brazo[0] > x else -.72, 1.5), brazo, r, pl, ro)


def dedazo(c, a, b, r, piel, ropa):
    """Brazo que señala de `a` hacia `b`."""
    a, b = np.array(a), np.array(b); u = (b - a) / np.linalg.norm(b - a); an = math.atan2(u[1], u[0]); w = r * .05; linea(c, V(a, b - u * r * .3), r * .42 + 2 * w); linea(c, V(a, b - u * r * .3), r * .42, ropa); f = lambda P: rot(np.asarray(P) * r, an) + b
    pieza(c, f(caja(.10, -.24, .66, -.04, .10)), piel, w); pieza(c, f(caja(-.36, -.27, .24, .27, .2)), piel, w)
    for i in range(3): linea(c, f(V((.04, -.02 + .10 * i), (.20, -.02 + .10 * i))), w * .7)


def nube(c, x, y, r, t, gesto="risa", mx=0., my=0., sx=1., sy=1., giro=0., mira=1., fase=0.):
    """El pedo: nubecita verde con cara de culpable."""
    a = np.linspace(0, 2 * pi, 110, endpoint=False); q = .80 + .26 * np.abs(np.sin(a * 3.5 + .35 * np.sin(t * 5 + fase) + fase)); P0 = np.stack([q * np.cos(a) * 1.10, q * np.sin(a) * .92], 1); f = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y); w = max(2, r * .05)
    pieza(c, f(P0), PEDO3, w, centro=(x, y)); pieza(c, f(P0 * .90 + (-.04, -.06)), PEDO, 0, centro=(x, y)); pieza(c, f(circ(-.42, -.52, .20, 20, ry=.11)), PEDO2, 0)
    for s in (-1, 1):
        ry = .23 * (1. if gesto != "risa" else .62); pieza(c, f(circ(s * .30, -.10, .22, 24, ry=ry)), BLA, w * .8); pieza(c, f(circ(s * .30 + .09 * mx, -.10 + .07 * my, .11, 16)), TINTA, 0); e = {"risa": -.25, "susto": .38, "culpa": .34}[gesto]; ceja(c, *f(V((s * .31, -.42)))[0], .17 * r, giro + s * e, w * 1.3); pieza(c, f(circ(s * .58, .16, .12, 16, ry=.08)), hx("#F2A65A"), 0)
    if gesto == "risa": pieza(c, f(np.vstack([circ(0, .20, .27, 20, 0, pi, ry=.30 + .05 * sen(t * 30))])), OSC, w * .8, centro=tuple(f(V((0, .28)))[0])); pieza(c, f(circ(0, .38, .13, 14, ry=.07)), hx("#FF6F86"), 0)
    elif gesto == "culpa": P = np.linspace(-.2, .2, 20); linea(c, f(np.stack([P, .30 + .03 * np.sin(P * 40 + t * 20)], 1)), w)
    else: pieza(c, f(circ(0, .34, .16, 20, ry=.20)), OSC, w * .8)


def vaho(c, x, y, h, t, n=3, sep=60, col=PEDO, w=13):
    """Olor: rayitas onduladas que suben."""
    for i in range(n):
        u = np.linspace(0, 1, 18); P = np.stack([x + (i - (n - 1) / 2) * sep + .16 * h * np.sin(u * 7 - t * 9 + i * 2), y - h * (u + .12 * sen(t * 4 + i))], 1); linea(c, P, w + 8); linea(c, P, w, col)


def mole(x, y, r, t, boca=.3, giro=0., mx=0., my=0., par=0., lentes=0., brazos=None, sx=1., sy=1., col=PEDO, hs=True, k=0):
    """El gas que huele: un azufre con dos hidrógenos. En píxeles de pantalla. lentes: 0 a 1 (bajan a la cara)."""
    u = Cam(0, 0, 1.); f = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x - 540, y - 960); w = max(3., r * .06)
    if brazos is not None:
        for s in (-1, 1): a = brazos + .18 * sen(t * 17 + k + s); tubo(u, f(V((s * .7, .1), (s * 1.15, .1 - .35 * a), (s * 1.30, .1 - 1.05 * a))), r * .15, col, w * .8)
    if hs:
        for s in (-1, 1): p = f(V((s * .82, .78)))[0] + (540, 960); bolas(0, p[0], p[1], r * .46, hx("#FFF6EC"), t, cara=0., rot=giro)
    bolas(0, x, y, r, col, t, boca=boca, rot=giro, mx=mx, my=my, par=par, sx=sx, sy=sy)
    if lentes > 0:
        dy = -.14 - 1.9 * (1 - lentes); linea(u, f(V((-.9, dy - .06), (.9, dy - .06))), w * 1.6)
        for s in (-1, 1): pieza(u, f(V((s * .05, dy - .20), (s * .70, dy - .20), (s * .66, dy + .10), (s * .46, dy + .26), (s * .22, dy + .24), (s * .08, dy + .06))), TINTA, w); pieza(u, f(V((s * .38 - .17, dy - .13), (s * .38 - .02, dy - .13), (s * .38 - .13, dy + .10), (s * .38 - .24, dy + .05))), hx("#7C6BD8"), 0)


