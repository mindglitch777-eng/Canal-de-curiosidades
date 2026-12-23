"""Corto 18: "Tenés cien elefantes arriba de la cabeza". python nube.py voz | prueba hoja.jpg t... | hacer salida.mp4"""
import motor
VEL = 1.10; VOZ, T, F, FIN = motor.encadena("nube", VEL, pausa=.13, extra={6: .12, 8: .10}, cola=.10)
C0 = [a for _, a, *_ in __import__("json").load(open(motor.B + "/cortes_nube.json"))]
en = lambda i, s: T[i] + (s - C0[i]) / VEL
from piezas import *
from estampas import estampa, pega
S = {}; PIX = {}; azar = np.random.default_rng(7)
MIRA, TONS, POLVO, PELO_, LENTO, SOST, MILLON, ENGOR, CAE = en(1, 5.33), en(3, 10.34), en(7, 20.05), en(8, 24.11), en(8, 25.02), en(9, 27.75), en(10, 33.63), en(12, 40.62), en(13, 42.71)
ROJA, AGU = dict(dentro="#FFFFFF", fuera="#C22F4F"), dict(dentro="#FFFFFF", fuera="#1F8FC4")
GE, GE2, ROSI = hx("#9AA6D8"), hx("#7C88C2"), hx("#FFB3C4"); DIA = ("#36A9E8", "#C9F2FF")


def elefante(c, x, y, r, t, giro=0., boca=.1, ab=1., mx=0., my=0., trompa=0., sx=1., sy=1., cuelga=0., salvavidas=False, lentes=False, enojo=0., triste=0., orejas=9., col=GE):
    """De frente. (x, y): centro; los pies en y + 2 r. cuelga: patas sueltas en el aire."""
    f = marco(x, y, r, giro, sx, sy); w = max(2.5, r * .055); G2 = mez(col, TINTA, .16); g = lambda a, b: uno(f, a, b)
    for s in (-1, 1): p = cuelga * .22 * sen(t * 6 + s * 1.4); P = f(rot(caja(-.32, -.3, .32, .75, .14), p) + (s * .62 + p * -.6, 1.25 + .1 * cuelga)); pieza(c, P, G2 if cuelga else col, w); [pieza(c, f(rot(circ(.2 * i, .68, .08, 10, pi, 2 * pi), p) + (s * .62 + p * -.6, 1.25 + .1 * cuelga)), BLA, w * .5) for i in (-1, 0, 1)]
    pieza(c, f(curva(V((-1.0, -.6), (-1.25, .5), (-1.0, 1.5), (1.0, 1.5), (1.25, .5), (1.0, -.6), (0, -1.1), (-1.0, -.6)), 7)), G2, w); pieza(c, f(circ(0, .75, .62, 28, ry=.62)), mez(col, BLA, .22), 0)
    if salvavidas: a = np.linspace(-.35, pi + .35, 40); P = f(np.stack([1.42 * np.cos(a), .62 + .48 * np.sin(a)], 1)); linea(c, P, r * .46 + 2 * w); linea(c, P, r * .46, ROJO); [linea(c, P[i:i + 5], r * .46, BLA) for i in (3, 13, 23, 33)]
    e = .10 * sen(t * orejas)
    for s in (-1, 1): pieza(c, f(curva(V((s * .55, -1.0), (s * (1.35 + e), -1.35), (s * (1.75 + e), -.5), (s * 1.35, .30), (s * .6, 0), (s * .55, -1.0)), 7)), col, w); pieza(c, f(curva(V((s * .75, -.85), (s * (1.25 + e), -1.05), (s * (1.45 + e), -.5), (s * 1.15, .05), (s * .75, -.85)), 6)), ROSI, 0)
    pieza(c, f(circ(0, -.55, .85, 44, ry=.82)), col, w); [pieza(c, f(circ(s * .58, -.32, .14, 14, ry=.09)), hx("#FF8FA8"), 0) for s in (-1, 1)]; h = marco(*g(0, -.6), r, giro, sx, sy); par_ojos(c, h, r, w, .40, -.16, .23, mx, my, ab, .52, enojo, giro, triste=triste)
    if boca > .12: pieza(c, f(circ(.0, .12, .26, 20, ry=.10 + .26 * boca)), OSC, w * .8)
    for s in (-1, 1): pieza(c, f(curva(V((s * .30, .0), (s * .42, .42), (s * .62, .46), (s * .50, .0), (s * .30, .0)), 5)), BLA, w * .8)
    P = f(curva(V((0, -.36), (0, .10), (.12 * sen(t * 4), .60), (.45 + .45 * trompa, .95 - .75 * trompa), (.75 + .60 * trompa, .70 - 1.35 * trompa)), 8)); a = np.linspace(r * .36, r * .24, len(P)); linea(c, P, a + 2 * w); linea(c, P, a, col); [linea(c, f(V((-.10, q), (.12, q + .02))), w * .6, G2) for q in (.0, .16, .32)]
    if lentes: linea(c, h(V((-.75, -.22), (.75, -.22))), w * 1.5); [pieza(c, h(V((s * .10, -.36), (s * .74, -.36), (s * .68, .02), (s * .42, .14), (s * .16, .0))), TINTA, w) for s in (-1, 1)]; [pieza(c, h(V((s * .40 - .14, -.28), (s * .40, -.28), (s * .40 - .10, -.02), (s * .40 - .20, -.05))), hx("#7C6BD8"), 0) for s in (-1, 1)]


