"""Corto 11: NEO desaparece de tu pantalla (el punto ciego).
La prueba: ojo izquierdo tapado, cruz a la izquierda, NEO 750 px a la derecha. En un celular son unos 47 mm: a unos 17 cm de la cara caen a 15,5 grados y NEO entra en el punto ciego (5,5 x 7,5 grados).
python ciego.py voz | prueba <hoja.jpg> t... | hacer <salida.mp4>"""
import sys, math, motor
VEL = 1.06
VOZ, T, F, FIN = motor.encadena("ciego", VEL, .14, {2: .10, 3: .15, 4: .10, 5: .15, 6: .55, 7: 1.10, 8: .35, 9: .45, 12: .10, 15: .15}, cola=.10)
from piezas import *
from seso import *
CX, NX, PY = 135, 885, 700                         # cruz, NEO y altura, en píxeles
LISO = "#FFC933"
NE_W = 262                                         # ancho del cuadro de NEO: él mide unos 175 x 260 px


_neo = neo
def neo(toma, q, x, y, w, *a, **k): w > 3 and _neo(toma, q, x, y, w, *a, **k)      # recién aparece: todavía no mide nada
def cuad(t, a, b):
    """Cuadro de la toma J que va y viene entre a y b (saluda)."""
    n = b - a; q = (t * 24) % (2 * n); return a + (q if q < n else 2 * n - q)
def cruz(c, x, y, r, t, ojos=True, enojo=0., mx=0., late=1.):
    k = 1 + .05 * late * sen(t * 7); f = marco(x, y, r * k); a = .34; pieza(c, f(V((-a, -1), (a, -1), (a, -a), (1, -a), (1, a), (a, a), (a, 1), (-a, 1), (-a, a), (-1, a), (-1, -a), (-a, -a))), TINTA, 0); pieza(c, circ(x, y, r * .17, 18), BLA, 0)


# ------------------------------------------------------------ planos
def neo_grande(t, d, y=1500, w=900, giro=0., q=None): neo("J", cuad(t, 1040, 1080) if q is None else q, 540, y, w, giro)
def p_gancho(t):
    d = t; e = t - T[0] - 1.05; u = ss(T[0] + 1.0, T[0] + 1.45, t); liso("#1FA9C9", "#7DE3F0", BLA, t, rayos=.6, ce=(0, 0)); c = Cam(0, 0, 1.); golpe_ = abs(sen(d * 9)) * (d < .9)
    s = 1 - .985 * u ** 2; neo("J", 1058 + 14 * abs(sen(t * 8)), 540, 1560 - 560 * u, 1000 * s * (1 + .05 * golpe_), .10 * sen(t * 4) * (1 - u) + 7 * u, pie=1.)
    if e > .28:
        v = e - .28; [pieza(c, circ((60 + 330 * (1 - math.exp(-v * 5))) * cos(a), 0 + (60 + 330 * (1 - math.exp(-v * 5))) * sen(a), 105 * max(0, 1 - v * 2.1), 18), BLA, 9) for a in np.arange(9) * 2 * pi / 9 if v < .47]
    cerrar(t, sac=.006 * exp(e - .28, 8)); letra("¡CHAU!", 230, 540, 330, pop(d - .15) * sale(t, .95 + T[0], T[0] + 1.1), -.06, **CAL); e > .3 and letra("¡PUF!", 260, 540, 960, pop(e - .3) * sale(t, T[1] - .1, T[1] + .02), -.05, **CAL)


