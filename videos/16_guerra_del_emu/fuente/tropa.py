"""Personajes de cuerpo entero para los cortos 16 y 17: emú, soldado, ametralladora, camión y trigo."""
from piezas import *
PLU, PLU2, PLU3, CUE, PICO, PATA = map(hx, ("#8A5A3C", "#6A4030", "#B98258", "#6FA9D6", "#F0A23C", "#8C8296"))
KAKI, KAKI2, CUERO, METAL, METAL2 = map(hx, ("#B9A25E", "#8F7A42", "#6B4028", "#6C7391", "#454B69"))
TRIGO, TRIGO2, TIERRA = map(hx, ("#FFD24A", "#E3A02C", "#D9703C"))


def emu(c, x, y, r, t, lado=1, corre=0., mx=.3, my=0., ab=1., boca=0., enojo=0., triste=0., giro=0., sx=1., sy=1., gorro=None, lentes=False, largavista=False, medalla=False, agacha=0., trigo=False, fase=0., cejas=True, casi=0., cuello=0.):
    """(x, y): el piso entre las patas. Mide unas 4,6 r. corre: ritmo de la carrera. agacha: 0 a 1, baja la cabeza a comer."""
    f = marco(x, y, r, giro, sx * lado, sy); w = max(2.5, r * .055); ph = t * corre + fase; bo = abs(sen(ph)) * .16 * (corre > 0); B0 = V((0, -bo))
    for s in (1, 0):
        p = ph + s * pi; pie = V((.95 * sen(p), -.55 * max(0, cos(p))))[0] if corre else V((-.32 + .62 * s, 0))[0]; cad = V((-.18 + .36 * s, -1.35 - bo))[0]; ro = (cad + pie) / 2 + (-.30 if corre else -.10, -.05)
        P = f(np.stack([cad, ro, pie])); linea(c, P, r * .17 + 2 * w); linea(c, P, r * .17, PATA)
        for d in (.42, .30, -.16): Q = f(np.stack([pie, pie + (d, .10 if d != .30 else -.02)])); linea(c, Q, r * .12 + 1.6 * w); linea(c, Q, r * .12, PATA)
    # cuello y cabeza
    H0, H1 = V((1.02 + casi, -4.05 - bo * .5 - cuello)), V((2.0, -.62)); k = agacha; hd = (H0 * (1 - k) + H1 * k)[0]; bz = V((.78, -2.20 - bo))[0]; me = (bz + hd) / 2 + V((.22 + .55 * k, .12 - .75 * k * (1 - k) * 2))[0]
    N = f(curva(np.stack([bz - (.25, -.2), bz + (.05, -.35), me, hd]), 10)); an = np.linspace(.62, .34, len(N)) * r; linea(c, N, an + 2 * w); linea(c, N, an, CUE)
    # cuerpo de plumas
    a = np.linspace(0, 2 * pi, 76, endpoint=False); z = 1 + .055 * np.where(np.arange(76) % 2, 1, -1) + .02 * np.sin(a * 5 + t * (6 if corre else 2)); C_ = np.stack([-.10 + 1.18 * z * np.cos(a), -1.95 - bo + .86 * z * np.sin(a)], 1); C_[:, 0] -= .32 * np.exp(-((a - pi) / .55) ** 2); C_[:, 1] += .18 * np.exp(-((a - pi) / .55) ** 2)
    pieza(c, f(C_), PLU, w, centro=uno(f, 0, -1.95 - bo)); pieza(c, f(circ(.05, -2.35 - bo, .72, 24, ry=.28)), mez(PLU, PLU3, .6), 0)
    if r > 45:
        for i in range(7): u, v = -.85 + .27 * i, -1.85 + .22 * (i % 2) - bo; linea(c, f(curva(V((u + .16, v - .20), (u, v), (u - .20, v + .10)), 5)), w * .8, PLU2)
    al = .12 * sen(t * 13) * (corre > 0); pieza(c, f(curva(V((.35, -2.25 - bo), (-.10, -2.35 - bo), (-.75, -1.75 - bo - al), (-.10, -1.62 - bo), (.35, -2.25 - bo)), 6)), PLU2, w * .8, centro=uno(f, -.1, -1.95 - bo))
    if medalla: linea(c, f(V((.62, -2.85), (.92, -2.28), (1.14, -2.80))), r * .11, ROJO); pieza(c, f(circ(.92, -2.05, .27, 22)), ORO, w); pieza(c, f(estrella((.92, -2.05), .17, 5, 1, -pi / 2)), BLA, 0)
    g = lambda P: f(np.asarray(P, float) * .80 + hd); q = r * .80
    for i in range(7): v = -.75 + .25 * i; linea(c, g(curva(V((v * .7, -.55), (v * 1.05, -1.05 - .12 * sen(i * 2.4)), (v * 1.35 + .08 * sen(t * 7 + i), -1.30 - .16 * (i % 2))), 5)), np.linspace(w * 2.6, w, 11))
    pieza(c, g(curva(V((-.85, .05), (-.72, -.62), (0, -.92), (.72, -.62), (.85, .05), (.55, .62), (0, .78), (-.55, .62), (-.85, .05)), 6)), mez(CUE, TINTA, .12), w, centro=uno(g, 0, 0)); pieza(c, g(circ(-.30, -.55, .24, 14, ry=.10)), mez(CUE, BLA, .3), 0)
    par_ojos(c, g, q, w, .36, -.12, .35, mx * lado, my, ab, .52, enojo * lado, giro, cejas=False)
    if cejas:
        for s in (-1, 1): ceja(c, *uno(g, s * .40, -.62 + .10 * enojo - .10 * (ab > 1.1)), .24 * q, giro + lado * s * (-.42 * enojo + .42 * triste), w * 1.7)
    # pico
    if boca > .05: pieza(c, g(curva(V((-.32, .30), (0, .38), (.32, .30), (.18, .55 + .45 * boca), (0, .66 + .55 * boca), (-.18, .55 + .45 * boca), (-.32, .30)), 5)), OSC, w * .8); pieza(c, g(circ(0, .55 + .34 * boca, .14, 12, ry=.10 * boca + .02)), hx("#FF6F86"), 0)
    pieza(c, g(curva(V((-.40, .22), (0, .02), (.40, .22), (.24, .48), (0, .80 - .25 * (boca > .05)), (-.24, .48), (-.40, .22)), 6)), PICO, w, centro=uno(g, 0, .35)); [pieza(c, g(circ(s * .12, .27, .045, 8)), TINTA, 0) for s in (-1, 1)]
    if trigo:
        for i in (-1, 1): Q = g(curva(V((0, .50), (i * .50, .55), (i * 1.0, .30 + .1 * sen(t * 9 + i))), 6)); linea(c, Q, w * 1.6); linea(c, Q, w * .8, TRIGO2); espiga(c, *Q[-1], q * .45, giro + i * 1.1)
    if lentes: linea(c, g(V((-.85, -.20), (.85, -.20))), w * 1.6); [(pieza(c, g(V((s * .04, -.36), (s * .78, -.36), (s * .70, .10), (s * .42, .22), (s * .12, .08))), TINTA, w), pieza(c, g(V((s * .42 - .18, -.27), (s * .42 - .02, -.27), (s * .42 - .14, .04), (s * .42 - .24, 0))), hx("#7C6BD8"), 0)) for s in (-1, 1)]
    if largavista: [(pieza(c, g(caja(s * .40 - .30, -.42, s * .40 + .30, .14, .12)), METAL, w), pieza(c, g(circ(s * .40, -.14, .36, 28)), hx("#A9B2D6"), w * .8), pieza(c, g(circ(s * .40, -.14, .22, 20)), hx("#9BE8FF"), w * .5), pieza(c, g(circ(s * .40 - .07, -.21, .05, 8)), BLA, 0)) for s in (-1, 1)]
    if gorro == "mayor": gorro_soldado(c, *uno(g, 0, -.62), q * 1.05, giro)
    if gorro == "casco": pieza(c, g(np.vstack([circ(0, -.42, .98, 26, pi, 2 * pi, ry=.86)])), hx("#6E8B4A"), w, centro=uno(g, 0, -.7)); pieza(c, g(caja(-1.12, -.52, 1.12, -.32, .08)), hx("#587038"), w)


