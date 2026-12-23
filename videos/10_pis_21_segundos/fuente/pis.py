"""Corto 10: el pis de 21 segundos. Carrera entre un elefante y tu perro.
python pis.py voz | prueba <hoja.jpg> t... | hacer <salida.mp4>"""
import sys, math, motor
VEL = 1.12
VOZ, T, F, FIN = motor.encadena("pis", VEL, .11, {4: .12, 7: .15, 8: .30, 9: .30, 10: .30, 14: .1, 16: .05, 17: .15}, cola=.10)
REVELA, LARGA = .95, 1.75                          # en el gancho: se ve que el tronco era una pata; el elefante también larga
YA = T[4] + .12; EMPATE = F[9] - .62; SECO = F[13] - .10
from piezas import *
GRI, GRI2, GRI3, PIS, PIS2 = hx("#A9B4D6"), hx("#C9D1EA"), hx("#7F8BB5"), hx("#FFD62E"), hx("#FFF08A"); CAN, CAN2 = hx("#D98B4A"), hx("#8A4B2C")


# ------------------------------------------------------------ personajes
def elefante(c, x, y, r, t, lado=1, boca=0., mx=0., my=0., ab=1., enojo=0., triste=0., trompa=0., paso=0., sx=1., sy=1., pup=.5, cruza=0.):
    """De costado; (x, y): el piso, en el medio. trompa: 0 colgando, 1 levantada."""
    f = lambda P: np.asarray(P, float) * (r * sx * lado, r * sy) + (x, y); w = max(5, r * .055); g = lambda a, b: uno(f, a, b); q = lambda a, b: f(V((a, b)))[0]; h = .05 * sen(t * 5)
    linea(c, f(curva(V((-1.55, -2.2), (-1.95, -1.9 + h), (-1.85 + .2 * sen(t * 9), -1.35)))), r * .05 + w); pieza(c, circ(*q(-1.85 + .2 * sen(t * 9), -1.28), r * .13, 14), TINTA, 0)
    pat = lambda X, col, k: pieza(c, f(curva(V((X - .34, -1.5), (X - .33 + k * .4, -.75), (X - .36 + k, 0), (X + .36 + k, 0), (X + .33 + k * .4, -.75), (X + .34, -1.5), (X - .34, -1.5)), 5)), col, w)
    k = .30 * cruza; pat(-.72, GRI3, -.1 + k + .1 * sen(t * 22) * cruza); pat(.98, GRI3, .1)
    pieza(c, f(curva(V((-1.65, -2.0), (-1.35, -2.95), (-.2, -3.25), (1.1, -3.0), (1.55, -2.1), (1.2, -1.1), (0, -.92), (-1.2, -1.05), (-1.65, -2.0)), 9)), GRI, w); pieza(c, f(circ(-.35, -2.85, .55, 20, ry=.13)), GRI2, 0)
    pat(-1.15, GRI, -k); pat(.62, GRI, 0); [pieza(c, f(circ(X + (i - 1) * .2, -.05, .085, 10, pi, 2 * pi)), BLA, w * .5) for X in (-1.15 - k, .62) for i in range(3)]
    hx_, hy = 1.55, -2.72 + h                     # cabeza
    for i, p in enumerate(((0, 0),)):
        a = trompa; P = curva(V((hx_ + .45, hy + .25), (hx_ + 1.0, hy + .55 - .3 * a), (hx_ + 1.05 + .35 * a, hy + 1.35 - 1.9 * a), (hx_ + .85 + .75 * a + .15 * sen(t * 3), hy + 2.05 - 3.0 * a))); W_ = np.linspace(.36, .20, len(P)) * r; linea(c, f(P), W_ + w); linea(c, f(P), W_, GRI)
        for j in range(4, len(P) - 3, 6): u = (P[j + 1] - P[j]); u = np.array([-u[1], u[0]]) / np.linalg.norm(u) * .15; linea(c, f(np.stack([P[j] - u, P[j] + u])), w * .5, GRI3)
    pieza(c, f(circ(hx_ + .1, hy, .88, 40, ry=.86)), GRI, w); pieza(c, f(curva(V((hx_ + .35, hy + .55), (hx_ + .8, hy + 1.02), (hx_ + 1.15, hy + .80), (hx_ + .78, hy + .72), (hx_ + .62, hy + .42), (hx_ + .35, hy + .55)), 6)), BLA, w * .8)
    if boca > .05: pieza(c, f(circ(hx_ + .22, hy + .78, .24, 20, ry=.05 + .22 * boca)), OSC, w * .8)
    e = 1 + .12 * sen(t * 6); pieza(c, f(curva(V((hx_ - .25, hy - .62), (hx_ - 1.05 * e, hy - .85), (hx_ - 1.35 * e, hy + .1), (hx_ - .85 * e, hy + .95), (hx_ - .22, hy + .45), (hx_ - .25, hy - .62)), 8)), GRI2, w); pieza(c, f(curva(V((hx_ - .42, hy - .38), (hx_ - .95 * e, hy - .5), (hx_ - 1.08 * e, hy + .1), (hx_ - .72 * e, hy + .6), (hx_ - .40, hy + .3), (hx_ - .42, hy - .38)), 6)), hx("#F2A5BC"), 0)
    par_ojos(c, lambda P: f(np.asarray(P, float) + (hx_ + .30, hy)), r, w, .29, -.12, .25, mx * lado, my, ab, pup, enojo, 0, True, triste)
def perro(c, x, y, r, t, lado=1, pata=1., boca=.4, mx=0., my=0., ab=1., enojo=0., triste=0., cola=1., sx=1., sy=1., pup=.55, lengua=True, cruza=0.):
    """De costado; (x, y): el piso. pata: 1 levantada."""
    f = lambda P: np.asarray(P, float) * (r * sx * lado, r * sy) + (x, y); w = max(5, r * .075); C_ = CAN; T_ = lambda P, e: (linea(c, f(curva(V(*P))), r * e + w), linea(c, f(curva(V(*P))), r * e, C_)); a = .5 * sen(t * 18) * cola
    T_(((-1.0, -1.55), (-1.45, -1.95), (-1.55 + a, -2.45)), .11); T_(((.55, -1.1), (.70, -.6), (.68, -.10)), .15)
    pieza(c, f(curva(V((-1.15, -1.35), (-.7, -1.85), (.4, -1.80), (.95, -1.5), (.75, -.95), (-.2, -.88), (-1.0, -.95), (-1.15, -1.35)), 8)), C_, w); pieza(c, f(circ(-.15, -1.58, .36, 18, ry=.24)), CAN2, 0)
    q = .22 * cruza * (1 + .3 * sen(t * 25)); T_(((.35, -1.05), (.38, -.6), (.36, -.10)), .16); T_(((-.72, -1.1), (-.68 + q, -.6), (-.62 + 2 * q, -.10)), .17)
    if pata > .03: T_(((-.85, -1.15), (-1.25, -1.05 - .22 * pata), (-1.62 - .1 * pata, -.55 - 1.05 * pata + .04 * sen(t * 20))), .17)
    else: T_(((-.95, -1.1), (-1.0 - q, -.6), (-.95 - 2 * q, -.10)), .17)
    X, Y = 1.05, -2.35 + .04 * sen(t * 7); pieza(c, f(curva(V((X - .78, Y - .1), (X - .45, Y - .80), (X + .30, Y - .82), (X + .72, Y - .2), (X + .55, Y + .55), (X - .1, Y + .72), (X - .65, Y + .45), (X - .78, Y - .1)), 8)), C_, w)
    pieza(c, f(circ(X + .52, Y + .22, .52, 28, ry=.37)), hx("#F6D9B0"), w); pieza(c, f(circ(X + .86, Y + .02, .17, 18, ry=.13)), TINTA, 0)
    if boca > .05: pieza(c, f(circ(X + .48, Y + .38, .22, 18, 0, pi, ry=.10 + .26 * boca)), OSC, w * .7, centro=uno(f, X + .48, Y + .42)); lengua and pieza(c, f(circ(X + .50, Y + .50 + .22 * boca, .13, 16, ry=.12 + .20 * boca)), hx("#FF6F86"), w * .6)
    else: linea(c, f(curva(V((X + .28, Y + .42), (X + .5, Y + .46), (X + .72, Y + .38)))), w * .8)
    par_ojos(c, lambda P: f(np.asarray(P, float) + (X + .12, Y)), r, w * .55, .27, -.28, .24, mx * lado, my, ab, pup, enojo, 0, True, triste)
    pieza(c, f(curva(V((X - .42, Y - .62), (X - .95, Y - .55), (X - 1.08, Y + .15 + .06 * sen(t * 9)), (X - .75, Y + .48), (X - .52, Y + .05), (X - .42, Y - .62)), 7)), CAN2, w); linea(c, f(curva(V((X - .55, Y + .62), (X - .05, Y + .86), (X + .35, Y + .74)))), w * 1.9, ROJO); pieza(c, f(circ(X - .05, Y + 1.0, .13, 14)), ORO, w * .6)
