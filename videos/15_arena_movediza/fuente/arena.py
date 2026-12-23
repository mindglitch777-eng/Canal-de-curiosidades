"""Video 15: la arena movediza no te puede tragar."""
import math, motor
from extra import *
VEL = 1.12; VOZ, T, F, FIN = motor.encadena("arena", VEL, extra={15: .04}); FIN = round(F[15] + .30, 2)
SALTA, MIENTE, CHAU, PISA, TOPE = T[0] + 1.32, T[1] + 1.35, T[2] + .79, T[3] + .82, T[4] + 1.05
PESA, CORCHO, TIRON, AUTO, NOO = T[5] + 1.95, T[6] + .85, T[8] + .55, T[9] + 1.0, T[10] + 1.1
ATRAS, BURP, OLA, TRAGA = T[11] + 1.0, T[13] + 1.55, T[14] + 1.75, T[15] + .95
MOJ, MOJ2, PROF = hx("#E3B566"), hx("#C98F45"), hx("#A86F38")


def expl(c, x, y, r, t, **k):
    """El explorador: bigote, sombrero y camisa caqui."""
    k.setdefault("sombr", True); k.setdefault("ropa", "#F0E2B8"); k.setdefault("pantalon", "#5B7A4A"); muneco(c, x, y, r, 1, t, **k)
def cara_arena(c, x, y, r, w=9, boca=.3, triste=0., mostacho=False, **k):
    f = marco(x, y, r, k.get("giro", 0.)); par_ojos(c, f, r, w, y=-.25, tam=.24, sep=.42, triste=triste, **k); boca_(c, f, w, .34, boca, .42, triste)
def arenal(c, t, y, hoyo=None, rad=150, col=None, agita=1.):
    """La arena de frente: tapa lo que quede debajo de y. hoyo: dónde está hundido alguien."""
    X = np.linspace(-1500, 1500, 150); Y = y + 7 * np.sin(X * .013 + t * 2.2 * agita)
    if hoyo is not None: Y = Y + 16 * np.exp(-((X - hoyo) / rad) ** 2) * (1 + .4 * sen(t * 6) * agita)
    pieza(c, np.vstack([np.stack([X, Y], 1), [(1500, 2800), (-1500, 2800)]]), col or MOJ, 11, centro=(0, y + 900)); r = np.random.default_rng(2)
    for i in range(26): pieza(c, circ(r.uniform(-600, 600), y + r.uniform(50, 800), r.uniform(5, 13), 12, ry=5), MOJ2, 0)
    if hoyo is not None:
        for i in range(2): u = (t * .5 * agita + i * .5) % 1; linea(c, circ(hoyo, y + 22, rad * (.75 + .8 * u), 30, .25, pi - .25, ry=26 + 34 * u), 9 * (1 - u) + 1, MOJ2)
def desierto(t, c, y, rayos=.3, cielo=("#FF8F5A", "#FFE49A")):
    liso(*cielo, t=t, c3=BLA, rayos=rayos, ce=(260, -480)); pieza(c, circ(260, -480, 95, 40), AMA, 10); loma(c, y - 60, 40, .005, .4, hx("#F2A65A"), 10)
    for x, h in ((-430, 150), (450, 110)): linea(c, V((x, y), (x, y - h - 40)), 62); [linea(c, curva(V((x, y - h * .45), (x + s * 52, y - h * .5), (x + s * 56, y - h * .85))), 42) for s in (-1, 1)]; linea(c, V((x, y), (x, y - h - 40)), 42, VERDE); [linea(c, curva(V((x, y - h * .45), (x + s * 52, y - h * .5), (x + s * 56, y - h * .85))), 24, VERDE) for s in (-1, 1)]
def burbujitas(c, x, y, t, n=5, ancho=150): [pieza(c, circ(x - ancho + 2 * ancho * i / (n - 1), y - 10 * u, 6 + 16 * u, 16), MOJ, 6) for i in range(n) for u in [(t * 1.5 + i * .37) % 1] if u < .85]


def hundido(c, t, u, s=0.):
    """Cuadro que comparten el principio y el final. u: 0 = sólo sombrero y mano; 1 = afuera hasta la cintura."""
    y = 165 - 295 * u; r = 118; b = s
    expl(c, 0, y, r, t, manos=((-1.35, .9 - 2.5 * (1 - u) - 1.0 * b), (1.30, -.55 - .5 * u)) if u < .5 else ((-1.4, -.3 + .25 * sen(t * 14)), (1.4, -.3 + .25 * sen(t * 14 + 2))), ab=1.3 if u > .2 else .2, boca=.8 if u > .3 else .3, codo=.2, mx=0, my=.7 if u > .5 else 0)
def plano_gancho(t):
    d = t - SALTA; u = min(1.15, pop(d)) if d > 0 else 0; k = 1 - min(1, u); c = Cam(0, -10, 1.10 - .08 * min(1, u) + .04 * ss(0, 1.2, t)); desierto(t, c, 130, rayos=.3 + 2 * (d > 0)); hundido(c, t, u); arenal(c, t, 125, 0, 170); burbujitas(c, 0, 128, t)
    e = d > 0; cara_arena(c, 0, 272 + (0 if e else 8 * sen(t * 13)), 135, boca=.75 if e else .35 + .35 * abs(sen(t * 9)), enojo=0 if e else .9, triste=.8 if e else 0, my=-.8, ab=1.25 if e else .7)
    if e: polvo(c, 0, 120, d, 190, 9, MOJ); golpazo(c, (0, 60), d, 260, 12)
    cartelon("¡GLUP!", 190, 350, t + .3, fin=SALTA + .3, tiembla=.03, t=t, col="rojo"); cartelon("¡NO PUEDE!", 175, 330, d, col="verde", tiembla=.015, t=t); cierra(t, sac=.024 * exp(d, 6), fl=destello(d, .04))
