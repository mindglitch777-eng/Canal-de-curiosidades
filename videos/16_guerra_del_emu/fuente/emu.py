"""Corto 16: "Australia perdió una guerra contra unos pájaros". python emu.py voz | prueba hoja.jpg t... | hacer salida.mp4"""
import motor
VEL = 1.13; VOZ, T, F, FIN = motor.encadena("emu", VEL, pausa=.15, extra={1: .12, 17: .15}, cola=.10)
from tropa import *
from estampas import estampa, pega
azar = np.random.default_rng(3); S = {}
OUT = dict(dentro="#FFFFFF", fuera="#C22F4F")


def prepara():
    for i in range(8): S["corre", i] = estampa(lambda c: emu(c, 0, 0, 100, 0, corre=1, fase=i * pi / 4, ab=1.15, boca=.5, my=.2), -190, -560, 260, 60)
    for i in range(3): S["quieto", i] = estampa(lambda c: emu(c, 0, 0, 100, i, mx=(-.8, 0, .8)[i], cejas=i == 1), -190, -560, 260, 60)
    S["come"] = estampa(lambda c: emu(c, 0, 0, 100, 0, agacha=1), -190, -330, 330, 60)
    r = np.random.default_rng(1); S["trigal"] = estampa(lambda c: [planta(c, -520 + 26 * i + r.uniform(-8, 8), 300, r.uniform(230, 300), r.uniform(-.09, .09)) for i in range(41)], -530, -40, 530, 300)


def emus(c, x, y, e, t, lado=1, k=0, modo="corre"): n = int(t * 13 + k * 2.6) % 8 if modo == "corre" else k % 3; pega(c, S[modo, n] if modo != "come" else S["come"], x, y, e, lado)
def trigal(c, y, t, e=1., x0=0., filas=1, paso=60):
    for j in range(filas):
        for i in range(-3, 4): pega(c, S["trigal"], (i * 1000 + j * 370 + x0) % 5000 - 2500 if x0 else i * 1000 * e + (j % 2) * 300, y + j * paso + 40, e, giro=.018 * sen(t * 2.2 + j + i), sy=1.)
def plumas(c, x, y, e, n=9, v=520., k=0):
    if 0 < e < 1.3:
        for i in range(n): a = i * 2.4 + k; d = v * (1 - math.exp(-e * 4)) * (.5 + .5 * ((i * .618) % 1)); u = marco(x + d * cos(a) + 24 * sen(e * 9 + i), y + d * sen(a) * .7 + 330 * e * e, 34 * (1 - e / 1.4), a + 3 * sen(e * 5 + i)); pieza(c, u(curva(V((-1, 0), (-.2, -.42), (1, 0), (-.2, .42), (-1, 0)), 5)), PLU3 if i % 2 else PLU, 5)
def sudor(c, x, y, r, t):
    for i in (-1, 1): u = (t * 1.7 + i * .25) % 1; gota(c, x + i * r * (.8 + .5 * u), y - r * .5 + r * 1.2 * u * u, r * .13, giro=-i * .3)


# ------------------------------------------------------------ planos
def duelo(t, fin=0.):
    """Frente a frente. `fin`: se usa también para cerrar el bucle."""
    d = t; c = Cam(0, 60, 1.02 + .05 * sen(min(d, 2) * .8), 0); oute(c, t, rayos=.25, cielo=("#FF8A4A", "#FFE08A")); ti = .12 < d < 1.75 and not fin; u = 6 * sen(t * 70) * ti
    soldado(c, -430, 60, 92, t, .9, 0, 1.1, .8 if ti else .1, 1, piel=1, manos=[None, (-330, 215)]); soldado(c, -235 + u, 20, 104, t, .9, 0, 1.05, .9 if ti else .15, 1, bigote=True, manos=[(-330, 230), (-120 + u, 175)])
    [linea(c, V((190 + 900 * u, 60 - 430 * u), (290 + 900 * u, 60 - 478 * u)), 9, AMA) for i in range(3) for u in [(t * 3 + i / 3) % 1] if ti]; ametralladora(c, -60, 165, 118, t, tira=ti, giro=-.45 - .05 * sen(t * 30) * ti); emu(c, 330, 330, 104, t, lado=-1, mx=.75, ab=.72 if d > .3 else 1., boca=.35 * (int(t * 7) % 2) if not ti else 0, trigo=True); return ti
def p_gancho(t):
    ti = duelo(t)
    cerrar(t, sac=.006 * ti, fl=destello(t - .12, .05)); ti and letra("¡RATATATÁ!", 150, 540, 420, pop(t - .12), .05 * sen(t * 40)); t > 1.8 and letra("¡NI UNA!", 190, 540, 380, pop(t - 1.8), -.06, **OUT)


