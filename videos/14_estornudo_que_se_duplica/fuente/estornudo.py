"""Video 14: ¿y si estornudaras el doble de fuerte cada segundo?"""
import math, motor
from extra import *
VEL = 1.13; VOZ, T, F, FIN = motor.encadena("estornudo", VEL, pausa=.14, extra={**{i: .46 for i in (2, 4, 6, 8, 10)}, 17: .12, 20: .52}); FIN = round(F[20] + .45, 2)
A = [T[i] - .50 for i in (2, 4, 6, 8, 10)]                   # los cinco estornudos de la mesa
PASA, BUM, JET, LLEGA, SALE_, PUF, CODO = T[11] + 1.75, T[12] + .95, T[13] + 1.0, F[14] - .1, T[15] + .75, T[17] + .55, T[20] - .55
KMH = lambda n: 16 * 2 ** n
miles = lambda n: f"{n:,}".replace(",", ".")
MOC_, MOC2, MOC3 = hx("#A6DB4F"), hx("#D3F28A"), hx("#6FA82E")
DOBLES = [.35 + .235 * i for i in range(13)]


def velocimetro(n, d, t, y=(235, 385)): cartelon(f"SEGUNDO {n}", 88, y[0], d + .3, col="blanco", giro=0); cartelon(f"{miles(KMH(n))} km/h", 165, y[1], d, giro=-.02)
def moco(c, x, y, r, t, giro=0., cola=1., casco=False, lentes=False, boca=.5, mx=.4, my=0., ab=1., sx=1., sy=1., triste=0., enojo=0.):
    """El protagonista: un moco volador. cola: largo de la estela que arrastra."""
    f = marco(x, y, r, giro, sx, sy); w = max(5, r * .06)
    if cola > .05:
        for i, (dy, l, g) in enumerate(((-.52, 1.7, .34), (.50, 1.9, .36), (0, 2.8, .62))): u = np.linspace(0, 1, 12); P = f(np.stack([-.3 - l * cola * u, dy + .16 * np.sin(u * 7 - t * 26 + i * 2) * u], 1)); q = r * g * 2 * (1 - .85 * u); linea(c, P, q + 2 * w); linea(c, P, q, MOC3 if i < 2 else MOC_)
    a = np.linspace(0, 2 * pi, 60, endpoint=False); q = 1 + .05 * np.sin(a * 5 + t * 9); pieza(c, f(np.stack([q * np.cos(a), q * np.sin(a)], 1)), MOC_, w); cola > .3 and pieza(c, f(circ(-.80, .02, .56, 26, ry=.66)), MOC_, 0); pieza(c, f(circ(-.35, -.58, .26, 18, ry=.13)), MOC2, 0)
    par_ojos(c, f, r, w, y=-.12, tam=.27, sep=.34, mx=mx, my=my, ab=ab, giro=giro, triste=triste, enojo=enojo, cejas=not lentes); boca_(c, f, w, .42, boca, .26, triste)
    if lentes: anteojos(c, f, -.12, w)
    if casco: P = f(circ(0, 0, 1.32, 50)); P = np.vstack([P, P[:1]]); linea(c, P, w * 3.4); linea(c, P, w * 1.6, BLA); linea(c, f(circ(0, 0, 1.10, 12, 3.5, 4.4)), w * 1.4, BLA); pieza(c, f(caja(-.62, 1.10, .62, 1.42, .12)), hx("#F4A940"), w)
def perfil(c, x, y, r, t, carga=0., suelta=0.):
    """El que estornuda, de costado, mirando a la derecha. Devuelve dónde está la boca."""
    g = -.38 * carga + .30 * suelta; x += r * (-.22 * carga + .24 * suelta); w = max(5, r * .05); f = marco(x, y, r, g); h = marco(x, y, r, 0); PI, PE = hx("#FFDDBE"), hx("#FF8A3C")
    pieza(c, h(curva(V((-.55, .7), (-1.1, 1.2), (-1.25, 6), (.85, 6), (.80, 1.3), (.25, .7), (-.55, .7)), 6)), hx("#2FB88A"), w, centro=uno(h, 0, 3)); a = .5 + .5 * sen(t * 40) * carga
    P = V((.30, -1.0), (.62, -.55), (.74, -.22), (1.16, .10), (1.08, .26), (.80, .27), (.86, .44), (.78, .86), (.30, 1.04), (-.35, .98), (-.86, .5), (-.95, -.2), (-.6, -.85), (0, -1.04), (.30, -1.0)); pieza(c, f(curva(P, 6)), PI, w, centro=uno(f, 0, 0))
    pieza(c, f(curva(V((-.70, .55), (-1.12, .25), (-1.05, -.35), (-1.30, -.75), (-.78, -.90), (-.62, -1.42), (-.18, -1.10), (.22, -1.46), (.38, -.92), (.70, -.62), (.10, -.62), (-.42, -.35), (-.48, .10), (-.70, .55)), 5)), PE, w, centro=uno(f, -.55, -.62)); pieza(c, f(circ(-.38, .12, .19, 20, ry=.24)), PI, w)
    pieza(c, f(circ(.30, .42, .17, 18, ry=.12)), hx("#FFA7A0"), 0); m = max(suelta, .55 * carga); pieza(c, f(circ(.60, .58, .10 + .16 * m, 22, ry=.04 + .27 * m)), OSC, w * .8)
    if suelta > .1 or carga > .5: linea(c, f(V((.18, -.36), (.50, -.20), (.18, -.06))), w * 1.6)
    else: pieza(c, f(circ(.36, -.18, .21, 22, ry=.25)), BLA, w * .8); pieza(c, f(circ(.44, -.16, .10, 14)), TINTA, 0)
    linea(c, f(V((.12, -.56 - .1 * carga), (.52, -.50 - .22 * carga))), w * 1.6); return uno(f, .95, .55)
