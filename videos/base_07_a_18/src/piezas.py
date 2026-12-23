"""Caja de herramientas de los cortos 07 a 18: junta lo mejor de los anteriores y agrega atajos.
from piezas import *   (después de haber importado motor)"""
import math, numpy as np
import terron as Q, corto as K, escenas as E, gl
from gl import W, H
from corto import ss, hx, mez, pop, sale, rebote, trazo, forma, estrella, TINTA, lz, ORO, AMA, ROJO, NAR, TUR, VIO, BLA, fondo, cerrar, destello, Cam, pieza, linea, circ, letra, neo, loma
from terron import gente, bolas, iris, dedo
from personajes import rot, caja, curva, tubo, ceja, persona, dedazo, nariz, nube, vaho, TIPO, V, sen, cos, pi, PEDO, PEDO2, PEDO3
OSC, CAL, LETRA = hx("#5A1838"), dict(dentro="#FFE14D", fuera="#FF4F2D"), dict(dentro="#FFFFFF", fuera="#2D7FE0")
ROSA, VERDE, MADERA, GRIS, CIELO, PASTO = map(hx, ("#FF5F8A", "#5FCB7E", "#C98350", "#8894B8", "#7FD8F5", "#6CCB5F"))
AGUA, ARENA = hx("#8FE6FF"), hx("#F3CF8A"); AZ, CEL = hx("#1F5FC4"), hx("#35BFE0")
_letra = letra
def letra(s, px, x, y, esc=1., giro=0., al=1., ancho=1000, **k):
    """Cartel de historieta en píxeles de pantalla; si no entra en `ancho`, se achica solo."""
    if esc > .01 and al > .01: _letra(s, px, x, y, esc * min(1., ancho / (E.FT(px).getlength(s) + 50 * px / 235)), giro, al, **k)
exp = lambda d, k=8.: math.exp(-max(0., d) * k) if d >= 0 else 0.          # golpe que se apaga; 0 antes


def marco(x, y, r, giro=0., sx=1., sy=1.): return lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y)
def uno(f, x, y): return tuple(f(V((x, y)))[0])
def par_ojos(c, f, r, w, sep=.30, y=-.18, tam=.21, mx=0., my=0., ab=1., pup=.5, enojo=0., giro=0., cejas=True, triste=0.):
    for s in (-1, 1):
        ry = tam * 1.08 * max(.10, ab); pieza(c, f(circ(s * sep, y, tam, 26, ry=ry)), BLA, w * .75)
        if ab > .25: q = (s * sep + mx * tam * .4, y + my * tam * .4 * ab); pieza(c, f(circ(*q, tam * pup, 18)), TINTA, 0); pieza(c, f(circ(q[0] - tam * .15, q[1] - tam * .2, tam * .17, 10)), BLA, 0)
        cejas and ceja(c, *uno(f, s * sep * 1.03, y - tam * 1.6), tam * .8 * r, giro + s * (-.42 * enojo + .42 * triste), w * 1.5)
def boca_(c, f, w, y, a, ancho=.22, triste=0.):
    """a: 0 cerrada, 1 bien abierta. triste: curva hacia abajo."""
    if a > .06: pieza(c, f(circ(0, y, ancho * (.45 + .6 * a), 26, ry=.03 + .24 * a)), OSC, w * .7); a > .4 and pieza(c, f(circ(0, y + .11 * a, ancho * .6 * a, 18, ry=.09 * a)), hx("#FF6F86"), 0)
    else: u = np.linspace(-1, 1, 16); linea(c, f(np.stack([u * ancho, y + (.10 * u ** 2) * (1 if triste else -1)], 1)), w)
def corazon(c, x, y, r, giro=0., col=ROJO, w=7, roto=0.):
    a = np.linspace(0, 2 * pi, 44, endpoint=False); P = np.stack([16 * np.sin(a) ** 3, -(13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a))], 1) / 16; f = marco(x, y, r, giro); pieza(c, f(P), col, w, centro=(x, y))
    if roto: linea(c, f(V((0, -.6), (-.2, -.25), (.15, .05), (-.12, .4), (0, 1.0))), w * 1.3)