def cara_ele(c, x, y, r, t, boca=0., mx=0., my=0., ab=1., enojo=0., pup=.5, triste=0., piel=GRI, trompa=0.):
    f = marco(x, y, r); w = max(5, r * .05)
    for s in (-1, 1): e = 1 + .06 * sen(t * 7 + s); pieza(c, f(curva(V((s * .7, -.6), (s * 1.5 * e, -.95), (s * 1.85 * e, 0), (s * 1.4 * e, .9), (s * .75, .5), (s * .7, -.6)), 8)), GRI2, w); pieza(c, f(curva(V((s * .8, -.4), (s * 1.35 * e, -.6), (s * 1.55 * e, 0), (s * 1.25 * e, .55), (s * .8, .35), (s * .8, -.4)), 7)), hx("#F2A5BC"), 0)
    pieza(c, f(circ(0, -.05, .98, 44, ry=1.0)), piel, w)
    for s in (-1, 1): pieza(c, f(curva(V((s * .30, .55), (s * .46, 1.25), (s * .72, 1.35), (s * .58, .60), (s * .30, .55)), 6)), BLA, w * .8)
    P = curva(V((0, .15), (0, .75), (.05 + .3 * trompa, 1.4 - .3 * trompa), (.22 * sen(t * 4) + 1.2 * trompa, 2.05 - 1.6 * trompa))); W_ = np.linspace(.30, .19, len(P)) * r; linea(c, f(P), W_ + w); linea(c, f(P), W_, piel); [linea(c, f(V((-.16 + .02 * i, .45 + .27 * i), (.18, .45 + .27 * i))), w * .5, GRI3) for i in range(3 if trompa else 5)]
    par_ojos(c, f, r, w, .38, -.25, .27, mx, my, ab, pup, enojo, 0, True, triste)
def cara_pe(c, x, y, r, t, boca=.4, mx=0., my=0., ab=1., enojo=0., pup=.55, triste=0.):
    f = marco(x, y, r); w = max(5, r * .05); pieza(c, f(curva(V((-.95, 0), (-.75, -.85), (0, -1.02), (.75, -.85), (.95, 0), (.7, .8), (0, 1.05), (-.7, .8), (-.95, 0)), 7)), CAN, w); pieza(c, f(circ(.36, -.28, .38, 24, ry=.42)), CAN2, 0)
    for s in (-1, 1): pieza(c, f(curva(V((s * .55, -.85), (s * 1.15, -.95), (s * 1.38, 0 + .08 * sen(t * 9 + s)), (s * 1.12, .55), (s * .88, .05), (s * .55, -.85)), 7)), CAN2, w)
    boca > .05 and (pieza(c, f(circ(0, .62, .36, 24, 0, pi, ry=.16 + .32 * boca)), OSC, w, centro=uno(f, 0, .68)), pieza(c, f(circ(.02, .80 + .2 * boca, .19, 18, ry=.16 + .22 * boca)), hx("#FF6F86"), w * .7)); pieza(c, f(np.vstack([circ(-.24, .42, .33, 18, .3, 1.75 * pi, ry=.27), circ(.24, .42, .33, 18, 1.25 * pi, 2.7 * pi, ry=.27)])), hx("#F6D9B0"), w, centro=uno(f, 0, .42)); pieza(c, f(circ(0, .22, .20, 20, ry=.14)), TINTA, 0)
    par_ojos(c, f, r, w, .36, -.28, .26, mx, my, ab, pup, enojo, 0, True, triste)


def chorro(c, a, b, w, t, largo=1., alto=0., gotas=1., salp=1.):
    """Pis en arco de a hasta b; largo: cuánto cayó. w: grosor (radio)."""
    if largo <= .01 or w < 1: return
    a, b = np.array(a, float), np.array(b, float); u = np.linspace(0, min(1, largo), 22); P = np.stack([a[0] + (b[0] - a[0]) * u, a[1] - alto * 4 * u * (1 - u) * .5 + (b[1] - a[1]) * u ** 1.8], 1); P[:, 0] += w * .22 * np.sin(u * 14 - t * 30) * u; Wd = w * (1 + .10 * np.sin(u * 20 - t * 44)); linea(c, P, Wd + max(min(5, 1.5 + w * .35), w * .28)); linea(c, P, Wd, PIS); linea(c, P + (-w * .3, 0), Wd * .26, PIS2)
    if largo >= 1 and salp:
        for i in range(7): v = (t * 3.1 + i * .37) % 1; s = (-1) ** i; pieza(c, circ(b[0] + s * (w * .8 + (w * 2.2 + 26) * v * (.5 + .13 * i)), b[1] - (w * 2.4 + 44) * 4 * v * (1 - v) * (.4 + .1 * i), max(3, (w * .34 + 4) * (1 - v * .5)), 12), PIS, 4)
def charco(c, x, y, l, t, h=22): l > 5 and (pieza(c, circ(x, y, l * (1 + .01 * sen(t * 9)), 40, ry=min(h, l * .28)), PIS, min(8, 1.5 + l * .05)), pieza(c, circ(x - l * .3, y - h * .25, l * .25, 16, ry=h * .18), PIS2, 0))
def crono(t):
    """Segundos de la carrera: coincide con lo que dice el relator."""
    return float(np.interp(t, [YA, T[5], T[7] - .05, T[7] + .25, T[8] - .05, T[8] + .2, T[9] - .02, T[9] + .30, EMPATE], [0, 2, 9, 10, 14.2, 15, 20, 21, 21]))
def reloj(c, x, y, r, s, col=BLA):
    f = marco(x, y, r); pieza(c, f(caja(-.16, -1.42, .16, -1.0)), GRIS, 8); pieza(c, f(circ(0, 0, 1.08, 40)), hx("#F0384F"), 10); pieza(c, f(circ(0, 0, .84, 40)), col, 6); a = np.linspace(-pi / 2, -pi / 2 + 2 * pi * min(1, s / 60) + 1e-3, 30); pieza(c, f(np.vstack([[(0, 0)], np.stack([.84 * np.cos(a), .84 * np.sin(a)], 1)])), AMA, 0, centro=(x, y)); a = 2 * pi * s / 60; [linea(c, f(V((.66 * sen(q), -.66 * cos(q)), (.76 * sen(q), -.76 * cos(q)))), 5) for q in np.arange(12) * pi / 6]; linea(c, f(V((0, 0), (.62 * sen(a), -.62 * cos(a)))), 8)
