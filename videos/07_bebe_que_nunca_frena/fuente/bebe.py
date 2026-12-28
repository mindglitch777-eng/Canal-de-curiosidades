"""Corto 07, "El bebé que nunca frena": duplica su peso cada cinco meses hasta pesar como la Tierra. Uso: ver motor.py."""
import sys, motor
if sys.argv[1:2] and sys.argv[1] in ("prueba", "tramo"): from piezas import *
VEL = 1.22
VOZ, T, F, FIN = motor.encadena("bebe", VEL, .13, {2: .05, 5: .25, 7: .2, 10: .3, 12: .25, 14: .2, 16: .45}, cola=.12)
CRAC = T[4] + 1.35                       # la espalda
PAF, PISA, SPLASH, FRENA = T[5] + 1.15, T[9] + .12, T[10] + .35, T[16] + 1.45


def planos():
    PIEL, PELO, PA = hx("#FFC9A3"), hx("#8A4B2D"), hx("#FFFDF7")

    def bebe(c, x, y, r, t, boca=.3, mx=0., my=0., ab=1., alto=0., enojo=0., giro=0., sx=1., sy=1., llora=0., babero=False, vela=0.):
        """Sentado; (x, y) es donde apoya la cola. alto: 0 brazos abajo, 1 pidiendo upa."""
        f = marco(x, y, r, giro, sx, sy); w = max(3.5, r * .05); g = lambda a, b: uno(f, a, b); m = .10 * sen(t * 11)
        pieza(c, f(curva(V((-.62, -1.05), (-.86, -.45), (-.72, .02), (0, .12), (.72, .02), (.86, -.45), (.62, -1.05), (0, -1.25), (-.62, -1.05)), 7)), PIEL, w, centro=g(0, -.5)); linea(c, f(circ(0, -.62, .06, 8, .3, 2.8)), w * .7)
        pieza(c, f(curva(V((-.86, -.42), (0, -.28), (.86, -.42), (.80, .06), (.35, .20), (0, .14), (-.35, .20), (-.80, .06), (-.86, -.42)), 7)), PA, w, centro=g(0, -.1))
        for s in (-1, 1):
            pieza(c, f(caja(s * .62 - .13, -.36, s * .62 + .13, -.20, .05)), TUR, w * .7); q = .06 * sen(t * 8 + s)
            pieza(c, f(rot(circ(0, 0, .42, 24, ry=.25), s * .35) + (s * .78, .06 + q)), PIEL, w); pieza(c, f(circ(s * 1.12, -.04 + q, .22, 20, ry=.27)), PIEL, w); [pieza(c, f(circ(s * 1.12 + .10 * (i - 1), -.30 + q + .03 * abs(i - 1), .065, 10)), PIEL, w * .6) for i in range(3)]
        for s in (-1, 1):
            h = (s * (1.2 + .16 * alto), -.45 - 2.1 * alto + m * alto * s); tubo(c, f(V((s * .58, -.95), (s * (1.02 + .30 * alto), -.72 - .45 * alto), h)), r * .28, PIEL, w); pieza(c, f(circ(*h, .20, 18)), PIEL, w)
        for s in (-1, 1): pieza(c, f(circ(s * 1.0, -1.72, .19, 18)), PIEL, w)
        a = np.linspace(0, 2 * pi, 56, endpoint=False); pieza(c, f(np.stack([1.02 * np.cos(a), -1.82 + .88 * np.sin(a)], 1)), PIEL, w)
        linea(c, f(curva(V((0, -2.66), (.10, -3.02), (.38, -2.98), (.34, -2.76), (.16, -2.82)))), w * 3.2); linea(c, f(curva(V((0, -2.66), (.10, -3.02), (.38, -2.98), (.34, -2.76), (.16, -2.82)))), w * 1.5, PELO)
        for s in (-1, 1): pieza(c, f(circ(s * .66, -1.52, .19, 18, ry=.13)), hx("#FF8FA0"), 0)
        h = marco(*g(0, -1.78), r, giro, sx, sy); par_ojos(c, h, r, w, .36, -.10, .24, mx, my, ab, .62, enojo, giro, triste=llora)
        pieza(c, h(circ(0, .13, .09, 12, ry=.07)), hx("#FF9F8A"), w * .6); boca_(c, h, w, .36, boca, .24, llora)
        if boca > .3: pieza(c, h(caja(-.07, .36 - .20 * boca, .07, .36 - .20 * boca + .12, .02)), BLA, w * .5)
        if babero: pieza(c, f(circ(0, -.92, .46, 26, -.2, pi + .2, ry=.44)), ROJO, w)
        if llora: [gota(c, *g(s * (.52 + .5 * u), -1.7 + 1.1 * u * u), r * .10, w=w * .7) for s in (-1, 1) for u in ((t * 1.7) % 1, (t * 1.7 + .5) % 1)]
        if vela: q = g(0, -2.7); pieza(c, V((-.07, 0), (.07, 0), (.07, -.42), (-.07, -.42)) * r * vela + q, TUR, w * .8); gota(c, q[0], q[1] - r * .52 * vela, r * .10 * vela * (1 + .2 * sen(t * 30)), AMA, w=w * .7)

    def balanza(c, x, y, s, n, t):
        """Balanza de baño; n: posición de la aguja (vueltas)."""
        pieza(c, caja(-1.25, -.02, 1.25, .62, .14) * s + (x, y), ROSA, 11); pieza(c, caja(-1.32, -.12, 1.32, .10, .08) * s + (x, y), BLA, 10); q = (x, y + .37 * s); pieza(c, circ(*q, .30 * s, 30, pi, 2 * pi), BLA, 8); a = pi + pi * (n % 1 if n < 1 else .5 + .5 * sen(n * 20)); linea(c, V(q, (q[0] + .25 * s * cos(a), q[1] + .25 * s * sen(a))), 9, ROJO)

    def elefante(c, x, y, r, t, giro=0., boca=.1, ab=1., mx=0., my=0., trompa=0., sx=1., sy=1.):
        f = marco(x, y, r, giro, sx, sy); w = max(5, r * .05); G, G2 = hx("#9AA6D8"), hx("#7C88C2"); pieza(c, f(curva(V((-1.0, -.6), (-1.25, .5), (-1.0, 1.5), (1.0, 1.5), (1.25, .5), (1.0, -.6), (0, -1.1), (-1.0, -.6)), 7)), G2, w)
        for s in (-1, 1): pieza(c, f(caja(s * .62 - .32, 1.1, s * .62 + .32, 2.0, .12)), G, w); [pieza(c, f(circ(s * .62 + .2 * i, 1.93, .08, 10, pi, 2 * pi)), BLA, w * .5) for i in (-1, 0, 1)]
        e = .10 * sen(t * 9)
        for s in (-1, 1): pieza(c, f(curva(V((s * .55, -1.0), (s * (1.35 + e), -1.35), (s * (1.75 + e), -.5), (s * 1.35, .30), (s * .6, 0), (s * .55, -1.0)), 7)), G, w); pieza(c, f(curva(V((s * .75, -.85), (s * (1.25 + e), -1.05), (s * (1.45 + e), -.5), (s * 1.15, .05), (s * .75, -.85)), 6)), hx("#FFB3C4"), 0)
        pieza(c, f(circ(0, -.55, .85, 44, ry=.82)), G, w); h = marco(*uno(f, 0, -.6), r, giro, sx, sy); par_ojos(c, h, r, w, .40, -.16, .21, mx, my, ab, .5, 0, giro)
        for s in (-1, 1): pieza(c, f(curva(V((s * .30, .0), (s * .42, .42), (s * .62, .46), (s * .50, .0), (s * .30, .0)), 5)), BLA, w * .8)
        P = f(curva(V((0, -.36), (0, .10), (.12 * sen(t * 4), .60), (.45 + .45 * trompa, .95 - .75 * trompa), (.75 + .60 * trompa, .70 - 1.35 * trompa)), 8)); linea(c, P, np.linspace(r * .36, r * .24, len(P)) + 2 * w); linea(c, P, np.linspace(r * .36, r * .24, len(P)), G)

    def ballena(c, x, y, r, t, giro=0., mx=0., boca=.2, ab=1.):
        f = marco(x, y, r, giro); w = max(5, r * .05); C_ = hx("#4F8FE8"); a = .12 * sen(t * 7)
        pieza(c, f(curva(V((1.35, -.05), (1.75, -.55 + a), (2.25, -.80 + a), (2.0, -.35 + a), (2.35, .05 + a), (1.85, .0 + a), (1.35, .25), (1.35, -.05)), 6)), C_, w); pieza(c, f(curva(V((-1.6, .1), (-1.45, -.6), (-.6, -.95), (.5, -.75), (1.5, -.05), (1.3, .35), (.4, .70), (-.9, .72), (-1.6, .1)), 9)), C_, w, centro=uno(f, 0, 0)); pieza(c, f(curva(V((-1.5, .25), (-.6, .38), (.4, .36), (1.05, .33), (.35, .64), (-.9, .66), (-1.5, .25)), 7)), BLA, w * .7)
        [linea(c, f(curva(V((-1.2 + .3 * i, .36 + .03 * i), (-1.0 + .3 * i, .52), (-.85 + .3 * i, .62)))), w * .5) for i in range(4)]; ojazo(c, V(uno(f, -.85, -.18))[0], r * .19, mx, 0, ab, .55, w * .8); boca > .3 and pieza(c, f(circ(-1.25, .16, .14, 14)), OSC, w * .6)
        k = (t * 2.2) % 1; [gota(c, *uno(f, -.35 + s * .55 * k, -1.0 - .9 * sen(k * pi)), r * .11, w=5, giro=s * k * 2) for s in (-1, 1)]

    def luna(c, x, y, r, t, mx=0., my=0., boca=.2, ab=1., giro=0., enojo=0.):
        f = marco(x, y, r, giro); w = max(6, r * .035); pieza(c, circ(x, y, r, 70), hx("#EDE6D2"), w); [pieza(c, f(circ(a, b, q, 18, ry=q * .8)), hx("#CFC5AC"), w * .5) for a, b, q in ((-.55, -.55, .19), (.62, -.45, .14), (.45, .62, .22), (-.62, .45, .12), (.05, -.78, .10))]; par_ojos(c, f, r, w, .30, -.10, .19, mx, my, ab, .5, enojo, giro); boca_(c, f, w, .28, boca, .18)

    def tierra(c, x, y, r, t, mx=0., my=0., boca=.2, ab=1., giro=0., enojo=0., triste=0.):
        f = marco(x, y, r, giro); w = max(6, r * .035); pieza(c, circ(x, y, r, 70), hx("#3FA9F0"), w)
        for a, b, q, s in ((-.50, -.52, .34, 1), (-.28, .52, .30, 2), (.55, -.45, .28, 3), (.62, .38, .25, 4)): z = np.linspace(0, 2 * pi, 30, endpoint=False); P = np.stack([a + q * (1 + .22 * np.sin(3 * z + s)) * np.cos(z), b + q * .85 * (1 + .2 * np.cos(2 * z + s)) * np.sin(z)], 1); k = np.hypot(P[:, 0], P[:, 1]); P = P / np.maximum(1, k / .965)[:, None]; pieza(c, f(P), hx("#56C98A"), w * .6)
        par_ojos(c, f, r, w, .30, -.12, .20, mx, my, ab, .5, enojo, giro, triste=triste); boca_(c, f, w, .30, boca, .20, triste)

    kilos = lambda s, d, x=540, y=365, px=200, g=-.04, a=1.: letra(s, px, x, y, pop(d) * (1 + .02 * sen(d * 21)), g, a, **CAL)
    edad = lambda s, d, a=1.: letra(s, 82, 540, 215, pop(d), .0, a, **LETRA)

    # ---------------------------------------------------------------- planos
    def gancho(t):
        """t negativo: el instante anterior al comienzo, para cerrar el bucle."""
        CAE = .34; d = t - CAE; cr = ss(T[1] + .55, T[1] + 1.0, t); k2 = t - T[2]; loc = max(0, k2 - .25); r = 150 * (1 + .20 * cr) * 2 ** (min(1.35, loc * 1.75)); q = rebote(d, 15, 4) * (d > 0) + .5 * rebote(t - T[1] - 1.0, 15, 4) * (t > T[1] + 1.0)
        z = 1.06 + .05 * max(0, t) * (k2 < 0); c = Cam(8 * sen(t * 40) * (loc > 0), -20, z, .015 * sen(t * 2) + .02 * sen(t * 37) * (loc > 0)); cuarto(c, t, "#8E7BE8", "#9C8AF0", "#E0905A"); [pieza(c, estrella((-420 + 210 * i, -380 + 70 * (i % 2) + 14 * sen(t * 4 + i)), 40, 5, 2, t + i, .48), AMA, 7) for i in range(5)]
        y = 215 - 1250 * max(0, -d) ** 1.2 * (d < 0) + 26 * max(0, q); balanza(c, 0, 215 + 26 * max(0, q), 215, .035 if t < T[1] + .55 else .06 + loc, t); bebe(c, 0, y - 18, r, t, boca=.8 if d < 0 else (.35 if k2 < 0 else .9), mx=.3 * sen(t * 3), my=-.3 if d < 0 else .1, ab=1.15 if k2 < 0 else 1.3, alto=1. if d < 0 else .35 * (sen(t * 7) > 0) if k2 < 0 else 1., sx=1 + .16 * q, sy=1 - .20 * q)
        if .0 < d < .3: polvo(c, 0, 230, d, 130)
        cerrar(t, sac=.018 * exp(d) + .006 * (loc > 0) + .012 * exp(t - T[1] - 1.), vel=.5 * (loc > .1)); kilos("3,5 KG", d, a=sale(t, T[1] + .8, T[1] + .9)); kilos("7 KG", t - T[1] - .95, y=385, px=240, a=sale(t, T[2] + .2, T[2] + .28)); edad("RECIÉN NACIDO", t - .5, sale(t, T[1] + .4, T[1] + .5)); edad("5 MESES", t - T[1] - .4, sale(t, T[2] + .2, T[2] + .28))
        if loc > 0: n = int(7 * 2 ** (loc * 5)); letra(f"{n:,}".replace(",", ".") + " KG", 170, 540, 330, 1 + .06 * sen(t * 50), .03 * sen(t * 37), **CAL)

    def espalda(t):
        d = t - T[3]; e = t - CRAC; u = t - T[4]; c = Cam(0, 0, 1.03 + .03 * d, .015 * sen(t * 2)); cuarto(c, t); pieza(c, caja(-470, -330, -230, -90, 12), CIELO, 12); linea(c, V((-350, -330), (-350, -90)), 10)
        if e < 0:
            l = ss(.15, 1.2, u); tr = 9 * sen(t * 55) * l; persona(c, 185 + tr * .4, 20 - 20 * l, 112, 1, t, largo=2.3, boca=-1 if l > .1 else .5, mx=-.6, my=.4 - 1. * l, ab=1. + .3 * l, giro=-.05 * l, enojo=l); yb = 335 - 95 * l; bebe(c, -150 + 70 * l + tr, yb, 150, t, boca=.5 + .3 * sen(t * 8), mx=.7, my=-.3, alto=ss(0, .3, u), babero=True)
            if l > .05: brazo(c, V((95 + tr, 215), (0, 300), (-60 + 70 * l + tr, yb + 20)), 44, TIPO[1][0], TIPO[1][2])
            for i in range(3): l > .3 and gota(c, 175 + 150 * cos(i * 1.2 - .3), -90 - 50 * ((t * 2 + i * .3) % 1), 13)
        else:                               # quedó doblado como una L
            persona(c, 350, 235 + 6 * sen(t * 30), 108, 1, t, largo=2.3, boca=.9, mx=-.9, ab=1.35, pup=.3, giro=1.35, verde=.0); bebe(c, -150, 325 + 26 * rebote(e, 15, 4), 168, t, boca=.75, mx=.8, my=-.2, alto=.9, babero=True, sy=1 - .12 * rebote(e, 15, 4)); [pieza(c, estrella((330 + 170 * cos(t * 5 + i * 1.57), 60 + 50 * sen(t * 5 + i * 1.57)), 34, 5, 2, t * 3, .46), AMA, 6) for i in range(4)]
        cerrar(t, sac=.024 * exp(e) + .004 * (e < 0) * (u > .4), fl=destello(d, .04) if e < 0 else destello(e, .05)); edad("1 AÑO Y 3 MESES", d - .1); kilos("28 KG", t - T[3] - .9, a=sale(e, -.06, 0)); letra("¡CRAC!", 260, 540, 380, pop(e), -.08 + .03 * sen(t * 40), **CAL)

    def ring(t):
        d = t - T[5]; e = t - PAF; g = t - T[6]; c = Cam(0, 0, 1.0 + .03 * d + .28 * ss(0, .25, g), .02 * sen(t * 3)); c.c = V((-130 * ss(0, .25, g), 60 * ss(0, .25, g)))[0]; liso("#2A1B5E", "#C2308F", AMA, t, 1.1, (-100, 0)); gente(*[np.array(v, float) for v in zip(*[(60 + 96 * i, 760 + 50 * (i % 2) - 24 * abs(sen(t * 9 + i)), 52) for i in range(11)])], (np.arange(11) * .618) % 1, t, boca=.8, brazos=1.); piso(c, 330, hx("#4F8FE8"))
        for i, y in enumerate((-40, 60, 160)): linea(c, V((-700, y), (700, y)), 24); linea(c, V((-700, y), (700, y)), 12, (ROJO, BLA, ROJO)[i])
        q = max(0, e); lx, ly = 285 + 1500 * q, 0 - 900 * q + 500 * q * q; persona(c, lx, ly - 20, 118, 2, t, largo=2.3, boca=.9 if e > -.2 else -1, mx=-.8, ab=1.3 if e > -.2 else .7, enojo=1. * (e < -.2), giro=q * 9 + .05 * sen(t * 20) * (e < 0)); av = ss(-.18, 0, e) * sale(e, .1, .3)
        bebe(c, -160 + 190 * av, 330, 165 * (1 + .05 * d), t, boca=.35 if e < 0 else .85, mx=.8 if g < 0 else 0, enojo=.9 * (e < 0), ab=.9, alto=ss(.1, .3, e), giro=.16 * av, sx=1 + .1 * av)
        if -.02 < e < .2: fogonazo(c, 210, 40, 190 * pop(e + .05), t, e * 4)
        cerrar(t, sac=.026 * exp(e), vel=.5 * exp(e, 5), fl=destello(d, .04) if e < 0 else destello(e, .04)); edad("2 AÑOS", d - .05, sale(g, -.05, 0)); kilos("97 KG", d - .35, a=sale(e, -.05, 0)); letra("¡PUM!", 235, 600, 400, pop(e), .08, sale(g, -.05, 0), **CAL); letra("CON PAÑAL", 170, 540, 330, pop(g), -.04, **LETRA)

    def subibaja(t):
        d = t - T[7]; e = d - .95; c = Cam(0, 0, 1.0 + .03 * d); patio(c, t); an = -.24 * (1 - ss(-.05, .1, e)) + .05 * rebote(e, 12, 3) * (e > 0); pieza(c, V((-70, 340), (0, 215), (70, 340)), ROJO, 11); L = rot(V((-430, 0), (430, 0)), an) + (0, 210); linea(c, L, 50); linea(c, L, 28, ORO)
        y0, y1 = L[0][1], L[1][1]; elefante(c, -330, y0 - 218, 112, t, giro=an * .3, boca=.4, ab=1.3 if e > -.2 else 1., mx=.8, my=.2 - .8 * (e < 0), trompa=.8 * (e > 0)); bebe(c, 320, y1 - 14 - 900 * max(0, -e) * (e < 0), 150, t, boca=.8, mx=-.7, alto=.8, sy=1 - .14 * rebote(e, 14, 4) * (e > 0))
        cerrar(t, sac=.014 * exp(e), fl=destello(d, .04)); edad("4 AÑOS Y MEDIO", d - .05); kilos("6.200 KG", e)

    def jardin(t):
        d = t - T[8]; e = t - PISA; c = Cam(0, 0, 1.02 + .05 * d); patio(c, t, cielo=("#FFB86B", "#FFE9B0"), rayos=.4); h = 1 - .86 * ss(0, .07, e); f = lambda P: np.asarray(P, float) * (1 + .25 * (1 - h), h) + (0, 335)
        if e > .02: polvo(c, 0, 330, e, 260, 9)
        pieza(c, f(caja(-300, -330, 300, 0)), hx("#FF8FA0"), 12); pieza(c, f(V((-360, -320), (0, -520), (360, -320))), hx("#7D5BE0"), 12); pieza(c, f(caja(-70, -190, 70, 0, 20)), MADERA, 10); [pieza(c, f(caja(s * 185 - 60, -230, s * 185 + 60, -110, 10)), CIELO, 10) for s in (-1, 1)]; col = [ROJO, AMA, TUR, NAR, VIO]
        if e > 0: [pieza(c, rot(V((-150, 40), (150, 40), (0, -60)), s * (.5 + e)) + (s * (270 + 190 * (1 - math.exp(-e * 5))), 260 - 500 * e + 900 * e * e if e < .5 else 300), hx("#7D5BE0"), 11) for s in (-1, 1)]
        rot_ = cartelito(c, "JARDÍN", 0, 335 - 275 * h, 330 * (h > .5) + 1, 84, 62, giro=0 if e < 0 else .2, esc=1. if h > .5 else 0.)
        for i in range(5): X = -480 + 58 * i if i < 3 else 380 + 60 * (i - 3); q = c([(X - 260 * max(0, e) * (1 if i < 3 else -1), 330 - 60 * abs(sen(t * 14 + i)) * (e > -.3))])[0]; gente(q[0], q[1], 46, i * .23, t, boca=.8, brazos=1. * (e > -.3), my=-.8 * (e < 0))
        if e < 0: s = ss(0, .8, d); pieza(c, circ(0, 372, 120 + 330 * s, 40, ry=22 + 26 * s), mez(PASTO, TINTA, .45), 0); bebe(c, 0, -330 + 60 * sen(t * 5) * 0 - 520 * (1 - s), 170, t, boca=.7, my=.6, alto=1.)
        else: bebe(c, 0, 300, 262, t, boca=.5, my=-.2, mx=.5 * sen(t * 4), alto=0., sy=1 - .16 * rebote(e, 14, 4), sx=1 + .10 * rebote(e, 14, 4))
        cerrar(t, sac=.034 * exp(e, 6), vel=.4 * exp(e, 5), fl=destello(d, .04) if e < 0 else destello(e, .05)); rot_(); letra("PRIMER DÍA", 140, 540, 330, pop(d - .05), -.04, sale(e, -.06, 0), **LETRA); letra("¡ÚLTIMO DÍA!", 150, 540, 300, pop(e), .04, **CAL)

    def olas(c, t, y, col, amp=26, k=.012, v=3., al=0.): X = np.linspace(-1700, 1700, 110); Y = y + amp * np.sin(X * k + t * v) + al; pieza(c, np.vstack([np.stack([X, Y], 1), [(1700, 2600), (-1700, 2600)]]), col, 11, centro=(0, y + 1200))

    def bano(t):
        d = t - T[10]; e = t - SPLASH; u = t - T[11]; c = Cam(0, 0, 1.0 + .02 * d, .02 * sen(t * 1.7)); liso("#4FC3F0", "#D8F6FF", BLA, t, .3, (300, -500)); K.sol(c, 360, -470, 95, t, -.4, .5, .5, 0.); lv = 60 * exp(e, 3); olas(c, t, 60 - lv, hx("#2F86E8"), 30, .010, 2.6)
        y = 300 - 1100 * max(0, -e); bebe(c, 40, y, 235, t, boca=.8, mx=-.7, my=.4, ab=1. if u < 0 else .75, alto=.45 + .35 * sen(t * 6), giro=.04 * sen(t * 3)); ballena(c, -300, 105 + 24 * sen(t * 3), 122, t, giro=.10 * sen(t * 3), mx=.8, ab=1.25, boca=.5)
        olas(c, t + 1, 215 - lv, hx("#3FA9F0"), 24, .014, -3.); q = c([(330, 235 + 14 * sen(t * 4))])[0]; pieza(c, V((255, 235), (420, 235), (385, 290), (290, 290)) + (0, 14 * sen(t * 4)), ROJO, 8); pieza(c, V((330, 230), (330, 130), (400, 215)) + (0, 14 * sen(t * 4)), BLA, 7); olas(c, t + 2, 305 - lv * .5, hx("#5FC3FF"), 18, .017, 4.)
        if u > -.1:                          # espuma, patito y ducha
            [pieza(c, circ(40 + 205 * cos(a), 300 - 425 + 190 * sen(a) - 20, 58 * pop(u - .03 * i), 18), BLA, 7) for i, a in enumerate(np.linspace(pi * 1.12, pi * 1.88, 7))]; [gota(c, -100 + 60 * i, -560 + 420 * ((t * 1.8 + i * .37) % 1), 13) for i in range(6)]; X, Y = 300 , 190 + 16 * sen(t * 5); pieza(c, circ(X, Y, 62, 24, ry=44), AMA, 8); pieza(c, circ(X - 40, Y - 52, 38, 20), AMA, 8); pieza(c, V((X - 72, Y - 60), (X - 112, Y - 46), (X - 70, Y - 38)), NAR, 7); pieza(c, circ(X - 48, Y - 60, 7, 10), TINTA, 0)
        if 0 < e < .8: [gota(c, 40 + (i - 4) * 100 * (1 + e), 60 - 700 * e * (1 - .12 * abs(i - 4)) + 900 * e * e, 26 * (1 - e), giro=(i - 4) * .2) for i in range(9)]
        cerrar(t, sac=.022 * exp(e, 6), fl=destello(d, .04)); edad("6 AÑOS Y MEDIO", d - .05); letra("150 TONELADAS", 122, 540, 335, pop(e - .3), -.03, sale(u, -.05, 0), **CAL); letra("¡A BAÑARSE!", 145, 540, 350, pop(u), .03, **LETRA)

    def lunar(t):
        d = t - T[12]; u = t - T[13]; c = Cam(0, 0, 1.0 + .03 * d, .02 * sen(t)); liso("#0E1440", "#4A2E9A", BLA, t, modo=2.); lv = ss(0, .5, u); x = -200 + 130 * lv + 190 * lv * sen(max(0, u) * 3.4); luna(c, 270 + 120 * lv, -120 - 60 * lv, 215 * (1 - .15 * lv), t, mx=-.9, my=.1, boca=.5 if d > .5 else .2, ab=1.25, giro=.06 * sen(t * 3), enojo=.8 * lv); bebe(c, x, 215 - 130 * lv, 168, t, boca=.7, mx=.8 if u < 0 else .5 * sen(t * 5), my=.0 if u < 0 else .6, alto=.4 + .4 * sen(t * 6), giro=.10 * sen(t * 2.2))
        if lv > 0:                           # el mar se estira hacia el bebé
            X = np.linspace(-1500, 1500, 120); Y = 760 - 460 * lv - 190 * np.exp(-((X - x) / 230) ** 2) * lv + 14 * np.sin(X * .02 + t * 5); pieza(c, np.vstack([np.stack([X, Y], 1), [(1500, 2600), (-1500, 2600)]]), hx("#3FA9F0"), 12, centro=(0, 1500)); k = int(np.argmin(abs(X - x))); ojazo(c, V((x - 48, Y[k] + 62))[0], 36, .2, -.9, 1.1, .5, 8); ojazo(c, V((x + 48, Y[k] + 62))[0], 36, -.2, -.9, 1.1, .5, 8); pieza(c, circ(x, Y[k] + 122, 26, 16, ry=20), OSC, 7)
        cerrar(t, fl=destello(d, .04)); edad("31 AÑOS", d - .05); letra("= LA LUNA", 180, 540, 335, pop(d - .75), -.04, sale(u, -.05, 0), **CAL); letra("¡ESPERANOS!", 150, 540, 335, pop(u - .25), .04, **LETRA)

    def mundial(t):
        d = t - T[14]; u = t - T[15]; c = Cam(0, 0, 1.0 + .02 * d, .015 * sen(t * 2)); liso("#0E1440", "#7A3FA6", BLA, t, modo=2.); an = .22 * (1 - ss(.7, 1.4, d)) + .07 * rebote(d - 1.4, 9, 2.5) * (d > 1.4); q = marco(0, -190, 1, an); A_, B_ = q(V((-290, 0), (290, 0)))
        linea(c, V((0, -190), (0, 395)), 52); linea(c, V((0, -190), (0, 395)), 28, ORO); pieza(c, caja(-150, 370, 150, 410, 14), ORO, 10); linea(c, V(A_, B_), 46); linea(c, V(A_, B_), 24, ORO); pieza(c, circ(0, -190, 36, 24), ROJO, 9)
        for P in (A_, B_): linea(c, V(P, (P[0] - 135, P[1] + 430)), 9); linea(c, V(P, (P[0] + 135, P[1] + 430)), 9); pieza(c, circ(P[0], P[1] + 430, 165, 24, 0, pi, ry=62), TUR, 11)
        tierra(c, A_[0], A_[1] + 300, 150, t, mx=.9, ab=1.3, boca=.6, giro=.05 * sen(t * 4), triste=.8 * (u > 0)); s = 1 + .10 * abs(sen(t * 9)) * (u > 0); bebe(c, B_[0], B_[1] + 440, 125 * s, t, boca=.4 if u < 0 else .95, mx=-.6 if u < 0 else 0, my=-.3 * (u > 0), alto=ss(0, .2, u), llora=0.)
        cerrar(t, sac=.012 * exp(u), fl=destello(d, .04)); edad("33 AÑOS Y MEDIO", d - .05); letra("= LA TIERRA", 160, 540, 335, pop(d - 1.0), -.04, sale(u, -.05, 0), **CAL); letra("¡UPAAA!", 235, 540, 385, pop(u) * (1 + .05 * sen(t * 40)), -.06 + .03 * sen(t * 33), **CAL)

    def freno(t):
        d = t - T[16]; e = t - FRENA; u = t - T[17]; pi_ = ss(-.25, 0, e)
        if u < 0:                            # adentro del cuerpo: una hormona pisa el freno
            c = Cam(0, 0, 1.0 + .04 * d + .05 * pi_, .02 * sen(t * 25) * (e < 0)); liso("#FF7A8A", "#8A2F6A", hx("#FFB3A0"), t, .5 + 3 * (e < 0)); piso(c, 300, hx("#C2476F")); linea(c, V((-190, 300), (-60 - 40 * pi_, 150 + 80 * pi_)), 40); linea(c, V((-190, 300), (-60 - 40 * pi_, 150 + 80 * pi_)), 20, GRIS); pieza(c, rot(caja(-88, -26, 88, 26, 14), .75 - .3 * pi_) + (-45 - 45 * pi_, 135 + 85 * pi_), ROJO, 11)
            x, y = 190 - 110 * pi_, -90 + 70 * pi_; bolas(0, *(c([(x, y)])[0]), 165 * c.z, hx("#5FD0FF"), t, boca=.9 if e < 0 else .5, rot=-.2 * pi_, mx=-.7, my=.5); tubo(c, V((x - 60, y + 130), (x - 30, y + 210), (x - 120 - 20 * pi_, 120 + 80 * pi_)), 40, hx("#5FD0FF"), 9); pieza(c, rot(circ(0, 0, 70, 24, ry=36), .6) + (x - 130 - 20 * pi_, 118 + 80 * pi_), BLA, 9); pieza(c, V((x - 130, y - 130), (x + 130, y - 130), (x + 105, y - 205), (x - 105, y - 205)), hx("#2A3F9E"), 9); pieza(c, V((x - 170, y - 122), (x + 130, y - 122), (x + 130, y - 145), (x - 150, y - 145)), TINTA, 6)
            if e > 0: [linea(c, V((-420 + 60 * i, 330 + 30 * (i % 3)), (-420 + 60 * i - 170 * exp(e, 2), 330 + 30 * (i % 3))), 12, BLA) for i in range(12)]
            cerrar(t, sac=.020 * exp(e, 5) + .005 * (e < 0), vel=.5 * (e < 0) * ss(.2, .8, d), fl=destello(d, .05)); letra("¡FRENÁ!", 220, 540, 350, pop(d - .35) * (1 + .03 * sen(t * 30)), -.05, sale(e, -.06, 0), **LETRA); letra("¡IIIIIK!", 230, 540, 350, pop(e), .06 + .04 * sen(t * 45), **CAL); return
        c = Cam(0, 0, 1.02 + .03 * u); cuarto(c, t, "#6FCFC0", "#80DACB", "#E0905A"); q = rebote(u, 14, 4); [pieza(c, V((-560 + 160 * i, -470 + 26 * (i % 2)), (-440 + 160 * i, -470 + 26 * (i % 2)), (-500 + 160 * i, -370 + 26 * (i % 2))), (ROJO, AMA, VIO, NAR)[i % 4], 8) for i in range(8)]; balanza(c, 0, 215, 215, .11, t); bebe(c, 0, 200, 172, t, boca=.8, mx=.4 * sen(t * 4), alto=.5 + .5 * sen(t * 8), sx=1 + .1 * q, sy=1 - .12 * q, vela=1.); p = c([(400, 330)])[0]; neo("J", 47.6 * 24 + (t * 26) % 40, p[0], p[1] - 26 * abs(sen(t * 8)), 230 * c.z, .06 * sen(t * 9))
        [pieza(c, rot(V((-13, -8), (13, -8), (13, 8), (-13, 8)), t * 6 + i) + (-500 + (i * 173) % 1000, -800 + ((t * 420 + i * 131) % 1150)), (ROJO, AMA, TUR, VIO)[i % 4], 4) for i in range(22)]; cerrar(t, sac=.012 * exp(u), fl=destello(u, .05)); edad("1 AÑO", u - .05); kilos("10,5 KG", u - .4)

    def final(t):
        d = t - T[18]; h = t - FIN                 # el globo del bebé se infla de nuevo y cae en la balanza del comienzo
        if h > -.16: return gancho(h)
        c = Cam(0, 0, 1.1 + .1 * d, .03 * sen(t * 30)); cuarto(c, t, "#8E7BE8", "#9C8AF0", "#E0905A"); balanza(c, 0, 215, 215, 1 + d, t); bebe(c, 0, 200, 172 * 2 ** (d * 1.6), t, boca=.9, ab=1.35, alto=1., mx=0, my=-.1); cerrar(t, sac=.006, vel=.5, fl=destello(d, .04)); letra("¡OTRA VEZ!", 170, 540, 330, pop(d - .1), .04 * sen(t * 30), **CAL)

    return [(0, gancho), (T[3] - .06, espalda), (T[5] - .06, ring), (T[7] - .06, subibaja), (T[8] - .06, jardin), (T[10] - .06, bano), (T[12] - .06, lunar), (T[14] - .06, mundial), (T[16] - .06, freno), (T[18] - .04, final)]


