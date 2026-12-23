"""Corto 17: "Lavate las manos", la historia de Semmelweis. python manos.py voz | prueba hoja.jpg t... | hacer salida.mp4"""
import motor
VEL = 1.16; VOZ, T, F, FIN = motor.encadena("manos", VEL, pausa=.13, extra={1: .15, 15: .12}, cola=.10)
C0 = [a for _, a, *_ in __import__("json").load(open(motor.B + "/cortes_manos.json"))]
en = lambda i, s: T[i] + (s - C0[i]) / VEL           # momento del corto en que suena el segundo s de la grabación de la frase i
from viena import *
ROJA, VERD = dict(dentro="#FFFFFF", fuera="#C22F4F"), dict(dentro="#FFFFFF", fuera="#2F9E5E")
OFEN, AHI, DIR, LAVA, NOA, ENOJ, CREE, ENCI, TENIA, GANA = en(0, 3.26), en(2, 12.08), en(6, 24.87), en(8, 30.01), en(10, 36.01), en(10, 36.49), en(12, 41.07), en(12, 41.94), en(13, 46.03), en(14, 50.2)
azar = np.random.default_rng(5)
hojas = lambda t, k: (np.sin(t * 2.3 + k * 1.7) > .97) * 1.


def sudor(c, x, y, r, t):
    for i in (-1, 1): u = (t * 1.7 + i * .25) % 1; gota(c, x + i * r * (.8 + .5 * u), y - r * .5 + r * 1.2 * u * u, r * .13, giro=-i * .3)
def burbujas(c, t, n=16, y0=500, alto=1500, r=26):
    for i in range(n): u = (t * (.25 + .05 * (i % 4)) + i * .618) % 1; x = -540 + (i * 397) % 1080 + 24 * sen(t * 3 + i); q = r * (.6 + .25 * (i % 4)); y = y0 - alto * u; pieza(c, circ(x, y, q, 20), mez(AGUA, BLA, .5), 5); pieza(c, circ(x - q * .3, y - q * .35, q * .2, 8), BLA, 0)
def moscas(c, x, y, t, n=3, r=110):
    for i in range(n): a = t * (4 + i) + i * 2; px, py = x + r * cos(a), y + r * .5 * sen(a * 1.3); [pieza(c, circ(px + s * 8, py - 9, 9, 8, ry=6 + 5 * sen(t * 90 + i)), BLA, 3) for s in (-1, 1)]; pieza(c, circ(px, py, 8, 8), TINTA, 0)
def equis(c, x, y, r, e):
    if e > 0: k = r * min(1.3, pop(e)); [(linea(c, V((x - k, y - s * k), (x + k, y + s * k)), 58), linea(c, V((x - k, y - s * k), (x + k, y + s * k)), 34, ROJO)) for s in (-1, 1)]


# ------------------------------------------------------------ planos
def pide(t, d):
    """Semmelweis ofrece el jabón; adelante, las manos mugrientas del médico."""
    u = ss(1.35, 1.75, d) if d < 9 else 0; c = Cam(0, -40 * u, 1. + .10 * u + .03 * exp(d - 1.75, 7)); sala(c, t); medico(c, -10, -170, 165, t, 0, mx=.0, my=.25 - 1.1 * u, ab=1.05 + .3 * (u == 1), triste=u == 1, boca=.55 * (.5 + .5 * abs(sen(t * 11))), manos=[(-215, 40 + 10 * sen(t * 8)), (180, -20 + 12 * sen(t * 8))]); jabon(c, 180, -80 + 12 * sen(t * 8), 78, -.15); k = pop(d + .12)
    for s in (-1, 1):
        g = s * (.16 + .03 * sen(t * 6)); y = 700 - 330 * k + 8 * sen(t * 5 + s); Q = mano(c, s * 335, y, 150, [hx("#FFC59A"), hx("#EDB487")][s > 0], g, -s, 1., 1., SACO[1])
        for i, p in enumerate(Q[:4]): germen(c, p[0], p[1] - 10 * abs(sen(t * 9 + i)), 44 + 6 * (i % 2), t, i + (s > 0), "risa", brazos=.8 if i % 2 else None)
        vaho(c, s * 335, y - 330, 150, t, 3, 80, MUGRE, 14)
    if u: germen(c, 170 * (1 - u) - 10, 60 * (1 - u) - 330 * u - 260 * sen(pi * u), 62, t, 0, 'risa', giro=6.28 * (1 - u), brazos=1)       # uno se le sube a la pelada
def p_gancho(t): pide(t, t); cerrar(t, fl=destello(t - 1.75, .04)); t < 1.75 and letra("¡LAVATE!", 215, 540, 290, pop(t + .06) * (1 + .03 * sen(t * 14)), -.05, **LETRA); t >= 1.75 and letra("¡PUAJ!", 250, 540, 280, pop(t - 1.75), .05, **VERD)
def p_ofende(t):
    d = t - OFEN; c = Cam(0, 0, 1.08 - .08 * ss(0, .2, d)); liso("#C22F4F", "#FFB347", t=t, rayos=1.6); piso(c, 330, hx("#7A3550"))
    for i, x in enumerate((-345, 0, 345)): e = d - .07 * i; medico(c, x, 5 + (-26 if i == 1 else 0) - 26 * max(0, rebote(e, 16, 5)), 116, t + i, i + 1, ab=1.35, pup=.32, boca=.95, enojo=1, galera=.75 * exp(e - .02, 2.4) * (e > 0) * abs(cos(e * 5)) + .06, mono=ss(.1, .45, d), sucias=1, manos=[(x - 150, 40), (x + 150, 40)], humo=.8 * ss(.2, .5, d))
    cerrar(t, sac=.014 * exp(d, 6), fl=destello(d, .05)); letra("¡¿QUÉÉÉ?!", 250, 540, 330, pop(d) * (1 + .04 * sen(t * 40)), .04 * sen(t * 23), **ROJA)