def tacho(c, x, y, w, h, u, t):
    """Tacho de basura transparente; u: cuánto está lleno."""
    f = lambda a, b: V((a, b))[0] + (x, y); an = lambda q: w * (.40 + .10 * q); P = V((-an(0), 0), (an(0), 0), (an(1), -h), (-an(1), -h)) + (x, y); pieza(c, P, hx("#DDEBFA"), 11)
    if u > .01: q = min(1, u) * .94; X = np.linspace(-1, 1, 20); S_ = np.stack([an(q) * X, -h * q + 7 * np.sin(X * 6 + t * 9)], 1) + (x, y); pieza(c, np.vstack([S_, V((an(0), 0), (-an(0), 0)) + (x, y)]), PIS, 5)
    for k in (-.5, 0, .5): linea(c, V((k * w * .8, -h * .1), (k * w * .95, -h * .88)) + (x, y), 5, GRIS)
    pieza(c, caja(x - w * .56, y - h - 24, x + w * .56, y - h + 12, 14), hx("#2FB88A"), 10)
def tribuna(c, t, y, anima=1., filas=4):
    pieza(c, caja(-1500, y - 105 * filas - 60, 1500, y), hx("#5B4AA8"), 10)
    for j in range(filas):
        yy = y - 105 * (filas - 1 - j) - 60; pieza(c, caja(-1500, yy + 30, 1500, yy + 62), hx("#46389A"), 7); X = np.arange(-7, 8) * 105 + 52 * (j % 2); k = np.arange(15) + 15 * j; sal = np.abs(np.sin(t * 7 + k * 1.7)) * 22 * anima; Q = c(np.stack([X, yy - 26 - sal], 1)); gente(Q[:, 0], Q[:, 1], 44 * c.z, (k * .618) % 1, t, boca=.3 + .7 * anima * (np.sin(t * 9 + k) > 0), brazos=anima * (np.sin(t * 5 + k * 2) > -.2))
    pieza(c, caja(-1500, y - 14, 1500, y + 22), BLA, 8)


# ------------------------------------------------------------ planos
def p_gancho(t, fin=False):
    d = t; k = 0. if fin else ss(REVELA - .08, REVELA + .38, t); e = t - REVELA - .3; la = 0. if fin else ss(LARGA, LARGA + .25, t); z = math.exp(math.log(3.3 + .15 * d) * (1 - k)); cx, cy = 84 * (1 - k) - 10 * k, 296 * (1 - k); te = 7 * la * sen(t * 50); c = Cam(cx + te, cy, z, .02 * sen(t * 3)); patio(c, t, 330)
    X, r = -150, 165; elefante(c, X, 345, r, t, 1, boca=.7 * (0 < e < .8) if e < 9 else 0, mx=.5, my=1. if e < 1.0 else -.2, ab=1.15 if 0 < e < .7 else .75, enojo=.8 * (e < .8), pup=.42, trompa=.0 + .9 * la)
    if la: chorro(c, (X - 60, 345 - .95 * r), (X - 30, 350), 46 * la, t, min(1, (t - LARGA) / .18)); charco(c, X, 362, 430 * ss(LARGA + .1, F[0] + .1, t), t, 40)
    px = X + .62 * r + 150; perro(c, px + 25, 372, 62, t, 1, 1., boca=.75, mx=.0 if k < .5 else -.6, my=-.2 if k < .5 else -.9, ab=.55 if k < .5 and not (e > 0) else 1.2, cola=1.); chorro(c, (px - 5, 372 - 58), (px - 95, 330), 6.5, t, 1., 22, salp=.0); charco(c, px - 95, 372, 38, t, 11)
    cerrar(t, sac=.004 * la + .012 * exp(e, 9) * (k > .5)); not fin and k < .4 and letra("psss...", 150, 640, 330, pop(d + .1) * (1 + .05 * sen(t * 12)) * (1 - 2 * k), -.12, **LETRA); 0 < e < .85 and letra("¡EH!", 230, 760, 360, pop(e), .10, **CAL); la and letra("¡FSSSSH!", 170, 540, 300, pop(t - LARGA) * (1 + .04 * sen(t * 40)), -.05, dentro="#FFFFFF", fuera="#D9A400")


def p_vs(t):
    d = t - T[1]; q = 1 - math.exp(-d * 12); c = Cam(0, 0, 1 + .05 * d); liso("#2D7FE0", "#2D7FE0", hx("#5FA8FF"), t, rayos=.8, ce=(-250, -350)); pieza(c, V((-900, 420), (900, -330), (900, 1500), (-900, 1500)), hx("#FF7A3C"), 14, centro=(0, 900)); [linea(c, V((900 * cos(a) + 220, 900 * sen(a) + 380), (220 + 300 * cos(a), 380 + 300 * sen(a))), 26, hx("#FF9A5C")) for a in np.arange(7) * .42 + .3 + .1 * sen(t)]
    cara_ele(c, -190 - 700 * (1 - q), -300, 215, t, mx=.9, my=.6, enojo=.9, ab=.75); cara_pe(c, 200 + 700 * (1 - q), 230, 185, t, boca=.1, mx=-.9, my=-.7, enojo=.9, ab=.75); cerrar(t, sac=.012 * exp(d - .15, 10), fl=destello(d, .05)); letra("VS", 330, 560, 930, pop(d - .15) * (1 + .03 * sen(t * 20)), -.08, **CAL)


def p_tacho(t):
    d = t - T[2]; u = ss(T[2] + .55, F[2] - .35, t); c = Cam(0, 0, 1.02 + .02 * rebote(d, 20, 5)); liso("#4FC3F0", "#C9F2FF", t=t, rayos=.5, ce=(-100, -150)); piso(c, 330, PASTO); q = pop(d - .25); elefante(c, -190, 345, 158, t, 1, boca=.2, mx=.9, my=.4, ab=.8, trompa=.15 + .1 * sen(t * 4), sx=1 + .015 * sen(t * 9)); tacho(c, 330, 380 - 700 * (1 - min(1, q)), 270, 400, u, t)
    pt = V((330, -115))[0]; 0 < u < 1 and chorro(c, (330 + 6 * sen(t * 30), -900), (330, 380 - 390 * max(.03, u) * .94), 30, t, 1., 0, salp=.7); cerrar(t, sac=.008 * exp(d - .42, 9)); letra(f"{18 * u:.0f} LITRO" + "S" * (round(18 * u) != 1), 160, 540, 290, pop(d - .5) * (1 + .15 * rebote(t - F[2] + .35, 20, 5)), -.03, **CAL)


def p_vasito(t):
    d = t - T[3]; q = pop(d - .05); c = Cam(0, 0, 1.08 + .02 * d); liso("#FF9FC0", "#FFE0EA", t=t, rayos=-.4, ce=(120, 100)); piso(c, 330, hx("#E0638F")); perro(c, -150, 345, 170, t, 1, 0., boca=.0, mx=.8, my=.7, ab=.95, triste=.9, cola=.3); u = ss(T[3] + .3, T[3] + .7, t); x, y = 335, 350; k_ = 1.9; P = V((-32, 0), (32, 0), (42, -95), (-42, -95)) * k_ * q + (x, y); pieza(c, P, hx("#DDEBFA"), 9); u > .02 and pieza(c, V((-32, -4), (32, -4), (32 + 8 * u, -4 - 74 * u), (-32 - 8 * u, -4 - 74 * u)) * k_ * min(1, q) + (x, y), PIS, 4)
    [gota(c, 330, -160 + 380 * ((t * 2.2 + i / 2) % 1), 19, PIS, w=6) for i in range(2) if u < 1]; cerrar(t, fl=destello(d, .03)); letra("UN VASITO", 130, 540, 300, pop(d - .35) * (.85 + .02 * sen(t * 9)), .03, **LETRA)