def chorro(c, p, e, k, t, ang=0.):
    """Lo que sale: e, segundos desde el estornudo; k, fuerza de 0 a 1."""
    if 0 < e < .62:
        q = 1 - ss(.36, .62, e); L = (250 + 900 * k) * (1 - math.exp(-e * 11)); r = np.random.default_rng(3)
        for i in range(int(8 + 10 * k)): a = ang + r.uniform(-1, 1) * (.42 - .20 * k); l = L * r.uniform(.5, 1.1); u = V((cos(a), sen(a)))[0]; linea(c, V(np.array(p) + u * l * .25, np.array(p) + u * l), (8 + 20 * k) * q + 1, BLA if i % 3 else MOC2)
        for i in range(int(7 + 9 * k)): a = ang + r.uniform(-1, 1) * (.40 - .16 * k); l = L * r.uniform(.5, 1.25); pieza(c, circ(p[0] + l * cos(a), p[1] + l * sen(a) + 260 * e * e, (13 + 20 * k * r.random()) * q + 2, 14), MOC_, 6)
def peluquin(c, x, y, r, giro=0.): f = marco(x, y, r, giro); pieza(c, f(curva(V((-.86, .30), (-.98, -.30), (-.45, -.72), (.45, -.76), (.98, -.24), (.86, .32), (.50, -.02), (.05, .12), (-.40, -.04), (-.86, .30)), 7)), hx("#8A4A2B"), max(5, r * .05), centro=uno(f, 0, -.35)); linea(c, f(curva(V((-.4, -.45), (0, -.58), (.5, -.35)))), r * .05, hx("#5B3426"))
def abuelo(c, x, y, r, t, peluca=True, sopa=0., cuerpo=True, **k):
    """El abuelo: bigote canoso y, si queda, peluquín."""
    cabeza(c, x, y, r, 1, t, pelo="#E4E6F2", ropa="#8E5BD0", cuerpo=cuerpo, **k); f = marco(x, y, r, k.get("giro", 0.)); peluca and peluquin(c, *uno(f, 0, -.72), r)
    if sopa > 0:
        [pieza(c, f(np.vstack([circ(q, -.42, .16 * sopa, 12, pi, 2 * pi), circ(q, -.42 + l * sopa, .13 * sopa, 12, 0, pi)])), NAR, r * .045) for q, l in ((-.62, .5), (-.36, .25), (.05, .30), (.42, .55), (.68, .3))]
        [linea(c, f(curva(V((q, -.9), (q + .16, -.72), (q - .1, -.55), (q + .1, -.38)))), r * .17) or linea(c, f(curva(V((q, -.9), (q + .16, -.72), (q - .1, -.55), (q + .1, -.38)))), r * .09, AMA) for q in (-.45, .15, .5)]


def comedor(t, n, d, e, k):
    """La mesa familiar, con el estornudo número n. e: segundos desde que sale; k: fuerza."""
    v = 13 * k * exp(e, 3.5) * sen(t * 90); c = Cam(v, -10 + v * .6, 1.03 + .05 * ss(-1.2, 0, e) - .04 * pop(e), -.05 * k * (pop(e) if e > 0 else 0)); cuarto(c, t, "#F2C14E", "#F6CF73", "#B9744A"); so = e > 0
    g = (.9 * k * math.exp(-max(0, e) * 1.2) * sen(e * 14) if so else 0) + (.9 if n >= 3 and so else 0); f = marco(60, -330, 1, g * .7); linea(c, V((60, -470), (60, -330)), 7); pieza(c, f(caja(-95, 0, 95, 130, 8)), hx("#7D5BE0"), 11); pieza(c, f(caja(-70, 24, 70, 106)), hx("#BFE9F5"), 6); pieza(c, f(V((-60, 104), (-15, 45), (15, 80), (35, 55), (65, 104))), VERDE, 5, centro=uno(f, 0, 95))
    return c, so
def mesa(c, t, plato=True, serv=True):
    pieza(c, caja(-620, 250, 620, 1200), hx("#F4F0FF"), 11); [pieza(c, caja(-600 + 200 * i, 262, -500 + 200 * i, 1200), hx("#FF8FA3"), 0) for i in range(7)]; pieza(c, caja(-640, 215, 640, 275, 20), BLA, 11)
    if serv: pieza(c, V((-150, 214), (-85, 95 + 5 * sen(t * 3)), (-20, 214)), hx("#FF8FA3"), 9)
    if plato: plato_(c, 110, 175, 1., t)
def plato_(c, x, y, s, t, giro=0., sopa=True): f = marco(x, y, 100 * s, giro); sopa and pieza(c, f(circ(0, -.30, .92, 30, ry=.24)), NAR, 8); pieza(c, f(np.vstack([circ(0, -.28, 1., 24, 0, pi, ry=.72)])), hx("#5FC8F2"), 9, centro=uno(f, 0, .1)); sopa and [linea(c, f(V((-.45 + .4 * i, -.75), (-.4 + .4 * i + .1 * sen(t * 5 + i), -1.25))), 9, BLA) for i in range(3)]


def plano_gancho(t):
    n = sum(t >= a for a in DOBLES); u = min(1, t / 3.3); k = n / 13; a = t - DOBLES[n - 1] if n else t; c = Cam(0, 60, 1.0 + .22 * u + .05 * exp(a, 8), .05 * sen(t * 34) * k); liso(mez(hx("#1FA9A2"), hx("#C2304F"), k), mez(hx("#FFE14D"), hx("#FF7A3C"), k), c3=BLA, t=t, rayos=1. + 4 * k, ce=(0, 40)); v = 16 * k * sen(t * 75)
    cabeza(c, v, 110 - 34 * sen(min(1, u * 1.2) * pi / 2), 300, 5, t, boca=.45 + .5 * abs(sen(t * 5 + 1)), ab=.10 if (t * 2.1) % 1 < .55 else .7, my=-1, infla=.5 * k + .3 * exp(a, 7), giro=.05 * sen(t * 6), nz=1.35 + .5 * exp(a, 7) + .4 * k, sx=1 + .05 * exp(a, 8), sy=1 - .04 * exp(a, 8), largo=8)
    for i in range(int(4 + 8 * k)): q = (t * (1.3 + k) + i * .23) % 1; an = i * 2.4; l = 760 - 560 * q; linea(c, V((l * cos(an), 170 + l * sen(an)), ((l + 90) * cos(an), 170 + (l + 90) * sen(an))), 10 * q + 2, BLA)
    cartelon("¿x2 CADA SEGUNDO?", 96, 250, t + .3, col="blanco", giro=0); cartelon(f"{miles(16 * 2 ** max(0, n - 1))} km/h", 170, 400, a + (.3 if n == 0 else .03), giro=-.02); cierra(t, sac=.006 * k + .006 * exp(a, 9))