def plano_cine(t):
    d = t - T[1]; m = t - MIENTE; c = Cam(0, 0, 1.0 + .05 * ss(0, 1.8, d)); pieza(c, caja(-900, -1400, 900, 1400), hx("#2A1C5A"), 0); q = ss(0, 1.5, d); pieza(c, caja(-430, -520, 430, 40), hx("#C9B79A"), 0); pieza(c, circ(200, -360, 70, 30), hx("#EFE3C8"), 7)
    muneco(c, 0, -330 + 330 * q, 95, 1, t, sombr=True, manos=((-1.1, -1.2 + .2 * sen(t * 13)), (1.1, -1.2 - .2 * sen(t * 13))), boca=.9, ab=1.3, ropa="#A89A80", pantalon="#6E6350", piel="#D8C8AC", pelo="#4A4034"); pieza(c, caja(-430, -110, 430, 300), hx("#8F7F63"), 9); burbujitas(c, 0, -110, t, 4)
    for q_ in (caja(-900, -1400, 900, -520), caja(-900, 40, 900, 1400), caja(-900, -540, -430, 60), caja(430, -540, 900, 60)): pieza(c, q_, hx("#2A1C5A"), 0)
    P = caja(-430, -520, 430, 40, 20); linea(c, np.vstack([P, P[:1]]), 30, ORO); linea(c, np.vstack([P, P[:1]]), 10); [pieza(c, curva(V((s * 455, -700), (s * 640, -700), (s * 700, 300), (s * 520, 330), (s * 455, -700)), 5), ROJO, 10, centro=(s * 560, -100)) for s in (-1, 1)]
    for i, (x, tp) in enumerate(((-330, 0), (0, 2), (330, 4))): cabeza(c, x, 270 + 8 * sen(t * 12 + i * 2) * (m < 0), 105, tp, t, boca=.8 if m < 0 else -1., ab=1.35 if m < 0 else .6, enojo=0 if m < 0 else 1., mx=0 if m < 0 else (.6 - .6 * i), my=-.4, largo=9)
    for i, x in enumerate((-165, 165)):
        [pieza(c, circ(x - 46 + 31 * j, 372 - 12 * (j % 2), 24, 14), hx("#FFF3C4"), 6) for j in range(4)]; pieza(c, V((x - 74, 372), (x + 74, 372), (x + 56, 520), (x - 56, 520)), ROJO, 9)
        [pieza(c, circ(x + 60 * sen(j * 2.1) + 90 * q2 * cos(j * 3.), 350 - 260 * sen(pi * q2), 17, 12), hx("#FFF3C4"), 5) for j in range(5) for q2 in [min(1, max(0, m * 1.4 - .05 * j))] if 0 < q2 < 1]
    if m > 0: e = pop(m); f = marco(0, -245, e, -.20); pieza(c, f(caja(-360, -88, 360, 88, 18)), ROJO, 12); cartelon("MENTIRA", 150, -245, m, x=0, c=c, giro=-.20, col="blanco")
    cierra(t, sac=.022 * exp(m))
def plano_peli(t):
    d = t - T[2]; e = t - CHAU; so = e > 0; c = Cam(0, 0, 1.08 + .1 * ss(0, .7, d) * (not so)); liso("#3A2A6A", "#C2508F", t=t, c3=ORO, rayos=.4, ce=(0, -60)); loma(c, 60, 40, .006, 1, hx("#4A2A6E"), 10); u = ss(0, .7, d); x = -260 + 260 * u
    expl(c, x, -330 + 75 + (1100 * max(0, e) if so else 0), 105, t, pies=((-.42 - .5 * sen(t * 18) * (u < 1), 3.6 - .35 * max(0, sen(t * 18)) * (u < 1)), (.42 + .5 * sen(t * 18) * (u < 1), 3.6 - .35 * max(0, -sen(t * 18)) * (u < 1))), largo=.9, boca=.2 if not so else 1., ab=1.3 if u == 1 else 1, manos=((-1.4, 1.6), (1.4, 1.6)) if not so else ((-1.1, -1.4), (1.1, -1.4)), sombr=not so, my=.8 * u)
    arenal(c, t, 140, 0 if so else None, 120, col=hx("#8E5A7A")); so and sombrero(c, 0, 118 - 70 * abs(sen(min(1, e * 2.2) * pi)), 108, .12 * sen(t * 5)); so and polvo(c, 0, 140, e, 130, 7, hx("#8E5A7A")); burbujitas(c, 0, 140, t, 4, 110) if so else None
    [pieza(c, caja(-900, a, 900, b), hx("#05040F"), 0) for a, b in ((-1400, -480), (330, 1400))]; cartelon("EN EL CINE", 110, 330, d + .2, col="blanco", giro=0); cartelon("CHAU", 190, 640, e, col="rojo", tiembla=.02, t=t); cierra(t, sac=.014 * exp(e))
