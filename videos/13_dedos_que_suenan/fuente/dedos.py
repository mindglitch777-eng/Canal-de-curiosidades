"""Video 13: el señor que se hizo sonar una sola mano durante más de cincuenta años."""
import math, motor
from extra import *
VEL = 1.12; VOZ, T, F, FIN = motor.encadena("dedos", VEL, extra={9: -.02, 15: .06}); FIN = round(F[15] + .22, 2)
# momentos que comparten el dibujo y el sonido
CR0 = (.10, .52, .94, 1.36, 1.78, 2.20); CR3 = (T[3] + .55, T[3] + 1.12); CR5 = [T[5] + .05 + .075 * i for i in range(22)]
CANAS, ARTR, SEPARA, POP = 2.45, T[1] + 1.95, T[8] + .72, T[9] + .30
NADA = [T[10] + v for v in (.45, .95, 1.45)]; CERO, PREMIO, NUBE, OJOTA = T[12] + .62, T[13] + 1.75, T[14] + 1.15, T[14] + 3.10


def planos():
    LIQ, PIEL = "#5FC8F2", "#FFC59A"

    def doblez(t, L, dura=.16):
        """Qué dedo se dobla en cada crac: uno por vez."""
        b = [0.] * 4
        for i, a in enumerate(L):
            if a - .10 < t < a + dura: b[i % 4] = max(b[i % 4], ss(a - .10, a, t) * (1 - ss(a, a + dura, t)))
        return [.75 * v for v in b]
    def cracs(c, t, L, P, px=120):
        for i, a in enumerate(L):
            p = P[i % len(P)]; golpazo(c, p, t - a, px * .8); cartelon("¡CRAC!", px, p[1] - 30 - 60 * max(0, t - a), t - a, x=p[0], giro=(-.16, .10, -.08, .18)[i % 4], c=c, fin=.36, col=("cal", "blanco")[i % 2])
    def señor(c, x, y, r, t, canas=0., **k): cabeza(c, x, y, r, 3, t, pelo=mez(hx("#5B3426"), hx("#E4E6F2"), canas), **k)
    def temblor(t, L, k=14): return sum(exp(t - a, 9) * sen((t - a) * 60) for a in L if 0 <= t - a < .5) * k

    def gancho(t, entra=1.):
        z = 1.04 - .04 * ss(0, .3, t) + .10 * ss(CANAS, 4.6, t); c = Cam(20 * ss(CANAS, 4.6, t), -30, z, .012 * sen(t * 5)); k = ss(CANAS, 4.35, t); liso("#6A3FD0", "#FF6F9C", c3=AMA, t=t, rayos=.5 + 2.5 * (0 < k < 1), ce=(120, 0))
        if 0 < k < 1:                                         # vuelan los almanaques
            for i in range(14): u = ((t - CANAS) * 1.5 + i * .137) % 1; q = V((-700 + 1500 * u, -420 + (i * 227) % 800 + 60 * sen(u * 9 + i)))[0]; g = t * 6 + i; pieza(c, q + rot(caja(-46, -52, 46, 52, 8), g * .5), BLA, 7); pieza(c, q + rot(caja(-46, -52, 46, -24, 4), g * .5), ROJO, 5)
        golpes = [a for a in CR0 if t < CANAS]; v = temblor(t, golpes, 9); ce = max([exp(t - a, 7) for a in golpes if t >= a] or [0]); jub = t > CANAS and sen(t * 16) > .3
        señor(c, -270, 60 + v, 190, t, k, mx=.9, my=-.2, boca=.55 * (.5 + .5 * abs(sen(t * 7))) if t < CANAS else .3, ab=1.15 - .75 * ce, enojo=0)
        P = mano(c, 205, 190 + v + 900 * (1 - entra), 185, t, -1, dobla=doblez(t, CR0) if t < CANAS else [.6 * max(0, sen(t * 22 + i * 1.6)) for i in range(4)], arrugas=k > .6, boca=.7 * ce + .15, triste=0, mx=.2, my=-.4, ab=1 - .6 * ce, giro=.03 * sen(t * 4)); cracs(c, t, CR0, P, 130)
        if t > CANAS: cartelon(f"AÑO {1 + int(50 * k)}", 170, 330, t - CANAS, tiembla=.03 * (k < 1), t=t); k > .1 and cracs(c, t, [CANAS + .25 + .28 * i for i in range(8)], P, 80)
        elif entra >= 1: cartelon("UNA SOLA MANO", 105, 330, t - .02, giro=-.03, col="blanco")
        cierra(t, sac=.012 * ce, fl=destello(t, .05))

    def mama(t):
        d = t - T[1]; a = t - ARTR; c = Cam(0, 0, 1 + .05 * d / 3 + .05 * pop(a) * (a > 0), .02 * sen(t * 6) * (a < 0)); cuarto(c, t, "#F2A7C0", "#F7BBD0", "#8A5AC0"); g = .35 * sen(t * 13)
        s = 1 + .08 * pop(a); [linea(c, V((-900, 330), (900, 330)), 3)]
        cabeza(c, 130, -30 - 30 * pop(d * .8), 235 * s, 0, t, enojo=1., boca=.35 + .5 * abs(sen(t * 11)) * (d > .55), mx=-.7, my=.6, ropa="#3FA9F0", giro=.05 * sen(t * 11), largo=8)
        m = V((420 + 60 * sen(t * 13), -150))[0]; brazo(c, V((370, 330), (455, 120), m), 84, hx("#FFD2AE"), hx("#3FA9F0")); f = lambda P: rot(np.asarray(P, float), g) + m; linea(c, f(V((0, 60), (0, -190))), 44); linea(c, f(V((0, 60), (0, -190))), 26, hx("#C98350")); pieza(c, f(circ(0, -235, 55, 26, ry=75)), hx("#C98350"), 8)
        h = 1 - .22 * pop(a); señor(c, -330, 250 + 60 * (1 - h) * 2, 125, t, mx=.7, my=-.8, boca=-1. if a > 0 else 0, ab=1.2, sy=h, sx=2 - h, ropa="#5FCB7E", largo=12)
        mano(c, -150, 300 + 30 * pop(a), 62, t, -1, dobla=[.5 * (a > 0)] * 4, ab=1.2, triste=1. * (a > 0), mx=.7, my=-.8, manga="#5FCB7E")
        cartelon("¿POR QUÉ?", 150, 330, d, col="blanco", fin=.75); cartelon("¡ARTRITIS!", 185, 330, a, tiembla=.02, t=t, col="rojo"); cierra(t, sac=.02 * exp(a, 7))

    def aver(t):
        d = t - T[2]; e = t - (T[2] + .62); c = Cam(0, -20, 1 + .32 * ss(.1, 1.1, d)); liso("#1FA9A2", "#FFD23F", c3=BLA, t=t, rayos=.4, ce=(0, 0)); señor(c, -60, 40, 300, t, mx=.75, my=.15, enojo=.8, ab=.62, boca=.0, giro=-.05 * pop(d), ropa="#5FCB7E")
        P = mano(c, 330, 330 - 90 * pop(d - .1), 105, t, -1, dobla=doblez(t, [T[2] + .8]), enojo=.7, ab=.7, mx=-.7, boca=.05, manga="#5FCB7E"); cracs(c, t, [T[2] + .8], P, 100); cartelon("A VER...", 200, 350, e + .5, col="viol"); cierra(t, sac=.008 * exp(t - T[2] - .8))

    def zurda(t):
        d = t - T[3]; n = t > T[3] + .84; c = Cam(0, 0, 1.03, .01 * sen(t * 8)); liso(*(("#241A5E", "#6A4FC0") if n else ("#4FC3F0", "#FFE7A8")), t=t, rayos=.3, ce=(0, -430)); a = CR3[n]; v = temblor(t, CR3)
        p = V((-300 if not n else 300, -300))[0]
        if n: pieza(c, circ(*p, 105), hx("#FFF3C4"), 9); pieza(c, circ(p[0] + 42, p[1] - 14, 84), hx("#3A2A86"), 0); [pieza(c, estrella((-420 + 170 * i, -560 + 90 * (i % 3)), 20, 5, 2, t, .45), AMA, 4) for i in range(6)]
        else: pieza(c, estrella(tuple(p), 165, 12, 3, t * .6, .74), AMA, 9); pieza(c, circ(*p, 100), ORO, 7)
        piso(c, 330, hx("#3B2A70" if n else "#F2A65A")); P = mano(c, 0, 210 + v, 215, t, -1, dobla=doblez(t, CR3, .22), enojo=.8, boca=.6 * exp(t - a, 5) + .1, mx=0, my=-.4, giro=.04 * sen(t * 9))
        pieza(c, caja(-212, 5 + v, 212, 62 + v, 12), ROJO, 9); [gota(c, s * (280 + 30 * sen(t * 9)), -20 + (t * 260 + 90 * s) % 220, 18) for s in (-1, 1)]
        for a in CR3: golpazo(c, P[1], t - a, 170); cartelon("¡CRAC!", 170, -520, t - a, x=-60 if a == CR3[0] else 60, c=c, giro=-.1 if a == CR3[0] else .1, fin=.42)
        cartelon("LA IZQUIERDA", 112, 250, d + .3, col="blanco", giro=0); cierra(t, sac=.014 * exp(t - a, 9))

    def diestra(t):
        d = t - T[4]; c = Cam(0, 0, 1.0 + .06 * d); liso("#FF9FC4", "#FFE9B0", c3=BLA, t=t, rayos=.25, ce=(0, 0)); b = 8 * sen(t * 5)
        for s in (-1, 1): pieza(c, curva(V((s * 560, -700), (s * 330, -620), (s * 400, -200), (s * 350, 330), (s * 700, 420), (s * 700, -700))), hx("#C2304F"), 10, centro=(s * 520, -150))
        P = mano(c, 0, 170 + b, 205, t, 1, ab=.34, boca=.12, corona=False, manga="#7A3FD0", giro=.03 * sen(t * 3)); f = marco(0, -330 + b, 150, .03 * sen(t * 3)); pieza(c, f(V((-.95, .35), (-1.15, -.60), (-.50, -.10), (0, -.85), (.50, -.10), (1.15, -.60), (.95, .35))), ORO, 11, centro=uno(f, 0, .1)); [pieza(c, f(circ(q, .08, .12, 14)), ROJO if q else TUR, 6) for q in (-.5, 0, .5)]
        for x, g in ((-330, .3), (330, -.3)): e = g + .30 * sen(t * 7 + g); h = marco(x, 160, 210, e); linea(c, h(V((0, 1), (0, 0))), 26); linea(c, h(V((0, 1), (0, 0))), 12, ORO); pieza(c, h(curva(V((0, .1), (-.5, -.3), (-.45, -.95), (0, -1.25), (.45, -.95), (.5, -.3), (0, .1)))), hx("#6CD6C0"), 9, centro=uno(h, 0, -.5))
        pieza(c, curva(V((-330, 400), (-360, 330), (0, 350), (360, 330), (330, 400), (360, 500), (0, 470), (-360, 500), (-330, 400))), hx("#7A3FD0"), 11, centro=(0, 415))
        for i in range(6): u = (t * 1.3 + i * .29) % 1; pieza(c, estrella((-330 + 132 * i, -330 + (i * 173) % 420), 42 * sen(pi * u), 4, 2, 0, .3), BLA, 5)
        cartelon("LA DERECHA", 112, 250, d + .3, col="blanco", giro=0); cartelon("DE PASEO", 170, 400, d - .55, col="viol"); cierra(t)

    def cuenta(t):
        d = t - T[5]; u = min(1, d / 1.45); n = int(36500 * max(0, u) ** 1.6); q = 1 - ss(1.4, 1.6, d); c = Cam(0, 0, 1 + .10 * u, .03 * sen(t * 31) * q); liso("#FF4F5E", "#FFB23F", c3=AMA, t=t, rayos=3., ce=(0, 60)); v = 10 * sen(t * 70) * q
        P = mano(c, v, 210 + v, 215, t, -1, dobla=[.7 * max(0, sen(t * 42 + i * 1.7)) * q for i in range(4)], enojo=1., boca=.75 * q + .1, ab=1.15 if q > .5 else .3, my=-.2, piel=mez(hx(PIEL), hx("#FF7A6A"), .5 * u))
        for i, a in enumerate(CR5): r = np.random.default_rng(i); x, y = (-1) ** i * r.uniform(180, 380), r.uniform(-330, 250); golpazo(c, (x, y), t - a, 80); cartelon("CRAC", int(r.uniform(56, 96)), y - 80 * max(0, t - a), t - a, x=x, giro=r.uniform(-.4, .4), c=c, fin=.32, col=("cal", "blanco", "turq")[i % 3])
        [gota(c, (-1) ** i * (240 + 200 * ((t * 2 + i * .23) % 1)), 60 - 200 * sen(pi * ((t * 2 + i * .23) % 1)), 17) for i in range(5)]; vaho(c, 0, -330, 160, t, 3, 110, BLA)
        cartelon(f"{n:,}".replace(",", "."), 235, 320, d + .3, tiembla=.02 * q, t=t); cierra(t, sac=.010 * q)

    def dedo_x(c, t):
        """Dedo por dentro: el contorno, en radiografía."""
        pieza(c, caja(-250, -1500, 250, 1500, 60), hx("#24408F"), 0); [linea(c, V((s * 250, -1500), (s * 250, 1500)), 12, hx("#7FB6FF")) for s in (-1, 1)]
    def rompe(t):
        d = t - T[6]; b = t - (T[6] + 1.12); c = Cam(0, 0, 1.06, .015 * sen(t * 4)); liso("#0E1740", "#1B2A6A", t=t, modo=0); dedo_x(c, t); e = b > 0
        if not e:
            hueso(c, 0, -330 + 6 * sen(t * 9), 440, 105, 0, mx=.6 * sen(t * 6), my=.8, ab=1.2, boca=.15); hueso(c, 0, 250 - 6 * sen(t * 9), 440, 105, 0, mx=-.6 * sen(t * 6), my=-.8, ab=1.2, boca=.15); golpazo(c, (0, -40), d - .05, 200); golpazo(c, (0, -40), d - .75, 160)
            cartelon("¿CRAC?", 190, 330, d, tiembla=.02, t=t)
        else:
            g = .16 * pop(b); hueso(c, -30, -330, 440, 105, -g, ab=1.3, boca=.8, triste=1., my=.8); hueso(c, 30, 260, 440, 105, g, ab=1.3, boca=.8, triste=1., my=-.8)
            for y, s in ((-330, 1), (260, -1)): f = marco(0, y, 105, -g * s); pieza(c, f(rot(caja(-.85, -.18, .85, .18, .1), .5) + (0, 1.35 * s)), hx("#F2C9A0"), 8); pieza(c, f(rot(caja(-.22, -.14, .22, .14), .5) + (0, 1.35 * s)), hx("#FFE3C8"), 4)
            cartelon("¿SE ROMPE?", 160, 330, b, col="rojo", tiembla=.02, t=t)
        cierra(t, sac=.012 * exp(d - .05) + .02 * exp(b))

    def pato(c, x, y, r, t):
        g = .12 * sen(t * 4); f = marco(x, y, r, g); pieza(c, f(curva(V((-1.1, -.1), (-1.25, -.55), (-.5, -.15), (.5, -.1), (.9, .1), (.6, .6), (-.6, .6), (-1.1, -.1)))), AMA, 7, centro=uno(f, 0, .25)); pieza(c, f(circ(.45, -.55, .48, 26)), AMA, 7); pieza(c, f(V((.85, -.65), (1.35, -.50), (.85, -.35))), NAR, 6); pieza(c, f(circ(.55, -.65, .09, 12)), TINTA, 0)
    def junta(t, sep, tira=0., rie=0.):
        """La articulación: dos huesos y el líquido de la cápsula. Devuelve la cámara."""
        c = Cam(0, 0, 1.0 + .03 * sen(t * 2)); liso("#0E1740", "#1B2A6A", t=t); pieza(c, caja(-430, -1500, 430, 1500, 60), hx("#F2A08C"), 12); pieza(c, circ(0, 0, 330, 60, ry=250 + sep * .35), hx("#C7506A"), 12); pieza(c, circ(0, 0, 300, 60, ry=222 + sep * .35), hx(LIQ), 8)
        for i in range(7): u = (t * .4 + i * .31) % 1; pieza(c, circ(-240 + 80 * i, 120 - 240 * u, 8 + 3 * (i % 3), 14), hx("#A6E4FF"), 3)
        return c
    def par(c, t, sep, **k):
        v = 5 * sen(t * 60) * (0 < sep < 120); y = 200 + sep / 2 + 100; hueso(c, v, -y, 420, 122, 0, my=.9, **k); hueso(c, -v, y, 420, 122, 0, my=-.9, **k)
    def liquido(t):
        d = t - T[7]; b = t - (T[7] + .62)
        if b < 0:
            c = Cam(0, 0, 1 + .05 * d); liso("#1B2A6A", "#3A56B8", t=t, rayos=.6); hueso(c, 0, 90, 620, 170, .16 * sen(d * 22), boca=.1, enojo=.5, w=12); cartelon("¡NO!", 300, 380, d, tiembla=.03, t=t, col="rojo"); return cierra(t, sac=.02 * exp(d))
        c = junta(t, 0); z = 1.7 - .7 * ss(0, .35, b); c.z *= z; c.m = c.m * z; par(c, t, 0, boca=.3); pato(c, 205 + 10 * sen(t * 3), 10 + 9 * sen(t * 5), 52, t); pato(c, -215 - 10 * sen(t * 3), -20 + 9 * sen(t * 5 + 1), 38, t + 1); cartelon("LÍQUIDO", 190, 330, b - .25, col="turq"); cierra(t, sac=.012 * exp(b))
    def estira(t):
        d = t - T[8]; b = t - SEPARA; s = 26 * ss(.05, .6, d) + 130 * (1 - math.exp(-max(0, b) * 14)); c = junta(t, s); par(c, t, s, boca=.8 if b < 0 else .5, triste=1., ab=1.25 if b > 0 else .35)
        for q in (-1, 1): y = q * (560 + s * .5); [linea(c, V((x, y), (x, q * 1300)), 40) or linea(c, V((x, y), (x, q * 1300)), 24, hx("#D9A95E")) for x in (-70, 70)]; pieza(c, caja(-130, y - 32, 130, y + 32, 20), hx("#D9A95E"), 10)
        cartelon("ESTIRÁS...", 160, 330, d, col="blanco", fin=SEPARA - T[8], tiembla=.03, t=t); cartelon("¡ZAS!", 230, 330, b); cierra(t, sac=.02 * exp(b, 6))
    def burbuja(t):
        d = t - T[9]; b = t - POP; s = 156.; c = junta(t, s); par(c, t, s, boca=.7, ab=1.3); q = pop(b); u = max(0, b)
        if b > 0: onda(c, 0, 0, 120 + 900 * u, 30 * sale(b, 0, .4)); burbu(c, 0, 0, 132 * q, t, boca=.7, ab=1.2, sx=1 + .12 * exp(b, 5) * sen(b * 40), sy=1 - .12 * exp(b, 5) * sen(b * 40)); golpazo(c, (0, 0), b, 300, 12)
        else: burbu(c, 0, 0, 10 + 40 * ss(0, .3, d), t, cara=False)
        cartelon("¡POP!", 300, 340, b, tiembla=.02, t=t); cierra(t, sac=.03 * exp(b, 6), fl=destello(b, .05))
    def espera(t):
        d = t - T[10]; u = ss(1.5, 3.1, d); m = int(round(20 * u)); s = 156 * (1 - .25 * u); k = 132 * (1 - .55 * u); c = junta(t, s); v = temblor(t, NADA, 12); y = 200 + s / 2 + 100; hueso(c, v, -y, 420, 122, 0, my=.9, boca=.1, enojo=.6, ab=.6); hueso(c, -v, y, 420, 122, 0, my=-.9, boca=.1, enojo=.6, ab=.6)
        burbu(c, 0, 0, k, t, lentes=True, boca=.05); f = marco(k * 1.15, 6 + 5 * sen(t * 4), 46); pieza(c, f(V((-.7, -.8), (.7, -.8), (.45, .9), (-.45, .9))), NAR, 6); linea(c, f(V((.1, -.7), (.45, -1.7))), 10, ROJO); pieza(c, f(circ(-.6, -.85, .38, 16)), AMA, 5)
        for a in NADA: cartelon("nada", 96, -330 - 60 * (t - a), t - a, x=330 * (-1) ** NADA.index(a), c=c, col="blanco", fin=.45, giro=.1)
        reloj(c, 0, -395, 170 * pop(d - 1.45), 20 / 60 * u); cartelon(f"{max(1, m)} MIN", 170, 270, d - 1.5, col="cal", giro=0); d < 1.5 and cartelon("¿OTRA VEZ?", 140, 330, d, col="turq"); cierra(t)

    def compara(t):
        d = t - T[11]; r = ss(0, .9, d); c = Cam(0, 0, 1 + .04 * d); liso("#2A8FD0", "#C9F2FF", c3=BLA, t=t, rayos=4 * (1 - r) + .2, ce=(0, 0)); q = -330 + 660 * (.5 + .5 * sen((d - 1.0) * 4.2)) if d > 1. else -330
        señor(c, 0, -40, 185, t, 1., mx=max(-1, min(1, q / 260)) if d > 1 else 0, my=.5, boca=.05, ropa="#F4F6FF", largo=8); P1 = mano(c, 330, 260, 140, t, -1, arrugas=1., manga="#F4F6FF", triste=1., my=-.3, mx=-.4, boca=.05); P2 = mano(c, -330, 260, 140, t, 1, arrugas=1., manga="#F4F6FF", mx=.4, my=-.3, boca=.05)
        if d > 1.: x, y = q, 130 + 40 * sen(t * 5); linea(c, V((x + 80, y + 80), (x + 170, y + 190)), 48); linea(c, V((x + 80, y + 80), (x + 170, y + 190)), 28, hx("#C98350")); P = circ(x, y, 110, 40); P = np.vstack([P, P[:1]]); linea(c, P, 34); linea(c, P, 18, ORO); linea(c, circ(x, y, 78, 12, 3.4, 4.4), 12, BLA)
        cartelon("50 AÑOS DESPUÉS", 105, 330, d, col="viol"); cierra(t, vel=.0)
    def sana(t):
        d = t - T[12]; b = t - CERO; k = b > 0; c = Cam(0, 0, 1 + .05 * pop(b), .02 * sen(t * 12) * k); liso(*(("#5FCB7E", "#FFF0A0") if k else ("#46507A", "#8894B8")), c3=BLA, t=t, rayos=.7 * k + .01, ce=(0, 0)); h = 55 * abs(sen(t * 11)) * k
        mano(c, 262, 170 - h, 165, t, -1, arrugas=1., manga="#F4F6FF", ab=1.2 if not k else .9, boca=.8 * k + .05, triste=0. if k else 1., mx=-.4, giro=-.05 - .06 * sen(t * 11) * k); mano(c, -262, 170 - 55 * abs(cos(t * 11)) * k, 165, t, 1, arrugas=1., manga="#F4F6FF", ab=1.2 if not k else .9, boca=.8 * k + .05, triste=0. if k else 1., mx=.4, giro=.05 + .06 * sen(t * 11) * k)
        papelitos(c, b); cartelon("¿ARTRITIS?", 160, 330, d, col="rojo", fin=CERO - T[12]); cartelon("¡EN NINGUNA!", 160, 330, b, tiembla=.02, t=t, col="verde"); cierra(t, sac=.02 * exp(b))

    def trofeo(c, x, y, r, t):
        f = marco(x, y, r, .06 * sen(t * 8)); pieza(c, f(caja(-.75, .75, .75, 1.35, .1)), hx("#5B3426"), 8); mano(c, *uno(f, 0, 0), r * .52, t, -1, piel="#F4C430", manga="#F4C430", cara=False, brazo_l=1.5)
    def premio(t):
        d = t - T[13]; b = t - PREMIO; k = b > 0; c = Cam(0, -10, 1.0 + .10 * ss(PREMIO, PREMIO + .3, t)); liso("#1B1450", "#5A2FA8", t=t)
        for i, x in enumerate((-420, 0, 420)): a = .22 * sen(t * 2.2 + i * 2); pieza(c, rot(V((-40, 0), (40, 0), (230, 1300), (-230, 1300)), a) + (x, -980), mez(hx("#5A2FA8"), AMA if k else BLA, .28), 0)
        piso(c, 330, hx("#3A1F7A")); pieza(c, caja(-210, 210, 210, 520, 10), ORO, 11); e = 24 * abs(sen(t * 10)) * k
        muneco(c, 0, -190 - e, 112, 3, t, pelo=hx("#E4E6F2"), ropa="#46507A", manos=((-1.5, .2 + .3 * sen(t * 13)), (1.25, .1)) if k else ((-1.3, 2.2), (1.3, 2.2)), pies=((-.42, 3.45), (.42, 3.45)), boca=.8 if k else 0, ab=1. if k else 1.2, mx=0 if k else .8 * sen(t * 4), largo=.8, zapas="#2B1B2E")
        if k: trofeo(c, 165, -330 - e, 80 * pop(b), t); papelitos(c, b); q = c([(-345, 330)])[0]; neo("J", 1150 + (t * 22) % 44, q[0], q[1] - 40 * abs(sen(t * 9)), 250 * c.z)
        cartelon("1 SOLO SEÑOR", 125, 330, d, col="blanco", fin=PREMIO - T[13]); cartelon("IG NOBEL 2009", 130, 300, b, tiembla=.012, t=t); cierra(t, sac=.014 * exp(b), fl=destello(b, .04))

    def cielo(t):
        d = t - T[14]; n = t - NUBE; o = t - OJOTA; u = ss(-.42, 0, o); c = Cam(0, -90 * ss(.2, .8, d), 1.); liso("#3FA9F0", "#D8F6FF", c3=AMA, t=t, rayos=.3, ce=(0, -330)); piso(c, 420, hx("#5FCB7E")); g = pop(n)
        if n > 0: pieza(c, circ(120, -390, 320 * g, 60), mez(AMA, BLA, .5), 0)
        ha = 1. if t > T[14] + 2.55 else 0.
        if n > 0:
            y = -390 - 6 * sen(t * 3); [pieza(c, curva(V((120 + s * 120, y + 130), (120 + s * 330, y - 40 - 40 * sen(t * 8)), (120 + s * 350, y + 90), (120 + s * 250, y + 190), (120 + s * 120, y + 180))), BLA, 9, centro=(120 + s * 240, y + 100)) for s in (-1, 1)]
            cabeza(c, 120, y, 135 * g, 0, t, enojo=1., boca=.7 * abs(sen(t * 14)) if ha else 0., mx=-.4, my=.8, ropa="#FFFFFF", cuerpo=False); P = circ(120, y - 235, 92 * g, 40, ry=24 * g); P = np.vstack([P, P[:1]]); linea(c, P, 30); linea(c, P, 15, AMA); [nubecita(c, 120 + x, y + 235 + dy, q) for x, dy, q in ((-230, 10, 95), (210, 0, 100), (0, 25, 110))]
        golpe = o > 0; sq = 1 - .28 * exp(o, 8) * (golpe) ; al = t > T[14] + 2.05
        muneco(c, -190, 120 + 60 * (1 - sq), 118, 3, t, pelo=hx("#E4E6F2"), ropa="#46507A", sy=sq, sx=2 - sq, manos=((-1.5, -.5 + .2 * sen(t * 12)), (1.55, -.3 + .2 * sen(t * 12 + 1))) if al and not golpe else ((-1.4, 2), (1.4, .9)), pies=((-.42, 3.3), (.42, 3.3)), largo=.75, boca=(.8 * abs(sen(t * 10)) if not golpe else .5) if al else .1, my=-.9, mx=.6, ab=.15 if golpe else 1.1, zapas="#2B1B2E")
        a, b = V((400, -300))[0], V((-190, 5))[0]; p = a + (b - a) * u + (0, -120 * sen(pi * u)); p = p + (V((1, -.75))[0] * 420 * o + (0, 900 * o * o) if golpe else 0)
        if .35 < n and o < -.42: brazo(c, V((210, -200), (330, -190), a + (0, 40)), 50, hx('#FFD2AE'), BLA)
        if n > .35: f = marco(*p, 95, 9 * u * pi / 3 + 9 * max(0, o)); pieza(c, f(curva(V((-1, 0), (-.7, -.40), (0, -.30), (.7, -.42), (1, 0), (.7, .42), (0, .30), (-.7, .40), (-1, 0)))), ROSA, 9); linea(c, f(V((-.05, -.30), (.45, 0), (-.05, .30))), 18, TUR)
        golpazo(c, (-190, 0), o, 210, 10)
        if golpe: [pieza(c, estrella((-190 + 150 * cos(t * 7 + i * 2.1), -40 + 36 * sen(t * 7 + i * 2.1)), 30, 5, 2, t * 3, .45), AMA, 5) for i in range(3)]
        cartelon("¡MAMÁ!", 150, 830, t - T[14] - 2.05, x=310, giro=-.08, fin=.75); cartelon("¡PLAF!", 190, 1120, o, x=730, giro=.08, col="rojo"); cierra(t, sac=.022 * exp(o))

    def final(t): d = t - T[15] + .06; gancho(0.0001 + min(0, t - FIN), entra=ss(.05, .45, d))
    return [(0, gancho), (T[1] - .08, mama), (T[2] - .08, aver), (T[3] - .08, zurda), (T[4] - .08, diestra), (T[5] - .06, cuenta), (T[6] - .08, rompe), (T[7] - .06, liquido), (T[8] - .06, estira), (T[9] - .02, burbuja), (T[10] - .08, espera), (T[11] - .08, compara), (T[12] - .08, sana), (T[13] - .08, premio), (T[14] - .08, cielo), (T[15] - .10, final)]