def plano_mesa(n):
    ini = T[(1, 3, 5, 7)[n]]; k = (.15, .4, .65, 1.)[n]
    def plano(t):
        d = t - ini; e = t - A[n]; c, so = comedor(t, n, d, e, k); ca = ss(-.75, -.12, e) * (not so); su = (1 - ss(.45, .8, e)) if so else 0.; b = max(0, e)
        kw = dict(peluca=n < 2, sopa=.7 if n == 2 else 0.)
        if n == 0: abuelo(c, 330, -10, 135, t, mx=-.8, ab=1.3 if so else .8, boca=.35 if so else 0)
        if n == 1: abuelo(c, 330, -10, 135, t, sopa=pop(b - .24), mx=-.8, ab=1.3 if not so or b < .24 else .12, boca=-1. if b > .24 else 0)
        if n == 2: abuelo(c, 330 + 10 * sen(t * 60) * su, -10, 135, t, peluca=not so, sopa=.7, mx=-.5 if not so else .8, my=0 if not so else -.9, ab=.6 if not so else 1.35, boca=0 if not so else .7)
        if n == 3 and not so: abuelo(c, 330, -10, 135, t, peluca=False, sopa=0, mx=-.8, ab=1.3, boca=-1.)
        p = perfil(c, -300, 0, 150, t, ca, su); mesa(c, t, plato=n == 0 or (n == 1 and not so), serv=n == 0 and not so); chorro(c, p, e, k, t, .10)
        if n == 0 and so: q = 1 - math.exp(-b * 2.2); x, y = -85 + 420 * q, 150 - 560 * q + 60 * sen(b * 8); pieza(c, rot(curva(V((-65, 0), (-20, -45), (40, -20), (65, 30), (10, 45), (-65, 0)), 5), b * 4) + (x, y), hx("#FF8FA3"), 9)
        if n == 1 and so: q = min(1, b / .24); x, y = 110 + 200 * q, 175 - 260 * sen(q * pi * .62); plato_(c, x + 160 * max(0, b - .24), y + 900 * max(0, b - .30) ** 2, 1., t, 2.4 * q + 5 * max(0, b - .24), sopa=False); b < .24 and [pieza(c, circ(130 + 190 * q + 30 * i, 100 - 190 * q + 26 * (i % 3), 28, 16), NAR, 7) for i in range(4)]
        if n == 2 and so: q = 1 - math.exp(-b * 2.0); peluquin(c, 330 + 130 * sen(b * 5), -110 - 330 * q, 128, b * 5); [linea(c, V((250 + 60 * i, -170), (245 + 60 * i, -215 - 20 * sen(t * 20 + i))), 9, BLA) for i in range(3)]
        if n == 3 and so:
            q = b * 1.05; x, y = 170 + 190 * cos(q * 5.2) + 900 * max(0, b - 1.25), -70 - 130 * sen(q * 5.2); s = 1; velocidad(t, 9, .7, .06); abuelo(c, x, y, 105, t, peluca=False, giro=b * 7, cuerpo=False, boca=.9, ab=1.4); f = marco(x, y, 105, b * 7); brazo(c, f(V((-.6, 1.1), (-1.3, .8), (-1.5, .1))), 38, hx("#E9A878"), hx("#8E5BD0")); brazo(c, f(V((.6, 1.1), (1.3, .8), (1.5, .1))), 38, hx("#E9A878"), hx("#8E5BD0")); pieza(c, f(caja(-.62, .90, .62, 2.1, .25)), hx("#8E5BD0"), 8); [pieza(c, f(caja(q_ - .20, 2.0, q_ + .20, 2.9, .1)), hx("#3A3F78"), 7) for q_ in (-.32, .32)]; abuelo(c, x, y, 105, t, peluca=False, giro=b * 7, cuerpo=False, boca=.9, ab=1.4)
        velocimetro(n, d, t); cartelon(("¡Achís!", "¡ACHÍS!", "¡ACHÍÍÍS!", "¡ACHÍÍÍÍÍS!")[n], (110, 145, 165, 190)[n], 610, e, x=(470, 480, 500, 530)[n], giro=-.10, col="verde", fin=.75, tiembla=.02 * k, t=t); n == 3 and cartelon("HURACÁN", 150, 1240, t - T[7] - .75, col="rojo", fin=A[3] - T[7] - .75); cierra(t, sac=.030 * k * exp(e, 4), fl=destello(e, .04))
    return plano