_CI = ((-1.25, .18, .55), (-.62, -.28, .74), (.18, -.52, .86), (.92, -.12, .66), (1.42, .24, .46), (-.2, .28, .66), (.6, .30, .60))
def nubota(c, x, y, r, t, mx=0., my=0., ab=1., boca=.2, triste=0., rubor=True, sx=1., sy=1., gris=0., cara=True, enojo=0., dulce=0.):
    """Nube con cara. gris: 0 a 1, de algodón a tormenta."""
    f = marco(x, y, r, 0, sx, sy); w = max(4, r * .06); A = mez(BLA, hx("#7C86B8"), gris); B_ = mez(hx("#CFE6FA"), hx("#5A6296"), gris); q = lambda i: 1 + .03 * sen(t * 3 + i * 1.7)
    base = caja(-1.72, .12, 1.80, .82, .34)
    for i, (a, b, k) in enumerate(_CI): pieza(c, f(circ(a, b, k * q(i), 40)), TINTA, 2 * w)
    pieza(c, f(base), TINTA, 2 * w)
    for i, (a, b, k) in enumerate(_CI): pieza(c, f(circ(a, b, k * q(i), 40)), B_, 0)
    pieza(c, f(base), B_, 0)
    for i, (a, b, k) in enumerate(_CI): pieza(c, f(circ(a - .03, b - .10, k * q(i) * .88, 40)), A, 0)
    if cara:
        h = marco(x + .05 * r, y + .05 * r, r, 0, sx, sy); par_ojos(c, h, r, w * .8, .40, -.05, .22, mx, my, ab, .66 if dulce else .52, enojo, triste=triste, cejas=not dulce); boca_(c, h, w * .8, .34, boca, .16, triste)
        dulce and [pieza(c, h(circ(s * .40 + .07, .03, .05, 10)), BLA, 0) for s in (-1, 1)]; rubor and [pieza(c, h(circ(s * .74, .22, .16, 18, ry=.10)), hx("#FF9DB5"), 0) for s in (-1, 1)]


def gotita(c, x, y, r, t, k=0, mx=0., my=0., ab=1., boca=.2, sx=1., sy=1., giro=0., brazos=None, triste=0., cejas=False, duerme=0.):
    """Gotita de nube: redonda, como las de verdad."""
    f = marco(x, y, r, giro, sx, sy); w = max(2.5, r * .06); col = hx("#6FD0FF")
    if brazos is not None: [tubo(c, f(V((s * .8, .1), (s * 1.2, .1 - .4 * brazos), (s * 1.35, .1 - 1.0 * brazos + .1 * sen(t * 13 + s)))), r * .16, col, w * .8) for s in (-1, 1)]
    pieza(c, f(circ(0, 0, 1, 50)), col, w); pieza(c, f(circ(.10, .16, .80, 40, ry=.76)), hx("#8FE0FF"), 0); pieza(c, f(circ(-.48, -.52, .24, 18, ry=.15)), BLA, 0); par_ojos(c, f, r, w, .32, -.05, .24, mx, my, ab, .58, 0, giro, cejas=cejas, triste=triste); boca_(c, f, w, .38, boca, .18, triste); [pieza(c, f(circ(s * .64, .22, .13, 14, ry=.08)), hx("#FF9DB5"), 0) for s in (-1, 1)]


def paragua(c, x, y, r, t, col=ROJO, abre=1., giro=0., mango=1.35, da_vuelta=0.):
    """(x, y): centro del borde de abajo de la tela."""
    f = marco(x, y, r, giro); w = max(6, r * .05); P = f(V((0, -.9), (0, mango))); linea(c, P, w * 2.6); linea(c, P, w * 1.1, MADERA); H = f(curva(V((0, mango), (.03, mango + .18), (.20, mango + .18), (.22, mango)), 6)); linea(c, H, w * 2.6); linea(c, H, w * 1.1, MADERA)
    s_ = 1 - 2 * da_vuelta; A = abre; a = np.linspace(pi, 2 * pi, 34); arco = np.stack([A * np.cos(a), s_ * .85 * np.sin(a)], 1); u = np.linspace(1, -1, 41); fest = np.stack([A * u, -.10 * np.abs(np.sin(u * 2 * pi)) * s_], 1); pieza(c, f(np.vstack([arco, fest])), col, w * 1.4, centro=uno(f, 0, -.4 * s_))
    for q in (-.5, 0, .5): linea(c, f(curva(V((0, -.85 * s_), (q * A * 1.05, -.5 * s_), (q * A, 0)), 6)), w * .8, mez(col, TINTA, .3))
    linea(c, f(V((0, -.85 * s_), (0, -1.02 * s_))), w * 1.6)


def prepara():
    S["ele"] = estampa(lambda c: elefante(c, 0, 0, 100, .2, cuelga=1, mx=0, my=.4), -190, -160, 190, 230)
    fondo(lz, c1=(0, 0, 0), c2=(0, 0, 0), c3=(0, 0, 0), t=0., modo=0., giro=0., ce=(0, 0)); elefante(Cam(0, 0, 1.), 0, -40, 185, 0, trompa=.6, ab=1.1, my=.3); I = np.frombuffer(lz.read(components=3, dtype="f4"), "f4").reshape(H, W, 3)[::-1]
    yy, xx = np.mgrid[400:1420:15, 100:980:15]; q = I[yy, xx]; m = q.sum(2) > .02; PIX["p"] = np.stack([xx[m] - 540, yy[m] - 960], 1).astype(float); PIX["c"] = q[m]; PIX["r"] = np.random.default_rng(2).normal(size=(m.sum(), 2))
def ele(c, x, y, e, giro=0., al=1.): pega(c, S["ele"], x, y, e, giro=giro, al=al)
def dia(t, c=None, y=330, nubes=True, rayos=None):
    liso(*DIA, t=t, rayos=rayos, ce=(0, -500))
    if c is not None: loma(c, y - 40, 30, .004, 1., mez(PASTO, TINTA, .16), 9); piso(c, y, PASTO)