def efectos(p, r, R):
    pon, bum, soplo, plop, boing, voc = R.pon, R.bum, R.soplo, R.plop, R.boing, R.vocecita
    def crac(t, g=1., pan=0.): pon(p, R.crac(), t, .8 * g, pan); pon(p, R.tic(True), t, .7 * g, pan); pon(p, plop(260, .08), t, .5 * g, pan)
    [crac(a, 1., (-1) ** i * .3) for i, a in enumerate(CR0)]; [crac(CANAS + .25 + .28 * i, .35) for i in range(8)]; pon(p, soplo(1.9, 300, 3800, .8), CANAS, .4)
    R.golpe(p, T[1], .5); [pon(p, voc(560, .16, r, 1.3), T[1] + .7 + .2 * i, .10, .4) for i in range(6)]; R.golpe(p, ARTR, .9); pon(p, voc(700, .4, r, .7), ARTR + .1, .14, -.5)
    pon(p, R.desliza(300, 900, .5), T[2], .10); crac(T[2] + .8); [crac(a, 1.2) for a in CR3]; pon(p, boing(210), CR3[0] + .05, .2); pon(p, R.campana(520, .7), T[3] + .84, .12)
    R.tada(p, T[4], (72, 76, 79, 84), .15); [pon(p, R.campana(R.nota(88 + 3 * i), .5), T[4] + .5 + .12 * i, .07) for i in range(4)]; [crac(a, .55, r.uniform(-.7, .7)) for a in CR5]; R.golpe(p, T[5] + 1.5, .7); pon(p, R.campana(1568, .9), T[5] + 1.5, .2)
    crac(T[6] + .05); crac(T[6] + .75, .6); crac(T[6] + 1.12, 1.3); [pon(p, voc(480 + 180 * i, .4, r, 1.5), T[6] + 1.2, .14, .5 - i) for i in (0, 1)]; R.golpe(p, T[7], .9); pon(p, R.splat(260), T[7] + .62, .6); R.glu(p, T[7] + .8, 12, r, .16); pon(p, voc(1100, .12, r, .7), T[7] + 1.3, .14); pon(p, voc(1000, .12, r, .7), T[7] + 1.5, .12)
    pon(p, R.desliza(180, 620, .66), T[8] + .04, .16); [pon(p, voc(300 + 60 * i, .5, r, 1.4), T[8] + .1, .10) for i in (0, 1)]; pon(p, soplo(.3, 400, 4000, .3), SEPARA, .6); R.golpe(p, SEPARA, .5); R.glu(p, SEPARA + .1, 8, r, .15); pon(p, plop(320, .35), POP, 1.3); pon(p, R.crac(), POP, .7); R.golpe(p, POP, .8); pon(p, voc(820, .5, r, 1.5), POP + .15, .16)
    for a in NADA: pon(p, R.splat(180), a, .25); pon(p, voc(260, .16, r, .7), a + .05, .10)
    for i in range(16): pon(p, R.tic(i % 2 == 0), T[10] + 1.5 + .1 * i, .35)
    pon(p, R.campana(1760, 1.), T[10] + 3.1, .2); pon(p, soplo(.9, 3800, 300, .3), T[11], .45); [pon(p, plop(500 + 130 * i, .1), T[11] + 1.0 + .3 * i, .25) for i in range(4)]; R.pasos(p, T[12], 4, .13, .4); R.tada(p, CERO, (72, 76, 79, 84), .24); [pon(p, voc(620 + 120 * i, .5, r, 1.4), CERO + .1, .13, i - .5) for i in (0, 1)]
    R.pasos(p, T[13] + .3, 6, .16, .3); R.tada(p, PREMIO, (67, 72, 76, 79, 84), .24); pon(p, bum(.6, 150, 45), PREMIO, .7); g = np_ruido(R, 1.4); pon(p, g, PREMIO, .22); [pon(p, R.campana(R.nota(m), 1.4), NUBE + .07 * i, .13) for i, m in enumerate((72, 76, 79, 83, 88))]
    pon(p, R.desliza(1500, 420, .42), OJOTA - .42, .16); pon(p, R.splat(420), OJOTA, 1.1); R.golpe(p, OJOTA, .8); pon(p, boing(230), OJOTA + .05, .4); [pon(p, R.campana(R.nota(91 + (i % 3) * 2), .3), OJOTA + .15 + .1 * i, .07) for i in range(5)]; pon(p, soplo(.4, 300, 3000, .7), T[15], .5)
def np_ruido(R, d):
    """Aplausos."""
    import numpy as np
    q = R.tt(d); return np.stack([R.S.fil(R.S.ruido(d), [600, 3200], "band") * (.6 + .4 * np.sin(q * 90 + 2 * k)) for k in (0, 1)], 1) * (np.minimum(1, q / .1) * np.minimum(1, (d - q) / .7))[:, None]


if __name__ == "__main__": motor.correr(__file__, "dedos", FIN, VEL, VOZ, planos, efectos)