def globo_ojo(c, x, y, r, t, mx, my, ab=1., venas=True, patas=False, brazos=None):
    w = 12
    if patas:
        for s in (-1, 1): q = .12 * sen(t * 14 + s); tubo(c, V((x + s * r * .35, y + r * .8), (x + s * r * .42, y + r * 1.15), (x + s * r * (.45 + q), y + r * 1.42)), r * .10, TINTA, 2); pieza(c, circ(x + s * r * (.52 + q), y + r * 1.44, r * .20, 18, ry=r * .11), ROJO, 9)
    if brazos:
        for s, m in zip((-1, 1), brazos): tubo(c, V((x + s * r * .9, y + r * .2), ((x + s * r * .9 + m[0]) / 2 + s * 40, (y + r * .2 + m[1]) / 2 + 40), m), r * .10, TINTA, 2); mano(c, m[0], m[1], r * .22, s * .3, -s)
    pieza(c, circ(x, y, r, 60), BLA, w)
    if venas:
        for a in (2.6, 3.0, .2, .55, 3.7, 5.6): P = V((.97, 0), (.80, .06), (.70, -.04), (.58, .02)); linea(c, rot(P * r, a) + (x, y), 6, hx("#FF9FA8"))
    q = (x + mx * r * .34, y + my * r * .34); pieza(c, circ(*q, r * .50, 40), hx("#2FB88A"), 10); [linea(c, rot(V((r * .28, 0), (r * .44, 0)), a) + q, 5, hx("#8BF0C4")) for a in np.arange(14) * pi / 7]; pieza(c, circ(*q, r * .25, 30), TINTA, 0); pieza(c, circ(q[0] - r * .17, q[1] - r * .20, r * .11, 18), BLA, 0)
    if ab < .98: h = 1 - ab; P = circ(x, y, r * 1.02, 40, pi, 2 * pi); yy = y - r + 2 * r * h; X = np.linspace(1, -1, 30); m = np.abs(X) <= 1; pieza(c, np.vstack([np.stack([x + r * 1.03 * np.cos(np.linspace(pi + math.asin(max(-1, min(1, (y - yy) / r))), 2 * pi - math.asin(max(-1, min(1, (y - yy) / r))), 40)), y + r * 1.03 * np.sin(np.linspace(pi + math.asin(max(-1, min(1, (y - yy) / r))), 2 * pi - math.asin(max(-1, min(1, (y - yy) / r))), 40))], 1)]), hx("#FFC59A"), w)
def galera(c, x, y, r, a): f = marco(x, y, r, a); pieza(c, f(V((-.62, 0), (-.7, -1.15), (.7, -1.15), (.62, 0))), hx("#3A3048"), 10); pieza(c, f(V((-.63, -.08), (-.65, -.34), (.65, -.34), (.63, -.08))), ROJO, 7); pieza(c, f(circ(0, 0, 1.08, 30, ry=.17)), hx("#3A3048"), 10)
def p_sintrucos(t):
    d = t - T[1]; k = T[1] + 1.02; e = t - k; c = Cam(0, 0, 1 + .03 * (rebote(e, 20, 5) if e > 0 else 0), .02 * sen(t * 3)); liso("#5B3FA8", "#FF5F8A", BLA, t, rayos=.8 if e > 0 else None)
    if e < 0: x = 0; q = pop(d + .03); galera(c, x, 230, 260 * q, .06 * sen(t * 9)); linea(c, V((250, -150), (400, -330)), 21); linea(c, V((250, -150), (400, -330)), 12, hx("#3A3048")); linea(c, V((375, -302), (400, -330)), 13, BLA); g = pop(d - .45); g > .02 and [linea(c, V((-330 * g * s, -330 * g), (330 * g * s, 330 * g)) + (0, 60), w, col) for w, col in ((44, TINTA), (30, ROJO)) for s in (-1, 1)]
    else: q = pop(e); m = ss(.25, .5, e); globo_ojo(c, 0, 0, 300 * q, t, .9 * sen(t * 5) * (1 - m), .25 * m, 1 - .9 * exp(e - .62, 14) * (e > .62), patas=True, brazos=((-300 + 60 * m, 60 + 60 * m), (300 - 60 * m, 60 + 60 * m)) if q > .5 else None)
    cerrar(t, sac=.008 * exp(e, 8), fl=destello(e, .04) if e > 0 else (1, 1, 1, 0)); e < 0 and letra("SIN TRUCOS", 150, 540, 300, pop(d), -.03, **LETRA); e > 0 and letra("¡ES TU OJO!", 160, 540, 290, pop(e - .1), -.04, **CAL)


