"""Personajes del corto 17: médicos de 1847, gérmenes, manos gigantes, cama con mamá y esqueleto."""
from piezas import *
SACO = {0: hx("#3E6FB5"), 1: hx("#4A3B6B"), 2: hx("#2F5E5A"), 3: hx("#7A3550")}
MUGRE, GER = hx("#8FBF3F"), [hx("#9BD94F"), hx("#FF8AC2"), hx("#FFB347"), hx("#8FD9FF")]


def germen(c, x, y, r, t, k=0, gesto="risa", mx=0., my=0., giro=0., sx=1., sy=1., brazos=None):
    """gesto: risa, susto o pícaro."""
    col = GER[k % 4]; a = np.linspace(0, 2 * pi, 64, endpoint=False); n = 7 + k % 3; q = .86 + .16 * np.cos(a * n + t * 5 + k) ** 3; f = marco(x, y, r, giro + .08 * sen(t * 7 + k), sx, sy); w = max(2, r * .07)
    if brazos is not None: [tubo(c, f(V((s * .7, .1), (s * 1.15, .1 - .4 * brazos), (s * 1.3 + .1 * sen(t * 19 + s), .1 - 1.0 * brazos))), r * .16, col, w * .8) for s in (-1, 1)]
    pieza(c, f(np.stack([q * np.cos(a) * 1.12, q * np.sin(a) * 1.12], 1)), col, w, centro=(x, y)); pieza(c, f(circ(-.38, -.52, .20, 14, ry=.12)), mez(col, BLA, .6), 0); [pieza(c, f(circ(u, v, .10, 10)), mez(col, TINTA, .25), 0) for u, v in ((.62, .30), (-.62, .22), (.12, .74))]
    par_ojos(c, f, r, w, .30, -.14, .25, mx, my, 1.15 if gesto == "susto" else .95, .48, .8 if gesto == "picaro" else 0, giro, triste=gesto == "susto", cejas=r > 24); boca_(c, f, w, .30, {"risa": .6 + .3 * sen(t * 15 + k), "susto": .95, "picaro": .02}[gesto], .24)


def mano(c, x, y, s, piel, giro=0., lado=1, abre=1., mugre=0., manga=None, guante=False, largo=2.6):
    """Mano abierta de frente, dedos hacia arriba. s: medio ancho de la palma."""
    f = marco(x, y, s, giro, lado); w = max(4, s * .06); col = BLA if guante else piel
    if manga is not None: pieza(c, f(caja(-.86, 1.15, .86, 1.15 + largo, .1)), manga, w); pieza(c, f(caja(-.80, 1.0, .80, 1.35, .08)), BLA, w)
    D = [((-.74, -.55), -.42, 1.25), ((-.27, -.80), -.13, 1.55), ((.23, -.82), .13, 1.50), ((.70, -.60), .40, 1.15), ((.85, .30), 1.02, 1.05)]
    P = [(V(p, np.array(p) + rot(V((0, -L * (.35 + .65 * abre))), a * abre)[0]), .42 if i < 4 else .46) for i, (p, a, L) in enumerate(D)]
    pieza(c, f(caja(-.95, -.90, .92, 1.1, .42)), col, w)
    for q, an in P: linea(c, f(q), an * s + 2 * w); linea(c, f(np.vstack([q[:1] * .7, q])), an * s, col)
    pieza(c, f(caja(-.86, -.62, .84, .95, .36)), col, 0)
    if not guante: [linea(c, f(curva(V(*L_))), w * .8, mez(piel, hx("#B0446A"), .45)) for L_ in (((-.60, .05), (-.05, -.10), (.45, -.35)), ((-.55, .45), (0, .22), (.62, .18)))]
    else: [linea(c, f(V((u, .1), (u, .75))), w * .8, GRIS) for u in (-.3, 0, .3)]
    if mugre: [pieza(c, f(circ(u, v, q * mugre, 14, ry=q * .75 * mugre)), mez(MUGRE, TINTA, .12 * (i % 3)), 0) for i, (u, v, q) in enumerate(((-.45, .1, .26), (.35, .55, .24), (.15, -.35, .2), (-1.0, -1.2, .14), (.36, -1.75, .14), (-.41, -1.6, .13), (1.3, -.02, .15), (-.35, .75, .17), (.95, -1.2, .13)))]
    return [uno(f, *p) for p in ((-.1, .15), (-1.15, -1.5), (.42, -2.05), (1.12, -1.45), (-.45, -2.1), (1.55, -.15))]