def efectos(p, r, R):
    """Un ruido por cada golpe que se ve."""
    pon, bum, boing, plop, desliza, vocecita, campana, soplo = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo; bebito = lambda t, g=.3, f=620, d=.35, s=1.4: pon(p, vocecita(f, d, r, s), t, g)
    pon(p, boing(150, .6), .34, .6); pon(p, bum(.4, 130, 50), .34, .7); bebito(.55, .22); pon(p, desliza(300, 800, .4), T[1] + .55, .14); pon(p, plop(260, .25), T[1] + .98, .8); pon(p, campana(1050, .5), T[1] + .98, .2); pon(p, desliza(160, 1500, 1.1, 1.4), T[2] + .25, .18); [pon(p, R.tic(i % 2), T[2] + .3 + .07 * i, .3) for i in range(12)]
    bebito(T[4], .3); [pon(p, desliza(200 + 20 * i, 260 + 30 * i, .12), T[4] + .4 + .15 * i, .12) for i in range(6)]; pon(p, R.crac(), CRAC, 1.); pon(p, R.crac(), CRAC + .07, .7); R.golpe(p, CRAC, .5); pon(p, vocecita(260, .5, r, .7), CRAC + .15, .35)
    pon(p, campana(880, .7), T[5], .3); pon(p, campana(880, .7), T[5] + .16, .3); R.golpe(p, PAF, .9); R.cae(p, 1700, .7, PAF + .1, .14, .6); R.tada(p, T[6], (72, 76, 79), .16); bebito(T[6] + .2, .2)
    R.cae(p, 1500, .6, T[7] + .35, .10); R.golpe(p, T[7] + .95, .9); pon(p, boing(120, .7), T[7] + .97, .5); pon(p, vocecita(200, .6, r, 1.8), T[7] + 1.2, .3); pon(p, campana(1320, .5), T[8], .2); pon(p, campana(1056, .6), T[8] + .22, .2); R.cae(p, 1800, .7, PISA - .7, .12); R.golpe(p, PISA, 1.2); pon(p, R.crac(), PISA + .05, .7); [pon(p, vocecita(700 + 90 * i, .3, r, 1.3), PISA + .25 + .07 * i, .08) for i in range(4)]
    pon(p, soplo(1.1, 300, 4000, .25), SPLASH, .9); pon(p, bum(1., 110, 32), SPLASH, 1.); R.glu(p, SPLASH + .4, 9, r); pon(p, vocecita(160, .9, r, 1.7), SPLASH + 1.0, .25); R.glu(p, T[11], 12, r, .16); pon(p, vocecita(900, .12, r, .8), T[11] + .4, .25); pon(p, vocecita(900, .12, r, .8), T[11] + .6, .25)
    [pon(p, campana(R.nota(m), 1.2), T[12] + .1 * i, .10) for i, m in enumerate((72, 79, 84))]; pon(p, soplo(1.5, 250, 2200, .6), T[13], .6); R.glu(p, T[13] + .2, 9, r); pon(p, desliza(500, 250, .6), T[14] + .7, .12); pon(p, bum(.6, 100, 40), T[14] + 1.4, .8); pon(p, vocecita(480, .9, r, 1.9), T[15] + .05, .5); R.golpe(p, T[15], .5)
    pon(p, desliza(300, 900, 1.2), T[16] + .1, .08); pon(p, desliza(2100, 1300, .6) + .6 * desliza(2600, 1700, .6), FRENA, .22); pon(p, bum(.5, 120, 45), FRENA, .9); R.tada(p, T[17], (72, 76, 79, 84), .18); bebito(T[17] + .5, .25); pon(p, desliza(200, 1400, .7), T[18], .16)


if __name__ == "__main__": motor.correr(__file__, "bebe", FIN, VEL, VOZ, planos, efectos, calla=[(T[2] + .2, T[3]), (CRAC - .1, CRAC + .5), (PISA - .4, PISA + .4), (FRENA, T[17])])