def prueba_fondo(): liso(LISO, LISO, hx(LISO))
def p_tapate(t):
    """Desde adentro de la cabeza: dos agujeros; una mano tapa el izquierdo."""
    d = t - T[2]; e = t - (F[2] - .38); k = ss(F[2] - .55, F[2] - .36, t); z = ss(T[3] - .22, T[3] + .02, t); c = Cam(270 * z, -60 * z, 1 + 2.6 * z ** 2, .012 * sen(t * 4)); liso("#FF9DB8", "#E0638F", t=t)
    for i, (x, y) in enumerate(((-440, -640), (-60, -700), (380, -600), (-300, 330), (240, 350), (-20, 420))): linea(c, curva(V((x - 110, y), (x - 40, y - 45), (x + 30, y + 30), (x + 110, y - 20))) + (0, 8 * sen(t * 3 + i)), 12, hx("#C9487A"))
    for s in (-1, 1):
        x = s * 265; pes = .5 * exp(-abs(d - .3), 14) if s > 0 else 0; pieza(c, circ(x, -60, 225, 50, ry=250), hx("#FFC4D3"), 13); pieza(c, circ(x, -60, 192, 50, ry=215), hx(LISO), 11)
    if k < 1: p = c([(-265, 80)])[0]; neo("J", cuad(t, 1060, 1090), *p, 250 * c.z)
    p = c([(265, 80)])[0]; z < .7 and neo("J", cuad(t, 1060, 1090), *p, 250 * c.z)
    if k > 0:                               # la palma llega de afuera, como una persiana
        yy = 760 * (1 - k); pieza(c, circ(-265, -60 + yy, 196, 50, ry=219), hx("#D98B5E"), 11); pieza(c, circ(-265, -20 + yy, 150, 40, ry=165), hx("#FFC59A"), 0); [linea(c, curva(V((-265 - 95, q + yy), (-265, q + 34 + yy), (-265 + 100, q - 6 + yy))), 8, hx("#D98B5E")) for q in (-110, -20)]
    cerrar(t, sac=.008 * exp(e, 9)); q = pop(d) * (1 - z); letra("IZQUIERDO", 100, 300, 520, q, -.04, ancho=500, dentro="#FFFFFF", fuera="#F0384F"); e > 0 and letra("¡TAPADO!", 100, 275, 905, pop(e) * (1 - z), .05, **LETRA)


def p_prueba(t):
    """La prueba de verdad. Fondo parejo, NEO chico y en el mismo lugar: si desaparece, es por tu ojo."""
    prueba_fondo(); c = Cam(0, 0, 1.); g = marco(CX - 540, PY - 960, 1); reta = T[4] - .05 < t < F[4] + .1; quieto = t > T[5]
    cruz(c, CX - 540, PY - 960, 62, t, late=1.)
    if t < T[5] + .1 or reta: u = pop(t - T[3] - .15); flechita(c, (CX - 540, PY - 960 - 92 - 26 * abs(sen(t * 8))), u * sale(t, T[5], T[5] + .1), 0, 1.15)
    if T[5] < t < T[6] + .1:                  # el gesto: el celular se arrima al ojo. Debajo de la cruz, para no robar la mirada
        a = pop(t - T[5]) * sale(t, T[6] - .1, T[6] + .1); v = ss(T[5] + .3, T[6] - .1, t); x, y = CX - 540 + 0, PY - 960 + 400
        if a > .02: ojazo(c, (x - 40, y), 52 * a, .9, 0, 1., .5, 8); X = x + 330 - 190 * v; pieza(c, caja(X - 17 * a, y - 72 * a, X + 17 * a, y + 72 * a, 8), hx("#3A3048"), 8); linea(c, V((X + 170, y), (X + 60, y)), 13); linea(c, V((X + 90, y - 26), (X + 60, y), (X + 90, y + 26)), 13)
    ent = pop(t - T[3] + .1, 18); enoja = reta; jq = 1072 if quieto else cuad(t, 1085, 1130) if not reta else cuad(t * 1.4, 1060, 1085)
    neo("J", jq, NX, PY + 132 + (0 if quieto or reta else -16 * abs(sen(t * 8))), NE_W * min(1.05, ent), 0 if quieto else .05 * sen(t * 9)); cerrar(t)
    if reta: letra("¡A MÍ NO!", 74, 842, 480, pop(t - T[4]) * sale(t, F[4] - .55, F[4] - .45), .05, dentro="#FFFFFF", fuera="#F0384F")
    if t > T[4] + .75 and t < T[5]: letra("¡ACÁ!", 100, 190, 450, pop(t - T[4] - .75), -.05, **LETRA)