LX, EX, EY = 285, -215, 330
def pista(c, t, anima, suelo=True): liso("#3A2C8C", "#C2508F", t=t, modo=2.); tribuna(c, t, 60, anima); piso(c, 60, hx("#E0704A")); [linea(c, V((-1500, 60 + q), (1500, 60 + q)), 8, hx("#FFD9BC")) for q in (120, 330)]
def p_largada(t):
    d = t - T[4]; e = t - YA; on = e > 0; c = Cam(0, 0, 1.0 + .03 * rebote(e, 20, 5), .015 * sen(t * 3)); pista(c, t, 1. if on else .3); u = min(1, max(0, e) / .2); chorro(c, (EX - 60, EY - 125), (EX - 30, EY + 20), 34 * min(1, max(0, e) * 6), t, u); elefante(c, EX, EY + 15, 128, t, 1, boca=.8 * on, mx=1., my=.2, ab=1., enojo=.7, trompa=.9 * on, cruza=float(not on)); perro(c, LX + 40, EY + 60, 78, t, 1, float(on), boca=.6 * on, mx=-.8, my=-.3, enojo=.7, cruza=float(not on)); chorro(c, (LX + 4, EY - 15), (LX - 105, EY + 60), 7, t, u, 24)
    f = 700 + 0; neo("J", 1090 + min(48, max(0, e + .2) * 60), 815, 905 - 40 * abs(sen(t * 10)) * on, 300); a = -1.2 + 2.2 * ss(YA - .15, YA + .08, t); p = c([(118, -170 + (0))])[0]
    g = marco(375, -190, 88, a * .6 + .3); linea(c, g(V((0, 0), (0, -1.6))), 9); [pieza(c, g(caja(.0 + .32 * i, -1.6 + .32 * j, .32 + .32 * i, -1.28 + .32 * j)), TINTA if (i + j) % 2 else BLA, 4) for i in range(4) for j in range(3)]
    cerrar(t, sac=.010 * exp(e, 8), fl=destello(e, .05) if on else (1, 1, 1, 0)); on and letra("¡YAAA!", 230, 540, 310, pop(e), -.06, **CAL)


def p_chorrito(t):
    d = t - T[5]; c = Cam(20, 60, 1.12 + .05 * d, .03 * sen(t * 2)); liso("#46C3EE", "#D6F6FF", t=t, rayos=.4, ce=(0, 0)); piso(c, 330, PASTO); X = -290; pieza(c, caja(X - 72, 60, X + 72, 335, 20), hx("#F0384F"), 11); pieza(c, circ(X, 60, 72, 26, pi, 2 * pi, ry=62), hx("#F0384F"), 11, centro=(X, 45)); pieza(c, caja(X - 90, 45, X + 90, 80, 14), hx("#C22F4F"), 10); [pieza(c, circ(X + s * 78, 155, 28, 18, ry=34), hx("#C22F4F"), 9) for s in (-1, 1)]
    linea(c, V((X, -5), (X, -25)), 22); par_ojos(c, marco(X, 165, 105), 105, 4.5, .30, -.12, .25, .8, .6, .55, .5, .6); perro(c, 130, 345, 165, t, 1, 1., boca=.3, mx=.3, my=-1., ab=.8, cola=1.); chorro(c, (40, 175), (X + 78, 225), 11, t, 1., 40, salp=.8); charco(c, X + 60, 352, 60 + 40 * d, t, 18)
    for i in range(3): u = (t * .9 + i / 3) % 1; nota(c, 330 + 90 * i * .6 + 30 * sen(t * 4 + i), -230 - 190 * u, 26 * min(1, 5 * u) * (1 - u ** 3))
    cerrar(t); letra("psss...", 150, 330, 330, pop(d) * (1 + .06 * sen(t * 13)), -.08, **LETRA)
def nota(c, x, y, r):
    if r > 1: linea(c, V((x + r * .7, y), (x + r * .7, y - 2.4 * r), (x + 1.7 * r, y - 1.9 * r)), r * .2 + 4); pieza(c, rot(circ(0, 0, r * .85, 14, ry=r * .62), -.3) + (x, y), TINTA, 0)


def rio(c, y, t, x0=-1500): X = np.linspace(x0, 1500, 70); P = np.stack([X, y + 15 * np.sin(X * .014 - t * 9) + 7 * np.sin(X * .033 - t * 14)], 1); pieza(c, np.vstack([P, [(1500, 2600), (x0, 2600)]]), PIS, 11, centro=(0, y + 900)); linea(c, P + (0, 38), 8, PIS2)
def pato(c, x, y, r, t):
    f = marco(x, y, r, .12 * sen(t * 6)); pieza(c, f(curva(V((-1.2, -.5), (-.8, .4), (.6, .45), (.95, -.1), (.3, -.35), (-.5, -.2), (-1.2, -.5)), 7)), AMA, 7); pieza(c, f(circ(.55, -.75, .5, 26)), AMA, 7); pieza(c, f(V((.95, -.85), (1.5, -.65), (.95, -.5))), NAR, 6); ojazo(c, f(V((.68, -.85)))[0], r * .17, .4, 0, 1, .6, 4)
def p_canilla(t):
    d = t - T[6]; u = min(1, d / .15); c = Cam(0, 0, 1 + .02 * sen(t * 40), .015 * sen(t * 37)); liso("#46C3EE", "#D6F6FF", t=t, rayos=1.4, ce=(-150, -100)); y = 330 - 120 * ss(.3, F[6] - T[6], d); piso(c, 330, PASTO); chorro(c, (-240, 100), (130, 340), 82 + 6 * sen(t * 30), t, u, 40, salp=2); elefante(c, -190, 345, 182, t, 1, boca=.8, mx=.3, my=-.3, ab=.35, trompa=1., sy=1 + .015 * sen(t * 40)); rio(c, y + 40, t)
    for i, v0 in enumerate((.1, .62, 1.15)):      # los que se lleva la corriente
        x = 620 - 0 + 0; x = -250 + 640 * (d - v0) if d > v0 else 9e3; yy = y + 26 + 13 * sen(t * 9 + i)
        if x < 900:
            if i == 1: pato(c, x + 80, yy, 62, t)
            else: q = c([(x + 80, yy - 40)])[0]; pieza(c, circ(x + 80, yy, 74, 28, ry=30), (hx("#FF5F8A"), 0, TUR)[i], 9); gente(q[0], q[1], 62 * c.z, .3 + .2 * i, t, boca=1., brazos=1., rot=.15 * sen(t * 8))
    cerrar(t, sac=.004); letra("¡FSSSSSH!", 200, 540, 290, pop(d - .05) * (1 + .05 * sen(t * 45)), -.05, dentro="#FFFFFF", fuera="#D9A400")