def plano_real(t):
    """Pisa, se hunde de a poco y a la cintura se frena."""
    d = t - T[3]; e = t - TOPE; h = 180. * ss(PISA, PISA + .75, t) + 60 * ss(PISA + .75, T[4] + .2, t) + 0.; r = 108; h2 = ss(PISA, TOPE - .1, t); y0 = 130; w = ss(0, PISA - T[3], d); cam = ss(T[4] - .2, T[4] + .3, t); c = Cam(0, 20 * cam, 1.04 + .10 * cam); desierto(t, c, y0); an = w < 1
    y = y0 - 3.95 * r + (3.95 - 2.32) * r * h2 - 10 * abs(sen(t * 13)) * an + 9 * exp(e, 5) * sen(e * 30); x = -330 + 330 * w; caminar = sen(t * 15) * an
    expl(c, x, y, r, t, pies=((-.42 - .5 * caminar, 3.8 - .3 * max(0, caminar)), (.42 + .5 * caminar, 3.8 - .3 * max(0, -caminar))), manos=((-1.4, 2.0), (1.4, 2.0)) if h2 < .05 else (((-1.35, -.7 + .3 * sen(t * 17)), (1.35, -.7 - .3 * sen(t * 17))) if e < 0 else ((-1.25, 1.75), (1.25, 1.75))), boca=(.15 if h2 < .05 else .9) if e < 0 else .1, ab=1.35 if h2 > 0 and e < 0 else .9, mx=.6 * an if e < 0 else .5 * sen(t * 7), my=.6 if h2 > 0 else 0)
    arenal(c, t, y0, x if h2 > 0 else None, 160, agita=1. if e < 0 else .4); h2 > 0 and e < 0 and burbujitas(c, x, y0 + 4, t)
    if t > T[4] - .25: cara_arena(c, 0, 292 + 5 * sen(t * 50) * (e < 0), 118, boca=.1 if e < 0 else .5, enojo=1. if e < 0 else 0, triste=0 if e < 0 else 1., my=-.8, ab=.6 if e < 0 else 1.2)
    if e > 0: q = pop(e); [linea(c, V((s * 150, y0), (s * (150 + 330 * q), y0)), 26) or linea(c, V((s * 150, y0), (s * (150 + 330 * q), y0)), 12, ROJO) for s in (-1, 1)]; golpazo(c, (0, y0), e, 230, 10)
    cartelon("EN LA VIDA REAL", 105, 280, d + .1, col="turq", giro=0, fin=T[4] - T[3]); cartelon("¡TOC!", 210, 300, e, fin=.55); cartelon("HASTA ACÁ", 160, 300, e - .55, col="verde"); cierra(t, sac=.02 * exp(e))
def plano_peso(t):
    d = t - T[5]; e = t - PESA; so = e > 0; c = Cam(0, 0, 1.); liso("#5A35B8", "#FF8FB8", c3=AMA, t=t, rayos=.5, ce=(0, -100)); piso(c, 330, hx("#3A2A86")); a = (.30 * (1 - math.exp(-max(0, e) * 7) * cos(e * 14)) if so else .03 * sen(t * 6)); linea(c, V((0, 330), (0, -170)), 52); linea(c, V((0, 330), (0, -170)), 30, ORO); pieza(c, caja(-150, 290, 150, 345, 16), ORO, 11)
    f = marco(0, -170, 1., a); linea(c, f(V((-300, 0), (300, 0))), 44); linea(c, f(V((-300, 0), (300, 0))), 22, ORO); pieza(c, circ(0, -170, 34, 24), ROJO, 9)
    for s in (-1, 1):
        x, y = uno(f, s * 285, 0); y += 270; [linea(c, V((x, y - 270), (x + q, y)), 9) for q in (-120, 120)]; pieza(c, caja(x - 150, y, x + 150, y + 30, 14), ORO, 9); h = marco(x, y - 100, 98, 0, 1 + .1 * exp(e, 5), 1 - .1 * exp(e, 5)); pieza(c, h(caja(-1, -1, 1, 1, .12)), hx("#E9A878") if s < 0 else MOJ, 10)
        if s < 0: par_ojos(c, h, 98, 8, y=-.15, tam=.24, sep=.34, ab=1.2 if so else 1, my=.6 if so else 0); pieza(c, h(curva(V((0, .30), (-.3, .22), (-.58, .44), (-.2, .46), (0, .38), (.2, .46), (.58, .44), (.3, .22), (0, .30)), 5)), hx("#3A2440"), 5); boca_(c, h, 8, .62, .4 if so else .05, .18); sombrero(c, x, y - 192, 92)
        else: [pieza(c, h(circ(p, q, .07, 10)), MOJ2, 0) for p, q in ((-.7, -.7), (.6, -.75), (.75, .6), (-.75, .7), (.1, .8))]; cara_arena(c, x, y - 96, 82, 8, boca=.3, enojo=.6 if so else 0, mx=-.5)
        q = d - .85 - .15 * (s > 0); cartelon("1 LITRO" if not so else ("1 KILO" if s < 0 else "2 KILOS"), 74, y + 86, (q if not so else e), x=x, c=c, giro=0, col="blanco" if not so else ("turq" if s < 0 else "rojo"))
    cartelon("¿POR QUÉ?", 160, 330, d, col="blanco", fin=.85); cartelon("¡EL DOBLE!", 185, 330, e, tiembla=.015, t=t); cierra(t, sac=.018 * exp(e))