def medico(c, x, y, r, t, tipo=1, mx=0., my=0., ab=1., boca=0., enojo=0., triste=0., manos=None, giro=0., sx=1., sy=1., camina=0., sucias=0., galera=0., mono=0., delantal=False, humo=0., pup=.5, nz=1.):
    """tipo 0: Semmelweis; 1 a 3: los otros. (x, y): centro de la cabeza; pies en y + 2,85 r. galera: altura extra del sombrero (salta). mono: el monóculo que se cae."""
    f = marco(x, y, r, giro, sx, sy); w = max(2.5, r * .055); pl = [hx("#FFD2AE"), hx("#FFC59A"), hx("#EDB487"), hx("#FFDDBE")][tipo]; pe = [hx("#5B3A24"), hx("#D9D3E6"), hx("#2B1B2E"), hx("#C9612E")][tipo]; ro = SACO[tipo]; ph = t * camina; g = lambda a, b: uno(f, a, b)
    for s in (-1, 1): d = .34 * sen(ph + (s > 0) * pi) * (camina > 0); u = .22 * max(0, cos(ph + (s > 0) * pi)) * (camina > 0); tubo(c, f(V((s * .25, 1.8), (s * .28 + d * .5, 2.2), (s * .30 + d, 2.62 - u))), r * .34, hx("#4B4A6E"), w); pieza(c, f(caja(s * .32 + d - .26, 2.55 - u, s * .32 + d + .32, 2.85 - u, .12)), TINTA, w)
    pieza(c, f(curva(V((-.45, .70), (-.72, 1.05), (-.78, 2.30), (0, 2.18), (.78, 2.30), (.72, 1.05), (.45, .70), (-.45, .70)), 7)), ro, w, centro=g(0, 1.4)); pieza(c, f(V((-.34, .72), (.34, .72), (0, 1.55))), BLA, w * .8)
    if delantal: pieza(c, f(caja(-.52, 1.15, .52, 2.35, .12)), hx("#F2EAD0"), w)
    pieza(c, f(V((0, .92), (-.30, .76), (-.30, 1.10))), ROJO if tipo == 0 else TINTA, w * .8); pieza(c, f(V((0, .92), (.30, .76), (.30, 1.10))), ROJO if tipo == 0 else TINTA, w * .8)
    if tipo != 1: [pieza(c, f(circ(s * .80, -.12, .24, 18, ry=.40)), pe, w) for s in (-1, 1)]
    for s in (-1, 1): pieza(c, f(circ(s * .82, .06, .17, 18)), pl, w)
    if tipo == 2: pieza(c, f(curva(V((-.80, -.05), (-.90, .55), (-.55, 1.15), (0, 1.38), (.55, 1.15), (.90, .55), (.80, -.05), (0, .3), (-.80, -.05)), 7)), pe, w, centro=g(0, .6))
    cara = np.array(circ(0, 0, .82, 44, ry=.92)); pieza(c, f(cara), mez(pl, hx("#FF4F4F"), .40 * min(1, humo)), w)
    if tipo == 2: pieza(c, f(curva(V((-.76, .18), (-.70, .62), (0, 1.12), (.70, .62), (.76, .18), (.35, .34), (0, .36), (-.35, .34), (-.76, .18)), 6)), pe, w * .8, centro=g(0, .65))
    [pieza(c, f(circ(s * .55, .28, .14, 16, ry=.10)), hx("#FF7F86"), 0) for s in (-1, 1)]
    par_ojos(c, f, r, w, .30, -.10, .22, mx, my, ab, pup, enojo, giro, triste=triste); pieza(c, f(circ(0, .18, .16 * nz, 18, ry=.18 * nz)), mez(pl, hx("#FF7F7F"), .45), w * .8)
    if tipo == 2: pieza(c, f(circ(0, .62, .20 + .04 * boca, 20, ry=.05 + .20 * boca)), OSC, w * .7)
    else: boca_(c, f, w, .60, boca, .20, triste)
    if tipo == 0: pieza(c, f(curva(V((0, .30), (.24, .30), (.46, .46), (.40, .62), (.18, .50), (0, .46), (-.18, .50), (-.40, .62), (-.46, .46), (-.24, .30), (0, .30)), 6)), pe, w * .8, centro=g(0, .40)); linea(c, f(curva(V((-.30, -.86), (0, -1.02), (.34, -.84)))), w * 2.2, pe)
    if tipo == 1: pieza(c, f(curva(V((0, .32), (.30, .28), (.66, .44), (.78, .20), (.66, .66), (.25, .60), (0, .48), (-.25, .60), (-.66, .66), (-.78, .20), (-.66, .44), (-.30, .28), (0, .32)), 6)), pe, w * .8, centro=g(0, .44)); mx_, my_ = .30 + .5 * mono, -.10 + 1.6 * mono; P = f(circ(mx_, my_, .28, 26)); linea(c, np.vstack([P, P[:1]]), w * 2.2); linea(c, np.vstack([P, P[:1]]), w * 1.1, ORO); linea(c, f(curva(V((mx_ + .24, my_ + .12), (.75, .6), (.55, 1.2)))), w * .7, ORO)
    if tipo == 3:
        for s in (-1, 1): P = f(circ(s * .30, -.10, .28, 26)); linea(c, np.vstack([P, P[:1]]), w * .9)
    if tipo: h = marco(*g(0, -.72 - galera), r, giro + .5 * galera); pieza(c, h(curva(V((-.60, 0), (-.56, -.6), (-.66, -1.05), (0, -1.12), (.66, -1.05), (.56, -.6), (.60, 0), (0, .06), (-.60, 0)), 6)), hx("#3A3560"), w, centro=uno(h, 0, -.5)); pieza(c, h(V((-.60, -.24), (.60, -.24), (.61, .0), (-.61, .0))), ROJO if tipo == 1 else ORO if tipo == 2 else TUR, w * .7); pieza(c, h(circ(0, .02, .98, 30, ry=.17)), hx("#3A3560"), w)
    if humo:
        for s in (-1, 1):
            for i in range(3): u = (t * 2.2 + i / 3) % 1; pieza(c, f(circ(s * (.95 + 1.1 * u), -.05 - .35 * u, .10 + .22 * u, 14)), BLA, w * .8 * (1 - u))
    for s, m in zip((-1, 1), manos or ()):
        if m is None: continue
        a, b = np.array(g(s * .60, 1.05)), np.array(m, float); d = b - a; k = V((-d[1], d[0]))[0] * .22; k = k if k[0] * s + .6 * k[1] > 0 else -k; tubo(c, np.stack([a, (a + b) / 2 + k, b]), r * .30, ro, w); pieza(c, circ(*b, r * .23, 18), mez(pl, MUGRE, .75 * sucias), w)
        if sucias: vaho(c, b[0], b[1] - r * .25, r * .7, t + s, 2, r * .22, MUGRE, max(4, r * .06))