_cien = np.array([(i % 10, i // 10) for i in range(100)], float)


# ------------------------------------------------------------ planos
def manada(c, t, k=1.):
    """Cien elefantes flotando sobre la persona."""
    for i, (a, b) in enumerate(_cien[::-1]):
        if b > 0: ele(c, (a - 4.5) * 128 + 60 * (b % 2) + 9 * sen(t * 2 + i), -400 - 100 * b + 12 * sen(t * 2.3 + i * 1.3), .30, .12 * sen(t * 2 + i * 2.1))
def arriba(t, d, mira=0., paraguas=False):
    c = Cam(0, 0, 1.); dia(t, c); manada(c, t); y = -262 + 16 * sen(t * 2.4)
    persona(c, 0, 330 - 3.15 * 82, 82, 5, t, mx=.0, my=.8 - 1.8 * mira, ab=.9 + .4 * mira, boca=.05 + .7 * mira, largo=2.3)
    if not paraguas: pieza(c, rot(caja(-34, -52, 34, 52, 10), -.12) + (72, 205), TINTA, 6); pieza(c, rot(caja(-26, -44, 26, 44, 6), -.12) + (72, 205), TUR, 0); [pieza(c, circ(q, 222, 20, 16), hx("#FFDDBE"), 6) for q in (38, 104)]
    [elefante(c, q * 330, y + 20 * abs(q) + 10 * sen(t * 2 + q), 118 if q == 0 else 92, t + q, cuelga=1, my=1, mx=-.5 * q, giro=.07 * sen(t * 2 + q), ab=1.05, boca=.2) for q in (-1, 1, 0)]; return c
def p_gancho(t):
    arriba(t, t); cerrar(t); letra("100", 330, 540, 330, pop(t - .55), -.05, **CAL); letra("ELEFANTES", 150, 540, 520, pop(t - .80), -.05, **LETRA)
def p_nomires(t):
    d = t - T[1]; c = Cam(0, -20, 1. + .10 * ss(0, 1.2, d)); liso("#FF9A3C", "#FFE14D", t=t, rayos=.7); s = en(1, 4.95); k = ss(s, s + .15, t); persona(c, 0, 60, 215, 5, t, mx=.35 * sen(t * 9) * (1 - k), my=-.9 * k - .5 * abs(sen(d * 5)) * (d > .45), ab=1.1 + .15 * k, boca=.05 + .3 * k)
    cerrar(t); k < .5 and letra("¡NO MIRES!", 200, 540, 300, pop(d), .04 * sen(t * 26), **ROJA); k >= .5 and letra("BUENO, SÍ", 190, 540, 300, pop(t - s - .07), -.04, **LETRA)
def p_mira(t):
    d = t - MIRA; u = ss(0, .32, d); c = Cam(0, 200 - 1000 * u, 1.); dia(t); loma(c, 290, 30, .004, 1., mez(PASTO, TINTA, .16), 9); piso(c, 330, PASTO); persona(c, 0, 72, 82, 5, t, my=-1, ab=1.3, boca=.6, largo=2.3); nubota(c, 0, -800, 175 * pop(d - .2), t, my=.6, dulce=1, boca=.3); cerrar(t, vel=.7 * sen(pi * u))
def p_tierna(t):
    d = t - T[2]; c = Cam(0, 0, 1. + .08 * ss(0, 1.1, d)); dia(t); liso("#FF9DC4", "#FFE9F2", t=t, rayos=.6); y = -40 + 18 * sen(t * 5); b = .04 * sen(t * 10); nubota(c, 0, y, 235, t, dulce=1, boca=.35, my=.1, sx=1 + b, sy=1 - b, ab=.05 if .5 < d < .6 else 1.1)
    for i in range(8): u = (t * .7 + i * .37) % 1; corazon(c, -440 + (i * 331) % 900 + 30 * sen(t * 3 + i), 400 - 1100 * u, 34 * sen(pi * u) + 6, .2 * sen(t * 4 + i))
    cerrar(t); letra("¡AWWW!", 230, 540, 300, pop(d - .15), .04 * sen(t * 8), dentro="#FFFFFF", fuera="#FF5F8A")


def flecha2(c, a, b, e):
    a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2; a, b = m + (a - m) * e, m + (b - m) * e; linea(c, np.stack([a, b]), 26); linea(c, np.stack([a, b]), 12, ROJO); u = (b - a) / (np.linalg.norm(b - a) + 1e-6); an = math.atan2(u[1], u[0])
    e > .2 and [pieza(c, rot(V((0, 0), (-46, -30), (-46, 30)), g) + p, ROJO, 8) for p, g in ((b, an), (a, an + pi))]
def p_km(t):
    """El cubo de nube, a escala con el Obelisco (67,5 m) y edificios de 30 a 90 m: 1 km son 640 unidades."""
    d = t - T[3]; e = pop(d - .05); u = ss(0, 1.0, max(0, t - TONS)); c = Cam(0, 0, 1.); dia(t); K = .64; q = 320; y0 = -20; r = np.random.default_rng(9); piso(c, 400, PASTO)
    for x in range(-560, 561, 26): h = r.uniform(30, 90) * K; abs(x - 8) > 26 and pieza(c, caja(x - 10, 400 - h, x + 10, 400), (hx("#8894B8"), hx("#B79BFF"), hx("#FFB26B"))[int(r.integers(3))], 4)
    pieza(c, V((3, 400), (5, 400 - 62 * K), (8, 400 - 67.5 * K), (11, 400 - 62 * K), (13, 400)), BLA, 4)
    dx, dy = 90 * e, -70 * e; L = q * e; F_ = V((-L, y0 - L), (L, y0 - L), (L, y0 + L), (-L, y0 + L)) - (40, 0); B2 = F_ + (dx, dy)
    pieza(c, np.stack([F_[0], B2[0], B2[1], F_[1]]), hx("#F2FAFF"), 10); pieza(c, np.stack([F_[1], B2[1], B2[2], F_[2]]), hx("#B5D3EE"), 10); pieza(c, F_, hx("#DDEFFC"), 10)
    if u > 0: h = 2 * L * .80 * u; X = np.linspace(F_[3, 0] + 6, F_[2, 0] - 6, 40); Y = F_[3, 1] - h + 10 * np.sin(X * .03 + t * 8); pieza(c, np.vstack([np.stack([X, Y], 1), [(F_[2, 0] - 6, F_[2, 1] - 6), (F_[3, 0] + 6, F_[3, 1] - 6)]]), hx("#4DB8F5"), 0, centro=(-40, F_[3, 1] - h * .4))
    par_ojos(c, marco(-40, y0, 190), 190, 10, .40, -.05, .22, .6 * sen(t * 2), .7 if u else 0, 1.2 if u else 1, .55, cejas=False); boca_(c, marco(-40, y0, 190), 10, .36, .1 + .5 * u, .16)
    if d > .3: a = min(1, pop(d - .3)); flecha2(c, (-360, y0 + 368), (280, y0 + 368), a); flecha2(c, (-425, y0 + 320), (-425, y0 - 320), a)
    p = c([(8, 400 - 95)])[0]; cerrar(t); u <= 0 and letra("1 KM", 200, 540, 290, pop(d - .35), -.04, **CAL); u > 0 and (letra(f"{int(500 * u)}", 290, 540, 250, pop(t - TONS) * (1 + .12 * max(0, rebote(t - TONS - 1, 18, 5)) * (u >= 1)), -.04, **AGU), letra("TONELADAS DE AGUA", 105, 540, 420, pop(t - TONS - .1), -.04, **LETRA))
def p_kilos(t):
    d = t - T[4]; e = d - .22; c = Cam(0, 0, 1.); cuarto(c, t, "#8FD0C8", "#A2DCD4", "#5FA8D9"); h = 900 * max(0, 1 - d / .22) ** 1.5; ap = .55 * exp(e, 3.5) * abs(cos(e * 11)) if e > 0 else 0
    pieza(c, caja(-250, 225, 250, 330, 24), ROSA, 11); pieza(c, caja(-270, 200, 270, 240, 14), BLA, 10); pieza(c, circ(0, 300, 62, 30, pi, 2 * pi), BLA, 8); a = pi + pi * min(1, max(0, e) * 6) + .2 * sen(t * 50) * (e > 0); linea(c, V((0, 300), (52 * cos(a), 300 + 52 * sen(a))), 10, ROJO)
    nubota(c, 0, 60 - h + 60 * ap, 190, t, ab=1.2, boca=.1, triste=1, mx=.8 * sen(t * 6), my=.8, sx=1 + ap, sy=1 - ap)
    if e > 0: [linea(c, marco(0, 260, 1, g)(V((300 + 300 * e, 0), (380 + 420 * e, 0))), 14 * max(0, 1 - e * 1.6), TINTA) for g in (-.2, -.6, pi + .2, pi + .6)]; [pieza(c, curva(V((-250 + 500 * i, 250), (-280 + 560 * i, 200 - 300 * e + 500 * e * e), (-300 + 600 * i, 240 - 300 * e + 500 * e * e)), 4), GRIS, 8) for i in (0, 1) if e < 1]
    cerrar(t, sac=.016 * exp(e, 7)); letra("500.000 KG", 185, 540, 310, pop(e), -.04, **ROJA)
def p_cien(t):
    d = t - T[5]; c = Cam(0, 0, 1.); liso("#5B3FA8", "#FF9DC4", t=t, rayos=.8)
    for i, (a, b) in enumerate(_cien): e = pop(d - .004 * i - .02 * b); e > 0 and ele(c, (a - 4.5) * 104, -260 + b * 82 + 7 * sen(t * 7 + i), .27 * e, .10 * sen(t * 6 + i))
    cerrar(t); letra("×100", 300, 540, 290, pop(d - .25), -.05, **CAL)


def p_porque(t):
    d = t - T[6]; c = Cam(0, 0, 1. + .05 * ss(0, 1.1, d)); dia(t, c); s = 10 * sen(t * 31); elefante(c, 0, -345 + s * .4, 205, t, cuelga=1, my=1, ab=1.1, giro=.06 * sen(t * 5), boca=.3);
    paragua(c, 95, 160, 95, t, giro=.10 + .05 * sen(t * 19), mango=1.1); persona(c, -20, 200, 62, 5, t, my=-1, ab=1.3, boca=.6, pup=.35, largo=2.1); [gota(c, -20 + q * (70 + 50 * u), 170 + 100 * u * u, 10, giro=-q * .4) for q in (-1, 1) for u in [(t * 2 + q * .25) % 1]]; cerrar(t); letra("¿Y?", 300, 215, 1110, pop(d - .1), -.12, ancho=380, **ROJA)
def p_polvo(t):
    d = t - T[7]; e = t - POLVO; c = Cam(0, 0, 1.); liso("#2A1C72", "#8A5AD0", t=t, rayos=.4 if e < 0 else None)
    if e < 0: elefante(c, 0, -40 + 6 * sen(t * 40) * (d > .5), 185, 0, trompa=.6, ab=1.1, my=.3); s = ss(-.35, 0, e); s > 0 and pieza(c, circ(0, -40, 1, 8), BLA, 0)
    else:
        P, k = PIX["p"], PIX["r"]; g = (1 - math.exp(-e * 2.2)); an = np.arange(len(P)); X = P[:, 0] + k[:, 0] * 95 * g + P[:, 0] * .28 * g + 14 * np.sin(t * 2 + an); Y = P[:, 1] + k[:, 1] * 80 * g + P[:, 1] * .12 * g - 30 * g * np.abs(np.sin(an)) + 10 * np.cos(t * 2.3 + an); C_ = PIX["c"] * (1 - .45 * g) + np.array(hx("#8FE0FF")) * .45 * g; bolas(0, X + 540, Y + 960, 8.5 + 1.5 * np.sin(an), C_, t, cara=0.)
    cerrar(t, sac=.012 * exp(e, 7), fl=destello(e, .05)); e < 0 and letra("ESE ELEFANTE", 140, 540, 310, pop(d - .1), -.04, **LETRA); e > 0 and letra("¡PUF!", 290, 540, 300, pop(e) * sale(e, .85, 1.), -.05, **CAL)


_go = np.stack([azar.uniform(-900, 900, 340), azar.uniform(-1300, 1300, 340), azar.uniform(.4, 9, 340)], 1); _go = _go[np.argsort(-_go[:, 2])]
def p_gotitas(t):
    d = t - T[8]; c = Cam(0, 0, 1.); liso("#5FB8F0", "#E9F8FF", t=t); z = 1 + (_go[:, 2] - 2.6 * ss(0, 2.0, d) * .9) % 9; f = 3.2 / z; X, Y = 540 + _go[:, 0] * f, 960 + _go[:, 1] * f + 10 * np.sin(t * 2 + _go[:, 0]); o = np.argsort(-z); k = np.arange(len(z))
    bolas(0, X[o], Y[o], 62 * f[o], np.tile(np.array(hx("#7CD4FF")), (len(o), 1)), t, cara=1., boca=.25 + .2 * np.sin(t * 5 + k[o]), mx=.5 * np.sin(k[o]), my=.3, par=(np.sin(t * 2.3 + k[o] * 1.7) > .96) * 1.); cerrar(t); letra("MILLONES", 190, 540, 310, pop(d - .15), -.04, **AGU); d > .8 and letra("Y MILLONES", 160, 540, 470, pop(d - .8), -.04, **LETRA)
def p_pelo(t):
    """A escala: un pelo de 70 micrones de ancho y una gotita de 20."""
    d = t - PELO_; c = Cam(0, 0, 1.); liso("#FFB26B", "#FFE9C9", t=t); P = V((-160, -1100), (-140, -400), (-170, 200), (-150, 1200)); tubo(c, P, 350, hx("#8A4B2D"), 12); [linea(c, curva(V((-325, y), (-150, y + 60), (15, y))), 9, hx("#6A3620")) for y in range(-900, 1000, 170)]; linea(c, curva(P) - (110, 0), 24, hx("#B06A45")); gotita(c, 240, 90 + 8 * sen(t * 4), 50 * pop(d - .05), t, mx=-1, ab=1.2, boca=.5)
    cerrar(t); letra("TU PELO", 130, 390, 330, pop(d), -.06, ancho=620, **LETRA); letra("GOTITA", 96, 790, 850, pop(d - .15), .05, ancho=440, **AGU)
def p_lento(t):
    d = t - LENTO; c = Cam(0, 0, 1.); dia(t); [nubecita(c, -500 + 500 * i, 120 + 90 * (i % 2) - 14 * d, 80) for i in range(3)]; g = .10 * sen(t * 1.8); x, y = 60 * sen(t * .9), 40 + 22 * d; f = marco(x, y - 270, 190, g)
    [linea(c, np.stack([f(V((q, .02)))[0], (x + q * 60, y - 40)]), 7) for q in (-.95, -.35, .35, .95)]; pieza(c, f(np.vstack([circ(0, 0, 1, 30, pi, 2 * pi, ry=.8), np.stack([np.linspace(1, -1, 41), -.09 * np.abs(np.sin(np.linspace(1, -1, 41) * 1.5 * pi))], 1)])), AMA, 11, centro=uno(f, 0, -.35)); pieza(c, f(np.vstack([circ(0, 0, .36, 20, pi, 2 * pi, ry=2.2), [(.33, 0), (-.33, 0)]]) * (1, .36)), ROJO, 8, centro=uno(f, 0, -.3))
    gotita(c, x, y + 40, 118, t, ab=.45, my=.6, mx=-.3, boca=.5 + .45 * sen(t * 3), giro=g); r = marco(x - 20, y + 120, 1, g - .08); pieza(c, r(V((-100, -50), (0, -38), (100, -50), (100, 48), (0, 60), (-100, 48))), BLA, 9); linea(c, r(V((0, -38), (0, 60))), 6); [linea(c, r(V((a, q), (a + 60, q + 3))), 6, GRIS) for a in (-82, 20) for q in (-20, 0, 20)]
    cerrar(t); letra("1 CM POR SEGUNDO", 120, 540, 300, pop(d - .1), -.04, **LETRA); d > .5 and letra("Z z z", 130, 830, 700, pop(d - .5), .1, ancho=420, **AGU)


def soplon(c, x, y, r, t, k=0):
    """Aire tibio: bocanada naranja con cachetes inflados que empuja para arriba."""
    a = np.linspace(0, 2 * pi, 60, endpoint=False); f = marco(x, y, r, .06 * sen(t * 9 + k)); q = .90 + .10 * np.abs(np.sin(a * 3 + .3 * sen(t * 6 + k))); w = max(4, r * .06); [tubo(c, f(V((s * .7, 0), (s * 1.0, -.6), (s * .62, -1.25 - .10 * sen(t * 16 + k)))), r * .22, hx("#FF9A4C"), w) for s in (-1, 1)]; pieza(c, f(np.stack([q * np.cos(a), q * np.sin(a)], 1)), hx("#FF9A4C"), w); pieza(c, f(circ(-.35, -.45, .22, 16, ry=.13)), hx("#FFD0A0"), 0)
    par_ojos(c, f, r, w, .30, -.18, .20, 0, -1, .9, .5, .7); [pieza(c, f(circ(s * .55, .22, .24, 18, ry=.20)), hx("#FF5F5F"), 0) for s in (-1, 1)]; pieza(c, f(circ(0, .28, .10, 14)), OSC, w * .7)
def p_tibio(t):
    d = t - T[9]; e = t - SOST; c = Cam(0, 0, 1.); liso("#5FB8F0", "#FFE2A0", t=t); piso(c, 330, PASTO); [linea(c, np.stack([x + 18 * np.sin(np.linspace(0, 9, 24) - t * 9 + x), 330 - 700 * np.linspace(0, 1, 24)], 1), 16, hx("#FFB26B")) for x in (-470, -240, 0, 240, 470)]
    u = ss(0, .55, d); [soplon(c, x, 700 - 520 * u + 30 * (i % 2) + 14 * sen(t * 8 + i), 92, t, i) for i, x in enumerate((-370, -125, 125, 370))]; k = abs(sen(t * 7)); y = -330 + 330 * ss(0, .7, d) - (90 * k + 40 * ss(0, .4, e)) * (d > .7)
    [gotita(c, x, y + 26 * (i % 2) - 20 * abs(sen(t * 7 + i * .9)), 66, t, i, my=.5, boca=.75 if d > .6 else .2, ab=1.1, brazos=1 if d > .6 else .2) for i, x in enumerate((-430, -260, -90, 90, 260, 430))]; cerrar(t); letra("AIRE TIBIO" if e < 0 else "¡UPA!", 180 if e < 0 else 260, 540, 310, pop(d - .1 if e < 0 else e), -.04, **(CAL if e < 0 else LETRA))


def forzudo(c, x, y, r, t, ab=1., boca=.2, sx=1., sy=1.):
    """El aire de la nube: globo celeste, enorme y musculoso."""
    f = marco(x, y, r, 0, sx, sy); w = max(6, r * .045); A = hx("#BFE9FF")
    for s in (-1, 1): tubo(c, f(V((s * .8, .1), (s * 1.45, .05), (s * 1.30, -.75))), r * .34, A, w); pieza(c, f(circ(s * 1.18, -.12, .27, 22, ry=.22)), A, w); pieza(c, f(circ(s * 1.28, -.86, .20, 18)), A, w)
    pieza(c, f(circ(0, 0, 1, 60, ry=.95)), A, w); pieza(c, f(circ(-.45, -.5, .24, 18, ry=.14)), BLA, 0); par_ojos(c, f, r, w, .28, -.20, .18, 0, .2, ab, .5, .8); boca_(c, f, w, .22, boca, .2); linea(c, f(curva(V((-.42, .62), (0, .74), (.42, .62)))), w, hx("#7CC4E8"))
def p_mar_aire(t):
    d = t - T[10]; e = t - MILLON; c = Cam(0, 0, 1.); liso("#FFB347", "#FFE9A8", t=t, rayos=.5 if e < 0 else 1.3); piso(c, 330, hx("#C98350")); h = 1500 * max(0, -e / .22) if e < 0 else 0; k = min(1, max(0, e) / .10); an = -.24 + .48 * k
    pieza(c, V((-70, 330), (0, 190), (70, 330)), hx("#8894B8"), 11); f = marco(0, 185, 1, an); L = f(V((-430, 0), (430, 0))); linea(c, L, 48); linea(c, L, 28, MADERA); a, b = f(V((-320, -30), (225, -30)))
    v = max(0, e); ya = -1500 * v + 700 * v * v
    for i, (p, q) in enumerate(((-90, 0), (90, 0), (0, -120))): elefante(c, a[0] + p - 120 * v * (1 - i), a[1] - 105 + q * .9 + (ya if e > 0 else 0), 54, t + i, giro=(1 - i) * 3 * v, cuelga=e > 0, ab=1.35 if e > 0 else .9, boca=.8 if e > 0 else .1, lentes=e < -.3, my=0)
    if d > 1.15 and e < 0:             # lo que uno cree que pesa el aire: un globito
        u = ss(1.15, 2.1, d); gx, gy = b[0] + 60 * sen(d * 5) * (1 - u), b[1] - 62 - 620 * (1 - u); linea(c, curva(V((gx, gy + 50), (gx + 12 * sen(t * 6), gy + 85), (gx, gy + 118))), 6); pieza(c, circ(gx, gy, 50, 30, ry=58), ROSA, 9); pieza(c, circ(gx - 18, gy - 24, 11, 12), BLA, 0); par_ojos(c, marco(gx, gy, 50), 50, 4, .34, 0, .22, -.5 if e < -.5 else 0, 0 if e < -.5 else -1, 1.1 if e < -.5 else 1.4, .5, cejas=False); boca_(c, marco(gx, gy, 50), 4, .42, .1 if e < -.5 else .9, .2)
    if e > -.22: forzudo(c, b[0], b[1] - 165 - h, 165, t, sy=1 - .22 * exp(e, 6), sx=1 + .22 * exp(e, 6))
    e > 0 and polvo(c, 270, 330, e, 190, 9); cerrar(t, sac=.022 * exp(e, 6))
    if e < 0: letra("AGUA", 120, 250, 500, pop(d - .1), -.05, ancho=420, **AGU); letra("500 T", 170, 250, 630, pop(d - .2), -.05, ancho=460, **LETRA); letra("AIRE", 120, 830, 500, pop(d - .8), .05, ancho=420, **AGU); letra("¿?", 230, 830, 660, pop(d - .9) * (1 + .06 * sen(t * 12)), .05, ancho=420, **CAL)
    else: letra("1.000.000", 240, 540, 270, pop(e), -.04, **CAL); letra("DE TONELADAS", 130, 540, 430, pop(e - .15), -.04, **LETRA)


def p_flotan(t):
    d = t - T[11]; c = Cam(0, 0, 1.); liso("#2FA8E8", "#D9F6FF", t=t); pieza(c, circ(-330, -330, 90), AMA, 9); [nubecita(c, -600 + (i * 520 + t * 30) % 1500, -160 + 60 * (i % 2), 60) for i in range(3)]; X = np.linspace(-1300, 1300, 90)
    ola = lambda y, col, v, f: pieza(c, np.vstack([np.stack([X, y + 20 * np.sin(X * .011 + t * v + f)], 1), [(1300, 2400), (-1300, 2400)]]), col, 11, centro=(0, y + 1400)); [ele(c, -480 + 192 * i, 10 + 9 * sen(t * 3 + i), .34, .1 * sen(t * 2 + i)) for i in range(6)]; ola(50, hx("#9BE3FF"), 2.2, 0)
    [elefante(c, x, 75 + 14 * sen(t * 2.6 + i), r, t + i, salvavidas=True, lentes=i != 1, giro=.08 * sen(t * 2 + i), trompa=.5 * (i == 1), boca=.4, ab=.8) for i, (x, r) in enumerate(((-330, 92), (330, 92)))]; ola(190, hx("#7CD4FF"), 2.8, 1); elefante(c, 0, 165 + 16 * sen(t * 2.4), 140, t, salvavidas=True, lentes=True, giro=.07 * sen(t * 2.4), boca=.4, trompa=.7); ola(390, hx("#4DB8F5"), 3.4, 2); cerrar(t); letra("MAR DE AIRE", 165, 540, 300, pop(d - .2), -.04, **AGU)
def p_juntan(t):
    d = t - T[12]; e = t - ENGOR; c = Cam(0, 0, 1.); g = ss(0, 1.8, d); liso(mez(hx("#5FB8F0"), hx("#3A3F78"), g), mez(hx("#E9F8FF"), hx("#8A94C8"), g), t=t); n = 9; tot = 1.0
    for i in range(n):
        ti = .30 + .15 * i; u = ss(ti - .25, ti, d); a = i * 2.4; R0 = 430
        if u < 1: gotita(c, R0 * cos(a) * (1 - u), 60 + R0 * .8 * sen(a) * (1 - u), 58, t, i, mx=-cos(a), my=-sen(a), boca=.4, brazos=.6)
        else: tot += .33
    b = 1 + .6 * ss(0, .5, e); sq = .10 * sen(t * 18) * math.exp(-((d - .3) % .15) * 9) * (d < 1.8); r = 72 * tot ** .5 * 1.12 * b; gotita(c, 0, 60 + 14 * ss(0, .5, e), r, t, sx=1 + sq + .10 * ss(0, .4, e), sy=1 - sq - .05 * ss(0, .4, e), ab=1 if e < 0 else .75, boca=.3 if e < 0 else .1, my=0 if e < 0 else .8, triste=e > .2, cejas=e > .2); e > .15 and linea(c, circ(0, 60 + r * .45, r * .55, 20, .5, pi - .5), 9, hx("#3F9FD0"))
    cerrar(t); e < 0 and letra("¡PLOP!", 220, 540, 300, pop(d - .28) * (1 + .5 * abs(sq)), .05 * sen(t * 15), **LETRA); e > 0 and letra("¡GORDITA!", 200, 540, 290, pop(e), -.04, **CAL)


_ll = np.random.default_rng(11).random((90, 3))
def lluvia(c, t, n=60, col=AGUA, v=1.9, L=70):
    for i in range(n): u = (t * v * (.8 + .4 * _ll[i, 0]) + _ll[i, 1]) % 1; x = -560 + 1240 * _ll[i, 2] - 90 * u; y = -1050 + 1900 * u; linea(c, V((x, y), (x - 9, y + L)), 9, col)
def p_cae(t):
    d = t - T[13]; e = t - CAE + .08; c = Cam(0, 0, 1.); liso("#2A2F5E", "#7C86B8", t=t); piso(c, 330, mez(PASTO, TINTA, .3)); [nubota(c, x, -560 + 10 * sen(t * 4 + i), 200, t + i, gris=.8, enojo=1, ab=.8, my=.9, boca=.1, rubor=False, cara=i == 2) for i, x in enumerate((-420, 420, 0))]
    persona(c, 0, 200, 60, 5, t, my=-1, ab=1.35, pup=.35, boca=.2 + .75 * (e > 0), largo=2.0)
    if e > 0:
        for i in range(26): u = e * (1.25 + .5 * ((i * .37) % 1)) - .05 * (i % 13); x = -520 + (i * 283) % 1080; x += 260 * (1 if x > 0 else -1) * (abs(x) < 170); 0 < u and ele(c, x, min(-600 + 1100 * u, 270), .40 + .16 * (i % 3), 3.5 * u * (-1) ** i if -600 + 1100 * u < 270 else .3 * (-1) ** i)
    cerrar(t, sac=.012 * (e > .5) + .006 * (e > 0), fl=destello(e, .06)); e > 0 and letra("¡LA MANADA!", 180, 540, 300, pop(e), .04 * sen(t * 30), **ROJA)
def p_lluvia(t):
    d = t - T[14]; c = Cam(0, 0, 1.); liso("#4A5590", "#A9B8E0", t=t); nubota(c, 0, -345, 200, t, gris=.6, my=.8, boca=.3, ab=.9, rubor=True); piso(c, 330, mez(PASTO, TINTA, .2)); pieza(c, circ(0, 372, 420, 40, ry=36), hx("#5FC8FF"), 9); persona(c, -60, 90, 88, 5, t, ab=.55, my=.2, boca=0, largo=2.0); [gota(c, -60 + q, 0 + 170 * u, 12) for q in (-86, 92) for u in [(t * 1.8 + q) % 1]]; neo("J", 47.9 * 24 + d * 18, *c([(250, 375)])[0], 230); paragua(c, 262, 105, 120, t, col=AMA, mango=1.0); lluvia(c, t, 54); [linea(c, np.vstack([P, P[:1]]), 7 * (1 - u), BLA) for i in range(6) for u in [(t * 2 + i * .3) % 1] for P in [circ(-330 + (i * 173) % 660, 372, 12 + 60 * u, 24, ry=3 + 14 * u)]]; cerrar(t); letra("LLUVIA", 230, 540, 300, pop(d), -.04, **AGU)
def p_paraguas(t):
    d = t - T[15]; e = d - .85; c = Cam(0, 0, 1.)
    if e < .42: k = ss(0, .35, d); liso(*DIA, t=t, rayos=.6); piso(c, 330, PASTO); ap = .35 * exp(e, 5) * (e > 0); persona(c, -40, 90 + 30 * ap, 88, 5, t, mx=.3, my=-.9 * (e > -.2), ab=1. + .3 * (e > 0), boca=.4 if e < 0 else .8, largo=2.0); paragua(c, 0, -30 + 60 * ap, 260, t, abre=.10 + .9 * pop(d - .1), mango=.95, da_vuelta=0); y = -330 - 900 * max(0, -e / .3) if e < 0 else -330 + 55 * ap; e > -.3 and elefante(c, 0, y - 60, 105, t, sy=1 - ap, sx=1 + ap, my=.8, boca=.3, ab=1.1); cerrar(t, sac=.014 * exp(e, 7)); e < 0 and letra("PARAGUAS", 190, 540, 300, pop(d - .1) * sale(d, .5, .6), -.04, **LETRA); e > 0 and letra("¡TOC!", 230, 540, 290, pop(e), .05, **CAL)
    else: arriba(t - FIN, 0); cerrar(t, fl=destello(e - .42, .06))


def planos():
    prepara(); g = .05
    return [(0, p_gancho), (T[1] - g, p_nomires), (MIRA - g, p_mira), (T[2] - g, p_tierna), (T[3] - g, p_km), (T[4] - g, p_kilos), (T[5] - g, p_cien), (T[6] - g, p_porque), (T[7] - g, p_polvo), (T[8] - g, p_gotitas), (PELO_ - g, p_pelo), (LENTO - g, p_lento), (T[9] - g, p_tibio), (T[10] - g, p_mar_aire), (T[11] - g, p_flotan), (T[12] - g, p_juntan), (T[13] - g, p_cae), (T[14] - g, p_lluvia), (T[15] - g, p_paraguas)]


def efectos(p, r, R):
    pon = R.pon
    def trompeta(t, g=.2, f=330, d=.45): x = R.vocecita(f, d, r, 1.7); pon(p, R.np.tanh(3 * x), t, g)
    trompeta(.12, .16); pon(p, R.boing(150), .55, .35); pon(p, R.plop(500), .8, .3); [pon(p, R.boing(120 + 20 * i, .4), 1.2 + .3 * i, .14) for i in range(4)]; [pon(p, R.boing(100, .3), T[1] + .05 + .16 * i, .3) for i in range(2)]; pon(p, R.plop(600), en(1, 4.95) + .05, .35); pon(p, R.soplo(.5, 300, 5000, .7), MIRA - .1, .45)
    [pon(p, R.campana(f, .8), T[2] + .08 * i, .13) for i, f in enumerate((1047, 1319, 1568, 2093))]; pon(p, R.boing(260), T[3] + .05, .3); pon(p, R.desliza(300, 900, .3), T[3] + .3, .14); R.glu(p, TONS, 14, r, .2); pon(p, R.soplo(1.1, 300, 1500, .9), TONS, .3); R.golpe(p, T[4] + .22); pon(p, R.boing(90, .7), T[4] + .25, .5)
    [pon(p, R.plop(250 + 12 * i, .08), T[5] + .02 + .02 * i, .15, r.uniform(-.7, .7)) for i in range(34)]; trompeta(T[5] + .45, .18, 300); [pon(p, R.vocecita(700, .10, r, 1.1), T[6] + .1 + .13 * i, .10) for i in range(7)]; pon(p, R.boing(80, .8), T[6] + .1, .3)
    pon(p, R.desliza(200, 900, .6), POLVO - .62, .16); pon(p, R.soplo(.8, 5000, 500, .12), POLVO, .6); [pon(p, R.campana(r.uniform(1500, 4200), .4), POLVO + .05 * i, .05, r.uniform(-.8, .8)) for i in range(16)]; R.glu(p, T[8] + .1, 20, r, .11); pon(p, R.boing(230), PELO_ + .05, .3); pon(p, R.plop(800), PELO_ + .18, .3); pon(p, R.vocecita(420, .8, r, .6), LENTO + .2, .16)
    pon(p, R.soplo(1.6, 200, 1400, .5), T[9], .4); [pon(p, R.boing(200 + 40 * i, .35), T[9] + .7 + .45 * i, .28) for i in range(3)]; [pon(p, R.vocecita(r.uniform(700, 1000), .2, r, 1.4), SOST + .06 * i, .13, r.uniform(-.7, .7)) for i in range(5)]; pon(p, R.plop(400), T[10] + .1, .3); pon(p, R.plop(300), T[10] + .85, .3); pon(p, R.desliza(1100, 600, .9), T[10] + 1.2, .08); pon(p, R.plop(900, .1), T[10] + 2.1, .3); R.cae(p, 1500, .35, MILLON - .33, .16); R.golpe(p, MILLON, 1.2); trompeta(MILLON + .1, .24, 420, .6)
    pon(p, R.soplo(1.7, 300, 900, .5), T[11], .3); trompeta(T[11] + .5, .12, 280, .4); [pon(p, R.plop(620 - 38 * i, .14), T[12] + .30 + .15 * i, .35) for i in range(9)]; pon(p, R.boing(75, .9), ENGOR, .5); pon(p, R.S.trueno(1.8, .8, 3), T[13] - .05, .5); [R.golpe(p, CAE + .5 + .16 * i, .5) for i in range(5)]; trompeta(CAE + .05, .2, 360, .7); trompeta(CAE + .3, .15, 280, .6)
    x = R.S.fil(R.S.ruido(1.1), 1200, "high") * .16; pon(p, x, T[14] - .05, .5); R.glu(p, T[14], 8, r, .12); pon(p, R.soplo(.25, 300, 3000, .5), T[15] + .1, .4); R.cae(p, 1400, .3, T[15] + .55, .14); R.golpe(p, T[15] + .85, .7); trompeta(T[15] + .95, .15, 340, .3)


if __name__ == "__main__": motor.correr(__file__, "nube", FIN, VEL, VOZ, planos, efectos, calla=[(POLVO, T[8]), (T[13], T[14])])