def plano_corcho(t):
    d = t - T[6]; e = t - CORCHO; so = e > 0; c = Cam(0, 0, 1.03); desierto(t, c, 130, cielo=("#38B6E8", "#FFF0B8"), rayos=.6); y0 = 130; b = 26 * sen(t * 5); x = 0 if not so else -245 * pop(e) / 1.0; expl(c, x, y0 - 250 + b, 100 if not so else 88, t, giro=.06 * sen(t * 4), manos=((-1.5, 1.4 + .3 * sen(t * 5)), (1.5, 1.4 - .3 * sen(t * 5))), ab=.8, mx=.9 if so else 0, boca=.3 if not so else 0)
    if so:
        f = marco(230, y0 - 205 - 900 * max(0, .22 - e) + 28 * sen(t * 5 + 2), 125, .10 * sen(t * 4 + 1)); w = 10; pieza(c, f(V((-.86, -1.25), (.86, -1.25), (.68, 1.6), (-.68, 1.6))), hx("#DDA366"), w); [pieza(c, f(circ(q, z, .07, 10, ry=.05)), hx("#A9683C"), 0) for q, z in ((-.6, -.95), (.55, -1.0), (.62, -.1), (-.6, .1), (.1, -1.08), (-.05, .28))]
        pieza(c, f(caja(-.80, .42, .80, 1.7, .06)), hx("#2F86E8"), w); pieza(c, f(caja(-.82, .36, .82, .60, .06)), hx("#5B3426"), w * .8); pieza(c, f(caja(-.13, .34, .13, .62, .04)), ORO, w * .6); par_ojos(c, f, 125, 9, y=-.45, tam=.22, sep=.30, mx=-.7, ab=1.); boca_(c, f, 9, .02, .35, .26); [tubo(c, f(V((s * .76, -.05), (s * 1.15, .12), (s * 1.2, -.35 - .2 * sen(t * 7)))), 20, hx("#DDA366"), 7) for s in (-1, 1)]
    arenal(c, t, y0, x, 140, agita=.7); cara_arena(c, 0, 292, 112, boca=.05, triste=1., my=-.7, ab=.6); cartelon("¡FLOTÁS!", 190, 330, d, col="turq", fin=CORCHO - T[6]); cartelon("CORCHO CON PANTALONES", 120, 330, e); cierra(t, sac=.010 * exp(e))
def plano_trampa(t):
    d = t - T[7]; c = Cam(0, 0, 1 + .16 * ss(0, .9, d), .02 * sen(t * 20)); liso("#1B1030", "#7A2A4A", c3=ROJO, t=t, rayos=1.4, ce=(0, 60)); arenal(c, t, -190 - 40 * pop(d), None, col=hx("#C98F45")); cara_arena(c, 0, 90, 285, 13, boca=.35 + .45 * abs(sen(t * 16)), enojo=1., ab=.75, mx=.5 * sen(t * 5)); cartelon("UNA TRAMPA", 160, 330, d - .25, col="rojo", tiembla=.03, t=t); cierra(t, sac=.012 * exp(d - .25))


def corte(c, t, y0):
    """La arena por dentro: se dibuja antes que las piernas."""
    pieza(c, caja(-1500, y0, 1500, 2600), PROF, 11, centro=(0, y0 + 900)); r = np.random.default_rng(5); [pieza(c, circ(r.uniform(-560, 560), y0 + r.uniform(40, 900), r.uniform(9, 24), 14, ry=r.uniform(8, 16)), mez(PROF, MOJ, r.uniform(.15, .5)), 0) for _ in range(70)]
def manota(c, a, b, r, t):
    """Mano de arena que agarra."""
    a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2 + (40 * sen(t * 9 + a[0]), 0); tubo(c, np.stack([a, m, b]), r, MOJ, 9); u = np.sign(-b[0] + (a[0] * -.01)) or 1.
    for i in range(3): tubo(c, np.stack([b, b + (u * r * .9, -r * .5 + r * .45 * i), b + (u * r * 1.5, -r * .15 + r * .40 * i)]), r * .42, MOJ, 7)
def plano_tiron(t):
    d = t - T[8]; e = t - TIRON; so = e > 0; y0 = -40; r = 112; c = Cam(0, 0, 1.03 + .04 * ss(0, .3, e), .012 * sen(t * 40) * so); desierto(t, c, y0); corte(c, t, y0); j = 7 * sen(t * 70) * so; u = .45 * ss(0, .2, e) * (1 + .12 * sen(t * 22)); fx, fy = 62 + j, 372 - 95 * u
    expl(c, -20, y0 - 2.05 * r - 10 * so + j * .5, r, t, giro=-.07 * so, pies=((-.55, 3.95), (.62 + .02 * j, 3.95 - .62 * u)), manos=((-1.35, 1.0), (1.35, 1.0)) if not so else ((-.35, 2.65), (1.15, 2.65)), enojo=1. if so else 0, boca=-1. if so else .1, ab=.35 if so else 1, my=.8, codo=.55)
    for a, b in (((330, 420), (175, 215 - 60 * u)), ((-60, 470), (18, 262 - 60 * u)), ((-420, 380), (-190, 215))): manota(c, a, b, 48, t)
    if so: [gota(c, -20 + (-1) ** i * (130 + 170 * q), y0 - 330 + 160 * q * q - 60 * q, 16) for i in range(4) for q in [(t * 2 + i * .27) % 1]]; flechita(c, (330, -170), -1, 0) if 0 else pieza(c, V((330, -260 - 20 * sen(t * 14)), (400, -170), (355, -170), (355, -70), (305, -70), (305, -170), (260, -170)), ROJO, 10)
    cartelon("DE GOLPE...", 160, 330, d, col="blanco", fin=TIRON - T[8]); cartelon("¡NO SALE!", 180, 330, e, col="rojo", tiembla=.03, t=t); cierra(t, sac=.010 * so)
def autito(c, x, y, s, t, giro=0., **k):
    f = marco(x, y, s, giro); w = 10; pieza(c, f(curva(V((-1.15, -.30), (-.80, -1.05), (.45, -1.05), (.95, -.30), (-1.15, -.30)), 6)), hx("#4FA8F0"), w, centro=uno(f, -.1, -.6)); pieza(c, f(caja(-.72, -.90, -.10, -.36, .1)), hx("#D8F6FF"), w * .7); pieza(c, f(V((.06, -.90), (.40, -.90), (.72, -.36), (.06, -.36))), hx("#D8F6FF"), w * .7)
    pieza(c, f(caja(-1.75, -.36, 1.75, .36, .22)), hx("#4FA8F0"), w); pieza(c, f(circ(1.55, -.06, .15, 16)), AMA, w * .6); pieza(c, f(caja(-1.72, -.16, -1.52, .06, .05)), ROJO, w * .5)
    for q in (-1.0, 1.0): p = uno(f, q, .38); pieza(c, circ(*p, s * .40, 26), hx("#2A2440"), w * .9); pieza(c, circ(*p, s * .18, 16), GRIS, 6)