def vista(c, t): patio(c, t, 330)
def p_agujero(t):
    d = t - T[9]; e = t - T[9] - .42; q = pop(e); c = Cam(0, 0, 1.04 + .03 * d, .01 * sen(t * 3)); patio(c, t, 330); 
    for x, h, col in ((-400, 300, "#FF9A3C"), (-210, 430, "#5B8DEF")): pieza(c, caja(x - 85, 330 - h, x + 85, 330), hx(col), 11); [pieza(c, caja(x - 50 + 60 * i, 330 - h + 40 + 85 * j, x - 10 + 60 * i, 330 - h + 90 + 85 * j, 5), AMA, 6) for i in range(2) for j in range(3 if h < 400 else 4)]
    tubo(c, V((290, 330), (285, 200), (295, 60)), 46, hx("#8A5A3A"), 10); [pieza(c, circ(295 + a, b, r, 24), VERDE, 11) for a, b, r in ((-90, 10, 105), (95, 0, 110), (0, -90, 130))]
    if q > .02:                              # el agujero: se abre justo donde estaba el árbol
        f = lambda k: circ(285, 60, 1, 60) * 0 + np.stack([285 + k * 215 * q * (1 + .03 * np.sin(np.arange(60) * 1.05 + t * 9)) * np.cos(np.arange(60) * pi / 30), 40 + k * 290 * q * (1 + .03 * np.sin(np.arange(60) * 1.05 + t * 9)) * np.sin(np.arange(60) * pi / 30)], 1); pieza(c, f(1.), BLA, 12, centro=(285, 40)); pieza(c, f(.90), hx("#1A1038"), 0, centro=(285, 40)); h = ss(T[9] + .95, T[9] + 1.2, t); p = c([(285, 200)])[0]; h > 0 and neo("H", 690 + 6 * abs(sen(t * 6)), p[0], p[1] + 90, 480 * h)
    cerrar(t, sac=.010 * exp(e, 8)); letra("UN AGUJERO", 150, 540, 290, pop(d - .6), -.04, **LETRA)


def p_cable(t):
    """Corte del ojo: los sensores tapizan el fondo, menos donde sale el cable."""
    d = t - T[10]; D = F[10] - T[10]; k = ss(1.35, 1.95, d); aN = .30; R = 330; cx, cy = -60, -60; ce = V((cx + R * cos(aN), cy + R * sen(aN)))[0]; z = 1.0 + 1.35 * k; c = Cam(*(np.array([0, 0]) * (1 - k) + (ce - (10, 0)) * k), z, .012 * sen(t * 3)); liso("#5B2A6E", "#C2508F", t=t)
    P = np.stack([cx + 70 + np.linspace(R - 90, 900, 20), cy + 95 + 60 * np.sin(np.linspace(0, 3.2, 20)) + 10 * np.sin(np.linspace(0, 9, 20) - t * 5)], 1); linea(c, P, 74); linea(c, P, 60, AMA); [linea(c, P + (0, q), 7, NAR) for q in (-30, 0, 30)]
    pieza(c, circ(cx, cy, R + 34, 70), BLA, 13); pieza(c, circ(cx, cy, R, 70), hx("#FFB3BF"), 9); pieza(c, circ(cx, cy, R - 56, 70), hx("#3A1F5E"), 0)
    pieza(c, V((cx + (R - 62) * cos(aN - .20), cy + (R - 62) * sen(aN - .20)), (cx + (R + 60) * cos(aN - .17), cy + (R + 60) * sen(aN - .17)), (cx + (R + 60) * cos(aN + .17), cy + (R + 60) * sen(aN + .17)), (cx + (R - 62) * cos(aN + .20), cy + (R - 62) * sen(aN + .20))), AMA, 9); [linea(c, V((cx + (R - 50) * cos(aN + q), cy + (R - 50) * sen(aN + q)), (cx + (R + 60) * cos(aN + q), cy + (R + 60) * sen(aN + q))), 6, NAR) for q in (-.09, 0, .09)]
    pieza(c, np.vstack([circ(cx - R - 0, cy, 118, 30, .5 * pi, 1.5 * pi, ry=150)]), hx("#BFEBFF"), 11, centro=(cx - R, cy)); pieza(c, circ(cx - R + 62, cy, 40, 26, ry=108), hx("#E9F7FF"), 9)
    A = [a for a in np.linspace(-1.75, 1.95, 25) if abs(a - aN) > .235]; Q = c(V(*[(cx + (R - 40) * cos(a), cy + (R - 40) * sen(a)) for a in A])); n = len(A); L_ = .5 + .5 * np.sin(t * 8 + np.arange(n)); bolas(0, Q[:, 0], Q[:, 1], 33 * c.z, np.array([(TUR, hx("#FF8AA5"), VERDE)[i % 3] for i in range(n)]), t, boca=.2 + .5 * L_, rot=np.array(A) - pi * 0, mx=-.8, my=np.clip((aN - np.array(A)) * 2, -1, 1) if k > .3 else 0)
    ll = min(1, max(0, d - .2) / .35); lz_ = V((cx - R - 500, cy - 150), (cx - R + 60, cy - 20), (cx + (R - 66) * cos(aN), cy + (R - 66) * sen(aN)))
    if ll > 0 and k < .7: u = np.linspace(0, ll, 24); X = np.interp(u, [0, .45, 1], lz_[:, 0]); Y = np.interp(u, [0, .45, 1], lz_[:, 1]); linea(c, np.stack([X, Y], 1), 17); linea(c, np.stack([X, Y], 1), 9, AMA)
    if k > .6: x, y = cx + (R - 105) * cos(aN), cy + (R - 105) * sen(aN); p = c([(x - 40, y + 45)])[0]; neo("I", 878 + 20 * abs(sen(t * 2)), p[0], p[1], 150 * c.z * pop(t - T[10] - 1.75))
    cerrar(t); letra("EL CABLE", 140, 640, 330, pop(d - .75) * sale(d, 1.35, 1.45), -.04, **CAL); letra("0 SENSORES", 150, 540, 290, pop(d - 2.0), -.03, dentro="#FFFFFF", fuera="#F0384F")