def cama(c, x, y, s, t, tipo=0, fiebre=0., bebe=True, mx=0., my=0., ab=1., boca=.1, triste=0., susto=0.):
    """Cama de frente con mamá y bebé. (x, y): centro de la cabeza de la mamá; s: su radio."""
    w = max(4, s * .055); f = marco(x, y, s); pieza(c, f(caja(-1.75, -1.55, 1.75, 2.9, .35)), hx("#A9683C"), w); pieza(c, f(caja(-1.35, -1.05, 1.35, 1.2, .4)), BLA, w)
    persona(c, x, y, s, tipo, t, boca=boca, mx=mx, my=my, ab=ab, largo=2.4); [pieza(c, f(circ(q * .5, .33, .26, 16, ry=.18)), ROJO, 0) for q in (-1, 1)] if fiebre else 0
    pieza(c, f(curva(V((-1.9, 1.5), (-.9, 1.22), (0, 1.4), (.9, 1.22), (1.9, 1.5), (1.95, 4.0), (0, 4.1), (-1.95, 4.0), (-1.9, 1.5)), 7)), hx("#8FC7F0"), w, centro=uno(f, 0, 2.7)); [linea(c, f(V((q, 1.75), (q, 3.9))), w * 1.6, BLA) for q in (-1.3, -.65, 0, .65, 1.3)]
    if fiebre: a = f(V((.16, .62), (.95, .30))); linea(c, a, s * .20 + 2 * w); linea(c, a, s * .20, BLA); linea(c, np.stack([a[0], a[0] + (a[1] - a[0]) * (.3 + .65 * fiebre)]), s * .09, ROJO); pieza(c, circ(*a[0], s * .13, 14), ROJO, w * .7)
    if bebe: b = marco(x + s * 1.02, y + s * 1.55, s * .56, .2 + .05 * sen(t * 4)); pieza(c, b(circ(0, .9, .85, 26, ry=1.15)), BLA, w); pieza(c, b(circ(0, 0, .72, 26)), TIPO[tipo][0], w); par_ojos(c, b, s * .5, w * .8, .28, 0, .18, mx, my, 1, .6, cejas=False); boca_(c, b, w * .8, .36, .1 + .8 * susto, .16); linea(c, b(curva(V((0, -.7), (.12, -1.0), (.3, -.9)))), w)