def p_carrera(t):
    s = crono(t); e = t - EMPATE; fin = e > 0; d = t - T[7]; c = Cam(0, 0, 1. + .03 * rebote(e, 20, 4) + .02 * sum(rebote(t - T[i] - .2, 22, 6) for i in (7, 8)), .01 * sen(t * 3) + .02 * sen(t * 47) * (0 < T[9] - t < .4)); pista(c, t, 1.); ne = ss(T[8] - .2, T[8] + .2, t); 
    if not fin: chorro(c, (EX - 60, EY - 125), (EX - 30, EY + 20), 34, t); chorro(c, (LX + 4, EY - 15), (LX - 105, EY + 60), 7, t, 1., 24)
    charco(c, EX + 30, EY + 40, 60 + 13 * s, t, 40); charco(c, LX - 110, EY + 66, 12 + 2.2 * s, t, 14)
    elefante(c, EX, EY + 15, 128, t, 1, boca=(.9 * fin), mx=.2 if d < 1.2 else 1., my=.9 if d < 1.2 else -.1, ab=(.6 if d < 1.2 else .9) if not fin else 1.2, trompa=1. * fin, enojo=.8 * ne * (not fin), cruza=0); perro(c, LX + 40, EY + 60, 78, t, 1, 1. if not fin else 0., boca=.9 * fin if fin else .1, mx=-.9 if ne else .5, my=-.4 if ne else -.9, ab=.7 if not fin else 1.2, enojo=.8 * ne * (not fin), sx=1 + .02 * sen(t * 60) * ne)
    if d < 1.35: x, y = EX + 330, EY - 330; q = pop(d); [pieza(c, V((x, y - 85), (x + k * 100 * q, y - 105), (x + k * 100 * q, y + 65), (x, y + 85)), BLA, 8) for k in (-1, 1)]; [linea(c, V((x + k * 18, y - 50 + 28 * i), (x + k * 80 * q, y - 62 + 28 * i)), 5, GRIS) for k in (-1, 1) for i in range(5)]
    if ne and not fin: [gota(c, x + 60 * sg * (.4 + v), yy - 40 + 90 * v * v, 11, w=4) for x, yy in ((LX + 120, EY - 160), (EX + 210, EY - 400)) for i in range(2) for sg in (-1, 1) for v in [((t * 2 + i / 2) % 1)]]
    if fin:                                       # la última gotita, a la vez, y papelitos
        v = min(1, e / .35); [gota(c, x, y0 + (y1 - y0) * v * v, r, PIS, w=5) for x, y0, y1, r in ((EX - 60, EY - 120, EY + 20, 18), (LX + 4, EY - 15, EY + 60, 10)) if v < 1]
        for i in range(46): x = -560 + (i * 211) % 1120; yy = -960 + ((i * 97) % 700) + 900 * e * (1 + i % 3 * .3); pieza(c, rot(caja(-14, -8, 14, 8), i + t * (5 + i % 4)) + (x + 25 * sen(t * 4 + i), yy), (AMA, TUR, ROJO, BLA, VIO)[i % 5], 4)
    q = 1 + .22 * max(0, rebote(t - T[7] - .2, 20, 6)) + .22 * max(0, rebote(t - T[8] - .15, 20, 6)) + .3 * max(0, rebote(t - T[9] - .28, 20, 6)); reloj(c, 0, -590, 128 * q, s); cerrar(t, sac=.010 * exp(e, 7), fl=destello(e, .10, (1, 1, 1))); letra(f"{s:.0f} s", 190, 540, 610, q * pop(d + .2), -.03, **CAL)
    fin and letra("¡EMPATE!", 175, 540, 768, pop(e) * (1 + .03 * sen(t * 18)), -.05, dentro="#FFFFFF", fuera="#F0384F")


def espalda(c, k, x, y, r, t):
    """Vistos de atrás, haciendo fila en el baño. y: piso."""
    w = max(6, r * .06); f = marco(x, y, r); b = .03 * sen(t * 6 + x); cola = .3 * sen(t * 7 + x)
    if k == "ele":
        for s in (-1, 1): pieza(c, f(curva(V((s * .5, -3.1), (s * 1.35, -3.5 + b), (s * 1.6, -2.75), (s * 1.1, -2.2), (s * .5, -2.4), (s * .5, -3.1)), 7)), GRI2, w); pieza(c, f(caja(s * .55 - .36, -1.0, s * .55 + .36, 0, .1)), GRI3, w)
        pieza(c, f(circ(0, -2.95, .82, 30)), GRI, w); pieza(c, f(circ(0, -1.55, 1.18, 40, ry=1.12)), GRI, w); linea(c, f(curva(V((0, -1.9), (.1 + cola * .5, -1.4), (cola, -.9)))), w * 1.6); pieza(c, f(circ(cola, -.85, .13, 12)), TINTA, 0)
    elif k == "vaca":
        for s in (-1, 1): pieza(c, f(curva(V((s * .4, -2.95), (s * .85, -3.35), (s * .65, -2.75), (s * .4, -2.95)), 6)), hx("#F3E3C8"), w); pieza(c, f(circ(s * .95, -2.62, .33, 18, ry=.17)), hx("#F2A5BC"), w); pieza(c, f(caja(s * .45 - .24, -.9, s * .45 + .24, 0, .08)), BLA, w); pieza(c, f(caja(s * .45 - .25, -.22, s * .45 + .25, 0, .06)), TINTA, 0)
        pieza(c, f(circ(0, -2.5, .66, 28)), BLA, w); pieza(c, f(circ(0, -1.35, .92, 36, ry=.95)), BLA, w); pieza(c, f(circ(-.40, -1.65, .32, 16, ry=.25)), hx("#3A3048"), 0); pieza(c, f(circ(.42, -1.1, .30, 16, ry=.36)), hx("#3A3048"), 0); pieza(c, f(circ(.2, -2.65, .28, 16, ry=.22)), hx("#3A3048"), 0); linea(c, f(curva(V((0, -1.7), (.1 + cola * .5, -1.2), (cola, -.7)))), w * 1.5); pieza(c, f(circ(cola, -.62, .14, 12, ry=.2)), hx("#3A3048"), w * .6)
    elif k == "perro":
        for s in (-1, 1): pieza(c, f(caja(s * .36 - .2, -.8, s * .36 + .2, 0, .08)), CAN, w); pieza(c, f(curva(V((s * .3, -2.95), (s * .85, -2.85 + b), (s * 1.0, -2.1), (s * .7, -2.0), (s * .3, -2.95)), 6)), CAN2, w)
        pieza(c, f(circ(0, -2.45, .68, 28)), CAN, w); pieza(c, f(circ(0, -1.2, .70, 32, ry=.82)), CAN, w); linea(c, f(V((-.5, -1.92), (.5, -1.92))), w * 2, ROJO); P = curva(V((0, -.9), (.45 * cola * 2, -1.3), (.9 * cola * 2, -1.55))); linea(c, f(P), r * .11 + w); linea(c, f(P), r * .11, CAN)
    else:
        for s in (-1, 1): pieza(c, f(caja(s * .34 - .25, -1.0, s * .34 + .25, 0, .06)), hx("#3A3F78"), w); pieza(c, f(circ(s * .72, -2.88, .16, 16)), TIPO[1][0], w)
        pieza(c, f(curva(V((-.35, -2.4), (-.80, -2.1), (-.85, -.85), (.85, -.85), (.80, -2.1), (.35, -2.4), (-.35, -2.4)), 6)), TIPO[1][2], w); pieza(c, f(circ(0, -2.95, .70, 30, ry=.76)), TIPO[1][1], w); pieza(c, f(caja(-.30, -2.42, .30, -2.2, .05)), TIPO[1][0], w * .7)
def mingitorio(c, x, y, r): pieza(c, caja(x - r, y - 2.6 * r, x + r, y, r * .5), BLA, 9); pieza(c, circ(x, y - r * .75, r * .62, 26, ry=r * .5), hx("#C9D8EE"), 7); pieza(c, caja(x - 11, y - 3.2 * r, x + 11, y - 2.6 * r), GRIS, 7)
def banio(c, t, y=330):
    pieza(c, caja(-2000, -2400, 2000, y), hx("#8FD9E8"), 0); [linea(c, V((-1500, q), (1500, q)), 3, hx("#B9ECF5")) for q in range(-1100, y, 110)]; [linea(c, V((q, -1500), (q, y)), 3, hx("#B9ECF5")) for q in range(-1210, 1300, 110)]; piso(c, y, hx("#4F78B8"))