def gorro_soldado(c, x, y, r, giro=0.):
    f = marco(x, y, r, giro); w = max(2.5, r * .06); pieza(c, f(curva(V((-.58, .02), (-.56, -.62), (-.28, -.80), (0, -.66), (.28, -.80), (.56, -.62), (.58, .02), (-.58, .02)), 6)), KAKI2, w, centro=uno(f, 0, -.3)); pieza(c, f(caja(-.59, -.24, .59, .0)), CUERO, w * .6)
    pieza(c, f(curva(V((-1.15, .10), (-.6, .0), (0, .02), (.62, .0), (.98, -.62), (1.10, -.50), (.74, .20), (0, .26), (-.7, .24), (-1.15, .10)), 6)), KAKI2, w, centro=uno(f, 0, .12)); pieza(c, f(circ(.84, -.30, .13, 12)), ORO, w * .5)


def soldado(c, x, y, r, t, mx=0., my=0., ab=1., boca=0., enojo=0., triste=0., bigote=False, manos=None, giro=0., sx=1., sy=1., camina=0., piel=0, gorro=True, nz=1., pup=.5):
    """(x, y): centro de la cabeza; los pies quedan en y + 2,85 r. manos: dos puntos del dibujo."""
    f = marco(x, y, r, giro, sx, sy); w = max(2.5, r * .055); pl = [hx("#FFD2AE"), hx("#E9A878"), hx("#FFC59A")][piel]; ph = t * camina
    for s in (-1, 1): d = .34 * sen(ph + (s > 0) * pi) * (camina > 0); u = .22 * max(0, cos(ph + (s > 0) * pi)) * (camina > 0); tubo(c, f(V((s * .27, 1.8), (s * .30 + d * .5, 2.2), (s * .32 + d, 2.62 - u))), r * .36, KAKI2, w); pieza(c, f(caja(s * .32 + d - .24, 2.50 - u, s * .32 + d + .32, 2.85 - u, .12)), CUERO, w)
    pieza(c, f(curva(V((-.45, .70), (-.70, 1.05), (-.66, 2.05), (0, 2.14), (.66, 2.05), (.70, 1.05), (.45, .70), (-.45, .70)), 7)), KAKI, w, centro=uno(f, 0, 1.4)); linea(c, f(V((0, .8), (0, 2.05))), w * .8); linea(c, f(V((-.67, 1.72), (.67, 1.72))), r * .17 + w); linea(c, f(V((-.66, 1.72), (.66, 1.72))), r * .13, CUERO); pieza(c, f(caja(-.13, 1.60, .13, 1.84)), ORO, w * .7); [pieza(c, f(caja(s * .36 - .17, 1.05, s * .36 + .17, 1.35, .04)), KAKI2, w * .7) for s in (-1, 1)]
    for s in (-1, 1): pieza(c, f(circ(s * .80, .06, .18, 18)), pl, w)
    pieza(c, f(circ(0, 0, .82, 44, ry=.90)), pl, w); [pieza(c, f(circ(s * .54, .34, .15, 16, ry=.10)), hx("#FF7F86"), 0) for s in (-1, 1)]
    par_ojos(c, f, r, w, .30, -.08, .22, mx, my, ab, pup, enojo, giro, triste=triste); pieza(c, f(circ(0, .20, .15 * nz, 18, ry=.17 * nz)), mez(pl, hx("#FF7F7F"), .45), w * .8)
    boca_(c, f, w, .58 if bigote else .52, boca, .22, triste)
    if bigote: pieza(c, f(curva(V((0, .32), (.30, .28), (.62, .42), (.72, .22), (.60, .58), (.25, .56), (0, .46), (-.25, .56), (-.60, .58), (-.72, .22), (-.62, .42), (-.30, .28), (0, .32)), 6)), hx("#D9682F"), w * .8, centro=uno(f, 0, .42))
    gorro and gorro_soldado(c, *uno(f, 0, -.52), r, giro)
    for s, m in zip((-1, 1), manos or ()):
        if m is None: continue
        a, b = np.array(uno(f, s * .58, 1.05)), np.array(m, float); d = b - a; k = V((-d[1], d[0]))[0] * .22; k = k if k[0] * s + .6 * k[1] > 0 else -k; tubo(c, np.stack([a, (a + b) / 2 + k, b]), r * .30, KAKI, w); pieza(c, circ(*b, r * .21, 18), pl, w)