def esqueleto(c, x, y, r, t, saluda=0.):
    f = marco(x, y, r, .05 * sen(t * 5)); w = max(3, r * .055); H = BLA
    linea(c, f(V((0, .7), (0, 2.1))), r * .22 + 2 * w); linea(c, f(V((0, .7), (0, 2.1))), r * .22, H)
    for i in range(3): L = f(curva(V((-.55 + .06 * i, 1.12 + .28 * i), (0, 1.0 + .28 * i), (.55 - .06 * i, 1.12 + .28 * i)))); linea(c, L, r * .15 + 2 * w); linea(c, L, r * .15, H)
    pieza(c, f(curva(V((-.5, 2.0), (0, 2.15), (.5, 2.0), (.3, 2.45), (0, 2.35), (-.3, 2.45), (-.5, 2.0)), 6)), H, w)
    for s in (-1, 1):
        A = f(V((s * .15, 2.3), (s * .28, 2.75), (s * .3, 3.2))); linea(c, A, r * .16 + 2 * w); linea(c, A, r * .16, H); a = saluda * (s > 0); L = f(V((s * .55, 1.05), (s * 1.0, 1.45 - .5 * a), (s * 1.05 + .22 * a * sen(t * 13), 2.0 - 2.2 * a))); linea(c, L, r * .16 + 2 * w); linea(c, L, r * .16, H); pieza(c, circ(*L[2], r * .19, 14), H, w)
    pieza(c, f(curva(V((-.78, -.15), (-.55, -.85), (0, -1.0), (.55, -.85), (.78, -.15), (.48, .30), (.42, .68), (-.42, .68), (-.48, .30), (-.78, -.15)), 6)), H, w, centro=uno(f, 0, 0))
    for s in (-1, 1): pieza(c, f(circ(s * .32, -.12, .24, 20, ry=.27)), TINTA, 0); pieza(c, f(circ(s * .32 + .06, -.14, .07, 10)), BLA, 0)
    pieza(c, f(V((0, .12), (-.09, .30), (.09, .30))), TINTA, 0); [linea(c, f(V((q, .42), (q, .64))), w * .8) for q in (-.2, 0, .2)]; linea(c, f(V((-.36, .52), (.36, .52))), w * .8)


def puerta(c, x, y, w_, h, col, abre=0., marco_=hx("#7A4A2E")):
    """Puerta con el piso en y. abre: 0 a 1."""
    pieza(c, caja(x - w_ / 2 - 24, y - h - 24, x + w_ / 2 + 24, y), marco_, 10); pieza(c, caja(x - w_ / 2, y - h, x + w_ / 2, y), hx("#2A1C44"), 8); a = w_ * (1 - .8 * abre)
    pieza(c, V((x - w_ / 2, y - h), (x - w_ / 2 + a, y - h + 30 * abre), (x - w_ / 2 + a, y - 20 * abre), (x - w_ / 2, y)), col, 8); abre < .6 and pieza(c, circ(x - w_ / 2 + a - 28, y - h * .46, 12, 12), ORO, 5)
def sala(c, t, pared="#8FD0C8", raya="#A2DCD4"): cuarto(c, t, pared, raya, "#A9683C")
def jabon(c, x, y, r, giro=0.): f = marco(x, y, r, giro); w = max(4, r * .07); pieza(c, f(caja(-1, -.6, 1, .6, .4)), hx("#FFB3D9"), w); pieza(c, f(caja(-.68, -.34, .68, .34, .25)), hx("#FFD0E8"), w * .6); [pieza(c, f(circ(u, v, q, 14)), BLA, w * .7) for u, v, q in ((-.9, -.62, .24), (-.52, -.85, .3), (.85, -.55, .22), (.95, .5, .2))]
def balde(c, x, y, s, t, agua=1.):
    """(x, y): centro del borde de arriba."""
    f = marco(x, y, s); w = max(6, s * .06); linea(c, f(curva(V((-1, 0), (-.7, -.85), (0, -1.1), (.7, -.85), (1, 0)))), w * 2.2); linea(c, f(curva(V((-1, 0), (-.7, -.85), (0, -1.1), (.7, -.85), (1, 0)))), w, GRIS)
    pieza(c, f(circ(0, 0, 1.02, 40, ry=.26)), hx("#6C7391"), w); pieza(c, f(circ(0, .03, .88, 36, ry=.19)), AGUA, w * .6); pieza(c, f(np.vstack([circ(0, 0, 1.02, 24, pi, 0, ry=.26), [(.80, 1.65), (-.80, 1.65)]])), hx("#A9B2D6"), w, centro=uno(f, 0, .9)); linea(c, f(V((-.93, .72), (.93, .72))), w * .8, METAL_)
METAL_ = hx("#6C7391")