def p_cara(t):
    d = t - CARA; z = 1.0 + .22 * ss(0, 1.4, d); c = Cam(0, -40, z); liso("#36BFD9", "#FFE2A0", t=t, rayos=.5); emu(c, -330, 1080, 290, t, mx=-.25 + .5 * (d > .8), my=0, ab=.05 if .45 < d < .57 else .8, boca=.3 * (int(t * 8) % 2), trigo=True)
    for i in range(3): u = (t * .9 + i * .37) % 1; x = 520 - 1100 * u; mosca(c, x, -330 + 60 * i + 40 * sen(t * 12 + i), t)
    cerrar(t, fl=destello(d, .04)); letra("UN PÁJARO", 165, 540, 330, pop(d - .08), -.05)
def mosca(c, x, y, t): [pieza(c, circ(x + s * 10, y - 12, 12, 10, ry=8 + 6 * sen(t * 90)), BLA, 4) for s in (-1, 1)]; pieza(c, circ(x, y, 10, 10), TINTA, 0)


def p_perdio(t):
    d = t - T[1]; c = Cam(0, 60, 1.0 + .03 * rebote(d - .28, 20, 6)); liso("#FF4F6D", "#FFB347", t=t, rayos=1.2); piso(c, 330, TIERRA); e = pop(d + .1)
    for i, s in enumerate((-1, 1)): soldado(c, s * 390, 105, 78, t + i, -s * .5, -.6, 1.1, 0, triste=1, piel=i, manos=[(s * 390 - 135, -10 + 16 * sen(t * 17)), (s * 390 + 135, -10 - 16 * sen(t * 17))])
    linea(c, V((-300, 160), (-262, -210)), 22); linea(c, V((-300, 160), (-262, -210)), 12, MADERA); X = np.linspace(0, 190, 14); W_ = 14 * np.sin(X * .03 - t * 14) * X / 190; pieza(c, np.vstack([np.stack([X - 262, -210 + W_], 1), np.stack([X - 268, -90 + W_], 1)[::-1]]), BLA, 8)
    emu(c, -30, 330, 118 * e, t, gorro="mayor", lentes=d > .2, medalla=True, boca=.0, sy=1 + .08 * rebote(d, 18, 6)); cerrar(t, sac=.014 * exp(d - .28, 9), fl=destello(d - .28, .04)); letra("¡PERDIÓ!", 230, 540, 330, pop(d - .28), -.07, **OUT)


_ma = [(azar.uniform(-1, 1), i / 90) for i in range(90)]
def p_invaden(t):
    d = t - T[2]; c = Cam(0, 0, 1.); oute(c, t, y=-60, cielo=("#4FC3F0", "#FFF0B8")); n = ss(.3, 3.2, d)
    pieza(c, V((-2000, -40), (2000, -40), (2000, 2000), (-2000, 2000)), TRIGO2, 9); av = max(0, d - .9)
    for j in range(7): trigal(c, -40 + 34 * j + 7 * j * j, t + j, .20 + .11 * j)
    for k, (x, q) in enumerate(_ma):               # de atrás para adelante: vienen hacia la cámara
        z = (q * 1.0 + av * .17) % 1.0 if av > 0 else -1
        if z > 0 and q < n * 1.05: emus(c, x * (260 + 700 * z), -30 + 830 * z ** 1.6 - 14 * abs(sen(t * 9 + k)), .10 + .62 * z ** 1.4, t, 1 if x < 0 else -1, k)
    trigal(c, 640, t, 1.25, filas=2, paso=150)
    if d < 2.4: r = ss(1.2, 2.3, d); soldadito = Cam(0, 0, 1.); persona(soldadito, -60 + 900 * r, 180 - 40 * abs(sen(t * 16)), 125, 2, t, mx=-.8 + 1.2 * (d < .9), ab=1.2 if d > .7 else .9, boca=.95 if d > .7 else .2, giro=.10 * sen(t * 16) * (d > 1.2), largo=2.3)
    cerrar(t, sac=.004 * (d > .9)); d < 1.35 and letra("1932", 230, 540, 330, pop(d - .05) * sale(d, 1.25, 1.35), -.04); d > 1.35 and letra(f"{int(20 * ss(1.35, 2.5, d)):d}.000".replace("0.000", "0") if d < 1.5 else f"{max(1, int(20 * ss(1.35, 2.5, d)))}.000", 215, 540, 300, pop(d - 1.35) * (1 + .12 * rebote(d - 2.5, 20, 5) * (d > 2.5)), -.04, **CAL); d > 1.6 and letra("EMÚES", 130, 540, 450, pop(d - 1.6), -.04)