def ametralladora(c, x, y, s, t, giro=0., lado=1, tira=False, pata=True, dobla=0., humo=False):
    """Pivote en (x, y); caño de 2 s hacia adelante. Tambor chato arriba, como la Lewis."""
    w = max(4, s * .055); f = marco(x, y, s, giro, lado); fu = tira and int(t * 22) % 2 == 0; ox = -.10 * fu; h = lambda P: f(np.asarray(P, float) + (ox, 0))
    if pata: p = marco(x, y, s, 0, lado); [(linea(c, p(V((0, .1), (q, 1.15))), s * .13 + 2 * w), linea(c, p(V((0, .1), (q, 1.15))), s * .13, METAL2)) for q in (-.65, .10, .75)]
    pieza(c, h(curva(V((-.7, -.08), (-1.15, -.05), (-1.45, .05), (-1.45, .45), (-1.05, .30), (-.7, .20), (-.7, -.08)), 6)), MADERA, w, centro=uno(h, -1.1, .15))
    if dobla: u = np.linspace(0, 1, 16); P = np.stack([.5 + 1.45 * u - .55 * dobla * u ** 3, -.02 - 1.0 * dobla * u ** 2.2], 1); linea(c, h(P), s * .30 + 2 * w); linea(c, h(P), s * .30, METAL)
    else: pieza(c, h(caja(.4, -.17, 1.75, .15, .10)), METAL, w); [linea(c, h(V((q, -.10), (q, .08))), w * .7) for q in np.arange(.65, 1.65, .2)]; pieza(c, h(caja(1.72, -.12, 2.0, .10, .04)), METAL2, w)
    pieza(c, h(caja(-.75, -.20, .55, .26, .08)), METAL2, w); linea(c, h(curva(V((-.45, .28), (-.35, .52), (-.12, .28)), 5)), w); pieza(c, h(caja(-.55, .26, -.40, .60, .05)), MADERA, w * .8)
    pieza(c, h(circ(.02, -.33, .52, 30, ry=.17)), METAL, w); pieza(c, h(circ(.02, -.38, .30, 20, ry=.07)), METAL2, w * .6)
    if fu: q = uno(h, 2.35, -.02); fogonazo(c, *q, s * .55, t, t * 9)
    if humo: [pieza(c, circ(*(np.array(uno(h, 1.9, -.6 * dobla - .2)) + (18 * sen(t * 4 + i * 2), -s * 1.3 * u)), s * (.12 + .22 * u), 16), mez(GRIS, BLA, .4), w * .6) for i in range(4) for u in [(t * .8 + i / 4) % 1]]