def plano_auto(t):
    d = t - T[9]; e = t - AUTO; so = e > 0; c = Cam(0, -20, 1.0 + .06 * pop(e)); liso("#E8503A", "#FFD23F", c3=BLA, t=t, rayos=.8 + 1.5 * so, ce=(0, -60)); piso(c, 330, hx("#7A3FD0")); j = 6 * sen(t * 60); r = 108; k = pop(e); y = 330 - 3.95 * r + 10
    if not so: j *= .5
    expl(c, j * .5, y + 40 * (1 - min(1, k)), r, t, sy=.96 + .02 * sen(t * 30), manos=((-1.55, -1.55), (1.55, -1.55)) if so else ((-1.15, 2.7), (1.15, 2.7)), pies=((-.85, 3.8), (.85, 3.8)), enojo=1., ab=.35 if so else .9, boca=-1. if so else .1, codo=.5, my=.7 if not so else 0); ay = (y - 1.55 * r - 62) if so else y + 2.7 * r - 10
    if so: autito(c, j, ay, 165, t, .035 * sen(t * 11)); [brazo(c, V((s * 78 + j * .5, y + 1.25 * r), (s * 1.55 * r, y - .1 * r), (s * 1.42 * r + j, y - 1.45 * r)), 40, hx("#E9A878"), hx("#F0E2B8")) for s in (-1, 1)]
    else: pieza(c, caja(-290, 268, 290, 330, 10), hx("#5B3426"), 9); zap = marco(0, 225, 120, .04 * sen(t * 20)); pieza(c, zap(curva(V((-.9, .35), (-.85, -.55), (-.2, -.55), (.1, -.10), (.85, .02), (1.0, .35), (-.9, .35)), 5)), ROJO, 10, centro=uno(zap, 0, .1)); linea(c, zap(V((-.9, .36), (1.0, .36))), 24, BLA)
    [gota(c, (-1) ** i * (150 + 200 * q), y - 60 + 200 * q * q - 60 * q, 17) for i in range(5) for q in [(t * 1.8 + i * .23) % 1]] if so else None
    cartelon("1 PIE", 190, 330, d, col="blanco", fin=AUTO - T[9]); cartelon("= 1 AUTO", 190, 290, e, tiembla=.015, t=t); cierra(t, sac=.022 * exp(e) + .003 * so)
def helicoptero(c, x, y, s, t):
    f = marco(x, y, s, .06 * sen(t * 6)); w = 10; linea(c, f(V((-.6, -.1), (-2.3, -.35))), 46); linea(c, f(V((-.6, -.1), (-2.3, -.35))), 26, ROJO); a = t * 30; linea(c, f(V((-2.3 - .35 * cos(a), -.35 - .35 * sen(a)), (-2.3 + .35 * cos(a), -.35 + .35 * sen(a)))), 14); pieza(c, f(circ(0, 0, 1., 40, ry=.72)), ROJO, w); pieza(c, f(circ(.42, -.08, .48, 26, ry=.42)), hx("#D8F6FF"), w * .8); cabeza(c, *uno(f, .42, -.02), s * .27, 2, t, cuerpo=False, mx=-.2, my=.9, boca=.4)
    linea(c, f(V((0, -.7), (0, -1.0))), 18); q = 1.9 * abs(cos(t * 32)) + .3; linea(c, f(V((-q, -1.0), (q, -1.0))), 18)
def plano_goma(t):
    d = t - T[10]; e = t - NOO; so = e > 0; u = ss(.35, 1.9, d); u = u + .05 * sen(t * 25) * u; r = 92; y0 = 170; c = Cam(0, -30, 1.); desierto(t, c, y0); L = 1. + 1.55 * u; y = y0 - (.95 + 1.35 * L) * r; hy = -470 - 25 * u; linea(c, V((0, hy + 40), (0, y - 1.75 * r)), 24); linea(c, V((0, hy + 40), (0, y - 1.75 * r)), 12, hx("#D9A95E")); helicoptero(c, 0, hy, 95, t)
    expl(c, 0, y, r, t, largo=L, sx=1 - .20 * u, manos=((-.35, -1.65), (.35, -1.65)), boca=.95 if so else .3, ab=1.4, codo=.9, my=0, sombr=False); arenal(c, t, y0, 0, 140); so or cara_arena(c, 0, 310, 105, boca=.6, enojo=.7, my=-.8)
    cartelon("¡NO TIREN!", 150, 1235 - 960, e, x=0, c=c, col="rojo", tiembla=.03, t=t) if so else None; cierra(t, sac=.012 * exp(e))