def ojazo(c, p, r, mx, my, ab, pup, w):
    pieza(c, circ(*p, r, 28, ry=r * max(.10, ab)), BLA, w)
    if ab > .2: q = p + V((mx * r * .42, my * r * .42 * ab))[0]; k = min(1, ab * 1.15); pieza(c, circ(*q, r * pup, 20, ry=r * pup * k), TINTA, 0); pieza(c, circ(q[0] - r * .14, q[1] - r * .16 * k, r * .15, 10), BLA, 0)
def sombrero(c, x, y, r, giro=0.):
    f = lambda P: rot(np.asarray(P, float) * r, giro) + (x, y); w = max(1.6, r * .07); pieza(c, f(curva(V((-.52, 0), (-.46, -.62), (-.25, -.84), (0, -.70), (.25, -.84), (.46, -.62), (.52, 0), (-.52, 0)), 6)), hx("#A9683C"), w, centro=tuple(f(V((0, -.3)))[0])); pieza(c, f(caja(-.51, -.24, .51, -.05)), hx("#5B3426"), w * .6)
    pieza(c, f(curva(V((-1.15, -.28), (-.6, .06), (0, .10), (.6, .06), (1.15, -.28), (.85, .16), (0, .28), (-.85, .16), (-1.15, -.28)), 6)), hx("#C98350"), w, centro=tuple(f(V((0, .12)))[0]))
def mar(c, t, piso=330, hondo=0., rayos=0., burb=1., ce=(0, 0), arena=ARENA):
    a, b = mez(AZ, hx("#12205A"), hondo), mez(CEL, hx("#2B4FA8"), hondo); fondo(lz, c1=a, c2=b, c3=BLA, t=t, modo=1. if rayos else 0., giro=t * rayos, ce=ce)
    if burb:
        for i in range(12): u = (t * .22 * (1 + i % 3 * .4) + i * .618) % 1; x = -560 + (i * 397) % 1120 + 24 * sen(t * 3 + i); r = 9 + 5 * (i % 4); y = 700 - 1700 * u; pieza(c, circ(x, y, r, 18), mez(b, BLA, .45), 4)
    if piso is not None:
        X = np.linspace(-1500, 1500, 80); Y = piso + 16 * np.sin(X * .008 + 1); pieza(c, np.vstack([np.stack([X, Y], 1), [(1500, 2600), (-1500, 2600)]]), mez(arena, hx("#4A4A9A"), hondo * .6), 11, centro=(0, piso + 900))
        for i in range(12): pieza(c, circ(-700 + (i * 311) % 1400, piso + 70 + (i * 83) % 420, 12 + 5 * (i % 3), 14, ry=7), mez(hx("#D9A95E"), hx("#4A4A9A"), hondo * .6), 0)
def alga(c, x, y, h, t, col=hx("#2FB88A"), w=30):
    u = np.linspace(0, 1, 16); P = np.stack([x + h * .13 * np.sin(u * 7 - t * 3 + x) * u, y - h * u], 1); linea(c, P, np.linspace(w + 16, 20, 16)); linea(c, P, np.linspace(w, 6, 16), col)