def plano_techo(t):
    d = t - T[9]; e = t - A[4]; so = e > 0; b = max(0, e); v = 12 * exp(e, 3) * sen(t * 85); c = Cam(v, -60 - 200 * pop(b) * so, 1.02 - .10 * ss(0, .5, e)); patio(c, t, rayos=.3 if not so else 2.); infl = 1 + (.05 * ss(-.5, 0, e) * abs(sen(t * 30)) if not so else 0)
    f = lambda P: np.asarray(P, float) * (infl, 1) + (0, 0); pieza(c, f(caja(-300, -60, 300, 335)), hx("#FFE9C9"), 11); pieza(c, f(caja(-60, 130, 60, 335, 8)), hx("#C98350"), 10); [pieza(c, f(caja(x - 62, 20, x + 62, 140, 8)), hx("#8FE6FF") if not so else AMA, 10) for x in (-185, 185)]; [linea(c, f(V((x, 20), (x, 140))), 7) for x in (-185, 185)]
    if so: cabeza(c, 0, -110, 105, 5, t, cuerpo=False, boca=.95 if b < .5 else .3, ab=.1 if b < .5 else 1.3, my=-.9); pieza(c, f(caja(-300, -64, 300, 20)), hx("#FFE9C9"), 0); linea(c, f(V((-300, -60), (-60, -60))), 11); linea(c, f(V((60, -60), (300, -60))), 11); [linea(c, V((x, -150), (x * 1.5, -520)), 14 * (1 - ss(.3, .8, b)) + 1, BLA if i % 2 else MOC2) for i, x in enumerate((-250, -170, -90, 90, 170, 250))]
    y = -60 - 300 * (1 - math.exp(-b * 3)) + 24 * sen(b * 5); g = .22 * sen(b * 3.2); h = marco(0, y, 1., g); pieza(c, h(caja(110, -250, 190, -90)), hx("#C2584A"), 10)
    pieza(c, h(V((-370, 0), (-220, -190), (220, -190), (370, 0))), hx("#E8503A"), 12, centro=uno(h, 0, -90)); [linea(c, h(V((-300 + 24 * i, -48 * i - 46), (300 - 24 * i, -48 * i - 46))), 7, hx("#A93328")) for i in range(3)]; x, q = uno(h, 60, -285); abuelo(c, x, q, 82, t, peluca=False, cuerpo=False, giro=g, boca=.9 if so else 0, ab=1.4 if so else .7, my=.6 if so else 0); brazo(c, h(V((60, -215), (100, -170), (165, -180))), 34, hx("#E9A878"), hx("#8E5BD0"))
    velocimetro(4, d, t); cartelon("¡ACHÍÍÍÍÍÍS!", 180, 1165, e, col="verde", fin=.8, tiembla=.03, t=t); cierra(t, sac=.03 * exp(e, 4), fl=destello(e, .05))
def auto(c, x, y, s, t, ab=1., mx=.6, boca=.1):
    """Auto de carrera de costado, sin marca."""
    f = marco(x, y, s); R_ = hx("#E8303F"); pieza(c, f(V((-2.5, -.95), (-1.85, -.95), (-1.85, -.55), (-2.5, -.55))), TINTA, 8); linea(c, f(V((-2.1, -.6), (-1.9, -.1))), 16)
    cx, cy = uno(f, -.12, -.72); r = s * .42; pieza(c, circ(cx, cy, r, 30), AMA, 9); pieza(c, np.vstack([circ(cx + r * .25, cy, r * .72, 16, -1.0, 1.0), [(cx - r * .1, cy + r * .5), (cx - r * .1, cy - r * .5)]]), BLA, 7); pieza(c, circ(cx + r * (.45 + .2 * mx), cy, r * .2, 12), TINTA, 0)
    pieza(c, f(curva(V((-2.2, .30), (-2.2, -.25), (-1.2, -.62), (-.6, -.35), (.4, -.40), (1.4, -.05), (2.6, .16), (2.6, .36), (-2.2, .30)), 5)), R_, 10, centro=uno(f, -.2, 0)); pieza(c, f(caja(2.05, .28, 2.85, .44, .05)), TINTA, 6); pieza(c, f(circ(-.95, -.1, .26, 20)), BLA, 6)
    for q in (-1.55, 1.55): p = uno(f, q, .22); pieza(c, circ(*p, s * .52, 30), hx("#2A2440"), 9); pieza(c, circ(*p, s * .24, 18), GRIS, 6); a = t * 40; linea(c, V((p[0] - s * .2 * cos(a), p[1] - s * .2 * sen(a)), (p[0] + s * .2 * cos(a), p[1] + s * .2 * sen(a))), 8)