def plano_pileta(t):
    d = t - T[11]; e = t - ATRAS; u = ss(-.05, .40, e); so = u > 0; c = Cam(0, 0, 1.02 + .04 * u); desierto(t, c, 140, cielo=("#38B6E8", "#FFF0B8"), rayos=.5); y0 = 140; g = -1.42 * u + .04 * sen(t * 3) * u; r = 105; x, y = -215 * u, y0 - 2.3 * r + (2.3 * r - 72) * u + 7 * sen(t * 3) * u
    if u > .5: f = marco(x - 50, y + 60, 120, 0); pieza(c, f(curva(V((-1.0, .5), (-1.15, -.1), (-.6, -.45), (.0, -.2), (.2, .5), (-1.0, .5)), 5)), ROSA, 9)
    expl(c, x, y, r, t, giro=g, manos=((-1.4, 1.0), (1.4, 1.0)) if u < .5 else ((-.9, -.75), (1.05, 1.9 + .2 * sen(t * 3))), ab=1 if u < .4 else .1, boca=.1 if u < .4 else .25, mx=.6 * sen(t * 6) * (u < .4), codo=.6, pies=((-.42, 3.7), (.42, 3.7 + .25 * sen(t * 6) * u)), sombr=u < .5)
    if u > .8: f = marco(x, y, r, g); anteojos(c, f, -.18, 8); q = V((x + 10, y - 175))[0]; k = marco(q[0] + 190, q[1] + 82, 52, .1); pieza(c, k(V((-.7, -.8), (.7, -.8), (.45, .9), (-.45, .9))), NAR, 7); linea(c, k(V((.1, -.7), (.45, -1.6))), 11, ROJO); pieza(c, k(circ(-.6, -.85, .38, 16)), AMA, 6)
    arenal(c, t, y0, x + 190 * u, 160 + 200 * u, agita=.6); u > .3 and polvo(c, 0, y0, e - .22, 200, 9, MOJ); cara_arena(c, 0, 296, 110, boca=.1, triste=1., my=-.8); cartelon("¿CÓMO SALÍS?", 135, 330, d, col="blanco", fin=ATRAS - T[11]); cartelon("PARA ATRÁS", 160, 330, e - .1, col="turq"); cierra(t, sac=.010 * exp(e - .25))
def plano_agua(t):
    d = t - T[12]; u = ss(.5, 2.1, d); y0 = -60; r = 108; c = Cam(0, 0, 1.03); desierto(t, c, y0, cielo=("#38B6E8", "#FFF0B8")); corte(c, t, y0); a = .30 * sen(t * 6.5); g = -.30; f = marco(-60, y0 - 1.95 * r, r, g); P = [((-.42 - .25 - a), 3.9), ((.42 + .25 + a), 3.9)]
    for s, p in zip((-1, 1), P): M = f(np.stack([V((s * .34, 2.0))[0], V((s * .34, 2.0))[0] * .5 + np.array(p) * .5, np.array(p) + (s * .1, .12)])); linea(c, curva(M), 60 + 75 * u + 16); linea(c, curva(M), 60 + 75 * u, hx("#5FC8F2"))
    for i in range(12): q = (t * .9 + i * .31) % 1; h = (i % 4) / 3; b = f(V((-1.2 + 2.6 * h, 2.0 + 2.0 * q)))[0]; q > .02 and gota(c, b[0] + 14 * sen(q * 9 + i), b[1], 17 * (1 - abs(q - .5)) + 3, giro=0)
    expl(c, -60, y0 - 1.95 * r, r, t, giro=g, pies=P, manos=((-1.4, 1.5 + .2 * sen(t * 6)), (1.4, 1.3 - .2 * sen(t * 6))), boca=.12, ab=.8, my=.6); cartelon("DESPACITO", 170, 330, d, col="turq"); cartelon("AGUA", 100, 250, d - 1.45, x=355, c=c, giro=.06, col="blanco"); cierra(t)
def plano_sale(t):
    d = t - T[13]; b = t - BURP; y0 = 150; c = Cam(0, 0, 1.03); desierto(t, c, y0, rayos=1., cielo=("#38B6E8", "#FFF0B8")); r = 86; s = ss(0, .32, d); x = -120 + 380 * s; y = y0 - 3.95 * r - 210 * sen(pi * s) + 260 * (1 - s) - 26 * abs(sen(t * 9)) * (s == 1)
    if s == 1: expl(c, x, y, r, t, zapas=None, manos=((-1.3, -.8), (1.3, -.8)), boca=.8, ab=1 if b < 0 else .8, mx=-.6 * (b > 0), my=.6 * (b > 0)); [linea(c, V((x + q * 1.0, y + 3.9 * r + 12), (x + q * 1.4, y + 3.9 * r + 4)), 6, ROJO) for q in (-34, 34)]
    else: expl(c, x, y, r, t, zapas=None, manos=((-1.3, -.8), (1.3, -.8)), boca=.9, ab=1.3)
    arenal(c, t, y0, -160 if s < 1 else None, 140); polvo(c, -160, y0, d - .08, 170, 8, MOJ); m = abs(sen(t * 10)) if b < 0 else .9 * exp(b, 2); f = marco(-150, 270, 150, .03 * sen(t * 10)); par_ojos(c, f, 150, 10, y=-.40, tam=.24, sep=.42, ab=.6 if b < 0 else (.15 if b < .3 else .9), mx=.6 * (b > .3)); pieza(c, f(circ(0, .36, .55, 34, ry=.10 + .28 * m)), OSC, 10)
    for i, q in enumerate((-.24, .24)): z = marco(*uno(f, q, .28 + .10 * m * (-1) ** i), 42, .5 * (-1) ** i + .3 * sen(t * 10)); b < 0 and pieza(c, z(curva(V((-.9, .35), (-.85, -.55), (-.2, -.55), (.1, -.10), (.85, .02), (1.0, .35), (-.9, .35)), 5)), ROJO, 7, centro=uno(z, 0, .1)); b < 0 and linea(c, z(V((-.9, .36), (1.0, .36))), 10, BLA)
    if b > 0: [pieza(c, circ(-150 + 60 * sen(i * 2 + b * 3), 250 - 330 * b - 40 * i, 16 + 26 * b, 18), MOJ, 6) for i in range(3) if b < .9]
    if t > T[13] + .5: q = c([(-400, y0 + 6)])[0]; neo("J", 1150 + (t * 20) % 44, q[0], q[1], 185)
    cartelon("¡SALISTE!", 180, 330, d - .2, col="verde", fin=.85); cartelon("SIN ZAPATILLAS", 125, 330, d - 1.05, fin=BURP - T[13] - 1.05); cartelon("¡BURP!", 200, 330, b, col="rojo", tiembla=.02, t=t); cierra(t, sac=.012 * exp(b))