FILA = [("perro", -430, 78, 0), ("persona", -225, 112, 1), ("vaca", 20, 128, 2), ("ele", 330, 152, 3)]
def p_fila(t):
    d = t - T[10]; D = F[10] - T[10]; u = ss(0, .9, d / D); c = Cam(-190 * (1 - u) + 0 * u, 60 * (1 - u), 1.35 - .35 * u, 0); banio(c, t); dado = F[10] - 1.45
    for i, (k, x, r, _) in enumerate(FILA): mingitorio(c, x, 200 if k != "perro" else 260, r * (.85 if k != "ele" else .95)); 
    for i, (k, x, r, _) in enumerate(FILA):
        espalda(c, k, x, 372, r, t); q = pop(t - dado - .10 * i); ytop = 372 - r * 3.75
        q > .01 and reloj(c, x, ytop - 78, 58 * q, 21)
    s = min(21, max(0, t - T[10]) / (dado - T[10]) * 21); cerrar(t); letra("CASI TODOS", 130, 540, 255, pop(d - .2) * sale(t, dado - .1, dado), -.03, **LETRA); letra("UNOS 21 SEGUNDOS", 130, 540, 255, pop(t - dado), -.03, **CAL)


def tanque(c, x, y, r, L, wp, u, t, cara=True, col=BLA, **k):
    """Vejiga con cara y su caño. (x, y): centro de la vejiga; L: largo del caño; wp: radio del caño."""
    sx = 1 + .02 * sen(t * 7); P = np.vstack([circ(0, 0, r, 30, .62 * pi, 2.38 * pi), [(wp + 6, r * 1.12), (-wp - 6, r * 1.12)]]) * (sx, 1) + (x, y); linea(c, V((x, y + r), (x, y + r + L)), wp + 10); linea(c, V((x, y + r), (x, y + r + L)), wp, hx("#FFC4D3")); pieza(c, P, hx("#FF9DB8"), 11, centro=(x, y))
    if u > .02: h = y + r - 2 * r * u; a0 = math.asin(max(-1, min(1, (h - y) / r))); pieza(c, np.vstack([circ(x, y, r * .90, 34, a0, pi - a0)]), PIS, 0, centro=(x, y + r * .5 if u < .5 else y))
    cara and (par_ojos(c, marco(x, y - r * .05, r), r, max(5, r * .06), .30, -.12, .23, **{a: b for a, b in k.items() if a != "boca"}), boca_(c, marco(x, y, r), max(5, r * .05), .32, k.get("boca", 0.), .18))
def p_canio(t):
    d = t - T[11]; e = t - (T[11] + .85); c = Cam(0, 0, 1.03 + .01 * sen(t)); liso("#7D5BE0", "#FF9FC0", t=t); q = ss(T[11] + .75, T[11] + 1.25, t) * (1 + .10 * rebote(t - T[11] - 1.25, 18, 5)); L = 40 + 540 * q
    tanque(c, -190, -290, 200, L, 34, .85, t, mx=.6, my=.8 if q < .9 else -.2, boca=.6 * (q > .1), ab=1.1); tanque(c, 300, -170, 78, 70, 11, .8, t, mx=-.9, my=-.2 + .8 * q, ab=1.2, boca=.0 if q < .5 else .7)
    if q > .5: x = -330; k = pop(t - T[11] - 1.3); linea(c, V((x, -80), (x, -80 + 575 * min(1, k))), 9, BLA); [linea(c, V((x - 24, yy), (x + 24, yy)), 9, BLA) for yy in (-80, -80 + 575 * min(1, k))]
    chorro(c, (-190, -90 + L), (-190, 1100), 40, t, 1. * (q > .9), 0, salp=0); chorro(c, (300, -22), (300, 1100), 9, t, 1., 0, salp=0); cara_ele(c, 0 + -190, -650, 62, t, mx=.2); cara_pe(c, 300, -345, 48, t, boca=.3); cerrar(t); letra("¿EL TRUCO?", 150, 540, 235, pop(d) * sale(t, T[11] + .7, T[11] + .8), -.03, **LETRA)
    letra("1 METRO", 120, 700, 1080, pop(t - T[11] - 1.45), -.05, **CAL)


def p_tobogan(t):
    d = t - T[12]; D = F[12] - T[12]; sal = F[12] - .85; e = t - sal; vel = .35 + 2.6 * ss(.0, sal - T[12], d) ** 1.6; fase = float(np.interp(d, *_vel())); c = Cam(0, 0, 1. + .05 * sen(t * 2), .05 * sen(t * 2.4) + .012 * sen(t * 50) * ss(.8, 2.4, d))
    if e < 0:
        liso("#FF9DB8", "#E0638F", t=t); pieza(c, V((-330, -1300), (330, -1300), (330, 1300), (-330, 1300)), hx("#FFC4D3"), 14); [pieza(c, curva(V((s * 330, yy - 110), (s * 285, yy), (s * 330, yy + 110)), 8), hx("#FF9DB8"), 8) for s in (-1, 1) for k in range(-1, 6) for yy in [-1100 + ((k * 420 - fase * 900) % 2520)]]
        for i in range(9): x = -250 + (i * 131) % 510; yy = -1100 + (i * 311 - fase * 900) % 2300; linea(c, V((x, yy), (x, yy + 60 + 200 * vel)), 7, BLA)
        for i, (x, y0) in enumerate(((-150, -330), (130, -60), (-120, 190), (150, -480))):
            y = y0 + 30 * sen(t * 5 + i * 2) + 120 * ss(0, 2.6, d) - 60; r = 82; f = marco(x + 5 * sen(t * 40 + i) * vel, y, r, .15 * sen(t * 6 + i), 1 - .06 * vel, 1 + .12 * vel); pieza(c, f(np.vstack([circ(0, 0, 1., 30, -.4, pi + .4), [(0, -1.9 - .5 * vel)]])), PIS, 9, centro=(x, y)); par_ojos(c, f, r, 6, .34, -.12, .27, 0, .8, 1.2, .4, 0, 0, False); boca_(c, f, 6, .42, .5 + .5 * min(1, vel), .26)
            for s in (-1, 1): h = f(V((s * 1.45, -1.0 + .25 * sen(t * 25 + i))))[0]; tubo(c, V(f(V((s * .85, .0)))[0], f(V((s * 1.3, -.3)))[0], h), 9, PIS, 6)
            pieza(c, f(np.vstack([circ(0, -.52, .78, 20, pi, 2 * pi, ry=.62)])), (ROJO, TUR, VIO, VERDE)[i], 8, centro=(x, y - r * .7))
        x, y, v = 330, -600, min(1, (max(0, d) / (sal - T[12])) ** 1.3); a = np.linspace(pi, 2 * pi, 30); pieza(c, np.vstack([circ(x, y, 150, 30, pi, 2 * pi), [(x + 150, y + 26), (x - 150, y + 26)]]), BLA, 11, centro=(x, y)); [linea(c, V((x + 112 * cos(q), y + 112 * sen(q)), (x + 134 * cos(q), y + 134 * sen(q))), 7, ROJO if q > 5.4 else TINTA) for q in np.linspace(pi + .12, 2 * pi - .12, 8)]; q = pi + .15 + (pi - .3) * v + .05 * sen(t * 60) * v; linea(c, V((x, y), (x + 105 * cos(q), y + 105 * sen(q))), 10, hx("#F0384F")); pieza(c, circ(x, y, 17, 16), TINTA, 0)
    else:
        liso("#FF9A3C", "#FFE14D", AMA, t, rayos=2., ce=(0, -420)); chorro(c, (0, -900), (0, 1200), 210 + 12 * sen(t * 40), t, 1., 0, salp=0); pieza(c, V((-270, -1300), (270, -1300), (250, -560), (-250, -560)), hx("#FFC4D3"), 14); pieza(c, caja(-290, -640, 290, -550, 40), hx("#FF9DB8"), 13)
        for i in range(7): v = (e * 1.25 + i * .143) % 1; s = (-1) ** i; x = s * (120 + 560 * v); y = -520 + 1500 * v * v + 60 * i * .4; r = 62; f = marco(x, y, r, s * 6 * v); pieza(c, f(np.vstack([circ(0, 0, 1., 24, -.4, pi + .4), [(0, -1.9)]])), PIS, 8, centro=(x, y)); par_ojos(c, f, r, 5, .34, -.1, .27, 0, 0, 1.2, .4, 0, 0, False); boca_(c, f, 5, .42, 1., .26)
    cerrar(t, sac=.004 * min(1, vel / 3) + .012 * exp(e, 7), fl=destello(e, .05) if e > 0 else (1, 1, 1, 0)); e > 0 and letra("¡YUJUUU!", 200, 540, 300, pop(e) * (1 + .04 * sen(t * 40)), -.06, **CAL)
