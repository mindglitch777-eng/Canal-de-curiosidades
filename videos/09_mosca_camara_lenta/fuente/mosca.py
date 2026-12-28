"""Corto 09, "La mosca que te ve venir": tu manotazo, en la cámara lenta de una mosca. Uso: ver motor.py."""
import sys, motor
if sys.argv[1:2] and sys.argv[1] in ("prueba", "tramo"): from piezas import *
VEL = 1.12
VOZ, T, F, FIN = motor.encadena("mosca", VEL, .13, {2: .05, 3: .45, 5: .2, 6: .1, 7: .15, 12: .15, 16: .2, 19: .15, 21: .95, 22: .55}, t0=.12, cola=.1)
PAF, CRASH = T[2] + .10, T[21] - .70


def planos():
    OJO, OJO2, CUE, ALA, PIEL, MANGA, CAL2 = map(hx, ("#F0405E", "#FF7A8E", "#5B6390", "#D6F3FF", "#FFDDBE", "#2FB88A", "#7D5BE0"))

    def mosca(c, x, y, r, t, mx=0., my=0., ab=1., boca=.1, vuela=0., giro=0., sx=1., sy=1., mate=False, lentes=0., casco=False, zapas=False, enojo=0., risa=False, codo=0.):
        """La mosca de frente. vuela: 0 alas quietas, 1 aleteando. y: donde apoya las patas."""
        f = marco(x, y, r, giro, sx, sy); w = max(3., r * .05); g = lambda a, b: uno(f, a, b); al = sen(t * 95) * vuela
        for s in (-1, 1): P = rot(circ(0, -.80, .36, 30, ry=.80), s * (.95 + .45 * al)) + (s * .20, -1.0); pieza(c, f(P), ALA, w); linea(c, f(rot(V((0, -.2), (0, -1.35)), s * (.95 + .45 * al)) + (s * .20, -1.0)), w * .5, hx("#9CCBE8"))
        for i, (a, b) in enumerate(((.55, .0), (.95, .02), (1.30, -.06))):
            for s in (-1, 1):
                q = .07 * sen(t * 12 + i * 2 + s) * (1 if zapas else .3) + (.22 * vuela); p = (s * a, b + q * (1 if vuela else abs(sen(t * 14 + i * 1.7 + s)) * -1.6 if zapas else 0)); linea(c, f(V((s * .35, -.62 + .1 * i), (s * (a + .12), -.52 + .10 * i), p)), w * 1.7); zapas and pieza(c, f(np.vstack([circ(p[0] + s * .06, p[1], .17, 12, pi, 2 * pi, ry=.15), [(p[0] + s * .06 + .17, p[1] + .05), (p[0] + s * .06 - .17, p[1] + .05)]])), (ROJO, AMA, TUR)[i], w * .7)
        pieza(c, f(circ(0, -.72, .62, 40, ry=.60)), CUE, w); [linea(c, f(circ(0, -.72 + .17 * i, .50 - .06 * i, 14, .5, pi - .5, ry=.26)), w * .8, hx("#39406B")) for i in range(2)]
        for s in (-1, 1): linea(c, f(curva(V((s * .12, -1.75), (s * .16, -2.05), (s * .34, -2.16)))), w * 1.4)
        pieza(c, f(circ(0, -1.32, .60, 40, ry=.50)), CUE, w)
        for s in (-1, 1):
            pieza(c, f(circ(s * .46, -1.44, .47, 36, ry=.53)), OJO, w); [pieza(c, f(circ(s * .46 + .15 * (i - 2) + (.075 if j % 2 else 0), -1.44 + .14 * (j - 2.5), .045, 8)), OJO2, 0) for i in range(5) for j in range(6) if ((.15 * (i - 2) + .075 * (j % 2)) / .38) ** 2 + ((.14 * (j - 2.5)) / .44) ** 2 < 1]
            pieza(c, f(circ(s * .46, -1.40, .27, 26, ry=.29 * max(.1, ab))), BLA, w * .7); ab > .2 and (pieza(c, f(circ(s * .46 + .12 * mx, -1.40 + .12 * my * ab, .13, 16, ry=.13 * min(1, ab * 1.2))), TINTA, 0), pieza(c, f(circ(s * .46 + .12 * mx - .04, -1.45 + .12 * my * ab, .04, 8)), BLA, 0))
            (enojo or risa) and ceja(c, *g(s * .46, -1.86), .24 * r, giro + s * (-.35 * enojo + .25 * risa), w * 1.6)
        boca_(c, marco(*g(0, -1.05), r, giro, sx, sy), w, .05, boca, .17)
        if lentes > 0:
            d = -1.44 - 1.2 * (1 - lentes); linea(c, f(V((-.80, d - .14), (.80, d - .14))), w * 2.2); [pieza(c, f(V((s * .08, d - .22), (s * .86, d - .22), (s * .78, d + .18), (s * .45, d + .32), (s * .16, d + .18))), TINTA, w) for s in (-1, 1)]; [pieza(c, f(V((s * .46 - .2, d - .13), (s * .46 - .04, d - .13), (s * .46 - .14, d + .14), (s * .46 - .25, d + .08))), hx("#7C6BD8"), 0) for s in (-1, 1)]
        if casco: pieza(c, f(np.vstack([circ(0, -1.80, .62, 26, pi, 2 * pi, ry=.50)])), AMA, w); pieza(c, f(caja(-.74, -1.86, .74, -1.72, .06)), AMA, w)
        if mate:
            m = marco(*g(.92, -.92 - .12 * codo), r * .55, .06 * sen(t * 4)); linea(c, V(g(.5, -.7), g(.8, -.62), m(V((-.3, .3)))[0]), w * 2); linea(c, V(m(V((.05, -.3)))[0], m(V((-.55, -1.0)))[0], g(.12, -1.02)), w * 2.6); linea(c, V(m(V((.05, -.3)))[0], m(V((-.55, -1.0)))[0], g(.12, -1.02)), w * 1.2, hx("#E8EDFF")); pieza(c, m(curva(V((-.42, -.42), (-.55, .1), (-.28, .55), (.28, .55), (.55, .1), (.42, -.42), (-.42, -.42)), 6)), hx("#8A4B2D"), w); pieza(c, m(circ(0, -.42, .42, 20, ry=.13)), hx("#5FA83A"), w * .8)

    def manota(c, x, y, s, giro=0., piel=PIEL, dedos=0., manga=MANGA, largo=9.):
        """Mano abierta vista de palma; apunta hacia arriba con giro 0. (x, y): centro de la palma."""
        f = marco(x, y, s, giro); w = max(6, s * .07); linea(c, f(V((0, 1.2), (0, largo))), s * 1.25 + 2 * w); linea(c, f(V((0, 1.2), (0, largo))), s * 1.25, manga); pieza(c, f(caja(-.72, .82, .72, 1.25, .12)), BLA, w)
        for i, (a, l) in enumerate(((-.30, 1.0), (-.10, 1.2), (.10, 1.15), (.32, .92))): b = a * (1 + dedos); P = f(rot(V((0, -.45), (0, -.55 - l)), b) + (-.52 + .35 * i, .0)); linea(c, P, s * .36 + 2 * w); linea(c, P, s * .36, piel)
        P = f(V((-.5, .45), (-1.15, -.05), (-1.35, -.45))); linea(c, P, s * .38 + 2 * w); linea(c, P, s * .38, piel); pieza(c, f(caja(-.74, -.72, .74, .98, .34)), piel, w); linea(c, f(V((-.5, -.55), (.5, -.55))), s * .34, piel); linea(c, f(V((-.48, .42), (-.74, .24))), s * .33, piel)
        O = mez(piel, OSC, .35); linea(c, f(curva(V((-.45, .05), (-.05, .12), (.50, -.12)))), w * .7, O); linea(c, f(curva(V((-.40, -.18), (.05, -.12), (.45, -.36)))), w * .7, O)

    def mesa(c, t, y=300, pared=("#FFD98A", "#FFE2A3")):
        cuarto(c, t, *pared, "#C97F4A", 2000); pieza(c, caja(-900, y, 900, y + 62), hx("#E3A868"), 12); pieza(c, caja(-900, y + 62, 900, 2600), hx("#C98350"), 10); [linea(c, V((-900, y + 170 + 150 * i), (900, y + 170 + 150 * i)), 6, hx("#A8683C")) for i in range(6)]
    def taza(c, x, y, s, roto=0., t=0.):
        """La taza de mamá; roto: segundos desde el golpe (0 = sana)."""
        if not roto:
            f = marco(x, y, s); linea(c, f(circ(.62, -.55, .34, 18, -1.5, 1.6)), s * .20 + 14); linea(c, f(circ(.62, -.55, .34, 18, -1.5, 1.6)), s * .20, ROSA); pieza(c, f(V((-.62, -1.15), (.62, -1.15), (.52, 0), (-.52, 0))), ROSA, 10); pieza(c, f(circ(0, -1.15, .62, 30, ry=.15)), hx("#7A3A20"), 9); corazon(c, *uno(f, 0, -.42), s * .26, 0, BLA, 6); return
        for i in range(8): a = -pi * (i + .5) / 8; v = 1 - math.exp(-roto * 5); X, Y = x + 330 * v * cos(a) * (1 + .3 * (i % 2)), min(y - 18, y - 60 + 380 * v * sen(a) + 900 * roto * roto); pieza(c, rot(V((-.32, -.22), (.30, -.30), (.22, .26), (-.18, .30)) * s, i + 6 * min(roto, .6)) + (X, Y), ROSA if i % 3 else BLA, 9)
    def mira(c, x, y, r, col=ROJO): P = circ(x, y, r, 50); P = np.vstack([P, P[:1]]); linea(c, P, 26); linea(c, P, 13, col); [(linea(c, V((x + r * .55 * a, y + r * .55 * b), (x + r * 1.35 * a, y + r * 1.35 * b)), 26), linea(c, V((x + r * .55 * a, y + r * .55 * b), (x + r * 1.32 * a, y + r * 1.32 * b)), 13, col)) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]

    # ---------------------------------------------------------------- planos
    def gancho(t):
        """La mano levantada y la mosca lo más tranquila. t negativo: cierre del bucle."""
        e = t - PAF; z = 1.0 + .10 * ss(0, PAF, t); c = Cam(0, 40 * ss(0, 1.2, t), z, .012 * sen(t * 2)); mesa(c, t); k = ss(-.05, .0, e); sube = ss(.30, .62, e); ten = ss(.2, 1.2, t) * (e < 0)
        y = -425 - 45 * ten + 6 * sen(t * 47) * ten + 655 * k - 470 * sube; pieza(c, circ(0, 318, 200 + 50 * k - 60 * ten, 36, ry=26), hx("#A8683C"), 0)
        if e < -.03: mosca(c, 0, 305, 128, t, mx=.35 * sen(t * 2.3), my=-.2 if t < .7 else -.9, ab=1. if t < .7 else .75, boca=.1, risa=t > .7)
        elif e > .34: mosca(c, 285, 120 - 90 * ss(.34, .5, e) + 14 * sen(t * 9), 84, t, vuela=1., mx=-.8, my=.2, boca=.8, risa=True, giro=.12 * sen(t * 8))
        manota(c, 0, y, 185, pi + .06 * sen(t * 3) * (e < 0), dedos=.1 + .5 * k)
        if e > 0: polvo(c, 0, 300, e, 220, 9)
        cerrar(t, sac=.036 * exp(e, 7) + .003 * ten, vel=.6 * exp(e, 8), fl=destello(e, .04)); letra("CHAU, MOSCA", 160, 540, 300, pop(t - .1) if t > 0 else 0, -.04, sale(t, T[1] - .1, T[1]), **CAL); letra("VOS:", 170, 540, 300, pop(t - T[1]), -.03, sale(e, -.06, 0), **LETRA); letra("¡PAF!", 290, 540, 330, pop(e), -.08 + .04 * sen(t * 45), sale(e, .55, .65), **CAL); letra("¿EH?", 200, 540, 330, pop(e - .62), .05, **LETRA)

    def lenta(t):
        """El mismo golpe, visto por la mosca."""
        d = t - T[3]; u = t - T[4]; k = min(1, max(0, d / (F[4] - T[3] + .15))); c = Cam(0, 0, 1.0 + .03 * d, .01 * sen(t)); mesa(c, t, 300, ("#6C7BD8", "#7988E2")); y = -640 + 560 * k; pieza(c, circ(0, 318, 120 + 200 * k, 36, ry=26), hx("#8A5530"), 0)
        co = ss(2.0, 2.9, d); mosca(c, 330 * co * 1.0, 305 - 60 * sen(pi * co), 125, t, mx=.0 if d < .7 else -.2, my=-.9 if .5 < d < 1.1 or d > 1.8 else .1, ab=.55 if d < 2 else .8, boca=.0, mate=True, codo=sen(t * 3), risa=True, giro=.08 * sen(t * 9) * (0 < co < 1)); manota(c, -40 * co, y, 230, pi + .02 * sen(t), dedos=.3)
        for i in range(3): r = 330 + 80 * i; linea(c, circ(0, y + 80, r, 14, -.35 + pi, .0 + pi + .05), 9, BLA); linea(c, circ(0, y + 80, r, 14, -.05, .35), 9, BLA)
        cerrar(t, fl=destello(d, .05, (.7, .8, 1.))); letra("LA MOSCA:", 135, 540, 300, pop(d), -.03, sale(u, -.05, 0), **LETRA); n = int(max(0, u) * 4.2)
        if u > 0: letra("PA" + "A" * min(8, n) + ("F" if u > 1.85 else ""), 230, 540, 320, min(1, pop(u)), .02 * sen(t * 4), **CAL)

    def ojos_(t):
        d = t - T[5]; e = d - .95
        if e < 0: z = .95 + 1.9 * ss(0, .95, d) ** 1.5; c = Cam(110 * ss(0, .9, d), -170 * ss(0, .9, d) - 30, z); liso("#6C4BD0", "#E0527A", AMA, t, 1.2); mosca(c, 0, 290, 250, t, mx=.6 * sen(t * 9), my=.3 * cos(t * 7), ab=1.15, boca=.3); cerrar(t, vel=.5 * ss(.3, .9, d), fl=destello(d, .04)); letra("¡QUÉ OJAZOS!", 145, 540, 300, pop(d - .1), -.04, sale(e, -.15, -.05), **CAL); return
        c = Cam(0, 0, 1.0 + .015 * e); liso("#FF9A3C", "#C2308F", AMA, t, .5); n = [1, 4]
        for j, (yy, m, col) in enumerate(((-205, 2, CIELO), (150, 8, hx("#B9E08A")))):      # el mismo instante: 2 cuadros contra 8
            en = pop(e - .1 - .35 * j, 14); pieza(c, caja(-475, yy - 140, 475, yy + 140, 20) * (max(.01, en), 1), hx("#2A2150"), 11); 
            if en < .5: continue
            L = 900 / m; ac = int((e * 5.5) % m) if j else int((e * 5.5 / 4) % m)
            for i in range(m):
                x0 = -450 + L * i; pieza(c, caja(x0 + 5, yy - 100, x0 + L - 5, yy + 100, 8), col if i <= ac else mez(col, TINTA, .55), 6); u = (i + .5) / m * 1.0
                if i <= ac: q = min(1., (i + .5) / m); s = min(L * .30, 62); manota(c, x0 + L / 2, yy - 62 + 88 * q, s * .62, pi, largo=1.35)
            [pieza(c, caja(-460 + 58 * i, yy + s * 121 - 9, -430 + 58 * i, yy + s * 121 + 9, 4), BLA, 0) for i in range(17) for s in (-1, 1)]
        q1, q2 = c(V((0, -385), (0, -28))); cerrar(t, sac=.010 * exp(e - .45), fl=destello(e, .04)); letra("VOS", 100, 540, q1[1], pop(e - .15), -.03, **LETRA); letra("LA MOSCA", 100, 540, q2[1], pop(e - .5), .02, **LETRA); letra("HASTA x4", 190, 540, 300, pop(t - T[5] - 2.0), -.05, **CAL)

    def edificio(t):
        d = t - T[6]; k = ss(.4, 3.2, d); c = Cam(0, 0, 1.0 + .03 * d, .01 * sen(t * 2)); liso("#FFB86B", "#FF7A8E", BLA, t, modo=0.); [(pieza(c, caja(x - 80, 330 - h, x + 80, 330), q, 10), [pieza(c, caja(x - 52 + 62 * a, 330 - h + 40 + 80 * b, x - 14 + 62 * a, 330 - h + 86 + 80 * b, 4), AMA, 6) for a in (0, 1) for b in range(int((h - 60) / 80))]) for x, h, q in ((-430, 300, CAL2), (-250, 420, TUR), (440, 520, ROSA))]; piso(c, 330, hx("#5A5F8A")); [pieza(c, caja(-900 + 240 * i, 445, -760 + 240 * i, 470), AMA, 0) for i in range(9)]
        an = -.12 - .95 * k; f = marco(330, 380, 100, an); pieza(c, f(caja(-1.35, -7.4, 1.35, 1.0, .1)), MANGA, 13); [pieza(c, f(caja(-1.0 + .75 * a, -3.9 + .95 * b, -.5 + .75 * a, -3.3 + .95 * b, .05)), AMA, 7) for a in range(3) for b in range(5)]        # vos, hecho edificio
        h = uno(f, 0, -5.6); persona(c, *h, 165, 5, t, giro=an * .9, boca=.9, ab=.8, mx=-.6, my=.6, largo=1.2); pieza(c, f(caja(-1.45, -4.5, 1.45, -4.2, .05)), BLA, 9)
        mosca(c, -235, 392, 82, t, mx=.7, my=-.7, ab=.6, boca=0., mate=True, codo=sen(t * 3), risa=True); [pieza(c, circ(150 - 40 * i, 385 + 10 * (i % 2), 22 + 9 * sen(t * 5 + i), 14), hx("#E8D8C0"), 6) for i in range(5)]
        cerrar(t, sac=.004 * k, fl=destello(d, .04)); letra("CRIIIIIC...", 165, 540, 300, pop(d - .15), .03 * sen(t * 3), sale(d, 1.6, 1.75), **LETRA); letra("DESPACITO", 165, 540, 300, pop(d - 1.8), -.04, **CAL)

    def tiempo(t):
        d = t - T[7]; m = t - T[8]; v = t - T[9]; p_ = t - T[10]; q = t - T[11]
        if m < 0:                            # reposera
            c = Cam(0, 0, 1.02 + .08 * d); patio(c, t, rayos=.5, pasto=ARENA); K.sol(c, 330, -330, 105, t, -.5, .6, .4, 0.); linea(c, V((-300, 330), (-120, 235), (190, 235), (330, -20)), 56); linea(c, V((-300, 330), (-120, 235), (190, 235), (330, -20)), 34, TUR); [linea(c, V((a, 240), (b, 350)), 22) for a, b in ((-90, -160), (150, 230))]; mosca(c, 30, 235, 165, t, giro=.32, lentes=1., boca=.05, mate=True, codo=sen(t * 3)); cerrar(t, fl=destello(d, .04)); letra("RELAX", 230, 540, 310, pop(d - .05), -.05, **LETRA); return
        if v < 0:                            # te mira
            c = Cam(0, -150, 1.5 + .5 * m); liso("#6C4BD0", "#E0527A", AMA, t, 2.); mosca(c, 0, 230, 260, t, mx=0, my=-.1, ab=.55 + .7 * ss(.1, .2, m), boca=0., enojo=.0, risa=False); cerrar(t, vel=.4, sac=.008 * exp(m), fl=destello(m, .04)); letra("TE VI", 250, 540, 330, pop(m - .08), -.05, **CAL); return
        if p_ < 0:                           # pizarrón
            c = Cam(0, 0, 1.0 + .05 * v); cuarto(c, t, "#FFD98A", "#FFE2A3"); pieza(c, caja(-460, -400, 460, 90, 14), MADERA, 12); pieza(c, caja(-425, -365, 425, 55), hx("#2C6E5A"), 9); s = min(1, v / .8); P = curva(V((330, -300), (150, -260), (0, -150), (-60, 0)), 14); P = P[:max(2, int(len(P) * s))]; linea(c, P, 12, BLA); manota(c, 335, -285, 38, -2.3, piel=BLA, manga=hx("#2C6E5A"), largo=1.3); pieza(c, circ(-60, 5, 20, 14), ROJO, 6)
            if s > .7: P = curva(V((-75, 0), (-200, -120), (-330, -20)), 12); linea(c, P[:max(2, int(len(P) * min(1, (s - .7) / .3)))], 12, AMA); s >= 1 and pieza(c, estrella((-335, -5), 38, 5, 2, 0, .45), AMA, 6)
            mosca(c, -110, 385, 120, t, mx=.7, my=-.7, casco=True, boca=.5); linea(c, V((-10, 290), (60, 230), (30, 60)), 20); linea(c, V((-10, 290), (60, 230), (30, 60)), 9, NAR); qs = [c([z])[0] for z in ((-250, -300), (210, -40))]; cerrar(t, fl=destello(v, .04)); letra("ÁNGULO = 47°", 58, *qs[0], pop(v - .15), 0, **LETRA); letra("v = LENTÍSIMO", 58, *qs[1], pop(v - .4), 0, **LETRA); letra("CALCULA...", 165, 540, 290, pop(v), -.03, **CAL); return
        if q < 0:                            # las patitas
            c = Cam(0, 120, 1.25 + .15 * p_, .03 * sen(t * 8)); liso("#3FD9D2", "#7D5BE0", AMA, t, 1.5); piso(c, 330, hx("#E3A868")); [pieza(c, circ(-350 + 175 * i, 380 + 26 * (i % 2), 60, 20, ry=20), hx(("#FF9FB0", "#FFE14D", "#8FD9F5")[i % 3]), 0) for i in range(5)]; mosca(c, 0, 325, 225, t, mx=.2 * sen(t * 6), my=.9, zapas=True, boca=.4, giro=.06 * sen(t * 14), sy=1 + .05 * sen(t * 28)); cerrar(t, fl=destello(p_, .04)); letra("TIC TAC TIC", 150, 540, 300, pop(p_) * (1 + .03 * sen(t * 28)), .03 * sen(t * 14), **LETRA); return
        c = Cam(0, 0, 1.0 + .06 * q); liso("#1F2A6B", "#C2308F", AMA, t, 2.4); r = 285 * pop(q + .03); pieza(c, caja(-45, -350, 45, -240, 10), GRIS, 12); pieza(c, circ(0, 60, r, 60), ORO, 14); pieza(c, circ(0, 60, r * .84, 60), BLA, 10); [linea(c, V((r * .72 * cos(a), 60 + r * .72 * sen(a)), (r * .80 * cos(a), 60 + r * .80 * sen(a))), 11) for a in np.linspace(0, 2 * pi, 10, endpoint=False)]; a = -pi / 2 + .628 * min(1, q / .3); pieza(c, np.vstack([[(0, 60)], circ(0, 60, r * .70, 10, -pi / 2, a + 1e-3)]), ROJO, 6); linea(c, V((0, 60), (r * .70 * cos(a), 60 + r * .70 * sen(a))), 18); mosca(c, 290, 385, 88, t, mx=-.6, lentes=ss(.3, .5, q), boca=.4)
        cerrar(t, sac=.014 * exp(q), fl=destello(q, .05)); letra("0,1 SEGUNDO", 160, 540, 290, pop(q), -.04, **CAL)

    def saltos(t):
        """Le pegás de un lado y salta para el otro."""
        lado = 1 if t < T[14] else -1; a0, a1 = (T[12], T[13]) if lado > 0 else (T[14], T[15]); d = t - a0; e = t - a1; c = Cam(0, 0, 1.03 + .03 * d, .015 * lado * sen(d * 3)); mesa(c, t, 300, ("#8FE0C0", "#9FEACC") if lado > 0 else ("#FF9FB0", "#FFB0BE")); k = 1 - math.exp(-max(0, e) * 9); x = -360 * k * lado; y = 300 - 330 * k * (1 - .25 * k) - 10 * sen(t * 12) * k
        hx_ = lado * (720 - 330 * ss(0, .45, d) - 420 * ss(-.05, .06, e)); manota(c, hx_, 150 + 120 * ss(-.05, .06, e), 150, -lado * (pi / 2 + .45 * (1 - ss(-.05, .06, e))), dedos=.2)
        for i in range(3): e > 0 and k < .97 and linea(c, V((x + lado * (90 + 60 * i), y - 60 + 50 * i), (x + lado * (230 + 60 * i), y - 20 + 55 * i)), 10, BLA)
        mosca(c, x, y, 112, t, mx=.9 * lado, my=-.1, vuela=1. * (e > 0), ab=.75 if e < 0 else 1., boca=.1 if e < 0 else .9, giro=-.35 * lado * k * exp(e, 2), risa=e > 0)
        cerrar(t, sac=.018 * exp(e), fl=destello(d, .04)); letra("DE ADELANTE" if lado > 0 else "DE ATRÁS", 140, 540, 300, pop(d), -.03 * lado, sale(e, -.05, 0), **LETRA); letra("¡PARA ATRÁS!" if lado > 0 else "¡PARA ADELANTE!", 145, 540, 300, pop(e), .04 * lado, **CAL)

    def trampa(t):
        d = t - T[16]; u = t - T[17]; v = t - T[18]
        if u < 0: c = Cam(0, 0, 1.05 + .15 * d); liso("#5B3FA8", "#E0527A", BLA, t, 1.2); persona(c, 0, 90, 250, 5, t, boca=.5, mx=.4 * sen(t * 6), my=-.8, enojo=.8, ab=.8); q = pop(d - .08); pieza(c, circ(0, -330, 82 * q, 30), AMA, 11); pieza(c, caja(-36 * q, -262, 36 * q, -215, 8), GRIS, 9); [linea(c, V((118 * cos(a), -330 + 118 * sen(a)), (165 * cos(a), -330 + 165 * sen(a))), 13, AMA) for a in np.linspace(-pi, 0, 7)]; cerrar(t, fl=destello(d, .04)); return
        c = Cam(0, 0, 1.0 + .03 * u); mesa(c, t); k = ss(-.05, .25, v); taza(c, -345, 300, 150); mosca(c, 200, 300, 112, t, mx=-.4, my=-.2, ab=.9, boca=.2 if v < .4 else .5); xs, ys = -95, 200
        if v > 0:                            # el lugar adonde va a saltar
            q = pop(v - .15); P = curva(V((150, 100), (90, -30), (-40, -40), (xs, ys - 105)), 10); [linea(c, P[i:i + 3], 15, AMA) for i in range(0, int(len(P) * min(1, v / .5)) - 3, 5)]; [linea(c, circ(xs, ys, 95 * q, 6, a, a + .32), 12, BLA) for a in np.arange(0, 6.28, .628)]
        mx_, my_ = 200 + (xs - 200) * k, 180 + (ys - 180) * k; mira(c, mx_, my_, 125 * (1 + .25 * exp(u, 7) + .08 * sen(t * 9)), ROJO if v < .1 else VERDE)
        if .35 < u and v < 0: s = pop(u - .35); [(linea(c, rot(V((-150, 0), (150, 0)) * s, a) + (200, 180), 52), linea(c, rot(V((-150, 0), (150, 0)) * s, a) + (200, 180), 28, ROJO)) for a in (.785, -.785)]
        cerrar(t, sac=.012 * exp(u - .35) + .010 * exp(v - .15), fl=destello(u, .04)); letra("A ELLA NO", 175, 540, 300, pop(u - .3), -.04, sale(v, -.05, 0), **CAL); q = c([(xs, ys + 5)])[0]; letra("¡ACÁ!", 200, 540, 300, pop(v - .2), .04, **LETRA)

    def intento(t):
        d = t - T[19]; u = t - T[20]; e = t - CRASH
        if u < 0: c = Cam(0, 0, 1.0 + .25 * d); liso("#C22F4F", "#2A1B5E", AMA, t, .8); persona(c, 0, 60, 300, 5, t, boca=-.6, enojo=1., ab=.5, my=.4, pup=.42); [gota(c, s * 250, -140 + 260 * ((t * 1.1 + s * .3) % 1), 24) for s in (-1, 1)]; cerrar(t, sac=.004, fl=destello(d, .04)); letra("AHORA SÍ", 185, 540, 260, pop(d), -.04, **CAL); return
        k = ss(-.06, 0, e); c = Cam(-60 * ss(0, 1.2, u), 60 * ss(0, 1.2, u), 1.0 + .18 * ss(0, CRASH - T[20], u), .01 * sen(t * 3)); mesa(c, t); taza(c, -330, 300, 165, max(0, e), t); sm = ss(0, .8, u); mosca(c, 215, 300 - 260 * ss(0, .2, e), 108, t, vuela=1. * (e > 0), mx=-.7, my=-.5 * (e < 0), ab=.8, boca=.1 if e < 0 else .9, risa=True)
        mano_y = -300 - 40 * sm + 5 * sen(t * 47) * sm + 520 * k - 0; X = 200 - 530 * ss(.05, .85, u); mira(c, X, 190, 105 * (e < 0) + .1, VERDE) if e < 0 else None; manota(c, X, mano_y - 170 * ss(.35, .7, e), 170, pi + .05 * sen(t * 5) * (e < 0), dedos=.1 + .5 * k)
        if e > 0: [gota(c, -330 + (i - 4) * 70 * (1 + e), 240 - 520 * e + 900 * e * e, 20, hx("#7A3A20")) for i in range(9)]
        cerrar(t, sac=.034 * exp(e, 6) + .003 * sm * (e < 0), vel=.6 * exp(e, 7) + .3 * sm * (e < 0), fl=destello(u, .04) if e < 0 else destello(e, .05)); letra("UN POQUITO MÁS...", 110, 540, 290, pop(u), .015 * sen(t * 20), sale(e, -.06, 0), **LETRA); letra("¡CRASH!", 250, 540, 320, pop(e), -.07 + .04 * sen(t * 40), **CAL)

    def mama(t):
        d = t - T[21]; u = t - T[22]; h = t - FIN
        if h > -.16: return gancho(h)
        c = Cam(0, 0, 1.0 + .05 * d + .10 * ss(.55, .8, d), .01 * sen(t * 2)); cuarto(c, t, "#6C7BD8", "#7988E2", "#B9744A"); s = ss(.45, .7, d); y = 95 - 25 * s; pieza(c, caja(-10, -380, 420, 332, 10), hx("#F6E3B8"), 13); persona(c, 205, -5, 150, 0, t, largo=2.2, boca=-.8 if u < 0 else .95, enojo=1., ab=1., pup=.42, mx=-.9, my=.3, giro=.03 * sen(t * 30)); f = marco(205, -5, 150)
        for s_ in (-1, 1): tubo(c, f(V((s_ * .85, 1.15), (s_ * 1.55, 1.7), (s_ * .85, 2.15))), 52, TIPO[0][2], 9)
        for i in range(3): v = (t * 1.4 + i / 3) % 1; pieza(c, circ(205 + (i - 1) * 90 + 20 * sen(t * 6 + i), -230 - 190 * v, 34 * (1 - v) + 6, 14), hx("#FF8A5C"), 7)
        persona(c, -270, 100, 92, 5, t, largo=2.3, boca=-1., ab=1.35, pup=.3, mx=.8, my=-.6, sy=1 - .10 * s); [pieza(c, rot(V((-.32, -.22), (.30, -.30), (.22, .26), (-.18, .30)) * 90, i * 1.3) + (-150 + 48 * i, 375 - 8 * (i % 2)), ROSA if i % 2 else BLA, 7) for i in range(4)]
        k = ss(.1, .5, d); mosca(c, -270 + 260 * (1 - k), -28 - 210 * (1 - k), 52, t, vuela=1. * (k < 1), mx=.4, boca=.6, risa=True, lentes=ss(.0, .25, u))
        cerrar(t, sac=.012 * exp(d) + .012 * exp(u), fl=destello(d, .04)); letra("LA DE MAMÁ", 165, 540, 290, pop(d - .05), -.04, sale(u, -.05, 0), **LETRA); letra("¡LA REVANCHA!", 145, 540, 290, pop(u), .04, **CAL)

    return [(0, gancho), (T[3] - .06, lenta), (T[5] - .06, ojos_), (T[6] - .06, edificio), (T[7] - .06, tiempo), (T[12] - .06, saltos), (T[16] - .06, trampa), (T[19] - .06, intento), (T[21] - .06, mama)]