def plano_marea(t):
    d = t - T[14]; e = t - OLA; u = ss(-.15, 1.2, e); y0 = 170; r = 82; c = Cam(-14 * u, 0, 1.03 - .03 * u, .015 * sen(t * 20) * u); liso(mez(hx("#5AA8E0"), hx("#2A3F7A"), u), mez(hx("#D8F6FF"), hx("#7FA0D8"), u), c3=BLA, t=t, rayos=.3, ce=(300, -400)); X = np.linspace(-900, 900, 60); pieza(c, np.vstack([np.stack([X, 60 - 40 * u + 10 * np.sin(X * .02 + t * 4)], 1), [(900, 900), (-900, 900)]]), hx("#2F86D8"), 10, centro=(0, 500))
    expl(c, 215, y0 - 2.3 * r, r, t, mx=-.9 if e > -.3 else .4 * sen(t * 5), ab=1.4 if e > -.3 else .8, boca=.9 if e > 0 else .1, manos=((-1.35, -.6 + .3 * sen(t * 18)), (1.35, -.6 - .3 * sen(t * 18))) if e > 0 else ((-1.35, 1.6), (1.35, 1.6))); arenal(c, t, y0, 215, 130); cara_arena(c, 215, 305, 88, 8, boca=.1 if e < 0 else .5, mx=-.8, my=-.4, triste=1. * (e > 0))
    wx = -1260 + 1060 * u; h = 560 * u; W_ = curva(V((wx - 700, 2600), (wx - 700, y0 - h * .9), (wx - 200, y0 - h * 1.12), (wx + 130, y0 - h * 1.05), (wx + 300, y0 - h * .72), (wx + 150, y0 - h * .66), (wx + 95, y0 - h * .30), (wx + 210, y0 + 40), (wx + 420, y0 + 130), (wx + 420, 2600)), 8); pieza(c, W_, hx("#2F86D8"), 12, centro=(wx - 180, y0 + 60)); u > .05 and [pieza(c, circ(wx - 160 + 88 * i, y0 - h * (1.10 - .02 * i * i + .02 * (i < 2)) + 9 * sen(t * 9 + i), 50, 18), BLA, 8) for i in range(6)]
    if u > .1: f = marco(wx - 70, y0 - h * .52, 150 * min(1, u * 1.3), .05); par_ojos(c, f, 150, 10, y=-.2, tam=.26, sep=.36, enojo=1., mx=.8); boca_(c, f, 10, .40, .7, .32); [gota(c, wx + 250 + 60 * i, y0 - h * .6 + 60 * sen(t * 7 + i), 18) for i in range(3)]
    cartelon("EL PELIGRO REAL", 120, 330, d, col="blanco", fin=OLA - T[14]); cartelon("¡LA MAREA!", 175, 330, e, col="rojo", tiembla=.02, t=t); cierra(t, sac=.010 * ss(0, .5, e))
def plano_final(t):
    """Tranquilo... hasta que termina donde empezó el video."""
    d = t - T[15]; e = t - TRAGA; u = 1 - ss(0, .30, e); c = Cam(0, -10, 1.02 + .08 * (1 - u)); desierto(t, c, 130, rayos=.3); y = 165 - 295 * u
    if u > .5: expl(c, 0, y + 6 * sen(t * 4), 118, t, ab=.1 if e < 0 else 1.4, boca=.05 if e < 0 else .9, manos=((-1.3, .55), (1.3, .55)), codo=.5)
    else: hundido(c, min(0., t - FIN), u)
    arenal(c, t - FIN, 125, 0, 170); burbujitas(c, 0, 128, t - FIN + 20); k = ss(-.5, -.1, e); cara_arena(c, 0, 272, 135, boca=.05 + .3 * k + .3 * (e > 0), enojo=.9 * k, triste=0, my=-.8 * k - .1, ab=.9 - .2 * k); polvo(c, 0, 120, e - .1, 180, 8, MOJ)
    cartelon("TRANQUILO", 160, 340, d, col="turq", fin=TRAGA - T[15] + .05); cartelon("¡GLUP!", 190, 350, e, tiembla=.03, t=t, col="rojo"); cierra(t, sac=.014 * exp(e))


def planos():
    return [(0, plano_gancho), (T[1] - .06, plano_cine), (T[2] - .06, plano_peli), (T[3] - .06, plano_real), (T[5] - .06, plano_peso), (T[6] - .06, plano_corcho), (T[7] - .06, plano_trampa), (T[8] - .06, plano_tiron), (T[9] - .06, plano_auto), (T[10] - .06, plano_goma), (T[11] - .06, plano_pileta), (T[12] - .06, plano_agua), (T[13] - .06, plano_sale), (T[14] - .06, plano_marea), (T[15] - .06, plano_final)]