def plano_f1(t):
    d = t - T[11]; o = t - PASA; c = Cam(5 * sen(t * 50), 5 * cos(t * 43), 1.03); liso("#4FC3F0", "#C9F2FF", t=t); pieza(c, caja(-900, -260, 900, 60), hx("#6A4FC0"), 10); X = -560 + (np.arange(27) % 9) * 150 - (t * 900) % 150; Y = -205 + 88 * (np.arange(27) // 9); P = c(np.stack([X, Y], 1)); gente(P[:, 0], P[:, 1], 36., (np.arange(27) * .618) % 1, t, boca=.6, brazos=.8)
    pieza(c, caja(-900, 60, 900, 150), BLA, 9); [pieza(c, caja(-900 + 240 * i - (t * 2600) % 240, 66, -780 + 240 * i - (t * 2600) % 240, 144), ROJO, 0) for i in range(9)]; piso(c, 150, hx("#5A5F7D")); [pieza(c, caja(-1000 + 400 * i - (t * 3000) % 400, 420, -780 + 400 * i - (t * 3000) % 400, 446), BLA, 0) for i in range(7)]; velocidad(t, 7, .5)
    x = -40 + 25 * sen(t * 5) - 160 * ss(0, .7, o); m = -900 + 640 * ss(.5, 1.3, d) + 620 * ss(-.35, .45, o); auto(c, x, 255, 118, t, mx=-1 if o < 0 else 1); cartelon("372 km/h", 66, 80, d - .5, x=x - 20, c=c, col="rojo", giro=0); moco(c, m, 5 + 22 * sen(t * 13), 105, t, cola=1.2, boca=.8 if o > -.3 else .4, mx=.8, my=.5 if o < 0 else 0, enojo=.5 if o < 0 else 0)
    velocimetro(5, d, t); cartelon("¡CHAU!", 120, -220, o - .1, x=m, c=c, col="verde", giro=-.1); cierra(t, sac=.004)
def plano_sonido(t):
    d = t - T[12]; b = t - BUM; so = b > 0; c = Cam(10 * sen(t * 70) * exp(b, 3), 0, 1.04 + .06 * ss(0, .9, d) - .06 * pop(b)); liso("#2F6FE0", "#FFC9DD", c3=BLA, t=t, rayos=3. if so else .4, ce=(120, 60)); [nubecita(c, 900 - (t * (1500 + 200 * i) + 500 * i) % 1900, -330 + 190 * i, 75) for i in range(4)]; velocidad(t, 10, .7)
    x, y = 90 + (6 * sen(t * 80) if not so else 0), 60
    for i in range(3 if so else 1): q = 260 + 190 * i + (260 * b) % 190 * so; P = V((x - q * 1.15, y - q), (x - q * .22, y - q * .52), (x + 165 - 40 * i, y), (x - q * .22, y + q * .52), (x - q * 1.15, y + q)); P = curva(P); al = 30 if so else 14 + 10 * sen(t * 40); linea(c, P, al + 14); linea(c, P, al, BLA)
    if so:                                                    # se rompe el vidrio del cielo
        for i in range(16): r = np.random.default_rng(i); a = r.uniform(0, 6.28); l = 130 + 900 * b * r.uniform(.5, 1.2); p = V((x + l * cos(a), y + l * sen(a) + 500 * b * b))[0]; s = r.uniform(30, 70); pieza(c, rot(V((-s, s * .5), (s * .2, -s), (s, s * .7)), a + b * 5) + p, hx("#D8F6FF"), 7)
        onda(c, x, y, 150 + 1300 * b, 36 * sale(b, .1, .7))
    moco(c, x, y, 130, t, cola=1.1, boca=.9 if so else 0., ab=1.3 if so else .5, enojo=0 if so else .9, sx=1.12, sy=.92); velocimetro(7, d, t); cartelon("¡BOOOOM!", 230, 1190, b, col="rojo", tiembla=.03, t=t); cierra(t, sac=.035 * exp(b, 4), fl=destello(b, .07))
def jet(c, x, y, s, t, mx=0., ab=1.):
    f = marco(x, y, s, .02 * sen(t * 9)); C = hx("#6B7596"); L = 1.6 + .4 * sen(t * 60); pieza(c, f(V((-2.3, -.28), (-2.3 - L, 0), (-2.3, .28))), ORO, 9); pieza(c, f(V((-1.9, -.2), (-2.7, -1.35), (-2.1, -1.35), (-.9, -.35))), C, 9)
    p = uno(f, .95, -.42); pieza(c, f(circ(.95, -.32, .62, 28, ry=.52)), hx("#BFE9F5"), 9); persona_ = s * .30; cabeza(c, p[0], p[1] - s * .02, persona_, 2, t, cuerpo=False, mx=mx, ab=ab, boca=.5 if ab > 1 else 0)
    pieza(c, f(curva(V((-2.3, .34), (-2.3, -.32), (-.6, -.42), (1.0, -.26), (2.2, -.02), (3.1, .24), (2.0, .42), (-2.3, .34)), 5)), C, 10, centro=uno(f, 0, 0)); pieza(c, f(V((.5, .12), (-1.5, .95), (-2.1, .95), (-1.2, .10))), mez(C, TINTA, .25), 9); pieza(c, f(circ(-1.7, 0, .17, 16)), AMA, 5)
def plano_jet(t):
    d = t - T[13]; o = t - JET; c = Cam(4 * sen(t * 44), 0, 1.02, -.05); liso("#1B2A7A", "#6FB8F0", t=t, c3=BLA); [nubecita(c, 1000 - (t * (1900 + 160 * i) + 640 * i) % 2200, 120 + 130 * i, 80) for i in range(3)]; velocidad(t, 11, .8, -.05); x = -60 - 200 * ss(0, .6, o); jet(c, x, 170, 105, t, mx=.9 if o > 0 else -.9, ab=1.4); m = -900 + 620 * ss(.1, .7, d) + 560 * ss(-.2, .35, o); moco(c, m, -130 + 14 * sen(t * 12), 112, t, cola=1.4, lentes=True, boca=.12 if o < .1 else .4, sx=1.1, sy=.94)
    velocimetro(8, d, t); cartelon("3.530 km/h", 70, 330, d - .35, x=x, c=c, col="rojo", giro=0); cartelon("PERMISO", 110, -330, o - .05, x=m - 40, c=c, col="verde"); cierra(t, sac=.004)


_AR = V((-66.2, -21.8), (-64.6, -22.2), (-62.8, -22.0), (-61, -23.8), (-57.7, -25.3), (-58.6, -27.2), (-56, -27.3), (-54.5, -27.6), (-57.6, -30.2), (-58.2, -32), (-58.4, -34), (-57, -35.6), (-57.4, -36.8), (-57.8, -38.2), (-62, -39), (-62.2, -40.6), (-65, -41), (-63.8, -42.5), (-65.3, -44), (-67.5, -46), (-65.8, -47.8), (-69, -50.5), (-68.4, -52.3), (-72, -52), (-73.3, -50.5), (-72, -48), (-71.7, -46), (-71.8, -43.5), (-71.8, -41), (-71, -38.5), (-70.1, -36), (-69.8, -33.5), (-70.4, -31), (-69.8, -28.5), (-68.4, -26.8), (-68.4, -24.5), (-67, -23))
_geo = lambda P: np.stack([(np.asarray(P, float)[:, 0] + 63.4) * .79 * 21.5, -(np.asarray(P, float)[:, 1] + 39.) * 21.5], 1)
def argentina(c, col):
    P = _geo(_AR); D = _geo(V((-56, -27.3), (-54.6, -25.6), (-53.7, -26.6), (-54.5, -27.6))); I = [_geo(V((-68.6, -52.7), (-68.6, -54.9), (-65.2, -54.7), (-67.5, -53.6))), _geo(V((-61, -51.8), (-60, -51.3), (-59.2, -52.1), (-60.4, -52.3))), _geo(V((-59, -51.4), (-57.8, -51.5), (-58.6, -52.2), (-59.3, -52)))]
    for q, w in ((P, 26), (D, 26), *((i, 20) for i in I)): Z = np.vstack([q, q[:1]]); linea(c, Z, w)
    ys = np.linspace(P[:, 1].min(), P[:, 1].max(), 90); Z = np.vstack([P, P[:1]]); lim = []
    for y in ys:
        xs = [a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) for a, b in zip(Z, Z[1:]) if (a[1] - y) * (b[1] - y) <= 0 and a[1] != b[1]]; lim.append((min(xs), max(xs)) if xs else lim[-1] if lim else (0, 0))
    for (a, b), (e, f), y, z in zip(lim, lim[1:], ys, ys[1:]): pieza(c, V((a, y - .6), (b, y - .6), (f, z + .6), (e, z + .6)), col, 0)
    for q in (D, *I): pieza(c, q, col, 0)