def p_miden(t):
    d = t - T[3]; c = Cam(0, 0, 1.03 - .03 * ss(0, .3, d)); cuarto(c, t, "#FFB26B", "#FFC080", "#A85A3C")
    for i in range(9): y = 330 - i * 88; linea(c, V((-60, y), (60 if i % 2 else 100, y)), 10)
    linea(c, V((-60, 340), (-60, -420)), 12); persona(c, -300, 330 - 3.15 * 135, 135, 5, t, mx=.8, my=-.1, ab=1.15, boca=.25, sy=1 + .03 * rebote(d - .35, 20, 6), largo=2.3)
    h = pop(d - .1); emu(c, 215, 330, 122 * h, t, lado=-1, mx=.7, ab=.8, cuello=.62 * ss(.35, .55, d)); u = -370 + 6 * sen(t * 3); linea(c, V((-480, u), (480, u)), 9, ROJO); cerrar(t); letra("1,80 m", 165, 540, 330, pop(d - .35), -.04)
def p_corren(t):
    d = t - CORR; c = Cam(0, 40, 1., -.03); oute(c, t, corre=1500, cielo=("#36BFD9", "#FFE2A0")); x = -760 + 1050 * ss(0, .55, d) + 40 * sen(t * 4); bx = 60 - 700 * ss(.35, 1.4, d)
    # una bici, que va a la mitad
    f = marco(bx, 235, 95); [(linea(c, np.vstack([P, P[:1]]), 22), linea(c, np.vstack([P, P[:1]]), 9, BLA)) for q in (-1.05, 1.05) for P in [f(circ(q, .1, .85, 30))]]; [linea(c, f(np.array(P)), 20, ROJO) for P in ([(-1.05, .1), (-.3, -1.0), (.75, -.95), (1.05, .1)], [(-.3, -1.0), (0, .1), (.75, -.95)])]
    persona(c, bx + 10, -60, 78, 3, t, mx=.9 if d < .5 else -.2, ab=1.2, boca=.7, enojo=0); [pieza(c, f(circ(q, .1, .16, 12)), TINTA, 0) for q in (-1.05, 1.05)]; pieza(c, caja(bx - 95, 150, bx + 60, 205, 20), hx("#46507A"), 8)
    emu(c, x, 330, 112, t, corre=26, mx=.5, ab=.75, lentes=d > .75, casi=.25); [polvo(c, x - 120 - 70 * i, 335, (t * 2 + i * .33) % .7, 85, 6) for i in range(3)]; velocidad(t, 8, .8)
    cerrar(t, vel=.35, fl=destello(d - .75, .05)); letra("50 KM/H", 190, 540, 330, pop(d - .55), -.05, **CAL)


def p_ejercito(t):
    d = t - T[4]; a, b_ = G4; c = Cam(0, 40, 1.02); liso("#3B5BA8", "#8FB6F0", t=t, rayos=.3); piso(c, 330, hx("#7C9A55"))
    e = pop(d - .25); soldado(c, -270, 330 - 2.85 * 150 * e, 150 * e, t, mx=.3, ab=.9, boca=.5 * (int(t * 9) % 2) * (d < 1.2), enojo=.8, bigote=True, manos=[(-405, 170), (-150, -190 + 5 * sen(t * 30))] if e > .85 else None)
    for i in range(2): q = pop(d - a - .18 * i); q > 0 and ametralladora(c, 215 + 60 * i, 25 + 190 * i - 500 * (1 - min(1, q)), 105, t, lado=1, pata=i == 1)
    n = int(60 * ss(b_, b_ + .7, d))
    for i in range(n): k = i % 12; j = i // 12; bala(c, -30 + 44 * k + 18 * (j % 2), 322 - 26 * j, 24, .2 * sen(i * 3.1))
    cerrar(t, sac=.008 * exp(d - b_ - .1, 6)); s, k = ("UN MAYOR", {}) if d < a else ("2 AMETRALLADORAS", OUT) if d < b_ else ("10.000 BALAS", CAL); u = d - (.2 if d < a else a if d < b_ else b_); letra(s, 175 if len(s) < 14 else 104, 540, 340, pop(u), -.04, **k)