def bebe_(c, x, y, r, t, k):
    f = marco(x, y, r, .05 * sen(t * 5)); w = 11; P_ = hx("#FFC9A3")
    for s in (-1, 1): pieza(c, f(circ(s * 1.0, .05, .20, 20)), P_, w); tubo(c, f(V((s * .55, 1.05), (s * 1.0, 1.2), (s * 1.25, .75 + .15 * sen(t * 12 + s)))), r * .24, P_, w); pieza(c, f(circ(s * 1.27, .66 + .15 * sen(t * 12 + s), .19, 18)), P_, w)
    pieza(c, f(curva(V((-.6, .7), (-.75, 1.3), (-.6, 1.8), (.6, 1.8), (.75, 1.3), (.6, .7), (-.6, .7)), 6)), TUR, w); pieza(c, f(circ(0, 0, 1.02, 50, ry=.92)), P_, w); P = curva(V((0, -.88), (.12, -1.2), (.42, -1.12), (.34, -.95), (.18, -1.02))); linea(c, f(P), 21); linea(c, f(P), 11, hx("#8A4B2D"))
    for s in (-1, 1):
        q = f(V((s * .42, -.08)))[0]; pieza(c, circ(*q, r * .36, 34), BLA, w); m = (q[0] + r * .05 * sen(t * 4), q[1] + r * .03); pieza(c, circ(*m, r * .20, 26), hx("#5B8DEF"), 7); pieza(c, circ(*m, r * .11, 20), TINTA, 0); pieza(c, circ(m[0] - r * .06, m[1] - r * .08, r * .05, 12), BLA, 0); pieza(c, f(circ(s * .72, .32, .15, 16, ry=.10)), hx("#FF8FA0"), 0)
        e = pop(t - T[11] - k[s > 0]); H = (q[0] + r * .24, q[1] + r * .02); e > .02 and (onda(c, *H, r * .13 * e, 6, ROJO), pieza(c, circ(*H, r * .10 * e, 18), TINTA, 0))
    pieza(c, f(circ(0, .48, .27, 24, ry=.20)), ROJO, w); pieza(c, f(circ(0, .48, .11, 18)), AMA, 8)
def p_bebe(t):
    d = t - T[11]; k = (F[11] - T[11] - .85, F[11] - T[11] - .45); c = Cam(0, 0, 1 + .04 * d); liso("#7DE3F0", "#FFE0EA", BLA, t, rayos=.4); bebe_(c, 0, -60, 260 * pop(d + .05), t, k); cerrar(t, fl=destello(d, .03)); 
    letra("DE FÁBRICA", 150, 540, 270, pop(d - .35), -.03, **CAL)
    for s, q in zip((-1, 1), k): letra("1" if s < 0 else "2", 150, 540 + s * 400, 720, pop(d - q), .08 * s, **LETRA)