def pez(c, x, y, r, t, col=hx("#FFD23F"), lado=1, mx=.5, my=0., ab=1., pup=.5, boca=.1, giro=0., sx=1., sy=1., gorra=False, mareo=0., enojo=0.):
    f = lambda P: rot(np.asarray(P, float) * (r * sx * lado, r * sy), giro) + (x, y); g = lambda *p: f(V(p))[0]; w = max(4, r * .055); a = .16 * sen(t * 11); os_ = mez(col, NAR, .55)
    pieza(c, f(curva(V((-.80, 0), (-1.55, -.55 + a), (-1.35, a * .6), (-1.55, .55 + a), (-.80, 0)), 6)), os_, w); pieza(c, f(curva(V((-.35, -.60), (0, -1.10), (.45, -.95), (.40, -.55), (-.35, -.60)), 6)), os_, w)
    pieza(c, f(circ(0, 0, 1., 50, ry=.76)), col, w); pieza(c, f(circ(-.25, -.45, .24, 16, ry=.09)), mez(col, BLA, .7), 0); [linea(c, f(circ(-.62 + .22 * i, .05, .20, 8, -1.1, 1.1)), w * .6, os_) for i in range(2)]
    for ox in (.28, .74):
        p = g(ox, -.18); q = r * .24
        if mareo:                          # ojos en espiral
            pieza(c, circ(*p, q, 26), BLA, w); u = np.linspace(.4, 13, 50); linea(c, p + (q * .82 * u / 13)[:, None] * np.stack([np.cos(u + t * 14), np.sin(u + t * 14)], 1), w * .7)
        else: ojazo(c, p, q, mx * lado, my, ab, pup, w * .8)
        if enojo: ceja(c, *g(ox, -.50), .20 * r, giro + (.4 if ox < .5 else -.4) * enojo * lado, w * 1.4)
    if boca < 0: P = np.linspace(-.20, .20, 24); linea(c, f(np.stack([.56 + P, .30 + .04 * np.sin(P * 38 + t * 22)], 1)), w)
    else: pieza(c, f(circ(.58, .28, .08 + .13 * boca, 20, ry=.03 + .22 * boca)), OSC, w * .7)
    pieza(c, f(curva(V((-.20, .20), (-.55, .50 + a), (-.15, .62 + a), (.05, .35), (-.20, .20)), 5)), os_, w)
    if gorra: pieza(c, f(curva(V((-.05, -.62), (-.15, -1.10), (.45, -1.28), (1.0, -1.05), (.95, -.58), (-.05, -.62)), 6)), hx("#2A3F9E"), w); pieza(c, f(V((-.05, -.72), (1.02, -.68), (1.32, -.52), (-.05, -.55))), TINTA, w); pieza(c, estrella(tuple(g(.45, -.93)), r * .15, 5, 2, giro - 1.57, .45), ORO, w * .5)
def onda(c, x, y, r, w, col=BLA):
    if r > 4 and w > 1: P = circ(x, y, r, 60); P = np.vstack([P, P[:1]]); linea(c, P, w + 16); linea(c, P, w, col)
def fogonazo(c, x, y, r, t, g=0): pieza(c, estrella((x, y), r, 12, 3, g, .52), ROJO, min(11, r * .07)); pieza(c, estrella((x, y), r * .74, 12, 5, g, .52), AMA, 0); pieza(c, estrella((x, y), r * .42, 9, 6, g, .6), BLA, 0)
def flechita(c, p, q, giro=0., esc=.8): q > 0 and pieza(c, rot(q * esc * V((0, 0), (-42, -52), (-17, -52), (-17, -125), (17, -125), (17, -52), (42, -52)), giro) + p, ROJO, 8)
def puno(c, x, y, r, an):
    f = lambda P: rot(np.asarray(P, float) * r, an) + (x, y); C_ = hx("#2F86E8"); linea(c, f(V((-9, 0), (-.5, 0))), r * 1.15 + 22); linea(c, f(V((-9, 0), (-.5, 0))), r * 1.15, C_); pieza(c, f(caja(-1., -.85, .55, .85, .4)), C_, 11); [pieza(c, f(caja(.05, -.86 + .43 * i, .82, -.43 + .43 * i, .19)), hx("#5AA6F5"), 9) for i in range(4)]; pieza(c, f(caja(-.55, .35, .45, .80, .2)), hx("#5AA6F5"), 9)


# ------------------------------------------------------------ escenarios y atajos
def liso(a, b, c3=BLA, t=0., rayos=None, ce=(0, 0), modo=0.):
    """Fondo: degradé de a (arriba) a b (abajo); rayos: velocidad de giro de los rayos de historieta."""
    fondo(lz, c1=hx(a) if isinstance(a, str) else a, c2=hx(b) if isinstance(b, str) else b, c3=c3, t=t, modo=modo if rayos is None else 1., giro=0. if rayos is None else t * rayos, ce=ce)
