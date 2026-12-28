"""Corto 08, "El tapón del inodoro": falla por falla hasta llegar al caño doblado. Uso: ver motor.py."""
import sys, motor
if sys.argv[1:2] and sys.argv[1] in ("prueba", "tramo"): from piezas import *
VEL = 1.17
VOZ, T, F, FIN = motor.encadena("inodoro", VEL, .13, {1: .1, 5: .15, 7: .35, 9: .2, 12: .1, 13: .3, 15: .2, 17: .15}, cola=.1)
CAEPOZO, TAPAZO, DOBLA, CHOQUE, BALDE = T[1] + 1.15, T[5] + 1.0, T[8] + .25, T[11] + 1.35, T[14] + 1.45
APRIETA = [T[12] + .95 + .62 * i for i in range(3)]


def planos():
    LOZA, SOM, ADEN, TIE, CACA = hx("#FFFDF7"), hx("#C9D3FA"), hx("#46507A"), hx("#A86B3C"), hx("#9A5B34")

    def olor(c, x, y, r, t, gesto="risa", mx=0., my=0., galera=True, **k):
        """El olor: nubecita verde muy educada, con galera y moño."""
        nube(c, x, y, r, t, gesto, mx, my, **k); f = marco(x, y, r, k.get("giro", 0.)); w = max(3, r * .05)
        for s in (-1, 1): pieza(c, f(V((0, .72), (s * .32, .56), (s * .32, .90))), ROJO, w)
        pieza(c, f(circ(0, .73, .09, 12)), ROJO, w)
        if galera: pieza(c, f(caja(-.34, -1.55, .34, -.86, .04)), hx("#2A2150"), w); pieza(c, f(caja(-.35, -1.06, .35, -.90)), ROJO, 0); pieza(c, f(caja(-.62, -.92, .62, -.78, .05)), hx("#2A2150"), w)

    def caca(c, x, y, r, t, mx=0., my=0., boca=.4, giro=0., sx=1., sy=1., ab=1., valija=False):
        f = marco(x, y, r, giro, sx, sy); w = max(4, r * .07)
        for yy, a, b in ((.45, 1.0, .42), (-.05, .76, .38), (-.50, .48, .34)): pieza(c, f(circ(0, yy, a, 30, ry=b)), CACA, w)
        pieza(c, f(curva(V((-.30, -.60), (-.05, -1.15), (.22, -1.25), (.10, -.95), (.34, -.60), (-.30, -.60)), 5)), CACA, w); pieza(c, f(circ(0, -.42, .40, 20, ry=.24)), CACA, 0)
        par_ojos(c, f, r, w, .28, -.12, .22, mx, my, ab, .5, 0, giro, cejas=False); boca_(c, f, w, .32, boca, .20)
        if valija: pieza(c, f(caja(.85, .10, 1.55, .72, .08)), ROSA, w); linea(c, f(V((1.05, .10), (1.05, -.08), (1.35, -.08), (1.35, .10))), w)

    def inod(c, x, y, s, t, tapa=1., agua=True, boton=0.):
        """Inodoro de frente. tapa: 1 levantada, 0 cerrada. y: piso."""
        f = marco(x, y, s); w = max(6, s * .055); pieza(c, f(caja(-.80, -2.25, .80, -1.05, .10)), LOZA, w); pieza(c, f(caja(-.88, -2.42, .88, -2.18, .08)), LOZA, w); pieza(c, f(circ(0, -2.46 + .06 * boton, .15, 16, pi, 2 * pi, ry=.12)), GRIS, w * .8)
        if tapa > .5: pieza(c, f(circ(0, -1.42, .78, 40, ry=.62 * tapa)), SOM, w)
        pieza(c, f(curva(V((-.86, -.95), (-.70, -.35), (-.42, -.12), (-.48, .02), (.48, .02), (.42, -.12), (.70, -.35), (.86, -.95), (-.86, -.95)), 7)), LOZA, w, centro=uno(f, 0, -.5)); pieza(c, f(circ(0, -.95, .90, 44, ry=.27)), LOZA, w); pieza(c, f(circ(0, -.95, .68, 40, ry=.17)), ADEN, w * .7)
        if agua: pieza(c, f(circ(0, -.90, .50, 34, ry=.10)), AGUA, 0)
        if tapa <= .5: pieza(c, f(circ(0, -.95 - .16 - .5 * tapa, .92, 44, ry=.27 + .2 * tapa)), SOM, w)

    def bano(c, t): cuarto(c, t, "#7FD3C8", "#8EDDD3", "#6F86C9"); [linea(c, V((-2000, -900 + 150 * i), (2000, -900 + 150 * i)), 5, hx("#6CC0B5")) for i in range(8)]

    # el caño doblado, en corte
    RUTA = None
    def cinta(P, h):
        """Cinta de ancho 2h alrededor de una curva, con las puntas rectas."""
        d = np.gradient(P, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1) / (np.linalg.norm(d, axis=1)[:, None] + 1e-9); return np.vstack([P + n * h, (P - n * h)[::-1]])
    def ruta(k=1.):
        """k: 0 caño derecho, 1 doblado."""
        a = V((-330, -300), (-330, -20), (-315, 125), (-180, 225), (-45, 125), (-30, -20), (110, -160), (250, -20), (260, 150), (260, 900)); b = np.stack([np.linspace(-430, 430, 10), np.zeros(10)], 1); return curva(a * k + b * (1 - k), 12)
    def sifon(c, t, nivel=-30, col=AGUA, tazon=True, gira=0.):
        """Dibuja el caño en corte con agua hasta `nivel` en la curva. Devuelve la ruta."""
        P = ruta(); pieza(c, cinta(P, 92), LOZA, 13, centro=(0, 0)) if False else None; linea(c, P, 208); linea(c, P, 182, LOZA); linea(c, P, 130); linea(c, P, 112, ADEN)
        if tazon: pieza(c, V((-600, -420), (-60, -420), (-225, -205), (-435, -205)), LOZA, 12); pieza(c, V((-550, -420), (-110, -420), (-268, -200), (-392, -200)), ADEN, 0); pieza(c, caja(-386, -240, -274, -150), ADEN, 0); pieza(c, caja(-640, -455, -20, -405, 22), LOZA, 12)
        if nivel is not None:
            i = np.arange(len(P)); m = (P[:, 1] > nivel) & (i < 70); S_ = P[m]
            if len(S_) > 3:
                pieza(c, cinta(S_, 56), col, 0); 
                for q in (S_[0], S_[-1]): X = np.linspace(-54, 54, 14); linea(c, np.stack([q[0] + X, q[1] + 6 * np.sin(X * .09 + t * 7)], 1), 11, BLA)
        return P

    # ---------------------------------------------------------------- planos
    def gancho(t):
        """La taza desde arriba: el agua, con cara, aguanta algo que empuja desde abajo. t negativo: cierre del bucle."""
        e = t - 1.55; z = 1.0 + .10 * max(0, t); emp = max(0., sen(max(0, e) * 9)) * (e > 0); c = Cam(0, 0, z, .03 * sen(t * 2.2)); liso("#FF9A3C", "#E0527A", AMA, t, 1.0); pieza(c, circ(0, 60, 470, 70, ry=430), LOZA, 15); pieza(c, circ(0, 75, 385, 70, ry=345), SOM, 10); pieza(c, circ(0, 95, 330, 70, ry=290), ADEN, 10)
        k = 0 if e < 0 else ss(0, .15, e); g = 1 + .05 * sen(t * 5) - .06 * emp
        if k > 0: [olor(c, 330 * cos(a) * .93, 95 + 285 * sen(a), 86 * k * (1 + .15 * emp), t + i, "risa", -cos(a), -sen(a), galera=False, giro=.2 * sen(t * 9 + i)) for i, a in enumerate(np.linspace(0, 2 * pi, 7, endpoint=False) + .3 + t * .35)]
        a = np.linspace(0, 2 * pi, 80, endpoint=False); r = 262 * g * (1 - .10 * k) + 10 * np.sin(a * 5 + t * 6) + 9 * emp * np.sin(a * 9 + t * 20); P = np.stack([r * np.cos(a), 95 + r * .86 * np.sin(a)], 1); pieza(c, P, AGUA, 13, centro=(0, 95)); linea(c, circ(0, 95, 205, 18, 3.5, 4.5, ry=170), 17, BLA)
        f = marco(0, 90, 230, .03 * sen(t * 30) * (e > 0)); par_ojos(c, f, 230, 11, .34, -.12, .23, .7 * sen(t * 3.5) if e < 0 else .5 * sen(t * 17), .1, 1. if e < 0 else 1.2, .55 if e < 0 else .4, 1. * (e > 0)); boca_(c, f, 11, .34, .15 if e < 0 else .5 + .3 * sen(t * 25), .20)
        cerrar(t, sac=.007 * (e > 0) + .014 * exp(e), vel=.35 * exp(t, 5) if t >= 0 else 0., fl=destello(e, .04)); letra("¿ESTOY DE", 135, 540, 270, pop(t - .12), -.04, sale(e, -.08, 0), **LETRA); letra("ADORNO?", 175, 540, 420, pop(t - .32), -.03, sale(e, -.08, 0), **CAL); letra("¡NO PASAN!", 170, 540, 330, pop(e) * (1 + .03 * sen(t * 40)), .04, **CAL)

    def pozo(t):
        d = t - T[1]; e = t - CAEPOZO; u = t - T[2]; c = Cam(0, 0, 1.03 + .03 * d, .012 * sen(t * 2)); patio(c, t); pieza(c, circ(-60, 345, 260, 40, ry=62), TIE, 12); pieza(c, circ(-60, 350, 205, 40, ry=42), hx("#3A2150"), 8)
        esf = (e < 0) * ss(.1, .8, d); sube = 1 - math.exp(-max(0, u - .25) * 7)
        if u > .25: olor(c, 200, 330 - 330 * sube, 105 * min(1, sube * 1.4), t, "risa" if u > .6 else "culpa", -.9, -.2, giro=.10 * sen(t * 7)); vaho(c, 60, 330, 200, t, 3, 60)
        persona(c, -60 + 5 * sen(t * 50) * esf, -35 + 12 * rebote(e, 14, 4) * (e > 0), 118, 0, t, largo=2.05, boca=-1. if esf > .1 else .8 if u < .4 else .5, ab=.35 if esf > .2 else 1. if u < .5 else 1.35, enojo=esf, mx=.9 * (u > .5), verde=.9 * ss(.5, .9, u), nz=1 + .3 * (u > .4)); pieza(c, circ(-60, 398, 262, 40, .15, pi - .15, ry=60), PASTO, 0)
        if .0 < e < .5: caca(c, -60, 240 + 260 * e, 66, t, boca=.9)
        if u > .55: brazo(c, V((130, 60), (90, 30 + 14 * sen(t * 24)), (45, 40 + 12 * sen(t * 24))), 30, PEDO)
        b = cartelito(c, "BAÑO", 370, 60, 220, 110, 72, MADERA, .06); linea(c, V((370, 115), (372, 340)), 26); linea(c, V((370, 115), (372, 340)), 12, MADERA); cerrar(t, sac=.012 * exp(e), fl=destello(d, .04)); b(); letra("¡PLOP!", 220, 540, 340, pop(e), -.06, sale(u, -.05, .02), **CAL); letra("BUENAS...", 185, 540, 340, pop(u - .5), .05, **dict(dentro="#D3F28A", fuera="#4E8A1E"))

    def subte(c, t, casas=1):
        """Corte del terreno, con un caño largo."""
        liso("#4FC3F0", "#C9F2FF", t=t); piso(c, -60, TIE); pieza(c, caja(-2000, -75, 2600, -30), PASTO, 10); [pieza(c, circ(-900 + (i * 353) % 2600, 20 + (i * 97) % 330, 18 + 7 * (i % 3), 10), mez(TIE, TINTA, .25), 0) for i in range(24)]
    def casita(c, x, col, s=1.): pieza(c, caja(x - 120 * s, -270 * s - 60, x + 120 * s, -62), col, 11); pieza(c, V((x - 155 * s, -262 * s - 60), (x, -390 * s - 60), (x + 155 * s, -262 * s - 60)), ROJO, 11); pieza(c, caja(x - 85 * s, -215 * s - 60, x - 25 * s, -150 * s - 60, 6), CIELO, 8); pieza(c, caja(x + 10 * s, -165 * s - 60, x + 75 * s, -62, 8), MADERA, 8)
    def tuberia(c, P, h=120): linea(c, P, h + 44); linea(c, P, h + 22, GRIS); linea(c, P, h); linea(c, P, h - 16, ADEN)

    def lejos(t):
        d = t - T[3]; k = min(1, max(0, (d - .35) / 1.6)); c = Cam(-140 + 900 * ss(.1, 1, k), 20, 1.0); subte(c, t); X0 = V((-200, 30), (-200, 80), (-120, 170), (100, 180), (700, 190), (1500, 190)); P = curva(X0); tuberia(c, P); casita(c, -200, AMA, 1.1)
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s = 60 + 1130 * k; x, y = np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1]); caca(c, x, y - 14, 72, t, mx=.9, boca=.9, giro=.25 * sen(t * 11), valija=True); 0 < k < 1 and [linea(c, V((x - 90 - 60 * i, y - 30 + 30 * i), (x - 170 - 80 * i, y - 30 + 30 * i)), 9, BLA) for i in range(3)]
        cerrar(t, vel=.4 * sen(pi * k), fl=destello(d, .04)); letra("¡CHAU!", 230, 540, 340, pop(d - .35), -.05, sale(d, 1.35, 1.5), **LETRA); letra("PROBLEMA RESUELTO", 100, 540, 340, pop(d - 1.55), -.03, **CAL)

    def barrio(t):
        d = t - T[4]; e = d - 1.55
        if e < 0:
            k = ss(0, 1.5, d); c = Cam(560 - 640 * k, 30, .92); subte(c, t); [linea(c, V((x, -60), (x, 170)), 90) or linea(c, V((x, -60), (x, 170)), 62, ADEN) for x in (260, 600, 940, 1280)]; tuberia(c, V((-190, 180), (1700, 180)), 150); [casita(c, x, q) for x, q in ((-200, AMA), (260, TUR), (600, ROSA), (940, VERDE), (1280, NAR))]
            [olor(c, 1250 - 1400 * k * (1 + .05 * i) + 150 * i, 178 + 26 * sen(t * 12 + i * 2), 62, t + i, "risa", -.9, 0, giro=-.2 + .1 * sen(t * 14 + i)) for i in range(6)]; [olor(c, x, -20 + 180 * ((t * 1.6 + i * .3) % 1), 40, t + i, "risa", -.6, .4, galera=False) for i, x in enumerate((260, 600, 940))]
            cerrar(t, vel=.35, fl=destello(d, .04)); letra("OLOR DE TODOS", 120, 540, 330, pop(d - .3), -.04, **dict(dentro="#D3F28A", fuera="#4E8A1E")); return
        c = Cam(0, 0, 1.03 + .04 * e, .02 * sen(t * 20)); bano(c, t); persona(c, 330, -20, 112, 0, t, largo=2.3, boca=.9, ab=1.35, pup=.32, mx=-.8, verde=ss(0, .5, e), giro=.15 * ss(0, .3, e)); inod(c, -150, 340, 190, t); [olor(c, -150 + (i - 1.6) * 150 * u, 150 - 560 * u + 200 * u * u, 60 + 60 * u, t + i, "risa", .3, 0, galera=i % 2 == 0, giro=.3 * sen(t * 7 + i)) for i in range(6) for u in [min(1, max(0, e - .05 * i) * 2.6)] if u > 0]
        cerrar(t, sac=.022 * exp(e, 5) + .003, fl=destello(e, .04)); letra("¡LLEGAMOS!", 160, 540, 320, pop(e), .04 + .02 * sen(t * 30), **dict(dentro="#D3F28A", fuera="#4E8A1E"))

    def tapa(t):
        d = t - T[5]; e = t - TAPAZO; g = t - T[6] - .55; c = Cam(0, 0, 1.05 + .05 * d + .14 * ss(-.5, 0, g), .015 * sen(t * 3)); bano(c, t); tie = .5 * sen(t * 45) * (e > .25) * (g < 0) * (sen(t * 5) > 0); k = 1 - ss(-.12, 0, e) if g < 0 else min(1, max(0, g) * 12)
        persona(c, 300, -20, 115, 0, t, largo=2.3, boca=.3 if e < 0 else .75 if g < 0 else 1., ab=1. if g < 0 else 1.4, pup=.5 if g < 0 else .28, mx=-.8, my=.3, giro=0 if g < 0 else .5 * ss(0, .3, g), verde=1. * (g > .05)); inod(c, -160, 340 + 5 * tie, 200, t, tapa=k)
        if g < 0: h = pop(e, 14); brazo(c, V((215, 125), (120, 170), (20 - 10 * (e > 0), 60 + 80 * ss(-.12, 0, e) if e < .4 else 40)), 44, TIPO[0][0], TIPO[0][2]); [linea(c, V((-160 + 210 * cos(a), 150 + 90 * sen(a)), (-160 + 270 * cos(a), 150 + 125 * sen(a))), 10, BLA) for a in np.linspace(pi, 2 * pi, 6) if tie]
        else: [olor(c, -160 + 640 * u * cos(a), 130 + 520 * u * sen(a), 50 + 90 * u, t + i, "risa", cos(a), 0, galera=i % 2 == 0, giro=.3 * sen(t * 9 + i)) for i, a in enumerate(np.linspace(-2.9, -.2, 9)) for u in [1 - math.exp(-g * 5)]]
        cerrar(t, sac=.018 * exp(e) + .028 * exp(g, 5), vel=.5 * exp(g, 5), fl=destello(d, .04) if g < 0 else destello(g, .05)); letra("¡PERFECTO!", 165, 540, 340, pop(e - .05), -.04, sale(t, T[6] - .05, T[6]), **LETRA); letra("NO LA ABRAS...", 125, 540, 340, pop(t - T[6]), .03 * sen(t * 26), sale(g, -.05, 0), **CAL); letra("¡SORPRESA!", 165, 540, 330, pop(g), .05 + .03 * sen(t * 33), **dict(dentro="#D3F28A", fuera="#4E8A1E"))

    def reloj(c, x, y, r, t, v=1.): pieza(c, circ(x, y, r, 34), ORO, 10); pieza(c, circ(x, y, r * .78, 30), BLA, 6); [linea(c, V((x, y), (x + l * r * cos(t * q * v), y + l * r * sen(t * q * v))), 9) for l, q in ((.55, 5), (.38, 1.3))]
    def relojero(t):
        d = t - T[7]; e = t - DOBLA; c = Cam(0, 0, 1.02 + .02 * d + .06 * ss(-.4, 0, e), .012 * sen(t * 2)); cuarto(c, t, "#8A5FB0", "#9669BC", "#7A4226", 300); [reloj(c, x, y, r, t + x, 1 + r * .004) for x, y, r in ((-400, -330, 74), (-225, -400, 52), (230, -400, 58), (410, -310, 80))]
        fu = ss(.5, 1.9, d) * (e < 0); y = -40; persona(c, 0, y, 150, 5, t, boca=.4 if e < -.3 else -1 if e < 0 else .9, ab=1. if e < -.3 else .5 if e < 0 else 1.3, enojo=1. * (-.3 < e < 0), my=.7, mx=.3 * sen(t * 2), giro=.02 * sen(t * 50) * (-.3 < e < 0))
        for s in (-1, 1): [pieza(c, circ(s * (128 + 8 * i), y - 60 + 52 * i, 36, 18), hx("#F1EBFF"), 8) for i in range(4)]
        [pieza(c, circ(-105 + 42 * i, y - 150 - 26 * sen(pi * i / 5), 40, 18), hx("#F1EBFF"), 8) for i in range(6)]
        pieza(c, caja(-2000, 285, 2000, 2500), MADERA, 12); pieza(c, caja(-2000, 285, 2000, 335), hx("#E3A868"), 10)
        k = ss(-.02, .10, e) + .12 * rebote(e, 16, 4) * (e > 0); P = ruta(k)[8:100] * (.72 - .06 * min(1, k)) + (30 * k, 215 - 20 * k); linea(c, P, 104); linea(c, P, 82, GRIS); linea(c, P - (0, 16), 16, SOM); [pieza(c, circ(*P[i], 46, 20), TIPO[5][0], 9) for i in ((14, -15) if e < 0 else (8, 84))]
        cerrar(t, sac=.024 * exp(e), fl=destello(d, .04) if e < 0 else destello(e, .04)); letra("1775", 250, 540, 330, pop(d - .1), -.05, sale(d, 1.5, 1.65), **CAL); letra("¿QUÉ HACE?", 160, 540, 330, pop(d - 1.75), .03, sale(e, -.06, 0), **LETRA); letra("¡CRIIIC!", 220, 540, 330, pop(e), -.06 + .04 * sen(t * 40), **CAL)

    def corte(t):
        """Tirar la cadena, visto por dentro."""
        d = t - T[9]; u = t - T[10]; v = t - T[11]; e = t - CHOQUE; c = Cam(-85, 30, .92 + .02 * d + .06 * ss(0, .4, u), .008 * sen(t * 3)); liso("#7FD3C8", "#4FA8C9", t=t); ni = -30 - 70 * sen(pi * min(1, max(0, d - .35) / .75)); P = sifon(c, t, ni if d < .5 or d > 1.1 else -170, AGUA); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; k = max(0, (d - .42) / 1.15)
        if .2 < d < 1.3: [gota(c, -330 + (i % 3 - 1) * 60, -420 + 230 * ((t * 3.5 + i * .27) % 1), 17) for i in range(8)]
        if k <= 0: caca(c, -330, -330 + 8 * sen(t * 9), 62, t, my=.5, boca=.2, ab=1.2)
        elif k < 1.15: s = L[-1] * k; caca(c, np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1]), 46, t, boca=1., giro=t * 9)
        if u > 0:                            # el charquito que queda, con cara
            q = pop(u - .1); f = marco(-180, 222, 108); par_ojos(c, f, 108, 8, .30 * q, -.15, .22 * q + .01, .9 if v > 0 else .2, -.6 if v > 0 else 0, 1.15, .5, .9 * (v > .3), cejas=q > .5); boca_(c, f, 8, .22, .4 if e < 0 else .8, .15); u < 1.6 and flechita(c, V((-180, 80 + 14 * sen(t * 10)))[0], pop(u - .4), 0, .85)
        if v > 0:
            I = np.arange(len(P)); pr = ss(0, CHOQUE - T[11], v)      # los olores suben por el caño y el primero choca con el agua
            for i in (2, 1, 0): k_ = (107 - 45.5 * pr + 6.5 * i) if e < 0 else 61.5 + 6.5 * i + (16 - 2 * i) * (1 - math.exp(-e * 6)) + 1.2 * abs(sen(t * 8 + i)); a_ = min(k_, 108); olor(c, np.interp(a_, I, P[:, 0]), np.interp(a_, I, P[:, 1]) + 300 * max(0, k_ - 108) / 12, 58, t + i, "risa" if e < 0 else "susto", -.8, .3, giro=.12 * sen(t * 12 + i), galera=i == 0, sx=1 + .4 * exp(e, 14) * (i == 0), sy=1 - .5 * exp(e, 14) * (i == 0))
        cerrar(t, sac=.018 * exp(e) + .010 * exp(d - .42), vel=.25 * (0 < k < 1), fl=destello(d, .04) if e < 0 else destello(e, .03)); letra("¡FLUSHHH!", 170, 540, 340, pop(d - .35), -.05 + .03 * sen(t * 26), sale(u, -.05, 0), **LETRA); letra("YO ME QUEDO", 140, 540, 340, pop(u - .15), .03, sale(v, -.05, 0), **CAL); letra("¡TOC!", 270, 540, 350, pop(e), -.08 + .03 * sen(t * 40), **CAL)

    def tapon(t):
        d = t - T[12]; n = sum(t > a for a in APRIETA); u = t - max([a for a in APRIETA if t > a], default=99); c = Cam(0, 0, 1.03 + .03 * d); liso("#FFB347", "#E0527A", AMA, t, 1.6 if n else .6); col = (AGUA, hx("#FFC4E1"), hx("#C9F7A5"), AGUA)[n]
        if not n: q = pop(d - .02, 14); f = marco(0, 40, 235 * q, .06 * sen(t * 5)); pieza(c, f(V((-.75, -.85), (.75, -.85), (.52, 1.0), (-.52, 1.0))), hx("#E3A868"), 13); pieza(c, f(circ(0, -.85, .75, 40, ry=.20)), hx("#F3C893"), 12); [pieza(c, f(circ(-.45 + .3 * (i % 4), -.35 + .32 * (i // 2 % 4), .05, 8)), hx("#B87B40"), 0) for i in range(9)]; par_ojos(c, f, 235, 11, .26, -.05, .19, .3, 0, 1.1, .5); boca_(c, f, 11, .40, .6, .16)
        else:
            q = rebote(u, 15, 4); inod(c, -190, 345, 215, t, boton=1. * (u < .12)); y = -260 + 30 * (u < .12); dedo_ = V((-190, y))[0]; pieza(c, caja(-222, y - 330, -158, y, 30), hx("#FFB98A"), 10); pieza(c, caja(-214, y - 48, -166, y - 12, 14), hx("#FFD9BC"), 0); X = 265; r = 165 * (1 + .12 * q)
            old = min(1, u / .3); old < 1 and gota(c, X + 700 * old, 120 - 300 * old + 700 * old * old, r * .8 * (1 - .4 * old), (AGUA, AGUA, hx("#FFC4E1"), hx("#C9F7A5"))[n], giro=old * 5, w=11); y_ = 110 - 700 * max(0, 1 - u / .16); gota(c, X, y_, r, col, w=12); f = marco(X, y_, r); par_ojos(c, f, r, 10, .34, -.05, .24, -.5, 0, 1., .55); boca_(c, f, 10, .42, .7, .2)
        cerrar(t, sac=.014 * exp(u, 9) if n else .010 * exp(d), fl=destello(d, .04)); letra("¡UN TAPÓN!", 165, 540, 330, pop(d - .05), -.04, sale(t, APRIETA[0] - .05, APRIETA[0]), **CAL); n and letra(("", "¡NUEVO!", "¡NUEVO!", "¡Y NUEVO!")[n], 190, 540, 330, pop(u), (-.05, .05, -.04, .06)[n], **LETRA)

    def vacas(t):
        d = t - T[13]; u = t - T[14]; e = t - BALDE; c = Cam(0, 0, 1.02 + .03 * d, .012 * sen(t * 2)); bano(c, t); ent = 1 - math.exp(-d * 7)
        inod(c, -170, 345, 200, t, agua=e > 0); f = marco(-170, 345, 200)
        if e < 0: [linea(c, f(V((-.85, -2.1), (-.85 + .7 * cos(a), -2.1 + .7 * sen(a)))), 5, BLA) for a in (0, .4, .8, 1.2, 1.57)]; [linea(c, f(circ(-.85, -2.1, q, 8, 0, pi / 2)), 5, BLA) for q in (.25, .45, .65)]
        fuera = max(0, e); [olor(c, x + (900 * fuera ** 1.3) * (1 if x > -170 else -1), y - 300 * fuera + 14 * sen(t * 5 + i), r, t + i, "risa" if e < 0 else "susto", .8, 0, galera=i == 0, giro=.1 * sen(t * 6 + i)) for i, (x, y, r) in enumerate(((-170, 35, 92), (-390, -130, 74), (20, -190, 66)))]
        x = 330 + 500 * (1 - ent); persona(c, x, -10, 112, 2 if False else 0, t, largo=2.3, boca=.7 if d < .7 else -1. if e < -.3 else .9, mx=-.8, nz=1. + .5 * ss(.5, .9, d) * (e < 0), ab=1.2, enojo=1. * (u > .2 and e < 0), verde=.7 * ss(.7, 1.3, d) * (e < 0)); sombrero(c, x, -130, 105, .08)
        if u < 0: pieza(c, caja(x - 260, 215, x - 110, 335, 14), NAR, 10); linea(c, V((x - 215, 215), (x - 215, 185), (x - 155, 185), (x - 155, 215)), 13)
        else:                               # balde
            g = -1.1 * ss(-.25, 0, e); bx, by = 100 - 20 * ss(-.25, 0, e), -20 - 60 * ss(0, .3, u); q = marco(bx, by, 95, g); pieza(c, q(V((-.8, -.7), (.8, -.7), (.6, .8), (-.6, .8))), hx("#4F8FE8"), 11); pieza(c, q(circ(0, -.7, .8, 26, ry=.2)), AGUA, 9); brazo(c, V((x - 80, 120), (x - 150, 110), (bx + 55, by + 40)), 42, TIPO[0][0], TIPO[0][2])
            if -.1 < e < .7: P = curva(V((bx - 90, by - 30), (-60, by + 20), (-150, 60), (-170, 150))); linea(c, P, 92 * (1 - max(0, e))); linea(c, P, 70 * (1 - max(0, e)), AGUA); [gota(c, -170 + (i - 3) * 60 * (1 + e), 130 - 400 * max(0, e) + 1000 * max(0, e) ** 2, 18) for i in range(7)]
        cerrar(t, sac=.016 * exp(e), fl=destello(d, .04)); letra("¡VOLVISTE!", 165, 540, 330, pop(d - .45), -.04, sale(u, -.05, 0), **dict(dentro="#D3F28A", fuera="#4E8A1E")); letra("SE SECÓ...", 165, 540, 330, pop(u - .1), .03, sale(e, -.06, 0), **LETRA); letra("¡SPLASH!", 215, 540, 330, pop(e), -.05, **CAL)

    def edificio(t):
        d = t - T[15]; u = t - T[16]; k = ss(-.35, .15, u); z = 1.0 + 3.3 * k; c = Cam(-150 * k, 262 * k, z, .01 * sen(t * 2)); liso("#2A1B5E", "#7A3FA6", BLA, t, modo=2.); piso(c, 345, hx("#4A3A6E")); pieza(c, caja(-470, -600, 440, 345), hx("#F0B27A"), 13); C_ = [hx(q) for q in ("#FFD66B", "#FF9FB0", "#8FD9F5", "#B9E08A")]
        for i in range(4): y = 345 - 236 * i; pieza(c, caja(-445, y - 218, 415, y - 12), C_[i], 8)
        X = 250; linea(c, V((X, -600), (X, 900)), 118); linea(c, V((X, -600), (X, 900)), 96, GRIS); linea(c, V((X, -600), (X, 900)), 74, ADEN)
        for i in range(4):
            y = 345 - 236 * i - 14; q = curva(V((-150, y - 72), (-150, y - 30), (-105, y - 14), (-62, y - 34), (-30, y - 84), (30, y - 70), (X, y - 40)), 8); linea(c, q, 42); linea(c, q, 28, LOZA); linea(c, q, 15, ADEN); m = (q[:, 1] > y - 42) & (q[:, 0] < -40); pieza(c, cinta(q[m], 7.5), AGUA, 0)
            pieza(c, V((-215, y - 118), (-85, y - 118), (-122, y - 62), (-178, y - 62)), LOZA, 7); pieza(c, caja(-228, y - 130, -72, y - 112, 6), LOZA, 6); pieza(c, caja(-262, y - 200, -212, y - 70, 8), LOZA, 7)
            if i: persona(c, -345, y - 130, 40, (2, 4, 1)[i - 1], t + i, largo=2.0, boca=.5, mx=.4)
            else: persona(c, -345, y - 130, 40, 0, t, largo=2.0, boca=.6 if u < 0 else .3, mx=.8, my=.3, nz=1.4)
        k > .3 and [ojazo(c, V((-107 + 8 * q, 345 - 14 - 31))[0], 7.5, 0, -.3, 1.1, .55, 2) for q in (-1, 1)]
        for i in range(7): v = (t * .75 + i / 7) % 1; caca(c, X, -620 + 1050 * v, 30, t + i, boca=.8, giro=.3 * sen(t * 8 + i))
        for i in range(4): y = 345 - 236 * i - 14; olor(c, X - 60 - 28 * abs(sen(t * 6 + i)), y - 62, 24, t + i, "risa", -.9, 0, galera=False)
        cerrar(t, sac=.010 * exp(u), vel=.5 * sen(pi * k), fl=destello(d, .04)); letra("TU NARIZ", 74, 270, 1282, pop(d - .15), -.05, sale(k, 0, .2), **LETRA); letra("LOS VECINOS", 130, 540, 300, pop(d - 1.2), -.03, sale(k, 0, .2), **CAL)
        if u > .1: letra("¡ESTE!", 230, 540, 330, pop(u - .1), -.06, **CAL); flechita(Cam(0, 0, 1.), V((-55, -30 + 18 * sen(t * 11)))[0], pop(u - .15), 0, 1.2)

    def final(t):
        d = t - T[17]; h = t - FIN
        if h > -.14: return gancho(h)
        c = Cam(0, 0, 1.03 + .1 * d); bano(c, t); inod(c, -130, 345, 215, t); persona(c, 310, -20, 115, 0, t, largo=2.3, boca=.9, mx=-.5, ab=1.1, giro=.05 * sen(t * 9)); f = marco(-130, 345, 215); par_ojos(c, marco(-130, 345 - 215 * .95, 100), 100, 7, .34, -.1, .24, .8, 0, 1., .5); p = c([(120, 335)])[0]; neo("J", 47.6 * 24 + (t * 26) % 40, p[0], p[1] - 24 * abs(sen(t * 8)), 190 * c.z, .06 * sen(t * 9)); cerrar(t, fl=destello(d, .04)); letra("¡GRACIAS, AGUA!", 125, 540, 330, pop(d - .05), -.04, **LETRA)

    return [(0, gancho), (T[1] - .06, pozo), (T[3] - .06, lejos), (T[4] - .06, barrio), (T[5] - .06, tapa), (T[7] - .06, relojero), (T[9] - .06, corte), (T[12] - .06, tapon), (T[13] - .06, vacas), (T[15] - .06, edificio), (T[17] - .06, final)]


def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, prrt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.prrt
    pon(p, plop(300, .25), .12, .6); pon(p, boing(210, .5), .32, .35); pon(p, bum(.5, 120, 40), 1.55, .9); [pon(p, vocecita(260 + 60 * (i % 3), .3, r, 1.3), 1.6 + .35 * i, .14, (-1) ** i * .5) for i in range(4)]; [pon(p, bum(.25, 110, 50), 1.72 + .35 * i, .5) for i in range(4)]
    [pon(p, desliza(180 + 15 * i, 230 + 20 * i, .12), T[1] + .1 + .15 * i, .12) for i in range(6)]; pon(p, prrt(.4, 100, 150), CAEPOZO - .38, .3); pon(p, plop(190, .3), CAEPOZO + .15, 1.); pon(p, desliza(240, 620, .4), T[2] + .25, .16); [pon(p, R.tic(True), T[2] + .75 + .13 * i, .4) for i in range(3)]; pon(p, vocecita(300, .5, r, 1.3), T[2] + .55, .25)
    pon(p, plop(260, .2), T[3] + .3, .6); pon(p, soplo(1.7, 300, 2600, .5), T[3] + .3, .5); R.tada(p, T[3] + 1.55, (72, 76, 79), .16)
    [pon(p, prrt(.3, 80 + 12 * i, 140 + 10 * i, i + 1), T[4] + .1 + .24 * i, .18, (-1) ** i * .5) for i in range(6)]; R.golpe(p, T[4] + 1.55, .9); pon(p, soplo(.9, 200, 3000, .3), T[4] + 1.55, .5); [pon(p, vocecita(300 + 50 * i, .3, r, 1.4), T[4] + 1.65 + .1 * i, .12) for i in range(5)]
    pon(p, R.crac(), TAPAZO, .8); pon(p, bum(.4, 130, 50), TAPAZO, .9); R.tada(p, TAPAZO + .08, (72, 76, 79, 84), .15); [pon(p, bum(.1, 200, 110), T[6] + .06 * i, .35) for i in range(8)]; R.golpe(p, T[6] + .55, 1.1); pon(p, prrt(.7, 80, 190, 5), T[6] + .57, .45)
    [pon(p, R.tic(i % 2), T[7] + .2 * i, .28, .5 * (-1) ** i) for i in range(20)]; pon(p, campana(660, .9), T[7] + .1, .25); pon(p, desliza(260, 900, .35), DOBLA - .1, .3); pon(p, R.crac(), DOBLA, .8); pon(p, boing(140, .7), DOBLA + .05, .6)
    pon(p, bum(.2, 180, 80), T[9] + .3, .7); pon(p, soplo(1.4, 500, 3200, .3), T[9] + .35, .9); R.glu(p, T[9] + .6, 12, r, .28); pon(p, plop(420, .2), T[10] + .1, .7); pon(p, vocecita(620, .3, r, 1.3), T[10] + .25, .22)
    [pon(p, vocecita(280 + 40 * i, .25, r, 1.3), T[11] + .1 + .25 * i, .14) for i in range(4)]; pon(p, boing(160, .8), CHOQUE, .8); pon(p, bum(.5, 130, 45), CHOQUE, .9); pon(p, vocecita(420, .3, r, .6), CHOQUE + .1, .3)
    pon(p, plop(180, .35), T[12] + .02, 1.); [(pon(p, R.tic(True), a, .6), pon(p, soplo(.4, 700, 3000, .3), a, .5), pon(p, plop(300 + 70 * i, .2), a + .16, .8)) for i, a in enumerate(APRIETA)]
    pon(p, campana(880, .5), T[13] + .05, .2); [pon(p, prrt(.25, 90 + 20 * i, 130, i + 3), T[13] + .45 + .25 * i, .2) for i in range(3)]; pon(p, R.snif(.35), T[13] + 1.0, .5); pon(p, soplo(.9, 400, 3600, .25), BALDE - .1, 1.); R.glu(p, BALDE + .15, 9, r, .28); [pon(p, vocecita(500 + 80 * i, .25, r, .7), BALDE + .1 + .08 * i, .14) for i in range(3)]
    [pon(p, plop(200 + 40 * (i % 3), .16), T[15] + .2 + .33 * i, .3) for i in range(9)]; pon(p, soplo(.5, 300, 4000, .8), T[16] - .4, .5); pon(p, campana(1320, .8), T[16] + .1, .3); R.tada(p, T[17] + .05, (76, 79, 84), .15)


if __name__ == "__main__": motor.correr(__file__, "inodoro", FIN, VEL, VOZ, planos, efectos, calla=[(1.5, 1.9), (TAPAZO + .5, T[6] + 1.1), (DOBLA - .4, DOBLA + .4), (CHOQUE - .1, CHOQUE + .4), (BALDE - .1, BALDE + .4)])