def p_media(t):
    d = t - MEDIA; c = Cam(0, 0, 1.); liso("#FF9A3C", "#FFE14D", t=t, rayos=.8); [emu(c, q * 330, 330, 100, t + q, lado=-q, mx=.9, my=.75, ab=1.1, boca=.2, triste=.6) for q in (-1, 1)]; g = 34 + 20 * pop(d - .1); f = marco(-g, 130 + 8 * sen(t * 6), 130, -.10); h = marco(g, 130 - 8 * sen(t * 6), 130, .10); CO = hx("#E8882C")
    pieza(c, f(V((-1, -.32), (0, -.32), (.13, -.1), (-.06, .08), (.10, .32), (-1, .32))), CO, 10, centro=uno(f, -.5, 0)); linea(c, f(V((-.78, -.32), (-.78, .32))), 8); pieza(c, h(np.vstack([[(0, -.32)], curva(V((.45, -.32), (.80, -.24), (1.1, 0), (.80, .24), (.45, .32)), 5), [(.10, .32), (-.06, .08), (.13, -.1)]])), hx("#D9693A"), 10, centro=uno(h, .5, 0)); cerrar(t, fl=destello(d, .04)); letra("½ BALA POR EMÚ", 124, 540, 330, pop(d), -.04, **OUT)


def p_ataque1(t):
    d = t - T[5]; e = d - .55; c = Cam(0, 40, 1.); oute(c, t, y=30, rayos=.6 if e > 0 else None); on = 0 < e
    for k in range(26):
        a = k * 2.4; r0 = 60 + 21 * k ** .9; x, y = 190 + r0 * cos(a) * 1.1, 190 + r0 * sen(a) * .42; u = max(0, e - .012 * k); v = 1500 * u ** 1.15; L = 1 if cos(a) > 0 else -1
        if on: emus(c, x + v * cos(a), y + v * (.30 if sen(a) > 0 else .06) * sen(a) - 25 * abs(sen(t * 20 + k)), .40 + .5 * max(0, sen(a)) * u, t * 1.6, L, k)
        else: emus(c, x, y, .40, t, 1 if k % 2 else -1, k, "quieto")
    [plumas(c, 190 + 130 * cos(i * 2), 110 + 50 * i, e - .1 * i, 7, 420, i) for i in range(3)]; polvo(c, 190, 300, e * .7, 150, 9)
    soldado(c, -430, 180, 78, t, .9, 0, 1.1, .8, 1, piel=2, manos=[None, (-335, 330)]); ametralladora(c, -280, 330, 100, t, tira=.45 < d < 1.35, giro=-.06)
    cerrar(t, sac=.008 * (.45 < d < 1.35)); d < .55 and letra("ATAQUE 1", 175, 540, 340, pop(d) * sale(d, .47, .55), -.04); on and letra("¡CHAU!", 240, 540, 340, pop(e), .06, **LETRA)


_mil = sorted([(azar.uniform(-900, 900), y, azar.integers(0, 3)) for y in np.repeat(np.linspace(-215, 215, 25), 40)], key=lambda p: p[1])
def p_ataque2(t):
    d = t - T[6]; c = Cam(0, 40, 1.0 + .05 * ss(0, 2.4, d)); oute(c, t, y=-205, cielo=("#7A4FD0", "#FF9A6A")); n = int(1000 * ss(.35, 1.9, d))
    for i, (x, y, k) in enumerate(_mil):
        if (i * 379) % 1000 < n: q = (y + 215) / 430; emus(c, x * (.55 + .5 * q), y + 5 * sen(t * 7 + i), .055 + .10 * q, t, 1 if i % 2 else -1, k, "quieto")
    [pieza(c, circ(-600 + 240 * i, 345 + 20 * (i % 2), 175, 40), hx("#3F8A4E"), 24) for i in range(6)]; [pieza(c, circ(-600 + 240 * i, 345 + 20 * (i % 2), 170, 40), hx("#3F8A4E"), 0) for i in range(6)]; pieza(c, caja(-900, 380, 900, 1800), hx("#3F8A4E"), 0); [linea(c, curva(V((x, y), (x + 14, y - 34), (x + 28, y))), 8, hx("#2F6E3E")) for x, y in ((-420, 420), (-150, 470), (120, 415), (300, 480), (-300, 560), (40, 590), (420, 570))]
    s = 8 * sen(t * 11)
    for i, x in enumerate((-300, 60)): X_ = x; y = 222 + 14 * sen(t * 3 + i); par_ojos(c, marco(X_, y + 60, 120), 120, 9, .32, -.1, .26, .3 * sen(t * 2.4), -.6, 1.1, .5, .6); gorro_soldado(c, X_, y - 10, 118)
    ametralladora(c, 330, 205 + s * .3, 105, t, giro=-.25, pata=False); cerrar(t); d < .6 and letra("ATAQUE 2", 175, 540, 340, pop(d) * sale(d, .5, .6), -.04); d > .6 and letra(f"{min(1000, n):,}".replace(",", "."), 240, 540, 320, pop(d - .6) * (1 + .15 * rebote(d - 1.9, 20, 5) * (d > 1.9)), -.03, **CAL); d > .75 and letra("EMÚES ADELANTE", 100, 540, 440, pop(d - .75), -.03)