RUTA = _geo(V((-65.6, -22.1), (-64.5, -27), (-65.5, -33), (-66.5, -39), (-69, -45), (-70.5, -49.5), (-68.3, -54.8)))
def plano_mapa(t):
    d = t - T[14]; u = ss(.35, LLEGA - T[14], d); c = Cam(0, 0, 1.); liso("#2FA9E0", "#1F7FC4", t=t, c3=BLA); [linea(c, np.stack([np.linspace(-520, 520, 40), -300 + 170 * i + 9 * np.sin(np.linspace(-520, 520, 40) * .04 + t * 3 + i)], 1), 7, hx("#7FD0F2")) for i in range(5)]; argentina(c, hx("#FFE9B0"))
    P = curva(RUTA, 20); n = max(2, int(u * len(P))); linea(c, P[:n], 34); linea(c, P[:n], 20, MOC_); p = P[n - 1]
    for q, s, l in ((RUTA[0], "LA QUIACA", -1), (RUTA[-1], "USHUAIA", 1)): pieza(c, circ(*q, 17, 18), ROJO, 7); cartelon(s, 62, q[1] + (-14 if l < 0 else 30), d - .1, x=q[0] + (215 if l < 0 else -190), c=c, col="blanco", giro=0)
    v = P[min(len(P) - 1, n)] - P[max(0, n - 3)]; moco(c, p[0], p[1], 66, t, giro=0, cola=0, boca=.8, mx=0, my=.8 if u < 1 else 0); u > .98 and golpazo(c, p, t - LLEGA, 90)
    k = 13.5 * u; reloj(c, 385, -215, 112 * pop(d), k / 60); cartelon(f"{int(k)} MIN", 105, -10, d, x=372, c=c, giro=0, col="rojo"); velocimetro(10, d, t, (200, 330)); cierra(t)
def tierra(c, x, y, r, t, panuelo=True, triste=1.):
    f = marco(x, y, r); pieza(c, f(circ(0, 0, 1, 70)), hx("#3FA9F0"), 12)
    for P in (V((-.75, -.55), (-.35, -.86), (.05, -.80), (-.10, -.50), (-.45, -.35), (-.62, -.38)), V((.50, -.70), (.80, -.40), (.92, -.05), (.62, -.12), (.45, -.45)), V((-.90, .25), (-.60, .30), (-.52, .62), (-.70, .60)), V((.35, .62), (.70, .50), (.62, .70), (.30, .88))): pieza(c, f(curva(np.vstack([P, P[:1]]), 6)), VERDE, 7)
    par_ojos(c, f, r, 10, y=-.30, tam=.17, sep=.24, my=-.8, mx=.6, triste=triste); boca_(c, f, 10, .06, .35, .16, 1.)
    if panuelo: a = .5 * sen(t * 9); brazo(c, f(V((.85, .3), (1.2, .05), (1.22, -.35))), r * .16, hx("#3FA9F0")); g = marco(*uno(f, 1.22, -.35), r * .42, a); pieza(c, g(curva(V((0, 0), (.4, -.9), (1.0, -.7), (.9, -.1), (.5, .2), (0, 0)), 5)), BLA, 8, centro=uno(g, .5, -.4))
def espacio(c, t, vel=0.):
    liso("#0B0F33", "#2A1C6A", t=t, c3=hx("#6A4FC0"))
    for i in range(46): r = np.random.default_rng(i); x, y = r.uniform(-600, 600), (r.uniform(-1000, 1000) + vel * t * r.uniform(.5, 1.5) + 1000) % 2000 - 1000; linea(c, V((x, y), (x, y - .06 * abs(vel) - 1)), r.uniform(5, 11), BLA)
def plano_escapa(t):
    d = t - T[15]; o = t - SALE_; c = Cam(0, 0, 1.); espacio(c, t, 500); u = 1 - math.exp(-max(0, o) * 1.8); tierra(c, -120, 420 + 60 * u, 420 - 110 * u, t, o > .2); x, y = 40 + 170 * u, 60 - 230 * u - 24 * ss(0, .7, d); q = V((x - 60, y + 90), (x - 150, y + 260), (-120, 300)); linea(c, curva(q), np.linspace(70, 26, 29)); linea(c, curva(q), np.linspace(50, 10, 29), MOC_); moco(c, x, y, 118, t, giro=.0, cola=0, casco=True, boca=.8, my=-.7, mx=.4)
    velocimetro(12, d, t); cartelon("¡CHAU, TIERRA!", 112, 560, o, col="verde"); cierra(t, sac=.012 * exp(o, 5))
def plano_marte(t):
    d = t - T[16]; q = t - T[16] - 1.35; c = Cam(0, 0, 1.); espacio(c, t, 260); z = .55 + .45 * ss(.6, 1.7, d); x, y, r = 190, 90, 260 * z; f = marco(x, y, r); pieza(c, f(circ(0, 0, 1, 70)), hx("#E8683A"), 12); [pieza(c, f(circ(a, b, s, 22, ry=s * .75)), hx("#C24A2A"), 7) for a, b, s in ((-.55, -.55, .16), (.62, -.42, .20), (.55, .60, .15), (-.62, .48, .11))]
    par_ojos(c, f, r, 10, y=-.02, tam=.19, sep=.27, mx=-.9, my=-.3, ab=1.35, triste=1.); boca_(c, f, 10, .42, .75, .20, 1.); p = c([(x + r * .55, y - r * .80)])[0]; neo("H", 690, p[0], p[1] + 12, 190 * z, .5)
    if q > 0: h = marco(x - r * 1.05, y - r * .35, 170 * pop(q), -.75); linea(c, h(V((0, 0), (0, 1.35))), 22); linea(c, h(V((0, 0), (0, 1.35))), 10, GRIS); pieza(c, h(np.vstack([circ(0, 0, 1, 26, pi, 2 * pi, ry=.85)])), ROSA, 10, centro=uno(h, 0, -.3)); [linea(c, h(curva(V((0, -.85), (a, -.5), (a * 1.5, 0)))), 7) for a in (-.35, .35)]
    u = ss(0, 2.3, d); moco(c, -330 + 60 * u, -190 + 60 * u + 12 * sen(t * 3), 100, t, giro=.25, cola=.9, casco=True, boca=.85, mx=.8, my=.4); cartelon("MARTE", 130, 420, d - .9, x=c([(x, 0)])[0][0], c=None, giro=0, col="rojo"); cartelon("UN MOCO TUYO", 130, 300, d, col="verde"); cierra(t)