def efectos(p, r, R):
    pon, voc, plop = R.pon, R.vocecita, R.plop; S = R.S
    def glup(t, g=1.): pon(p, R.desliza(520, 130, .22), t, .4 * g); pon(p, plop(190, .22), t + .16, 1.0 * g)
    def lodo(t, n, g=.3): [pon(p, plop(r.uniform(110, 240), .16), t + .13 * i, g, r.uniform(-.5, .5)) for i in range(n)]
    glup(.05, .8); lodo(.35, 7); pon(p, voc(260, .5, r, .8), .5, .12); pon(p, R.desliza(160, 900, .25), SALTA - .15, .3); pon(p, plop(300, .3), SALTA, 1.3); R.golpe(p, SALTA, .7); pon(p, R.boing(200), SALTA + .05, .5); pon(p, voc(210, .4, r, 1.5), SALTA + .3, .16)
    q = R.tt(1.3); pon(p, S.fil(S.ruido(1.3), 2500, "high") * (R.S.rng.random(len(q)) < .004) * 6, T[1], .3); [pon(p, voc(330 + 90 * i, .7, r, .8), T[1] + .1 + .1 * i, .10, i - 1.) for i in range(3)]; R.golpe(p, MIENTE, 1.); [pon(p, voc(190 + 40 * i, .4, r, .7), MIENTE + .15, .12, i - 1.) for i in range(3)]
    R.pasos(p, T[2] + .02, 5, .14, .4); pon(p, R.desliza(1300, 130, .35), CHAU, .25); glup(CHAU + .2, 1.1); pon(p, plop(620, .12), CHAU + .42, .5); [pon(p, R.campana(R.nota(m), 1.2), CHAU + .5, .08) for m in (48, 51, 54)]
    R.pasos(p, T[3], 5, .15, .35); lodo(PISA, 14, .35); pon(p, voc(300, .7, r, 1.5), PISA + .2, .16); pon(p, voc(340, .5, r, 1.4), PISA + 1.0, .14); pon(p, S.fil(np.sin(2 * np.pi * 1900 * R.tt(.35)) * (1 + .5 * S.ruido(.35)), [1200, 4200], "band") * np.exp(-R.tt(.35) * 6), TOPE - .30, .16); R.golpe(p, TOPE, 1.); pon(p, R.campana(330, .5), TOPE, .35); R.tada(p, TOPE + .55, (72, 76, 79), .15)
    [pon(p, plop(400 + 150 * i, .12), T[5] + .85 + .15 * i, .4, i - .5) for i in (0, 1)]; R.golpe(p, PESA, .9); pon(p, R.boing(150, .8), PESA + .05, .5); pon(p, voc(520, .35, r, 1.5), PESA + .15, .16, -.5)
    [pon(p, plop(260 + 40 * (i % 2), .18), T[6] + .1 + .6 * i, .4) for i in range(4)]; pon(p, plop(520, .25), CORCHO + .2, 1.2); R.tada(p, CORCHO + .25, (76, 79, 84), .16)
    [pon(p, voc(120, .14, r, .8), T[7] + .05 + .16 * i, .30) for i in range(5)]; R.golpe(p, T[7] + .25, .9); [pon(p, R.campana(R.nota(m), 1.), T[7] + .25, .12) for m in (45, 48, 51)]
    pon(p, voc(170, 1.1, r, 1.3), TIRON, .24); pon(p, R.desliza(140, 260, 1.1), TIRON, .2); lodo(TIRON, 7); R.golpe(p, TIRON, .6); pon(p, voc(150, .9, r, 1.2), AUTO + .1, .2); R.golpe(p, AUTO, 1.); [pon(p, S.fil(np.sign(np.sin(2 * np.pi * 415 * R.tt(.16))) + np.sign(np.sin(2 * np.pi * 523 * R.tt(.16))), 2600) * .5, AUTO + .55 + .22 * i, .20) for i in (0, 1)]; pon(p, R.crac(), AUTO + 1.3, .3)
    n = 22; [pon(p, R.bum(.10, 95, 60), T[10] + .095 * i, .40, .3) for i in range(n)]; pon(p, R.desliza(180, 760, 1.5), T[10] + .35, .16); pon(p, voc(400, .8, r, 1.6), NOO, .24)
    pon(p, R.desliza(700, 250, .3), ATRAS, .16); pon(p, R.splat(220), ATRAS + .25, 1.); pon(p, voc(200, .7, r, .8), ATRAS + .7, .12); [pon(p, R.campana(R.nota(m), .9), ATRAS + .5 + .16 * i, .09) for i, m in enumerate((72, 76, 79, 84))]; R.glu(p, T[12] + .1, 28, r, .16)
    pon(p, R.desliza(200, 900, .25), T[13], .25); pon(p, plop(260, .3), T[13] + .05, 1.2); R.tada(p, T[13] + .3, (72, 76, 79, 84), .2); [pon(p, S.fil(S.ruido(.1), [300, 1400], "band") * np.exp(-R.tt(.1) * 30), T[13] + .5 + .2 * i, .5, -.4) for i in range(5)]
    q = R.tt(.6); f = np.interp(q, [0, .15, .6], [95, 130, 70]) * (1 + .12 * np.sin(2 * np.pi * 27 * q)); x = 2 * ((np.cumsum(f) / S.SR) % 1) - 1; pon(p, S.fil(np.tanh(3 * x), [140, 1100], "band") * np.minimum(1, q / .03) * np.minimum(1, (.6 - q) / .15), BURP, .9)
    q = R.tt(3.2); pon(p, S.fil(S.ruido(3.2), [150, 1900], "band") * np.interp(q, [0, .4, 1.6, 2.9, 3.2], [0, .25, .4, 1., 0]), T[14], .6); [pon(p, R.campana(R.nota(m), .4), OLA + .28 * i, .16) for i, m in enumerate((76, 71, 76, 71))]; pon(p, voc(420, .7, r, 1.4), OLA + .3, .18, .4)
    [pon(p, R.campana(R.nota(m), 1.4), T[15] + .12 * i, .09) for i, m in enumerate((72, 79, 84))]; pon(p, R.desliza(900, 160, .28), TRAGA, .25); glup(TRAGA + .15, 1.1); lodo(TRAGA + .3, 3)


if __name__ == "__main__": motor.correr(__file__, "arena", FIN, VEL, VOZ, planos, efectos)