def p_nunca(t):
    d = t - T[12]; c = Cam(0, 0, 1.05, .02 * sen(t * 4)); liso("#FF9A3C", "#FFE14D", t=t, rayos=.5); m = sen(t * 7); persona(c, 0, 0, 220, 0, t, ab=1.25, pup=.42, mx=1.2 * m, my=.3 * cos(t * 5), boca=.35, giro=.07 * m); cerrar(t); [letra("?", p, x, y + 14 * sen(t * 6 + i), pop(d - .1 - .12 * i), g, dentro=("#FFFFFF", "#FFE14D", "#3FD9D2")[i], fuera="#5B3FA8") for i, (x, y, p, g) in enumerate(((200, 480, 260, -.2), (880, 430, 320, .2), (560, 300, 200, .05)))]


def p_pinta(t):
    """El cerebro empapela el agujero con el mismo dibujo de alrededor."""
    d = t - T[13]; D = F[13] - T[13]; u = ss(.55, D - .35, d); listo_ = t > T[14] - .06; e = t - T[14]; c = Cam(0, 0, 1.02 + .03 * (rebote(e, 20, 5) if e > 0 else 0)); pieza(c, caja(-2000, -2400, 2000, 2400), hx("#46C3A8"), 0); HX, HY, HR = 170, -230, 235
    def dibujos(solo=None):
        for i in range(-4, 5):
            for j in range(-7, 9):
                x, y = i * 170 + 85 * (j % 2), j * 135
                if solo is None or (np.hypot(x - HX, y - HY) < HR * 1.2 and (y - HY + HR) / (2 * HR) < solo + .06): (nota_flor)(c, x, y, 40, i + j)
    dibujos()
    if not listo_:
        P = circ(HX, HY, HR, 60); pieza(c, P, hx("#1A1038"), 13)
        if u > 0: yy = HY - HR + 2 * HR * u; a = math.asin(max(-1, min(1, (yy - HY) / HR))); A = np.linspace(pi - a, 2 * pi + a, 50); W_ = np.stack([HX + HR * 1.07 * np.cos(A), HY + HR * 1.07 * np.sin(A)], 1); pieza(c, W_, hx("#46C3A8"), 0, centro=(HX, min(HY, (HY - HR + yy) / 2))); dibujos(u)
        px = HX + HR * .55 * sen(t * 15) * (u > 0); py = HY - HR + 2 * HR * u + 15; linea(c, V((-90, 130), (px, py + 40)), 21); linea(c, V((-90, 130), (px, py + 40)), 12, MADERA); pieza(c, caja(px - 90, py - 26, px + 90, py + 26, 18), hx("#8BF0D8"), 10); cerebro(c, -235, 130, 190, t, boca=.25, mx=.9, my=-.8, ab=1., manos=((-450, 260, 52, -.4), (-90, 135, 52, .3)))
    else: cerebro(c, 0, 20, 270, t, boca=-1. if e > .75 else .1, mx=-.9 if e < .8 else .9 * sen(t * 3), my=-.7, ab=.75, manos=((-420, 160, 66, -.5), (420, 160, 66, .5)))
    cerrar(t, fl=destello(e, .05) if e > 0 else (1, 1, 1, 0)); listo_ or letra("NADIE VIO NADA", 118, 540, 270, pop(d - .7), -.03, **LETRA); listo_ and letra("¡LO INVENTA!", 165, 540, 290, pop(t - F[14] + .72), -.05, **CAL)
def nota_flor(c, x, y, r, k): col = (hx("#FFE14D"), hx("#FF8AA5"), BLA)[k % 3]; [pieza(c, circ(x + r * .55 * cos(a), y + r * .55 * sen(a), r * .40, 12), col, 5) for a in np.arange(5) * 2 * pi / 5]; pieza(c, circ(x, y, r * .32, 14), NAR, 5)


def p_final(t):
    d = t - T[15]; u = ss(FIN - .42, FIN, t); prueba_fondo(); c = Cam(0, 0, 1.)
    if u > 0: v = ss(.0, .8, u); liso("#1FA9C9", "#7DE3F0", BLA, t - FIN, rayos=.6) if v > .5 else None
    if u < .5: cruz(c, CX - 540, PY - 960, 62, t); flechita(c, (CX - 540, PY - 960 - 92 - 26 * abs(sen(t * 8))), pop(d), 0, 1.15)
    x = NX + (540 - NX) * u; neo("J", 1058 + 14 * abs(sen((t - FIN) * 8)), x, PY + 132 + (1560 - PY - 132) * u - 16 * abs(sen(t * 8)) * (1 - u), NE_W + (1000 - NE_W) * u ** 1.5, .10 * sen((t - FIN) * 4) * u); cerrar(t)