def plano_real(t):
    d = t - T[17]; e = t - PUF; c, so = comedor(t, -1, d, -9, 0.); abuelo(c, 330, -10, 135, t, mx=-.8, ab=.55 if e < .9 else .9, boca=0.); b = max(0, e); p = perfil(c, -300, 0, 150, t, ss(-.5, -.05, e) * (e < 0) * .8, (.5 * (1 - ss(.15, .4, e))) if e > 0 else 0); mesa(c, t)
    if e > 0:
        u = 1 - math.exp(-b * 2.4); x, y = p[0] + 230 * u, min(170, p[1] - 60 * sen(min(1, b * 1.6) * pi) + 190 * b * b); [pieza(c, circ(p[0] + 60 + 130 * u + 26 * i, p[1] - 10 * i, 20 * (1 - ss(.2, .7, b)) + 1, 12), BLA, 5) for i in range(3) if b < .7]; moco(c, x, y, 46, t, cola=0, boca=.05, triste=1., my=-.5, sy=.85 if y >= 170 else 1)
    cartelon("EN LA VIDA REAL", 108, 235, d + .1, col="blanco", giro=0); cartelon("16 km/h", 190, 395, t - T[17] - 2.05); cartelon("achís", 84, 640, e, x=480, col="verde", fin=1.1); cierra(t)
def plano_bici(t):
    d = t - T[18]; c = Cam(0, 0, 1.04); patio(c, t); piso(c, 330, hx("#8E93B5")); [pieza(c, caja(-900 + 300 * i - (t * 420) % 300, 400, -740 + 300 * i - (t * 420) % 300, 420), BLA, 0) for i in range(7)]; x, y = -20 + 40 * sen(d * 2), 230; a = t * 9
    for q in (-150, 150):
        P = circ(x + q, y, 92, 40); P = np.vstack([P, P[:1]]); linea(c, P, 26); linea(c, circ(x + q, y, 70, 30), 5, GRIS); [linea(c, V((x + q - 74 * cos(a + i), y - 74 * sen(a + i)), (x + q + 74 * cos(a + i), y + 74 * sen(a + i))), 5, GRIS) for i in (0, 1.05, 2.1)]
    for P in (V((x - 150, y), (x - 70, y - 130), (x + 105, y - 130), (x, y), (x - 150, y)), V((x - 70, y - 150), (x, y)), V((x + 150, y), (x + 95, y - 170), (x + 150, y - 190))): linea(c, P, 30); linea(c, P, 15, ROSA)
    pieza(c, caja(x - 115, y - 172, x - 30, y - 145, 10), TINTA, 6); moco(c, x - 30, y - 245 + 5 * sen(t * 18), 100, t, cola=.25, boca=.7, mx=.7); brazo(c, V((x + 45, y - 230), (x + 90, y - 190), (x + 140, y - 195)), 26, MOC_); cartelon("RIN RIN", 110, 640, d - .1, x=760, giro=.1, tiembla=.04, t=t, col="turq"); cartelon("16 km/h", 170, 330, d + .3); cierra(t)
def plano_codo(t):
    d = t - T[19]; e = t - CODO; s = t - T[20]; so = e > 0; c = Cam(0, 0, 1.02 + .10 * ss(0, 1.7, d) * (not so) - .02 * (s > 0)); liso("#1FA9A2", "#FFE14D", c3=BLA, t=t, rayos=1.2, ce=(0, 40)); tb = ss(.55, .85, d)
    if s > 0:
        q = pop(s); cabeza(c, 330, 120 + 700 * (1 - q), 135, 0, t, boca=.8, mx=-.8, largo=8, ropa="#3FA9F0"); abuelo(c, -345, 120 + 700 * (1 - q), 135, t, boca=.8, mx=.8, largo=8)
    cabeza(c, 0, 90 - 26 * ss(.2, 1.6, d) * (not so) + 30 * exp(e, 5), 215, 5, t, ab=.1 if (e > -.7 and s < .1) else 1.1, boca=.7 if not so else .2, my=-.8 if not so else 0, infla=.5 * ss(.8, 1.9, d) * (not so), nz=1.3 if e < .3 else 1, largo=8, giro=.05 * sen(t * 40) * (e > -.6) * (e < 0))
    b = V((420, 620), (330 - 60 * tb, 330 + 100 * (1 - tb)), (-150 + 520 * (1 - tb), 205 + 330 * (1 - tb)))
    if s < .25 or True: h = 260 * ss(0, .3, s); b = b + (0, h); linea(c, curva(b), 130); linea(c, curva(b), 112, hx("#2FB88A")); pieza(c, circ(*b[-1], 62, 24), hx("#FFDDBE"), 11)
    if so and s < .3: [pieza(c, circ(-60 + 60 * i, 170 - 90 * e, 22 * (1 - ss(.2, .6, e)) + 1, 12), BLA, 5) for i in range(4)]
    cartelon("CON EL CODO", 130, 330, d - .6, col="turq", fin=CODO - T[19] - .6); cartelon("¡mpfff!", 130, 330, e, col="verde", fin=.5); cartelon("¡SALUD!", 230, 350, s, tiembla=.02, t=t); s > 0 and papelitos(c, s); cierra(t, sac=.012 * exp(e, 6) + .012 * exp(s, 6))