def p_traba(t):
    d = t - T[7]; e = d - .32; c = Cam(-20, 0, 1.06 + .10 * exp(e, 6)); liso("#D02F62", "#FFB347", t=t, rayos=1.6 if e > 0 else .4); piso(c, 330, TIERRA); dob = .9 * min(1.25, pop(e)) if e > 0 else 0.
    soldado(c, -390, -20, 122, t, .8, .3, 1.25 if e > 0 else 1, .9 if e > 0 else .2, 0 if e > 0 else 1, triste=e > 0, piel=1, manos=[None, (-215, 175)]); sudor(c, -390, -20, 122, t)
    x = 620 - 300 * ss(.45, .75, d); emu(c, x, 330, 108, t, lado=-1, mx=.8, my=.35, ab=.9, boca=.3 * (d > .9), casi=.45 * ss(.7, .95, d)); ametralladora(c, -110, 130, 150, t, dobla=dob, humo=e > .1)
    if 0 < e < .5: [linea(c, marco(20, 60, 1, i * .9)(V((150, 0), (150 + 160 * e, 0))), 16 * (1 - e * 2), AMA) for i in range(7)]
    cerrar(t, sac=.016 * exp(e, 8), fl=destello(e, .05)); e > 0 and letra("¡CLIC!", 230, 540, 330, pop(e), .07, **CAL)


def tripula(c, x, y, s, t, giro, an, tira=False, sal=0.):
    q = lambda a, b: rot(V((a, b)) * s, giro)[0] + (x, y); p = q(-1.35, -2.0 - sal); soldado(c, *p, .40 * s, t, .9, -.2 * (sal > 0), 1.2, .9 if sal else .5, 0 if sal else .8, triste=sal > 0, giro=giro + .5 * sal, manos=[None, q(-.75, -1.42 - sal)]); ametralladora(c, *q(-.62, -1.48 - sal * .8), .50 * s, t, giro + an, tira=tira, pata=False); camion(c, x, y, s, t, giro)
def p_camion(t):
    d = t - T[8]; c = Cam(0, 40, 1.); oute(c, t); q = pop(d - .30); x = -40 - 900 * (1 - ss(0, .25, d)); s = 235 * (1 + .04 * rebote(d - .7, 20, 6) * (d > .7)); camion(c, x, 330, s, t, anda=d < .3)
    if d > .30: h = 700 * max(0, 1 - (d - .3) / .38) ** 1.6; ametralladora(c, x - 150, 10 - h, 120, t, pata=False); p = (x - 340, -120 - h * 1.2); soldado(c, *p, 92, t, .7, 0, 1.1, .5, .8, manos=[None, (x - 185, 25 - h)]); camion(c, x, 330, s, t, anda=0)
    cerrar(t, sac=.012 * exp(d - .7, 8)); d > .3 and letra("PLAN B", 215, 540, 330, q, -.05)


def p_persigue(t):
    d = t - T[9]; c = Cam(0, 40, 1.); oute(c, t, corre=1300, cielo=("#36BFD9", "#FFE2A0")); y = 330 - 10 * abs(sen(t * 14)); tripula(c, -300 - 60 * ss(0, 1.2, d), y, 165, t, .03 * sen(t * 13), .05)
    emu(c, 230 + 110 * ss(0, 1.2, d), 330, 100, t, corre=27, mx=-.95 if d > .35 else .5, ab=.7, boca=0, casi=.2); [polvo(c, 90 - 60 * i, 335, (t * 2 + i * .33) % .7, 46, 5) for i in range(3)]; velocidad(t, 7, .7); cerrar(t, vel=.25); letra("¡NI AHÍ!", 210, 540, 330, pop(d - .45), .05, **LETRA)