def bala(c, x, y, s, giro=0.): f = marco(x, y, s, giro); w = max(2, s * .10); pieza(c, f(caja(-1, -.32, .35, .32, .05)), ORO, w); pieza(c, f(curva(V((.35, -.32), (.80, -.24), (1.15, 0), (.80, .24), (.35, .32), (.35, -.32)), 5)), hx("#D9783A"), w)


def espiga(c, x, y, h, giro=0.):
    """Cabeza de trigo que crece hacia arriba desde (x, y)."""
    f = marco(x, y, h, giro); w = max(1.2, h * .045)
    for i in range(4):
        for s in (-1, 1): pieza(c, f(rot(circ(0, -.14, .10, 12, ry=.20), s * .55) + (s * .04, -.18 * i)), TRIGO, w)
    pieza(c, f(circ(0, -.95, .10, 12, ry=.20)), TRIGO, w)
def planta(c, x, y, h, giro=0.): p = rot(V((0, 0), (0, -h * .72)), giro) + (x, y); linea(c, p, h * .045 + 3); linea(c, p, h * .045, TRIGO2); espiga(c, *p[1], h * .30, giro)


def camion(c, x, y, s, t, giro=0., anda=1., cara=True, ab=1., mx=.5, triste=0.):
    """Camioncito de los años treinta mirando a la derecha. (x, y): piso al centro."""
    f = marco(x, y, s, giro); w = max(4, s * .035); az = hx("#5E8C6A"); az2 = hx("#3F6650")
    pieza(c, f(caja(-1.65, -.62, .25, -.42)), CUERO, w); pieza(c, f(caja(-1.70, -1.05, .10, -.60, .04)), hx("#A9683C"), w); [linea(c, f(V((q, -1.03), (q, -.62))), w * .6) for q in (-1.3, -.85, -.4)]
    pieza(c, f(curva(V((.15, -.45), (.12, -1.55), (.22, -1.75), (.75, -1.72), (.88, -1.10), (1.45, -1.02), (1.62, -.85), (1.62, -.45), (.15, -.45)), 5)), az, w, centro=uno(f, .8, -.8)); pieza(c, f(V((.32, -1.12), (.32, -1.55), (.66, -1.55), (.74, -1.12))), hx("#BFEFFF"), w * .8); pieza(c, f(caja(1.55, -.95, 1.74, -.48, .04)), GRIS, w * .8); pieza(c, f(circ(1.55, -1.0, .13, 16)), AMA, w * .8)
    for q in (-1.15, 1.05): pieza(c, f(circ(q, -.30, .46, 26, pi, 2 * pi)), az2, w, centro=uno(f, q, -.45)); pieza(c, f(circ(q, -.32, .32, 26)), TINTA, w); pieza(c, f(circ(q, -.32, .17, 18)), GRIS, w * .6); a = t * 14 * anda; linea(c, f(V((q - .15 * cos(a), -.32 - .15 * sen(a)), (q + .15 * cos(a), -.32 + .15 * sen(a)))), w * .7)


def oute(c, t, y=330, rayos=None, cielo=("#36BFD9", "#FFE2A0"), corre=0., sol=True):
    """Campo australiano: cielo, sol, sierras y tierra colorada."""
    liso(*cielo, t=t, rayos=rayos, ce=(330, -330)); sol and pieza(c, circ(330, -330, 88), AMA, 9); X = np.arange(-1700, 1701, 340); u = (t * corre * .25) % 680
    for q in range(-3, 4): P = V((-300, 0), (-230, -110), (-120, -135), (90, -125), (190, -90), (270, 0)) * (1.1, 1.0) + (q * 680 - u, y + 4); pieza(c, P, mez(TIERRA, hx("#8A4A9A"), .45), 8)
    piso(c, y, TIERRA)
    for i in range(16): p = ((i * 433 - t * corre) % 2400) - 1200; q = y + 50 + (i * 97) % 480; pieza(c, circ(p, q, 26 + 9 * (i % 3), 12, ry=7), mez(TIERRA, TINTA, .28), 0)