def piso(c, y, col, borde=11, x=2600): pieza(c, V((-x, y), (x, y), (x, y + 3500), (-x, y + 3500)), col, borde, centro=(0, y + 1500))
def cuarto(c, t, pared="#7FA8E8", raya="#8FB6F0", suelo="#B9744A", y=330):
    """Interior: empapelado a rayas, zócalo y piso."""
    pieza(c, caja(-2000, -2400, 2000, y), hx(pared), 0); [pieza(c, caja(i * 180 - 45, -2400, i * 180 + 45, y), hx(raya), 0) for i in range(-9, 10)]; piso(c, y, hx(suelo)); pieza(c, caja(-2000, y - 34, 2000, y), BLA, 8)
def patio(c, t, y=330, cielo=("#4FC3F0", "#C9F2FF"), rayos=None, pasto=PASTO):
    """Exterior: cielo, sol, nubecitas y pasto."""
    liso(*cielo, t=t, rayos=rayos, ce=(300, -500)); [nubecita(c, -620 + (i * 470 + t * 24) % 1500, -520 + 130 * (i % 2), 62 + 14 * i) for i in range(3)]; loma(c, y - 40, 30, .004, 1., mez(pasto, TINTA, .16), 9); piso(c, y, pasto)
def nubecita(c, x, y, r, col=BLA, w=8):
    P = np.vstack([circ(x - r * 1.1, y, r * .62, 12, pi * .55, pi * 1.45), circ(x - r * .35, y - r * .45, r * .78, 14, pi * 1.02, pi * 1.75), circ(x + r * .6, y - r * .25, r * .66, 14, pi * 1.25, pi * 2.05), circ(x + r * 1.25, y + r * .1, r * .50, 12, -pi * .45, pi * .5)]); pieza(c, P, col, w, centro=(x, y))
def cartelito(c, s, x, y, w, h, px, col=BLA, giro=0., esc=1., **k):
    """Cartel de madera o papel con texto; devuelve una función para escribir el texto DESPUÉS de cerrar()."""
    if esc <= .01: return lambda: None
    pieza(c, rot(caja(-w / 2, -h / 2, w / 2, h / 2, 16) * esc, giro) + (x, y), col, 10); q = c([(x, y)])[0]; return lambda: letra(s, px * c.z, q[0], q[1], esc, giro + c.g, **(k or LETRA))
def gota(c, x, y, r, col=hx("#5FD0FF"), giro=0., w=6): pieza(c, rot(np.vstack([circ(0, 0, r, 16, -.35, pi + .35), [(0, -r * 2.1)]]), giro) + (x, y), col, w, centro=(x, y))
def velocidad(t, n=9, al=1., giro=0., w=10, col=BLA):
    """Rayas de velocidad horizontales, en pantalla."""
    if al > .02: u = Cam(0, 0, 1., giro); [linea(u, V((x, y), (x + 330, y)), w * al, col) for i in range(n) for x, y in [((i * 397 - t * 4200) % 1900 - 1100, -760 + 1300 * i / n)]]
def polvo(c, x, y, e, r=150, n=8, col=hx("#E8D8C0")):
    """Nube de polvo de un golpe; e: segundos desde el golpe."""
    if 0 < e < .7: [pieza(c, circ(x + r * (.4 + 2.2 * (1 - math.exp(-e * 5))) * cos(pi * i / (n - 1)), y - r * .5 * sen(pi * i / (n - 1)) * (1 - math.exp(-e * 5)), r * .32 * (1 - e / .7), 14), col, 6) for i in range(n)]
def brazo(c, P, r, piel, ropa=None):
    """Brazo con mano redonda al final. P: hombro, codo y mano."""
    tubo(c, P, r, ropa or piel, max(5, r * .16)); pieza(c, circ(*P[-1], r * .72, 20), piel, max(5, r * .16))