def _vel(): x = np.linspace(0, 6, 200); v = np.array([.35 + 2.6 * ss(.0, F[12] - .85 - T[12], q) ** 1.6 for q in x]); return x, np.cumsum(v) * (x[1] - x[0])


def p_canillas(t):
    d = t - T[13]; u = max(0, 1 - ss(T[13] + .15, SECO, t)); c = Cam(0, 0, 1.0); liso("#46C3EE", "#D6F6FF", t=t); piso(c, 360, hx("#4F78B8")); seco = t > SECO
    for x, w, h, g, r in ((-190, 400, 560, 46, 1.0), (330, 130, 180, 13, .42)):
        y1 = 40; pieza(c, caja(x - w / 2, y1 - h, x + w / 2, y1, 26 * r + 6), hx("#DDEBFA"), 11); uu = .95 * u; uu > .02 and pieza(c, np.vstack([np.stack([np.linspace(-1, 1, 14) * (w / 2 - 12), np.full(14, -h * uu) + 6 * np.sin(np.linspace(0, 9, 14) + t * 12)], 1), [(w / 2 - 12, -12), (-w / 2 + 12, -12)]]) + (x, y1), PIS, 0, centro=(x, y1 - h * uu / 2)); pieza(c, V((x - g - 14, y1), (x + g + 14, y1), (x + g + 8, y1 + 74 * r + 14), (x - g - 8, y1 + 74 * r + 14)), GRIS, 10); pieza(c, caja(x - g - 34 * r - 14, y1 + 14, x - g - 10, y1 + 14 + 30 * r + 8, 8), ROJO, 8)
        not seco and chorro(c, (x, y1 + 74 * r + 16), (x, 380), g, t); seco and [gota(c, x, y1 + 100 * r + 280 * v * v, 20 * r + 6, PIS, w=5) for v in [min(1, (t - SECO) / .4)] if v < 1]; charco(c, x, 392, (60 + 190 * (1 - u)) * r + 20, t, 26)
        (cara_ele if r == 1 else cara_pe)(c, x, y1 - h - 62 * (1 if r == 1 else 1.0), 74 if r == 1 else 58, t, ab=1.2 if seco else 1, boca=.8 * seco, mx=.3 if r == 1 else -.4, my=.6)
    cerrar(t, sac=.008 * exp(t - SECO, 8)); letra("MÁS TANQUE, MÁS CANILLA" if 0 else "¡LOS DOS A LA VEZ!", 105, 540, 235, pop(t - SECO), -.03, **CAL)


def p_conta(t):
    d = t - T[14]; k = ss(T[15] - .15, T[15] + .15, t); e = t - (T[15] + .95); s = 1 + 2.3 * d if t < T[15] else np.interp(t, [T[15], T[15] + .8], [6, 60]); c = Cam(0, 0, 1.12 - .1 * k + .03 * rebote(e, 20, 5)); banio(c, t); mingitorio(c, -60, 210, 130); espalda(c, "persona", -60, 400, 185, t)
    if e > 0: q = pop(e); x = 330 + 500 * (1 - min(1, q)); cara_ele(c, x + 26 * sen(e * 17) * (e < .9), -60, 130, t, mx=-.8, my=.1, ab=.55, enojo=.6); reloj_ = 1
    reloj(c, -330 if 0 else 300, -520, 110 * pop(d), s % 60 or 60) if e < 0 or 1 else 0; cerrar(t, sac=.006 * exp(e, 8)); t < T[15] and letra(f"{int(s)}...", 230, 330, 330, 1 + .18 * max(0, rebote((s % 1) / 2.3, 25, 10)), -.05, **CAL); t >= T[15] and letra("1 MINUTO", 135, 390, 330, pop(t - T[15] - .75), -.05, dentro="#FFFFFF", fuera="#F0384F"); e > 0 and letra("NOP", 150, 850, 1140, pop(e - .1), .08, **LETRA)


def p_cine(t):
    d = t - T[16]; c = Cam(0, 0, 1.05 + .04 * d); liso("#1A1038", "#3A1F5E", t=t); pieza(c, caja(-430, -760, 430, -330, 20), hx("#BFEBFF"), 14); [linea(c, V((-330 + 73 * i, -740), (-330 + 73 * i + 8 * sen(t * 6 + i), -420)), 20 + 6 * (i % 3), (BLA, hx("#5FC8F5"), hx("#3FA9F0"))[i % 3]) for i in range(10)]; pieza(c, circ(0, -395, 410, 40, pi, 2 * pi, ry=50 + 8 * sen(t * 20)), BLA, 0, centro=(0, -400)); pieza(c, V((-430, -330), (430, -330), (900, 900), (-900, 900)), hx("#2A1850"), 0)
    pieza(c, caja(-250, -120, 250, 560, 60), hx("#C22F4F"), 12); te = 6 * sen(t * 55); persona(c, te, -20, 128, 5, t, ab=1.25, pup=.32, boca=-1., mx=.2 * sen(t * 9), my=-.6, largo=1.9)
    for s in (-1, 1): P = V((s * 60 + te, 225), (s * 150 - te, 300), (-s * 70 + te * 2, 395)); tubo(c, P, 40, hx("#3A3F78"), 9); pieza(c, circ(-s * 78 + te * 2, 412, 58, 20, ry=28), TINTA, 0)
    [gota(c, te + s * (150 + 60 * v), -110 + 150 * v * v, 14, w=5) for i in range(2) for s in (-1, 1) for v in [(t * 1.7 + i / 2) % 1]]
    q = pop(d - .1); pieza(c, V((-95, 0), (95, 0), (130, -430), (-130, -430)) * min(1.1, q) + (345, 420), hx("#F0384F"), 12); pieza(c, V((-108, -150), (108, -150), (118, -270), (-118, -270)) * min(1.1, q) + (345, 420), BLA, 8); pieza(c, caja(-145, -470, 145, -425, 18) * min(1.1, q) + (345, 420), BLA, 11); q > .9 and (linea(c, V((345, -50), (365, -190), (300, -230)), 17), linea(c, V((345, -50), (365, -190), (300, -230)), 10, TUR)); cerrar(t); p = c([(345, 210)])[0]; letra("5 L", 100, p[0], p[1], q * .9, 0, dentro="#F0384F", fuera="#FFFFFF")


def p_bucle(t):
    d = t - T[17]; u = ss(T[17], FIN, t); p_gancho_fin(t, d)