def p_salta(t):
    d = t - SALTA; c = Cam(-60, 0, 1. + .02 * sen(t * 31), .05 * sen(t * 11)); oute(c, t, corre=1100, cielo=("#FF8A4A", "#FFE08A")); k = (d * 1.9) % 1; sal = 4 * k * (1 - k); g = .22 * sen(d * 1.9 * 2 * pi); X = np.linspace(-1500, 1500, 140); P = np.stack([X, 318 - 46 * np.maximum(0, np.sin(X * .011 + t * 11))], 1); pieza(c, np.vstack([P, [(1500, 2400), (-1500, 2400)]]), TIERRA, 11, centro=(0, 1300))
    tripula(c, -60, 325 - 150 * sal, 205, t, g, -.75 + .55 * sen(t * 9), tira=True, sal=.75 * sal); [bala(c, -200 + 1100 * u * cos(a), -80 + 1100 * u * sen(a), 26, a) for i in range(7) for a in [-.3 - i * .42] for u in [(t * 1.6 + i * .31) % 1]]; polvo(c, -80, 330, k / 1.9 * 1.3, 170, 8)
    cerrar(t, sac=.012 * (1 - sal)); letra("¡BOING!", 215, 540, 330, pop(d - .1) * (1 + .10 * sen(t * 13)), .10 * sen(t * 12), **CAL)


def p_guardia(t):
    d = t - T[10]; c = Cam(0, 40, 1.); oute(c, t, cielo=("#2B4FA8", "#FFB08A")); loma(c, 250, 0, .004, 0, TIERRA, 1); X = np.linspace(-520, 720, 50); pieza(c, np.stack([X, 420 - 400 * np.exp(-((X - 150) / 210) ** 2)], 1), mez(TIERRA, ORO, .25), 11)
    for i in range(4): pega(c, S["come"], -430 + 210 * i + 40 * (i % 2), 420 + 60 * (i % 2), .62, 1 if i % 2 else -1, sy=1 + .03 * sen(t * 9 + i))
    e = pop(d - .55); emu(c, 120, 24, 80 * e, t, lado=1 if sen(t * 2.4) > 0 else -1, gorro="casco", largavista=d > 1.2, mx=.4, ab=.9, enojo=.6); cerrar(t); letra("EMÚ DE GUARDIA", 118, 540, 320, pop(d - .7), -.04)
def p_zoom(t):
    i = 0 if t < T[12] else 1; d = t - T[11 + i]; c = Cam(0, -20, 1. + .12 * ss(0, .5, d), .05 - .10 * i); liso(*(("#5B3FA8", "#FF7FA8") if i == 0 else ("#C22F4F", "#FF9A3C")), t=t, rayos=1.); r = 175 if i == 0 else 330; emu(c, *((-190, 830) if i == 0 else (-370, 1290)), r, t, gorro="casco", largavista=i == 1, ab=.7, enojo=.9, mx=.5 * sen(t * 3)); cerrar(t, sac=.010 * exp(d, 8), fl=destello(d, .04))
MASCARA = gl.Pase("uniform sampler2D a; void main(){ vec2 p=vec2(uv.x*1080.-540.,(1.-uv.y)*1920.-960.); float d=length(vec2(abs(p.x)-190.,p.y))-335.; vec3 c=texture(a,uv).rgb; c=mix(c,vec3(.36,.32,.62),smoothstep(-16.,-13.,d)); c=mix(c,vec3(.10,.063,.22),smoothstep(-3.,0.,d)); o=vec4(c,1.); }"); _copia = gl.lienzo()
def p_mira(t):
    d = t - T[13]; c = Cam(20 * sen(t * 2), 40, 1.25); oute(c, t)
    for i, x in enumerate((-190, 0, 200)): soldado(c, x, 145 + 20 * (i % 2), 62, t + i, .5 * sen(t * 3 + i), -.2, 1.1, .0, triste=.5, bigote=i == 1, piel=i, manos=[(x - 60, 270), (x + 60, 270)] if i != 1 else [(x - 30, 215), (x + 25, 195)])
    gl.copia(_copia, dict(a=lz.color_attachments[0])); MASCARA(lz, dict(a=_copia.color_attachments[0])); u = Cam(0, 0, 1.)
    linea(u, V((-60, 0), (60, 0)), 7, ROJO); linea(u, V((0, -60), (0, 60)), 7, ROJO); cerrar(t, fl=destello(d, .04)); letra("¡AL EJÉRCITO!", 135, 540, 380, pop(d), -.04, **CAL)