def planos(): return [(0., p_gancho), (T[1] - .05, p_sintrucos), (T[2] - .05, p_tapate), (T[3] + .02, p_prueba), (T[9] - .05, p_agujero), (T[10] - .05, p_cable), (T[11] - .05, p_bebe), (T[12] - .05, p_nunca), (T[13] - .05, p_pinta), (T[15] - .05, p_final)]


# ------------------------------------------------------------ sonido
def efectos(p, r, R):
    pon, S = R.pon, R.S
    [pon(p, R.bum(.2, 260, 120), .12 + .35 * i, .5) for i in range(3)]; pon(p, R.desliza(900, 200, .4), T[0] + 1.0, .2); pon(p, R.soplo(.5, 5000, 400, .3), T[0] + 1.32, .9); pon(p, R.plop(300, .25), T[0] + 1.33, .7)
    R.tada(p, T[1], (72, 76), .14); pon(p, R.crac(), T[1] + .45, .35); pon(p, R.plop(260, .3), T[1] + 1.02, .7); pon(p, R.boing(220), T[1] + 1.08, .45)
    pon(p, R.soplo(.25, 400, 3000), F[2] - .60, .5); pon(p, R.splat(200), F[2] - .37, .6); pon(p, R.soplo(.4, 300, 4000), T[3] - .25, .5)
    pon(p, R.plop(700), T[3] + .15, .35, -.6); [pon(p, R.vocecita(620, .16, r, 1.3), T[4] + .1 + .22 * i, .14, .6) for i in range(3)]; pon(p, R.plop(800), T[4] + .78, .35, -.6)
    x = S.tt(T[8] - T[5]); pon(p, sum(np.sin(2 * pi * f * x) for f in (110, 164.8, 220.5)) * .22 * np.minimum(1, x / 1.) * np.minimum(1, (x[-1] - x) / .6) * (1 + .3 * np.sin(2 * pi * 4 * x)), T[5], .30)     # misterio mientras se acerca
    for i in range(int((T[7] - T[5]) / .5)): pon(p, R.bum(.25, 85, 45), T[5] + .5 * i, .55); pon(p, R.bum(.2, 75, 45), T[5] + .5 * i + .14, .3)
    pon(p, R.soplo(.45, 5000, 500, .3), T[7], .6); pon(p, R.plop(300, .25), T[7] + .02, .5)
    pon(p, R.splat(170), T[9] + .42, .8); pon(p, R.desliza(700, 160, .45), T[9] + .42, .25); pon(p, R.vocecita(560, .25, r, 1.4), T[9] + 1.05, .2)
    pon(p, R.desliza(1500, 500, .35), T[10] + .2, .12); pon(p, S.chispa(.35), T[10] + .8, .5); pon(p, R.soplo(.6, 300, 3000), T[10] + 1.35, .45); [pon(p, R.vocecita(r.uniform(600, 900), .15, r), T[10] + 2.0 + .16 * i, .09, r.uniform(-.7, .7)) for i in range(5)]
    [pon(p, R.campana(R.nota(m), .7), T[11] + .16 * i, .13) for i, m in enumerate((84, 88, 91, 88, 84))]; [pon(p, R.plop(520 + 200 * i), F[11] - .85 + .4 * i, .45) for i in range(2)]
    [pon(p, R.boing(240 + 60 * i, .35), T[12] + .1 + .2 * i, .28) for i in range(3)]
    for i in range(7): pon(p, R.soplo(.2, 700, 2600), T[13] + .55 + .22 * i, .35, .5 * (-1) ** i)
    R.tada(p, T[14], (72, 76, 79), .16); x = S.tt(.5); pon(p, np.sin(2 * pi * np.cumsum(1500 + 220 * np.sin(2 * pi * 3 * x)) / S.SR) * np.minimum(1, x / .05) * np.minimum(1, (.5 - x) / .1), T[14] + .78, .10); R.tada(p, F[14] - .72, (76, 79, 84), .16)
    pon(p, R.plop(700), T[15], .35, -.6); pon(p, R.soplo(.45, 300, 4500, .9), FIN - .45, .6)


if __name__ == "__main__": motor.correr(__file__, "ciego", FIN, VEL, VOZ, planos, efectos, calla=((T[5], T[7] + .4),))