def p_viena(t):
    d = t - T[1]; c = Cam(0, -60 + 100 * ss(0, 2, d), 1.0 + .10 * ss(0, 2.2, d)); liso("#5B3FA8", "#FFB08A", t=t); o1, o2 = hx("#8A5AB8"), hx("#6E4AA0")
    for i, (x, w_, h) in enumerate(((-520, 190, 420), (-330, 150, 330), (300, 170, 380), (480, 180, 470), (-120, 170, 290), (140, 150, 330))): pieza(c, V((x - w_ / 2, 330), (x - w_ / 2, 330 - h), (x, 330 - h - 110), (x + w_ / 2, 330 - h), (x + w_ / 2, 330)), o1 if i % 2 else o2, 9)
    pieza(c, V((-45 - 215, 330), (-45 - 215, -260), (-215, -640), (45 - 215, -260), (45 - 215, 330)), o1, 9); [linea(c, V((-255, y), (-175, y)), 6) for y in range(-200, 300, 90)]     # la torre de la catedral
    pieza(c, caja(-330, -110, 330, 330), hx("#FFE3B0"), 11); pieza(c, V((-370, -110), (0, -270), (370, -110)), hx("#D9693A"), 11); pieza(c, circ(0, -165, 40), BLA, 8); linea(c, V((0, -188), (0, -142)), 13, ROJO); linea(c, V((-23, -165), (23, -165)), 13, ROJO)
    for x in (-230, -80, 80, 230): pieza(c, caja(x - 38, -70, x + 38, 30, 14), hx("#8FD9FF"), 8); linea(c, V((x, -70), (x, 30)), 5)
    for x, col in ((-165, hx("#C22F4F")), (165, hx("#2FA88A"))): puerta(c, x, 330, 120, 210, col)
    piso(c, 330, hx("#8A6A9E")); q = -900 + 1150 * ss(0, 1.9, d); k = 12 * abs(sen(t * 12))
    f = marco(q, 330, 100); pieza(c, f(curva(V((-1.0, -.6), (-1.1, -1.5), (0, -1.8), (1.0, -1.5), (.9, -.6), (0, -.4), (-1.0, -.6)), 6)), hx("#3A3560"), 9); pieza(c, f(caja(-.5, -1.45, .35, -.95, .08)), AMA, 7); [(pieza(c, f(circ(s, -.42, .42, 24)), BLA, 9), linea(c, f(V((s - .4 * cos(t * 9), -.42 - .4 * sen(t * 9)), (s + .4 * cos(t * 9), -.42 + .4 * sen(t * 9)))), 7)) for s in (-.8, .8)]; medico(c, q + 40, 80 - k, 52, t, 2, mx=.5)
    cerrar(t); letra("VIENA", 210, 540, 290, pop(d - .05), -.04, **LETRA); letra("1847", 200, 540, 470, pop(d - .75), -.04)


def p_sala1(t):
    d = t - T[2]; c = Cam(0, 0, 1. + .04 * ss(0, 2.6, d)); u = ss(.9, 2.2, d); sala(c, t, "#C97A8A", "#D58E9C"); k = ss(1.55, 2.4, d)
    for i, x in enumerate((-300, 265)): cama(c, x, -40, 112, t + i, (0, 4)[i], fiebre=u, ab=1 - .55 * u, triste=1, my=.3 * u, bebe=True, boca=.1 + .2 * u); u > .3 and sudor(c, x, -40, 112, t + i)
    pieza(c, caja(-30, 40, 30, 330), hx("#8A5A3C"), 9); pieza(c, caja(-26, -60, 26, 45, 6), BLA, 8); k < .6 and gota(c, 0, -78, 20 * (1 - k) * (1 + .15 * sen(t * 31)), AMA); k > .4 and vaho(c, 0, -80, 130 * k, t, 1, 0, GRIS, 12)
    for i in range(5): a = t * .9 + i * 1.3; germen(c, 430 * cos(a), -330 + 110 * sen(a * 1.7), 38, t, i, "picaro")
    cerrar(t, fl=(.10, .06, .22, .35 * k)); letra("SALA 1", 200, 540, 290, pop(d - .05), -.04, **ROJA)