def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt; import numpy as np
    def zum(d, f=190, g=.16, t=0., pan=0.): x = tt(d); y = R.S.fil(2 * ((np.cumsum(f * (1 + .06 * np.sin(2 * np.pi * 7 * x))) / R.SR) % 1) - 1, 1800); pon(p, y * np.minimum(1, x / .05) * np.minimum(1, (d - x) / .08), t, g, pan)
    zum(.25, 180, .10, .55); [pon(p, desliza(200 + 20 * i, 250 + 25 * i, .12), .2 + .2 * i, .10) for i in range(6)]; pon(p, R.crac(), PAF, 1.); R.golpe(p, PAF, .9); zum(T[3] - PAF - .3, 210, .16, PAF + .34, .5); pon(p, vocecita(620, .3, r, 1.5), PAF + .5, .25)
    pon(p, desliza(420, 60, F[4] - T[3], .7), T[3], .22); pon(p, soplo(F[4] - T[3] + .2, 120, 700, .8), T[3], .5); [pon(p, bum(.5, 80, 40), T[3] + .7 * i, .4) for i in range(5)]; t = tt(.5); pon(p, R.S.fil(R.S.ruido(.5), [300, 1100], "band") * (1 + np.sin(2 * np.pi * 24 * t)) * np.sin(np.pi * t / .5), T[4] + .9, .35)
    pon(p, soplo(.95, 300, 3000, .9), T[5], .4); pon(p, plop(300, .2), T[5] + 1.05, .6); pon(p, plop(420, .2), T[5] + 1.4, .6); [pon(p, tic(True), T[5] + 1.5 + .18 * i, .22, .4) for i in range(12)]; pon(p, campana(1320, .7), T[5] + 2.0, .3)
    pon(p, desliza(90, 55, 2.8), T[6], .3); [pon(p, desliza(300 + r.uniform(-60, 60), 380, .25), T[6] + .15 + .33 * i, .08) for i in range(8)]
    R.tada(p, T[7], (72, 76, 79, 84), .13); pon(p, bum(.4, 130, 45), T[8] + .1, .8); pon(p, boing(300, .3), T[8] + .1, .3); [pon(p, R.S.fil(R.S.ruido(.09), 2500, "high") * np.exp(-tt(.09) * 30), T[9] + .08 + .13 * i, .3) for i in range(8)]; R.pasos(p, T[10], 12, .09, .4); [pon(p, tic(i % 2), T[10] + .09 * i, .3) for i in range(12)]; pon(p, campana(1760, .9), T[11], .35); pon(p, bum(.4, 130, 50), T[11], .6)
    for i in (13, 15): pon(p, soplo(.35, 500, 5000, .5), T[i] - .08, .8, .5 if i == 13 else -.5); pon(p, desliza(300, 1300, .25), T[i], .2); zum(.55, 220, .16, T[i] + .05, -.5 if i == 13 else .5)
    pon(p, campana(1320, .8), T[16] + .08, .3); pon(p, tic(True), T[17] + .02, .5); pon(p, vocecita(180, .4, r, .8), T[17] + .35, .35); pon(p, bum(.4, 120, 50), T[17] + .35, .7); [pon(p, campana(R.nota(76 + 4 * i), .5), T[18] + .15 + .09 * i, .16) for i in range(3)]
    [pon(p, bum(.25, 85, 45), T[19] + .28 * i, .7) for i in range(int((CRASH - T[19]) / .28))]; pon(p, desliza(300, 900, CRASH - T[20]), T[20], .07); pon(p, R.crac(), CRASH, 1.); R.golpe(p, CRASH, 1.); [pon(p, campana(r.uniform(2200, 5200), .5), CRASH + .03 + .05 * i, .10, r.uniform(-.8, .8)) for i in range(12)]; zum(.5, 220, .16, CRASH + .2, .4)
    pon(p, bum(1., 70, 35), T[21] + .45, .9); pon(p, vocecita(190, .7, r, .8), T[21] + 1.05, .4); zum(.5, 220, .14, T[21], -.3); R.tada(p, T[22], (72, 77, 81), .16)


if __name__ == "__main__": motor.correr(__file__, "mosca", FIN, VEL, VOZ, planos, efectos, calla=[(PAF - .3, PAF + .6), (T[3], F[4]), (T[8], T[9]), (CRASH - .6, T[21] + .4)])