def p_gancho_fin(t, d):
    k = 1 - ss(T[17] + .5, FIN - .45, t); z = math.exp(math.log(3.3) * (1 - k)); c = Cam(84 * (1 - k) - 10 * k, 296 * (1 - k), z, .02 * sen((t - FIN) * 3)); T_ = t - FIN; patio(c, T_, 330); X, r = -150, 165; elefante(c, X, 345, r, T_, 1, mx=.7, my=.9, ab=.75, enojo=.6, pup=.42); px = X + .62 * r + 150; l = ss(FIN - .75, FIN - .5, t); perro(c, px + 25, 372, 62, T_, 1, ss(FIN - 1.05, FIN - .75, t), boca=.75, mx=0, my=-.2, ab=1. - .45 * l, cola=1.); chorro(c, (px - 5, 314), (px - 95, 330), 6.5, T_, l, 22, salp=0); charco(c, px - 95, 372, 38 * l, T_, 11); flechita(c, (px + 80, 150), pop(d - .3) * sale(t, FIN - .7, FIN - .5), 0, .9); cerrar(t)
def planos(): return [(0., p_gancho), (T[1] - .05, p_vs), (T[2] - .05, p_tacho), (T[3] - .05, p_vasito), (T[4] - .08, p_largada), (T[5] - .05, p_chorrito), (T[6] - .05, p_canilla), (T[7] - .08, p_carrera), (T[10] - .05, p_fila), (T[11] - .05, p_canio), (T[12] - .05, p_tobogan), (T[13] - .05, p_canillas), (T[14] - .05, p_conta), (T[16] - .05, p_cine), (T[17] - .08, p_bucle)]


# ------------------------------------------------------------ sonido
def efectos(p, r, R):
    pon, S = R.pon, R.S
    def agua(t0, t1, f0, f1, g, pan=0.):
        d = t1 - t0; x = S.tt(d); pon(p, S.fil(S.ruido(d), [f0, f1], "band") * (1 + .3 * np.sin(2 * pi * 11 * x + 3 * np.sin(2 * pi * 3 * x))) * np.minimum(1, x / .04) * np.minimum(1, (d - x) / .08), t0, g, pan)
    def barrito(d=.8): x = S.tt(d); f = np.interp(x / d, [0, .2, .6, 1], [260, 620, 540, 380]) * (1 + .03 * np.sin(2 * pi * 26 * x)); y = 2 * ((np.cumsum(f) / S.SR) % 1) - 1; return S.fil(np.tanh(2 * y), [500, 3200], "band") * np.minimum(1, x / .04) * np.minimum(1, (d - x) / .2)
    def guau(): x = S.tt(.16); f = np.interp(x, [0, .04, .16], [300, 620, 260]); return np.tanh(3 * S.fil(2 * ((np.cumsum(f) / S.SR) % 1) - 1 + .3 * S.ruido(.16), [350, 2400], "band")) * np.minimum(1, x / .01) * np.exp(-x * 14)
    def publico(t0, d, g): x = S.tt(d); pon(p, S.fil(S.ruido(d), [500, 1900], "band") * (1 + .35 * np.sin(2 * pi * 5 * x)) * np.minimum(1, x / .15) * np.minimum(1, (d - x) / .3), t0, g)
    agua(0, REVELA, 2500, 7000, .18, .3); pon(p, R.soplo(.4, 3000, 300, .5), REVELA - .1, .4); pon(p, R.boing(180), REVELA + .28, .6); pon(p, barrito(.45), REVELA + .3, .35); agua(LARGA, F[0] + .05, 300, 2600, .28, -.3)
    R.golpe(p, T[1] + .12, .7); R.tada(p, T[1] + .15, (60, 67, 72), .22); agua(T[2] + .55, F[2] - .35, 350, 3000, .4); pon(p, R.desliza(200, 900, F[2] - T[2] - .9), T[2] + .55, .10); pon(p, R.campana(1568, .8), F[2] - .3, .2); pon(p, R.bum(.5, 120, 45), T[2] + .4, .8)
    pon(p, R.plop(800), T[3] + .3, .35); pon(p, R.plop(950), T[3] + .5, .35); pon(p, R.plop(1200), T[3] + .7, .4); [pon(p, R.campana(R.nota(m), .4), F[3] - .35 + .15 * i, .11) for i, m in enumerate((67, 66, 65))]
    pon(p, S.fil(np.sign(np.sin(2 * pi * 2400 * S.tt(.32) + 6 * np.sin(2 * pi * 30 * S.tt(.32)))), [1800, 5000], "band") * np.minimum(1, (.32 - S.tt(.32)) / .05), YA - .10, .22); publico(YA, F[4] - YA + .1, .5); pon(p, guau(), YA + .4, .4, .4)
    agua(T[5] - .05, F[5] + .05, 2500, 7000, .25, .3); agua(T[6] - .05, F[6] + .05, 160, 3800, .95); pon(p, R.trueno(.6) if hasattr(R, "trueno") else S.trueno(1., .6, 3), T[6], .4); [pon(p, R.vocecita(r.uniform(450, 750), .25, r, 1.3), T[6] + .4 + .5 * i, .22, .4) for i in range(4)]; pon(p, R.plop(300, .2), T[6] + .75, .5)
    publico(T[7] - .05, EMPATE - T[7], .28); agua(T[7] - .05, EMPATE, 400, 4000, .22, -.3); s = crono(T[7])
    for i in range(int((EMPATE - T[7]) / .25)): pon(p, R.tic(i % 2 == 0), T[7] + .25 * i, .35)
    for q in (T[7] + .2, T[8] + .15, T[9] + .28): pon(p, R.campana(1245, .6), q, .24)
    publico(EMPATE, F[9] - EMPATE + .55, .9); R.tada(p, EMPATE, (72, 76, 79, 84), .26); R.golpe(p, EMPATE, .7); pon(p, barrito(.6), EMPATE + .15, .3, -.4); pon(p, guau(), EMPATE + .25, .45, .4); pon(p, guau(), EMPATE + .45, .45, .4)
    agua(T[10], F[10] - 1.45, 700, 5000, .14); [pon(p, R.campana(R.nota(72 + 3 * i), .5), F[10] - 1.45 + .10 * i, .2) for i in range(4)]
    pon(p, R.desliza(160, 700, .5), T[11] + .75, .3); pon(p, R.boing(200), T[11] + 1.22, .5); agua(T[11] + 1.2, F[11], 500, 3500, .22); pon(p, R.soplo(F[12] - T[12] - .8, 200, 6000, .97), T[12], .9); [pon(p, R.vocecita(r.uniform(500, 800), .3, r, 1.4), T[12] + .6 + .45 * i, .16, r.uniform(-.6, .6)) for i in range(4)]; R.golpe(p, F[12] - .85, .7); agua(F[12] - .85, F[12], 200, 4500, .6)
    agua(T[13] - .05, SECO, 300, 4000, .35); pon(p, R.plop(500), SECO + .35, .4, -.4); pon(p, R.plop(1000), SECO + .35, .35, .4); [pon(p, R.tic(True), T[14] + i / 2.3, .5) for i in range(4)]; [pon(p, R.tic(i % 2 == 0), T[15] + .055 * i, .35) for i in range(14)]; pon(p, R.campana(660, .5), T[15] + .8, .25); pon(p, R.boing(140), T[15] + .98, .5); agua(T[14], F[15], 2500, 7000, .08)
    agua(T[16] - .05, F[16], 200, 2500, .30); [pon(p, R.vocecita(620, .16, r, 1.3), T[16] + .3 + .4 * i, .16) for i in range(4)]; pon(p, R.desliza(500, 900, .3), T[17] + .3, .15); agua(FIN - .7, FIN - .02, 2500, 7000, .18, .3)


if __name__ == "__main__": motor.correr(__file__, "pis", FIN, VEL, VOZ, planos, efectos, calla=((REVELA - .05, REVELA + .35), (T[9] - .25, EMPATE)))