def p_vuelven(t):
    d = t - T[14]; c = Cam(0, 40, 1.); oute(c, t, corre=130, cielo=("#5B3FA8", "#FF9A6A"), sol=False); pieza(c, circ(-250, 150, 210), hx("#FFC933"), 10); piso(c, 330, TIERRA)
    for i in range(3): x = 360 - 300 * i - 60 * d; soldado(c, x, 75 + 9 * abs(sen(t * 5 + i)), 90, t + i * .4, -.4, .8, .55, 0, triste=1, bigote=i == 0, piel=i, camina=5.5, giro=.09, manos=[None, (x + 75, 275)] if i != 1 else [(x - 95, 250), (x + 70, 275)])
    x = -80 - 60 * d; ametralladora(c, x - 110, 275, 78, t, giro=.35, lado=-1, dobla=.9, pata=False)
    k = min(1, int(d * 4) / 4); f = marco(330, -330, 1, .05 + .04 * rebote(d - .4, 14, 4)); pieza(c, f(caja(-130, -130, 130, 130, 18)), BLA, 11); pieza(c, f(caja(-130, -130, 130, -60, 18)), ROJO, 9); cerrar(t); q = c(f(V((0, -95), (0, 30)))); s = "NOV" if d < .7 else "DIC"; letra(s, 64, *q[0], 1, .05, dentro="#FFFFFF", fuera="#7A1F3D"); n = 2 + int(28 * min(1, d / .7)) if d < .7 else 1 + int(9 * ss(.7, 1.3, d)); letra(str(n), 135, *q[1], 1, .05, dentro="#FFFFFF", fuera="#2A2358"); letra("CHAU", 170, 330, 500, pop(d - .3), -.06, **LETRA)
def p_trigo(t):
    d = t - T[15]; c = Cam(0, 40, 1. + .05 * ss(0, 1.6, d)); oute(c, t, rayos=.4, cielo=("#4FC3F0", "#FFF0B8")); trigal(c, 60, t, .8, filas=2)
    for i, (x, r) in enumerate(((-370, 78), (385, 80))): emu(c, x, 330, r, t + i, lado=1 if i == 0 else -1, trigo=True, boca=.5 * (int(t * 9 + i) % 2), ab=.8, medalla=True)
    emu(c, -25, 330, 118, t, gorro="mayor", trigo=True, lentes=d < .7, boca=.5 * (int(t * 8) % 2), ab=.6, medalla=True); trigal(c, 330, t, 1.0, filas=1)
    for i in range(16): u = (t * .5 + i * .19) % 1; pieza(c, rot(caja(-14, -8, 14, 8), t * 6 + i) + (-520 + (i * 173) % 1040, -760 + 900 * u), (ROJO, ORO, TUR, BLA)[i % 4], 5)
    cerrar(t); letra("¡ÑAM!", 220, 540, 330, pop(d - .35) * (1 + .06 * sen(t * 25)), .05, **CAL)
def p_quien(t):
    d = t - T[16]; b_ = (F[16] - T[16]) * .60; e = d - b_; c = Cam(0, 0, 1.); liso("#2A1C72", "#8A3FA6", t=t, rayos=.8); piso(c, 330, hx("#4C2F96")); soldado(c, -290, 30, 105, t, .6, .1, 1., 0, triste=1, bigote=True, manos=[(-400, 270), (-180, 270)]); emu(c, 200, 330, 100, t, lado=-1, gorro=None, mx=.6 if e < 0 else 0, ab=.7, medalla=True, boca=.3 * (e > 0))
    cerrar(t); letra("0", 330, 250, 370, pop(d - .05), -.05, **LETRA); letra("1", 330, 830, 370, pop(d - .15) * (1 + .2 * max(0, rebote(e, 18, 5)) * (e > 0)), .05, **CAL); letra("AUSTRALIA", 78, 270, 590, pop(d - .05), -.05, ancho=460, **LETRA); letra("EMÚES", 90, 820, 590, pop(d - .15), .05, ancho=460, **CAL)
def p_cierre(t):
    d = t - CIERRE; duelo(d - .0, fin=1); cerrar(t, fl=(1, .97, .84, .9 * exp(d, 18)))


CARA = T[0] + 2.42; CORR = T[3] + (F[3] - T[3]) * .44; G4 = ((F[4] - T[4]) * .36, (F[4] - T[4]) * .68); MEDIA = F[4] - .10; SALTA = T[9] + (41.45 - 40.08) / VEL; CIERRE = FIN - .30
def planos():
    prepara(); g = .06
    return [(0, p_gancho), (CARA, p_cara), (T[1] - g, p_perdio), (T[2] - g, p_invaden), (T[3] - g, p_miden), (CORR, p_corren), (T[4] - g, p_ejercito), (MEDIA, p_media), (T[5] - g, p_ataque1), (T[6] - g, p_ataque2), (T[7] - g, p_traba), (T[8] - g, p_camion), (T[9] - g, p_persigue), (SALTA, p_salta), (T[10] - g, p_guardia), (T[11] - g, p_zoom), (T[13] - g, p_mira), (T[14] - g, p_vuelven), (T[15] - g, p_trigo), (T[16] - g, p_quien), (CIERRE, p_cierre)]