_cu = np.array([(i % 10, i // 10) for i in range(100)], float); _or = azar.permutation(100)
def grilla(c, x0, y0, paso, t, cae, e=1., cual=None):
    """Cien mamás; las primeras `cae` del sorteo se vuelven velitas."""
    m = _or < cae; P = np.stack([x0 + (_cu[:, 0] - 4.5) * paso, y0 + (_cu[:, 1] - 4.5) * paso], 1); Q = c(P); k = np.arange(100); v = ~m
    gente(Q[v, 0], Q[v, 1], paso * .60 * c.z * e, (k[v] * .618) % 1, t, 0, 1, 1, .3, .0, .3 * np.sin(t + k[v]), 0, hojas(t, k[v]))
    for i in np.flatnonzero(m): x, y = P[i]; s = paso * .42; pieza(c, circ(x, y, s * 1.12, 20), TINTA, 0); pieza(c, caja(x - s * .34, y - s * .05, x + s * .34, y + s * .85), BLA, 0); gota(c, x, y - s * .42, s * .34 * (1 + .15 * sen(t * 30 + i)), AMA, w=0)
def p_salas(t):
    d = t - AHI; c = Cam(0, 0, 1.); fondo(lz, c1=hx("#7A3550"), c2=hx("#C97A8A"), c3=BLA, t=t, modo=0., giro=0., ce=(0, 0)); x = 0; pieza(c, caja(0, -1200, 1200, 1200), hx("#2FA88A"), 12)
    grilla(c, -272, 40, 50, t, 10); grilla(c, 272, 40, 50, t, 4); cerrar(t, fl=destello(d, .04)); K = dict(ancho=490)
    letra("SALA 1", 120, 272, 470, pop(d + .1), 0, **K, **ROJA); letra("AL LADO", 120, 812, 470, pop(d), 0, **K, **VERD); letra("10 %", 190, 272, 610, pop(d - .15), 0, **K); letra("4 %", 190, 812, 610, pop(d - .7) * (1 + .1 * rebote(d - .7, 18, 5) * (d > .7)), 0, **K)


def lupa(c, x, y, r, t, tipo_ojo=True, mx=0.):
    linea(c, V((x + r * .7, y + r * .7), (x + r * 1.75, y + r * 1.75)), r * .34 + 20); linea(c, V((x + r * .7, y + r * .7), (x + r * 1.75, y + r * 1.75)), r * .34, MADERA); pieza(c, circ(x, y, r, 60), hx("#CFF3FF"), 12); P = circ(x, y, r, 60); linea(c, np.vstack([P, P[:1]]), r * .16 + 20); linea(c, np.vstack([P, P[:1]]), r * .16, ORO)
    if tipo_ojo: ojazo(c, V((x, y))[0], r * .62, mx, .1, 1, .55, 9)
def p_porque(t):
    d = t - T[3]; c = Cam(0, 0, 1. + .05 * ss(0, 1.8, d)); sala(c, t, "#F2B35E", "#F7C27A"); pieza(c, caja(-430, -560, 430, -190, 20), hx("#A9683C"), 11); pieza(c, caja(-405, -535, 405, -215, 12), hx("#E3B27A"), 0)
    N = V((-320, -450), (-150, -300), (30, -460), (180, -290), (330, -440)); n = 1 + int(ss(.1, 1.1, d) * 4.99)
    for i, (x, y) in enumerate(N[:n]): pieza(c, rot(caja(-58, -52, 58, 52), .08 * (-1) ** i) + (x, y), BLA, 8); [lambda: gota(c, x, y + 8, 22), lambda: germen(c, x, y, 28, t, 1), lambda: corazon(c, x, y, 28), lambda: pieza(c, circ(x, y, 26), PEDO, 6), lambda: linea(c, V((x - 28, y), (x + 28, y)), 12)][i]()
    n > 1 and linea(c, N[:n], 7, ROJO); [pieza(c, circ(x, y - 50, 11, 12), ROJO, 5) for x, y in N[:n]]
    x = -60 + 90 * sen(t * 2.4); medico(c, x, -20, 122, t, 0, mx=.6 * sen(t * 2.4), ab=1.1, enojo=.4, manos=[(x - 140, 190), (x + 150, 150)]); lupa(c, x + 42, -34, 78, t, mx=.6 * sen(t * 2.4)); cerrar(t); letra("¿POR QUÉ?", 190, 540, 320, pop(d - .7), -.05)
def p_aire(t):
    d = t - T[4]; e = t - en(4, 18.73); c = Cam(0, 0, 1.); liso("#4FC3F0", "#C9F2FF", t=t); [nubecita(c, -620 + (i * 470 + t * 160) % 1500, -480 + 150 * (i % 2), 70) for i in range(3)]; piso(c, 330, PASTO); q = 1 + .10 * sen(d * 9)
    medico(c, -30, -150, 165, t, 0, mx=.7, my=-.4, ab=.6, nz=1 + .8 * abs(sen(d * 7)) * (e < 0), sx=q, triste=e > 0, manos=[(-200, 200), (170, 200)])
    if e < 0: [linea(c, curva(V((520 - 480 * u, -260 + 70 * i), (380 - 400 * u, -290 + 70 * i), (250 - 330 * u, -240 + 60 * i))), 14 * (1 - u), BLA) for i in range(4) for u in [(t * 2 + i * .25) % 1]]
    equis(c, 0, -40, 230, e); cerrar(t, sac=.012 * exp(e, 8)); letra("¿EL AIRE?" if e < 0 else "NO", 210 if e < 0 else 280, 540, 310, pop(d if e < 0 else e), -.05, **(LETRA if e < 0 else ROJA))
def p_comida(t):
    b_ = en(4, 19.39); d = t - b_; e = t - en(4, 20.45); c = Cam(0, 0, 1.); sala(c, t, "#FF9A3C", "#FFAC5C"); medico(c, 0, -150, 165, t, 0, my=.6 if e < 0 else -.2, mx=.1, boca=.85 * abs(sen(d * 8)) if e < 0 else 0, triste=e > 0, manos=[(-175, 120), (150, -20 - 40 * abs(sen(d * 8)) if e < 0 else 120)])
    pieza(c, caja(-420, 190, 420, 240), hx("#A9683C"), 10); pieza(c, circ(0, 110, 185, 40, 0, pi, ry=95), BLA, 11, centro=(0, 140)); pieza(c, circ(0, 110, 185, 40, ry=36), hx("#D9693A"), 10); [pieza(c, circ(-90 + 60 * i, 108 + 9 * sen(t * 5 + i), 20, 14, ry=12), (ORO, PASTO)[i % 2], 5) for i in range(4)]; vaho(c, -110, 60, 150, t, 2, 220, BLA, 12)
    equis(c, 0, -40, 230, e); cerrar(t, sac=.012 * exp(e, 8)); letra("¿LA COMIDA?" if e < 0 else "TAMPOCO", 190, 540, 310, pop(d if e < 0 else e), .05, **(LETRA if e < 0 else ROJA))


def p_vea(t):
    d = t - T[5]; c = Cam(0, 0, 1.); sala(c, t); e = ss(.25, .5, d)
    for i in range(3): x = 470 - 235 * i - 110 * d + 150; medico(c, x, 25 - 9 * abs(sen(t * 7 + i)), 106, t + i * .4, i + 1, camina=8, mx=-.4, ab=.75, sucias=1, manos=[(x - 125, 190), (x + 120, 190)]); moscas(c, x, 60, t + i)
    p = (-300, 90 + 60 * (1 - pop(d + .05))); medico(c, *p, 200, t, 0, mx=.8, my=-.9, ab=1. + .35 * e, pup=.5 - .2 * e, boca=.7 * e); cerrar(t); letra("MMM...", 190, 540, 300, pop(d - .2), -.04, **VERD)
def p_morgue(t):
    d = t - T[6]; k = d / (F[6] - T[6]); u = ss(.10, 1., k); X = 760 * u; c = Cam(X, 0, 1.); sala(c, t, "#7F8AC4", "#8D98D0"); pieza(c, caja(560, -2400, 2000, 330), hx("#FFB3C4"), 0); [pieza(c, caja(560 + 180 * i, -2400, 650 + 180 * i, 330), hx("#FFC4D2"), 0) for i in range(8)]; linea(c, V((560, -2400), (560, 330)), 16)
    puerta(c, -230, 330, 300, 560, hx("#4B5590"), 1.); esqueleto(c, -215, 10, 92, t, 1); q = [cartelito(c, "MORGUE", -230, -330, 360, 110, 62, hx("#C9D2F2")), cartelito(c, "PARTOS", 930, -330, 360, 110, 62, BLA)]
    e = t - DIR; cama(c, 960, 20, 105, t, 0, ab=1.3 if e > .3 else 1, boca=.1 + .85 * ss(.3, .5, e), mx=-.8, susto=ss(.3, .5, e))
    x = 60 + 620 * u; medico(c, x, 20 - 10 * abs(sen(t * 9)), 108, t, 1, camina=11 * (k < .97), mx=.7, ab=.8, sucias=1, manos=[(x - 20, 130), (x + 175, 60)]); moscas(c, x + 150, 0, t); [germen(c, x + 150 - 60 * i, -80 - 30 * i - 20 * abs(sen(t * 8 + i)), 30, t, i, brazos=1) for i in range(3)]
    cerrar(t, vel=.2 * (.2 < k < .9)); [f() for f in q]; e > 0 and letra("¡DIRECTO!", 200, 540, 310, pop(e), -.05, **ROJA)
def p_sucias(t):
    d = t - T[7]; c = Cam(0, 0, 1.0 + .10 * ss(0, 1., d), .03 * sen(t * 7)); liso("#2F5E5A", "#A6DB4F", t=t, rayos=1.); Q = mano(c, 0, 230, 270, hx("#FFC59A"), .04 * sen(t * 5), 1, 1, 1, SACO[1])
    for i, p in enumerate(Q): germen(c, p[0], p[1] - 26 * abs(sen(t * 8 + i * 1.3)), 74 + 10 * (i % 3), t, i, "risa", brazos=.9)
    vaho(c, 0, -330, 170, t, 4, 190, MUGRE, 18); germen(c, -400, -430 - 20 * abs(sen(t * 9)), 62, t, 3, brazos=1); cerrar(t, fl=destello(d, .04)); letra("¡FIESTA!", 200, 540, 260, pop(d - .15) * (1 + .05 * sen(t * 18)), .06 * sen(t * 9), **CAL)


def p_balde(t):
    d = t - T[8]; e = d - .42; c = Cam(0, 0, 1.); sala(c, t); h = 900 * max(0, 1 - d / .42) ** 1.4
    for i, x in enumerate((-345, 345)): medico(c, x, 20 - 30 * exp(e, 6), 112, t, i + 1, mx=-.7 * (-1 if i == 0 else 1), my=.7, ab=1.2 if e > 0 else .8, boca=.4 * (e > 0), sucias=1, manos=[(x - 120, 200), (x + 120, 200)], galera=.4 * exp(e, 5))
    balde(c, 0, 60 - h, 165, t)
    if 0 < e < .6: [gota(c, 170 * s * (.5 + 2 * e) + 60 * s * i, 40 - 900 * e * (1 - e / .55) * (.6 + .2 * i) , 24, giro=s * .6) for s in (-1, 1) for i in range(3)]
    q = cartelito(c, "CLORO", 0, 215, 215, 84, 62, AMA) if h < 5 else lambda: None; polvo(c, 0, 330, e, 170, 8); cerrar(t, sac=.014 * exp(e, 8)); q(); e > 0 and letra("¡PUM!", 260, 540, 330, pop(e), -.05, **CAL)
def p_lava(t):
    d = t - LAVA; c = Cam(0, 0, 1.); liso("#2D7FE0", "#8FE6FF", t=t, rayos=1.2); burbujas(c, t, 14, 400); g = 34 * sen(t * 22)
    for s in (-1, 1): mano(c, s * 175 + g * .4, 130 + s * g, 165, [hx("#FFC59A"), hx("#EDB487")][s > 0], s * .22, -s, .8, max(0, 1 - d * 1.8), SACO[1])
    for i in range(14): a = i * 2.4; r = 90 + 40 * (i % 5); pieza(c, circ(r * cos(a) + g * .5, 60 + r * .8 * sen(a) + 6 * sen(t * 9 + i), 46 + 11 * (i % 3), 24), BLA, 8)
    for i in range(6): u = max(0, d - .06 * i); s = (-1) ** i; germen(c, s * (150 + 520 * u) + 20 * i, -60 - 700 * u + 1500 * u * u, 58, t, i, "susto", giro=s * u * 7, brazos=1)
    pieza(c, V(*[(x, 560 + 26 * sen(x * .012 + t * 6)) for x in range(-1100, 1101, 55)], (1100, 2000), (-1100, 2000)), hx("#5FC8FF"), 11, centro=(0, 1300)); cerrar(t, fl=destello(d, .04)); letra("¡A LAVARSE!", 175, 540, 300, pop(d), -.04, **LETRA)


def p_bajan(t):
    d = t - T[9]; m = en(9, 32.984) - T[9]; u = ss(m - .25, m + .75, d); n = 18.3 - 16.1 * u; c = Cam(0, 0, 1.); liso("#5B3FA8", "#3FD9D2", t=t, rayos=.3); pieza(c, caja(-455, -330, 455, 330, 26), hx("#2A2358"), 11)
    grilla(c, 0, 0, 62, t, round(n)); germen(c, 400 - 40 * sen(t * 5), 340 + 900 * max(0, u - .5) ** 2, 70, t, 0, "susto" if u > .1 else "risa", brazos=1); cerrar(t, fl=destello(d - m - .8, .06, (.6, 1, .7))); letra(f"{round(n)}", 330, 350, 340, pop(d - .02) * (1 + .18 * max(0, rebote(d - m - .75, 18, 5)) * (d > m + .75)), -.04, **(ROJA if u < .6 else VERD)); letra("DE CADA", 78, 760, 300, pop(d - .15), -.04, ancho=420, **LETRA); letra("100", 130, 760, 410, pop(d - .15), -.04, ancho=420, **LETRA)


def p_aplauso(t):
    d = t - T[10]; c = Cam(0, 0, 1.); liso("#2A1C72", "#8A3FA6", t=t); pieza(c, V((-130, -1100), (130, -1100), (330, 330), (-330, 330)), mez(hx("#8A3FA6"), AMA, .35), 0); piso(c, 330, hx("#A9683C")); pieza(c, circ(0, 332, 330, 40, ry=40), AMA, 9); e = t - NOA; k = ss(0, .3, e)
    [pieza(c, curva(V((s * 640, -1100), (s * 330, -1100), (s * 400, -300), (s * 350, 330), (s * 640, 330)), 6), hx("#C22F4F"), 11, centro=(s * 520, -300)) for s in (-1, 1)]
    medico(c, 0, -10 + 12 * k, 118, t, 0, my=-.5 * (1 - k), mx=.8 * sen(t * 5) * k, ab=.8 + .4 * k, boca=.7 * (1 - k), triste=k > .5, manos=[(-190 + 60 * k, -140 + 330 * k), (190 - 60 * k, -140 + 330 * k)]); g = -500 + 900 * ((t * .35) % 1)
    pieza(c, circ(g, 300, 44, 20, ry=30), hx("#D9A95E"), 7); [linea(c, V((g + q, 300), (g + q + 14 * sen(t * 9 + q), 340)), 6) for q in (-20, 0, 20)]      # la clásica bola de pasto
    cerrar(t); e < 0 and letra("¡TA-DÁ!", 210, 540, 320, pop(d - .05), -.05, **CAL); e > 0 and letra("CRI... CRI...", 140, 540, 320, pop(e), .03, **LETRA)
def p_enojo(t):
    d = t - ENOJ; c = Cam(0, -10, 1.1 - .1 * ss(0, .15, d)); liso("#C22F4F", "#FF7A3C", t=t, rayos=2.); piso(c, 330, hx("#7A3550")); [medico(c, x + 5 * sen(t * 50 + i), 0, 118, t + i, i + 1, ab=.8, enojo=1.2, boca=.4 + .3 * sen(t * 20 + i), humo=1.4, manos=[(x - 130, 170), (x + 130, 170)], mono=0, triste=1) for i, x in enumerate((-345, 0, 345))]; cerrar(t, sac=.012 * exp(d, 4), fl=destello(d, .05)); letra("¡GRRR!", 260, 540, 320, pop(d), .05 * sen(t * 30), **ROJA)
def p_caballero(t):
    d = t - T[11]; c = Cam(0, 0, 1. + .06 * ss(0, 1.8, d)); liso("#4A3B6B", "#D9A0C8", t=t, rayos=.5); medico(c, -150, -120, 200, t, 1, mx=.8, my=.1, ab=.62, boca=.35 * abs(sen(t * 10)), manos=[(-380, 330), None], sucias=0); Q = mano(c, 285, 150, 125, hx("#FFC59A"), .10 + .10 * sen(t * 4), -1, 1, .8, SACO[1])
    for i, p in enumerate(Q[:5]): germen(c, *p, 40 + 14 * ss(.7, .9, d), t, i, "picaro" if d < .9 else "risa", brazos=1 if d > .9 else None)
    [pieza(c, estrella((285 + 230 * cos(i * 1.9 + .4), 0 + 250 * sen(i * 1.9 + .4)), 62 * abs(sen(t * 4 + i)), 4, 1, 0, .34), BLA, 4) for i in range(5)]; cerrar(t); letra("¿SUCIAS?", 200, 540, 300, pop(d - .05), -.04, **LETRA); d > .95 and letra("¡JI JI JI!", 130, 760, 560, pop(d - .95), .08, ancho=560, **CAL)


def p_echan(t):
    d = t - T[12]; c = Cam(0, 0, 1.); patio(c, t); pieza(c, caja(-2000, -2400, -190, 330), hx("#FFE3B0"), 11); puerta(c, -330, 330, 230, 470, hx("#C22F4F"), 1.); e = d - .10; f = marco(-240, 130, 70, -.5 + .5 * exp(e, 5))
    tubo(c, V((-330, 130), (-250, 150), (-140, 110)), 60, SACO[2], 9); pieza(c, caja(-165, 60, -95, 160, 14), TINTA, 8); u = max(0, e); medico(c, 60 + 620 * u, 0 - 700 * u + 900 * u * u, 100, t, 0, ab=1.3, boca=.9, giro=.4 + 5 * u, manos=[(60 + 620 * u - 130, -700 * u + 900 * u * u), (60 + 620 * u + 130, -700 * u + 900 * u * u)] if u < .05 else None); cerrar(t, sac=.012 * exp(e, 8)); letra("¡FUERA!", 220, 540, 310, pop(e), .06, **ROJA)
def p_nocreen(t):
    d = t - CREE; c = Cam(0, 0, 1.); liso("#2D5F9E", "#8FB6F0", t=t, rayos=-.5); piso(c, 330, hx("#46507A")); [medico(c, x, 0, 118, t + i, i + 1, ab=.05, enojo=.6, boca=.5 if i == 1 else 0, manos=[(x - 102, 0), (x + 102, 0)], giro=.06 * sen(t * 9 + i)) for i, x in enumerate((-345, 0, 345))]; cerrar(t); letra("¡LA LA LA!", 200, 540, 320, pop(d), .05 * sen(t * 12), **CAL)
def p_encierran(t):
    d = t - ENCI; e = d - .22; c = Cam(0, 0, 1. + .05 * ss(.2, 1, d)); cuarto(c, t, "#4B5078", "#535986", "#3A3F63"); medico(c, 0, 20, 122, t, 0, triste=1, ab=.7, my=.5, manos=[(-92, 120), (92, 120)] if e > 0 else None); h = 1500 * max(0, 1 - d / .22) ** 1.5
    for x in range(-475, 476, 190): linea(c, V((x, -1300 - h), (x, 345 - h)), 44); linea(c, V((x, -1300 - h), (x, 345 - h)), 24, GRIS)
    for y in (-330, 250): linea(c, V((-900, y - h), (900, y - h)), 50); linea(c, V((-900, y - h), (900, y - h)), 28, GRIS)
    e > 0 and [pieza(c, circ(s * 75, 120, 30, 16), hx("#FFD2AE"), 8) for s in (-1, 1)]; cerrar(t, sac=.012 * exp(e, 8), fl=(.10, .06, .22, .08)); e > 0 and letra("¡CLANC!", 200, 540, 320, pop(e), -.05, **LETRA)


def p_germenes(t):
    d = t - T[13]; c = Cam(0, 0, 1.); R_ = 60 + 480 * ss(.35, .95, d); liso("#101B2B", "#2A2358", t=t)
    if d < .75:
        f = marco(0, 60, 200 * (1 + 2.2 * ss(.35, .75, d))); [linea(c, f(np.array(P)), w_, col) for w_, col in ((78, TINTA), (56, hx("#6C7391"))) for P in ([(-.9, 1.35), (.9, 1.35)], [(.5, 1.35), (.75, .4), (.35, -.4)], [(-.5, .75), (.5, .75)])]; tubo(c, f(V((.45, -1.3), (.1, -.35), (-.15, .35))), 90, ORO, 10)
    else: pieza(c, circ(0, 20, R_ + 26, 70), GRIS, 12)
    if d > .45: pieza(c, circ(0, 20, R_, 70), hx("#D9F7E0"), 10); [germen(c, R_ * .66 * cos(i * 2.4) * ((i + .6) / 7.5) ** .5 * 1.25, 20 + R_ * .66 * sen(i * 2.4) * ((i + .6) / 7.5) ** .5 * 1.25 - 12 * abs(sen(t * 8 + i)), R_ * .16, t, i, "susto" if d < 1.15 else "risa", brazos=1) for i in range(8)]
    cerrar(t, fl=destello(d - .45, .05)); d > .55 and letra("¡GÉRMENES!", 175, 540, 280, pop(d - .55), -.05, **VERD)
def p_razon(t):
    d = t - TENIA; e = t - en(13, 46.75); c = Cam(0, 0, 1.); liso("#F4A940", "#FFE9A8", t=t, rayos=.7); piso(c, 330, hx("#7CC95A")); pieza(c, caja(-210, 150, 210, 330, 8), hx("#CFC9E0"), 11); pieza(c, caja(-250, 120, 250, 165, 8), hx("#E6E1F2"), 11); medico(c, 0, -205, 114, t, 0, ab=.85, boca=.1, manos=[(-150, 50), (175, -250)]); jabon(c, 185, -290, 62, .1); P = circ(0, -345, 88, 40, ry=20); linea(c, np.vstack([P, P[:1]]), 30); linea(c, np.vstack([P, P[:1]]), 14, AMA)
    [medico(c, x, 125, 72, t + i, i + 1 + (i > 0), triste=1, ab=.9, mx=-.8 * s, my=-.6, galera=.0, manos=[(x - 60, 260), (x + 60, 260)], humo=0) for i, (s, x) in enumerate(((-1, -400), (1, 400)))]
    for i in range(18): u = (t * .5 + i * .19) % 1; pieza(c, rot(caja(-15, -9, 15, 9), t * 6 + i) + (-520 + (i * 173) % 1040, -900 + 1200 * u), (ROJO, ORO, TUR, BLA)[i % 4], 5)
    q = c([(0, 245)])[0]; cerrar(t); letra("PERDÓN", 78, q[0], q[1], pop(d), 0, **ROJA); e > 0 and letra("¡TENÍA RAZÓN!", 150, 540, 300, pop(e), -.04, **CAL)


def p_hoy(t):
    d = t - T[14]; e = t - GANA; c = Cam(0, 0, 1. + .04 * ss(0, 2.4, d)); pieza(c, caja(-2000, -2400, 2000, 2400), hx("#8FE0F0"), 0); [linea(c, V((-1000, y), (1000, y)), 5, BLA) for y in range(-900, 340, 120)]; [linea(c, V((x, -1100), (x, 330)), 5, BLA) for x in range(-600, 601, 120)]; piso(c, 330, hx("#5FA8D9"))
    persona(c, -215, -90, 128, 5, t, mx=.7, my=.5 if e < 0 else -.7, ab=1.05, boca=.3 + .5 * (e > 0), largo=2.35); pieza(c, V((20, 60), (470, 60), (390, 200), (100, 200)), BLA, 11); pieza(c, caja(200, 200, 290, 330), BLA, 11); tubo(c, V((400, 60), (400, -90), (300, -110), (250, -30)), 34, GRIS, 9)
    linea(c, V((250, -20), (250, 90)), 44); linea(c, V((250, -20), (250, 90)), 28, hx("#5FD0FF")); g = 14 * sen(t * 18); tubo(c, V((-120, 60), (40, 90), (215 + g, 55)), 46, hx("#2FB88A"), 8); tubo(c, V((-120, 100), (50, 140), (262 - g, 75)), 46, hx("#2FB88A"), 8); [pieza(c, circ(x + g * s, y, 34, 18), hx("#FFDDBE"), 8) for x, y, s in ((225, 52, 1), (275, 78, -1))]
    for i in range(9): pieza(c, circ(250 + 75 * cos(i * 2.4), 62 + 38 * sen(i * 2.4) + 4 * sen(t * 9 + i), 24 + 6 * (i % 3), 18), BLA, 6)
    burbujas(c, t, 9, 100, 1000, 20); [germen(c, 170 + 60 * i + 30 * sen(t * 6 + i), 90 + 260 * ((t * .9 + i * .3) % 1) ** 2, 30, t, i, "susto", giro=t * 5, brazos=1) for i in range(3)]
    if e > -.45: k = pop(e + .45); y = -330 + 14 * sen(t * 5); P = circ(170, y - 122, 66, 34, ry=15); [pieza(c, curva(V((170 + s * 30, y + 95), (170 + s * (170 + 18 * sen(t * 16)), y - 10), (170 + s * 190, y + 90), (170 + s * 120, y + 150), (170 + s * 30, y + 130)), 6), BLA, 9) for s in (-1, 1)]; medico(c, 170, y, 88 * min(1.1, k), t, 0, ab=.95, my=.4, boca=.7, manos=[(60, y - 90), (285, y - 90)] if k > .8 else None); linea(c, np.vstack([P, P[:1]]), 26); linea(c, np.vstack([P, P[:1]]), 12, AMA)
    neo("J", 47.9 * 24 + d * 20, *c([(-415, 345)])[0], 230 * c.z); cerrar(t); e > 0 and letra("+1 PUNTO", 175, 540, 270, pop(e), -.05, **CAL)
def p_vuelta(t):
    d = t - T[15]; k = d * 3.2; i = int(k) % 1; c = Cam(0, 0, 1.); D_ = T[15] + .95
    if d < .95: L = [p_razon, p_encierran, p_lava, p_morgue, p_viena, p_ofende]; f = L[min(5, int(d / .95 * 6))]; a = {p_razon: TENIA + .8, p_encierran: ENCI + .7, p_lava: LAVA + .5, p_morgue: DIR + .5, p_viena: T[1] + 1.2, p_ofende: OFEN + .6}[f]; f(a - (d % .16)); u = 0; [gl.sprite(E.sal, gl.textura(E.Image.new("RGBA", (8, 8), (255, 253, 244, 255))) if not _px else _px[0], 540, (q * 330 + t * 2600) % 1920, 1080, 16 + 10 * q, .55) for q in range(5)]; letra("<<", 260, 540, 900, 1, 0, **LETRA)
    else: pide(t - D_, 0.); cerrar(t, fl=destello(t - D_, .06))
_px = []


def planos():
    _px.append(gl.textura(E.Image.new("RGBA", (8, 8), (255, 253, 244, 255)))); g = .05
    return [(0, p_gancho), (OFEN - g, p_ofende), (T[1] - g, p_viena), (T[2] - g, p_sala1), (AHI - g, p_salas), (T[3] - g, p_porque), (T[4] - g, p_aire), (en(4, 19.39) - g, p_comida), (T[5] - g, p_vea), (T[6] - g, p_morgue), (T[7] - g, p_sucias), (T[8] - g, p_balde), (LAVA - g, p_lava), (T[9] - g, p_bajan), (T[10] - g, p_aplauso), (ENOJ - g, p_enojo), (T[11] - g, p_caballero), (T[12] - g, p_echan), (CREE - g, p_nocreen), (ENCI - g, p_encierran), (T[13] - g, p_germenes), (TENIA - g, p_razon), (T[14] - g, p_hoy), (T[15] - g, p_vuelta)]


def efectos(p, r, R):
    pon = R.pon; risitas = lambda t, n, g=.13: [pon(p, R.vocecita(r.uniform(600, 1100), .16, r, 1.3), t + .11 * i, g, r.uniform(-.7, .7)) for i in range(n)]; error = lambda t: [pon(p, R.boing(95, .35), t + .13 * i, .5) for i in range(2)]
    pon(p, R.plop(500), .05, .4); risitas(.5, 7, .09); pon(p, R.desliza(400, 1300, .35), 1.38, .16); pon(p, R.splat(300), 1.75, .4); pon(p, R.splat(260), .15, .3); [pon(p, R.vocecita(f, .5, r, 1.5), OFEN + .04 * i, .22, (i - 1) * .6) for i, f in enumerate((220, 300, 260))]; R.golpe(p, OFEN, .7); [pon(p, R.plop(700 + 100 * i), OFEN + .25 + .1 * i, .25) for i in range(3)]
    R.pasos(p, T[1] + .1, 14, .10, .22); [pon(p, R.campana(f, 1.6), T[1] + .75 + .5 * i, .22) for i, f in enumerate((392, 330))]; pon(p, R.desliza(520, 180, 1.4, 1.3), T[2] + 1., .16); pon(p, R.soplo(.4, 2000, 300, .2), T[2] + 1.9, .3); risitas(T[2] + .3, 5, .06)
    pon(p, R.plop(330), AHI, .4); pon(p, R.plop(330), AHI + .15, .35); pon(p, R.campana(990, .6), AHI + .7, .25); [pon(p, R.plop(400 + 90 * i), T[3] + .1 + .22 * i, .3) for i in range(5)]; pon(p, R.boing(220), T[3] + .75, .25)
    [pon(p, R.snif(.3), T[4] + .05 + .4 * i, .4) for i in range(2)]; error(en(4, 18.73)); [pon(p, R.plop(260), en(4, 19.39) + .25 * i, .35) for i in range(3)]; error(en(4, 20.45)); pon(p, R.soplo(.35, 300, 4000, .8), T[5] - .1, .3); pon(p, R.boing(300), T[5] + .3, .35); R.pasos(p, T[5], 7, .18, .2)
    R.pasos(p, T[6], 14, .16, .28); [pon(p, R.tic(True), T[6] + .15 + .12 * i, .35, -.5) for i in range(5)]; pon(p, R.vocecita(620, .6, r, 1.6), DIR + .35, .22); risitas(T[7], 9, .16); [pon(p, R.bum(.2, 130, 60), T[7] + .23 * i, .4) for i in range(5)]
    R.cae(p, 1400, .4, T[8], .15); R.golpe(p, T[8] + .42); pon(p, R.crac(), T[8] + .42, .4); R.glu(p, T[8] + .5, 5, r); pon(p, R.soplo(.9, 500, 3000, .4), LAVA, .35); R.glu(p, LAVA, 14, r, .22); [pon(p, R.desliza(1200, 300, .35), LAVA + .08 * i, .09, r.uniform(-.7, .7)) for i in range(5)]
    m = en(9, 32.984); [pon(p, R.plop(300 + 30 * i, .1), m - .1 + .05 * i, .2) for i in range(16)]; R.tada(p, m + .8); R.tada(p, T[10] + .05, (72, 76, 79, 84), .22); [pon(p, R.campana(4200, .10), NOA + .05 + .07 * i, .10) for i in (0, 1, 2)]
    [pon(p, R.vocecita(f, .5, r, .8), ENOJ + .03 * i, .24, (i - 1) * .6) for i, f in enumerate((150, 190, 170))]; pon(p, R.soplo(.6, 2500, 6000, .3), ENOJ, .35); pon(p, R.campana(2100, .5), T[11] + .1, .14); risitas(T[11] + .95, 8, .17)
    pon(p, R.crac(), T[12] + .1, .5); R.golpe(p, T[12] + .1, .6); pon(p, R.desliza(300, 1300, .5), T[12] + .12, .2); [pon(p, R.vocecita(f, .16, r, 1.), CREE + .2 * i, .18) for i, f in enumerate((330, 392, 330))]; pon(p, R.crac(), ENCI + .2, .7); [pon(p, R.campana(f, 1.1), ENCI + .2, .22) for f in (180, 267, 395)]
    pon(p, R.soplo(.5, 300, 5000, .85), T[13] + .05, .4); pon(p, R.plop(300), T[13] + .5, .4); risitas(T[13] + .7, 9, .11); R.tada(p, TENIA); R.tada(p, en(13, 46.75), (76, 79, 84, 88), .2); pon(p, R.soplo(1.8, 900, 2500, .5), T[14], .22); R.glu(p, T[14] + .2, 12, r, .14); R.tada(p, GANA, (79, 84, 88), .22)
    pon(p, R.desliza(300, 2400, .9), T[15], .16); [pon(p, R.vocecita(r.uniform(500, 1500), .07, r, 1.4), T[15] + .07 * i, .12) for i in range(12)]; pon(p, R.tic(), T[15] + .95, .5)


if __name__ == "__main__": motor.correr(__file__, "manos", FIN, VEL, VOZ, planos, efectos, calla=[(NOA, ENOJ), (ENCI + .2, T[13])])
