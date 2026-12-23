"""El cerebro con manos del video 04, listo para reutilizar."""
from piezas import *
SESO, SESO2, SESO3, GUA = hx("#FF9DB8"), hx("#FFC4D3"), hx("#E0638F"), hx("#FFFDF4")


def mano(c, x, y, r, giro=0., s=1, abre=1., col=GUA, dedos=4):
    """Guante de dibujito; giro 0: dedos hacia arriba. s: de qué lado va el pulgar. dedos=1: señala."""
    f = lambda P: rot(np.asarray(P, float) * r, giro) + (x, y); w = max(5, r * .09); L = []
    for i in range(4):
        a = (i - 1.5) * .30 * abre; h = (.95, 1.12, 1.10, .90)[i] if (dedos == 4 or i == 1) else .42; L.append((f(V(((i - 1.5) * .24, -.25), ((i - 1.5) * .24 + h * sen(a), -.25 - h * cos(a)))), .27 * r))
    L.append((f(V((s * .30, .15), (s * (.62 + .25 * abre), -.28))), .27 * r)); q = circ(0, .02, .54, 26, ry=.50)
    for P, g in L: linea(c, P, g + 2 * w)
    pieza(c, f(q), col, 2 * w)
    for P, g in L: linea(c, P, g, col)
    pieza(c, f(q * .96), col, 0)
    for i in (-1, 0, 1): linea(c, f(V((i * .17, .06), (i * .17, .26))), w * .6, hx("#B9B3D9"))


def cerebro(c, x, y, r, t, boca=.3, mx=0., my=0., ab=1., enojo=0., manos=None, visor=True, sx=1., sy=1., giro=0., patas=True, codo=.5, risa=0.):
    """El editor. boca: -1 silba, 0 a 1 abierta. manos: [(x, y, tamaño, giro, dedos)] izquierda y derecha."""
    f = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y); w = max(5, r * .05); g = lambda px, py: tuple(f(V((px, py)))[0])
    if patas:
        for s in (-1, 1): tubo(c, f(V((s * .35, .75), (s * .42, 1.05), (s * .40, 1.30))), r * .15, SESO, w); pieza(c, f(circ(s * .52, 1.36, .27, 20, ry=.14)), hx("#5B6BE0"), w)
    a = np.linspace(0, 2 * pi, 132, endpoint=False); q = 1 + .085 * np.abs(np.sin(a * 6.5 + .25)); P = np.stack([1.12 * q * np.cos(a), .90 * q * np.sin(a)], 1); pieza(c, f(P), SESO3, w, centro=(x, y)); pieza(c, f(P * .93 + (-.02, -.035)), SESO, 0, centro=(x, y)); 
    for s in (-1, 1):                      # pliegues
        for C in (((.10, -.80), (.38, -.66), (.30, -.46), (.56, -.40)), ((.55, -.72), (.74, -.52), (.92, -.40)), ((1.02, -.18), (.78, -.14), (.84, .10), (1.04, .14)), ((.86, .42), (.66, .52), (.62, .70)), ((.30, .84), (.34, .66), (.12, .64))): linea(c, f(curva(V(*[(s * p, v) for p, v in C]), 7)), w * 1.1, SESO3)
    linea(c, f(curva(V((0, -.90), (.04, -.70), (-.03, -.52), (.02, -.40)), 7)), w * 1.3, SESO3); pieza(c, f(circ(-.62, -.62, .13, 16, ry=.07)), SESO2, 0)
    for s in (-1, 1):
        pieza(c, f(circ(s * .60, .24, .15, 18, ry=.09)), hx("#FF5F8A"), 0); ry = .27 * max(.08, ab); pieza(c, f(circ(s * .29, -.06, .24, 28, ry=ry)), BLA, w * .85)
        if ab > .25: q = (s * .29 + mx * .11, -.06 + my * .12 * ab); pieza(c, f(circ(*q, .115, 18)), TINTA, 0); pieza(c, f(circ(q[0] - .035, q[1] - .045, .04, 10)), BLA, 0)
        if not visor or enojo or ab > 1.15: ceja(c, *g(s * .31, -.41 - .10 * (ab > 1.15)), .19 * r, giro + s * (-.40 * enojo if enojo else .25), w * 1.6)
    if visor: pieza(c, f(np.vstack([circ(0, -.36, .74, 26, pi, 2 * pi, ry=.20), circ(0, -.36, .74, 26, 0, pi, ry=.05)])), hx("#2FB88A"), w, centro=g(0, -.40)); linea(c, f(V((-.55, -.46), (.2, -.51))), w * .8, hx("#9BF0CC"))
    if boca < 0: pieza(c, f(circ(.05, .36, .085, 16, ry=.10 + .02 * sen(t * 20))), OSC, w * .9)
    elif risa: pieza(c, f(np.vstack([circ(0, .24, .34, 20, 0, pi, ry=.34 * risa)])), OSC, w * .9, centro=g(0, .3)); linea(c, f(V((-.29, .28), (.29, .28))), w * 1.6, BLA)
    elif boca < .06: linea(c, f(curva(V((-.18, .34), (0, .37), (.18, .31)), 6)), w)
    else: pieza(c, f(circ(0, .36, .13 + .13 * boca, 24, ry=.03 + .22 * boca)), OSC, w * .9); boca > .4 and pieza(c, f(circ(0, .36 + .13 * boca, .14 * boca, 16, ry=.07 * boca)), hx("#FF6F86"), 0)
    for s, m in zip((-1, 1), manos or ()):
        if m is None: continue
        p0 = f(V((s * 1.04, .12)))[0]; p2 = np.array(m[:2]); n = V((s * codo * r * .7, codo * r * .25))[0]; tubo(c, V(p0, (p0 + p2) / 2 + n, p2), r * .13, SESO, w); mano(c, *p2, m[2], m[3] if len(m) > 3 else 0., -s, dedos=m[4] if len(m) > 4 else 4)