def planos():
    return [(0, plano_gancho)] + [(T[i] - .06, plano_mesa(n)) for n, i in enumerate((1, 3, 5, 7))] + [(T[9] - .06, plano_techo), (T[11] - .06, plano_f1), (T[12] - .06, plano_sonido), (T[13] - .06, plano_jet), (T[14] - .06, plano_mapa), (T[15] - .06, plano_escapa), (T[16] - .06, plano_marte), (T[17] - .10, plano_real), (T[18] - .06, plano_bici), (T[19] - .06, plano_codo)]


def achis(p, t, k, r, R):
    """aaa... ¡CHÍS! k: fuerza de 0 a 1."""
    S = R.S; R.pon(p, R.vocecita(230, .42, r, 1.7), t - .45, .20); d = .35 + .75 * k; q = R.tt(d); R.pon(p, S.fil(S.ruido(d), [500 - 300 * k, 5200], "band") * np.exp(-q * (9 - 5 * k)) * np.minimum(1, q / .004), t, .9 + .5 * k); R.pon(p, R.vocecita(420, .24, r, .6), t, .26)
    if k > .3: R.golpe(p, t, k); R.pon(p, R.soplo(.5 + .7 * k, 250, 2600, .3), t, .7 * k)
def efectos(p, r, R):
    pon, voc, plop = R.pon, R.vocecita, R.plop; S = R.S
    for i, a in enumerate(DOBLES): pon(p, R.campana(R.nota(60 + 2 * i), .4), a, .10); pon(p, R.bum(.25, 120 + 14 * i, 60), a, .35 + .03 * i); pon(p, R.tic(True), a, .3)
    pon(p, R.desliza(140, 1300, 3.1, 1.6), .2, .10); [pon(p, voc(210 + 45 * i, .55, r, 1.35), .15 + .75 * i, .14) for i in range(4)]
    for n, a in enumerate(A): achis(p, a, (.12, .4, .65, .9, 1.)[n], r, R)
    pon(p, R.soplo(.5, 500, 2500, .4), A[0] + .1, .25); pon(p, R.splat(250), A[1] + .24, 1.1); R.glu(p, A[1] + .4, 5, r, .2); pon(p, voc(170, .4, r, .8), A[1] + .5, .16, .5); pon(p, R.desliza(400, 1500, .35), A[2] + .05, .16); pon(p, R.boing(260), A[2] + .3, .3); pon(p, voc(300, .5, r, 1.5), A[2] + .4, .15, .5); [pon(p, voc(330 + 60 * i, .4, r, 1.5), A[3] + .1 + .38 * i, .18, .6 * (-1) ** i) for i in range(4)]; pon(p, R.desliza(300, 1500, .7), A[4] + .1, .14); pon(p, R.crac(), A[4], .9); pon(p, voc(380, .8, r, 1.5), A[4] + .3, .16)
    q = R.tt(3.4); f = np.interp(q, [0, 1.6, 2.2, 3.4], [150, 210, 150, 120]); x = 2 * ((np.cumsum(f) / S.SR) % 1) - 1; pon(p, S.fil(np.tanh(3 * x), [120, 1900], "band") * np.minimum(1, q / .3) * np.minimum(1, (3.4 - q) / .4), T[11], .30); pon(p, R.soplo(.7, 500, 5000, .5), PASA - .35, .9); pon(p, voc(700, .4, r, 1.4), PASA + .1, .16)
    pon(p, R.desliza(300, 1400, BUM - T[12]), T[12], .14); R.golpe(p, BUM, 1.5); pon(p, S.trueno(1.4, 1., 5), BUM, .8); [pon(p, R.campana(r.uniform(2200, 5200), .4), BUM + .03 + .05 * i, .08, r.uniform(-.7, .7)) for i in range(14)]
    q = R.tt(2.3); pon(p, S.fil(S.ruido(2.3), [180, 1500], "band") * np.minimum(1, q / .2) * np.minimum(1, (2.3 - q) / .5), T[13], .35); pon(p, R.soplo(.6, 600, 5200, .4), JET - .2, .9); R.tada(p, JET + .1, (76, 79, 84), .14)
    n = int((LLEGA - T[14] - .35) / .09); [pon(p, R.tic(i % 2 == 0), T[14] + .35 + .09 * i, .28) for i in range(n)]; pon(p, R.desliza(1500, 350, LLEGA - T[14] - .35), T[14] + .35, .09); pon(p, R.campana(1568, 1.), LLEGA, .25); pon(p, R.splat(300), LLEGA, .6)
    pon(p, R.soplo(1.1, 200, 3200, .3), SALE_ - .1, .8); R.golpe(p, SALE_, .8); [pon(p, voc(260 - 20 * i, .35, r, .7), SALE_ + .5 + .4 * i, .12) for i in range(2)]; [pon(p, R.campana(R.nota(m), 1.6), T[16] + .22 * i, .10) for i, m in enumerate((76, 83, 88, 91))]; pon(p, plop(500, .2), T[16] + 1.35, .7); pon(p, voc(240, .5, r, .7), T[16] + 1.5, .16)
    pon(p, np.tanh(3 * R.desliza(2400, 400, .3)) * .5, T[17] - .1, .22); achis(p, PUF, .0, r, R); pon(p, R.splat(200), PUF + .85, .35); pon(p, voc(420, .4, r, .6), PUF + 1.0, .12); pon(p, R.campana(1200, .7), T[17] + 2.05, .2)
    [pon(p, R.campana(2637, .35) * np.sign(np.sin(2 * np.pi * 18 * R.tt(.35))), T[18] + .08 + .3 * i, .14) for i in range(2)]; pon(p, voc(230, .6, r, 1.7), CODO - .6, .2); pon(p, S.fil(S.ruido(.4), [200, 1100], "band") * np.exp(-R.tt(.4) * 9), CODO, 1.2); R.tada(p, T[20], (72, 76, 79, 84), .2); pon(p, R.bum(.5, 150, 50), T[20], .6)


if __name__ == "__main__": motor.correr(__file__, "estornudo", FIN, VEL, VOZ, planos, efectos)