def efectos(p, r, R):
    pon = R.pon
    def tiros(a, b, g=.5):
        t = a
        while t < b: pon(p, R.bum(.16, 210, 70), t, g, .2 * (-1) ** int(t * 40)); pon(p, R.crac(), t, g * .55); t += 1 / 11
    def tambor(t, g=.55): [pon(p, R.bum(.40, 120, 62), t + .17 * i, g) for i in range(2)]         # el emú de verdad suena a tambor
    tiros(.12, 1.75); pon(p, R.boing(180), 1.8, .35); pon(p, R.desliza(900, 300, .25), CARA - .15, .2); tambor(CARA + .2); R.golpe(p, T[1] + .28); R.tada(p, T[1] + .35, (67, 71, 74))
    pon(p, R.boing(200), T[2] + .05, .3); R.pasos(p, T[2] + .9, 22, .12, .32); pon(p, R.S.trueno(2.4, .4, 2), T[2] + 1.0, .35); pon(p, R.vocecita(520, .5, r, 1.5), T[2] + .85, .22)
    pon(p, R.plop(500), T[3] + .1, .3); pon(p, R.plop(700), T[3] + .35, .3); pon(p, R.soplo(.6, 400, 4000, .5), CORR, .45); R.pasos(p, CORR, 12, .09, .3); pon(p, R.campana(1500, .4), CORR + .75, .16)
    a, b = G4; R.golpe(p, T[4] + .25, .6); [pon(p, R.boing(150 + 40 * i, .4), T[4] + a + .18 * i, .35) for i in range(2)]; [pon(p, R.campana(r.uniform(1800, 3200), .25), T[4] + b + .035 * i, .07, r.uniform(-.6, .6)) for i in range(22)]; pon(p, R.desliza(700, 180, .4), MEDIA, .25)
    tiros(T[5] + .45, T[5] + 1.35, .42); pon(p, R.soplo(.7, 300, 5000, .35), T[5] + .5, .5); [pon(p, R.vocecita(r.uniform(400, 700), .22, r, 1.4), T[5] + .6 + .09 * i, .11, r.uniform(-.8, .8)) for i in range(8)]
    [pon(p, R.plop(r.uniform(300, 900), .08), T[6] + .4 + .045 * i, .12, r.uniform(-.8, .8)) for i in range(34)]; tambor(T[6] + 2.0, .4)
    pon(p, R.tic(True), T[7] + .30, .8); pon(p, R.crac(), T[7] + .32, .6); pon(p, R.boing(110, .8), T[7] + .36, .55); tambor(T[7] + .95, .35)
    pon(p, R.soplo(.4, 200, 1500, .7), T[8] - .05, .3); R.cae(p, 1200, .35, T[8] + .32, .15); R.golpe(p, T[8] + .69, .8)
    [pon(p, R.bum(.10, 90, 50), T[9] + .09 * i, .28) for i in range(int((T[10] - T[9]) / .09))]; pon(p, R.vocecita(300, .35, r, .7), T[9] + .5, .16)
    for i in range(4): pon(p, R.boing(150 + 25 * i, .45), SALTA + i / 1.9, .42); R.cae(p, 1500, .3, SALTA + .15 + i / 1.9, .08)
    tiros(SALTA + .1, F[9] + .05, .2); pon(p, R.plop(420), T[10] + .55, .4); tambor(T[10] + 1.5, .4); [R.golpe(p, T[i], .5) for i in (11, 12)]; pon(p, R.campana(1200, .6), T[13], .2); pon(p, R.crac(), T[13], .2)
    R.pasos(p, T[14] + .1, 8, .27, .28); [pon(p, R.tic(), T[14] + .06 * i, .12) for i in range(12)]; pon(p, R.desliza(420, 160, 1.0, 1.5), T[14] + .9, .16)
    [pon(p, R.crac(), T[15] + .3 + .16 * i, .22, r.uniform(-.5, .5)) for i in range(8)]; R.tada(p, T[15] + .1); pon(p, R.plop(300), T[16] + .05, .3); pon(p, R.campana(990, .7), T[16] + .15, .25); tambor(F[16] - .05, .5)


if __name__ == "__main__": motor.correr(__file__, "emu", FIN, VEL, VOZ, planos, efectos, calla=[(T[7] + .3, T[8]), (T[11], T[13] + .5)])
