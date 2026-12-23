"""Corto 12: ¿Cuántos países entran en Argentina? Cada país llena el mapa con su superficie de verdad.
python paises.py voz | prueba <hoja.jpg> t... | hacer <salida.mp4>"""
import sys, math, motor
VEL = 1.12
VOZ, T, F, FIN = motor.encadena("paises", VEL, .10, {8: .10, 13: .15, 15: .15}, cola=.12)
ENTRAN = ["ES", "FR", "DE", "IT", "UK", "JP", "PT", "GR", "UY"]
# momento en que cada uno cae adentro del mapa
CAE = dict(ES=T[2] + .55, FR=T[3] + 1.15, DE=T[4] + 1.02, IT=F[5] - .10, UK=F[6] - .15, JP=T[7] + 1.0, PT=T[9] + .75, GR=T[9] + 1.45, UY=F[9] - .40)
PUERTA, SALTA, CHOCA, REVIENTA = T[1] + .30, T[13] - .12, T[13] + .30, F[15] - .52
MUERDE = [F[16] - 1.50, F[16] - 1.02, F[16] - .55]

from atlas import *          # los dibujos


def planos():
    global X, SC, AY, banda, LIM
    X, SC, AY = -40, .285, -70
    y0, y1 = GEO["AR"].bounds[1::2]; ys = np.linspace(y0, y1, 400); ar = np.array([GEO["AR"].intersection(box(-3000, y, 3000, y1 + 1)).area for y in ys]) / GEO["AR"].area; NIV = lambda u: float(np.interp(-u, -ar, ys))
    @functools.lru_cache(4096)
    def banda(k, u0, u1): g = GEO["AR"].intersection(box(-3000, NIV(u1), 3000, NIV(u0))); return ([(col, tri(z)[0]) for col, z in bandera(k, g)], tri(g)[1], g.bounds, max(partes(g), key=lambda p: p.area).representative_point().coords[0]) if g.area > 50 else None
    a = np.cumsum([0] + [SUP[k] for k in ENTRAN]) / SUP["AR"]; LIM = {k: (a[i], a[i + 1]) for i, k in enumerate(ENTRAN)}
    return [(0., p_gancho), (T[1] - .05, p_puerta), (T[2] - .05, p_mapa), (T[11] - .05, p_suiza), (T[14] - .05, p_cocina), (T[15] - .08, p_brasil), (T[16] - .05, p_traga), (T[17] - .05, p_final)]


# ------------------------------------------------------------ accesorios
def boina(c, f): w = 7; pieza(c, f(np.vstack([circ(-.15, -1.02, .95, 26, ry=.34)])), hx("#C22F4F"), w); linea(c, f(V((-.1, -1.32), (-.02, -1.52))), 7)
def baguette(c, x, y, l, a, w=26): P = rot(V((-l / 2, 0), (l / 2, 0)), a) + (x, y); linea(c, P, w + 9); linea(c, P, w, hx("#E8A552")); [linea(c, rot(V((k * l - 12, -14), (k * l + 12, 14)), a) + (x, y), 5, hx("#A9683C")) for k in (-.32, -.11, .11, .32)]
def gorro(c, f): pieza(c, f(curva(V((-.95, -.62), (-.6, -1.35), (.3, -1.55), (1.35, -.75), (.8, -.85), (.75, -.62), (-.95, -.62)), 8)), hx("#7D5BE0"), 6); pieza(c, f(circ(1.38, -.68, .20, 16)), BLA, 6); linea(c, f(V((-.9, -.62), (.75, -.62))), 12, BLA)
def lentes(c, f, w=6):
    for s in (-1, 1): P = f(circ(s * .42, -.18, .43, 28)); linea(c, np.vstack([P, P[:1]]), w)
    linea(c, f(V((-.05, -.2), (.05, -.2))), w)
def paraguas(c, x, y, r, a=0.):
    f = marco(x, y, r, a); linea(c, f(V((0, -.9), (0, .9))), 9); P = np.vstack([circ(0, 0, 1., 26, pi, 2 * pi, ry=.85)] + [circ(.75 - .5 * i, 0, .25, 8, 0, pi, ry=-.14) for i in range(4)]); pieza(c, f(P), hx("#2B55C9"), 9, centro=tuple(f(V((0, -.3)))[0])); [linea(c, f(curva(V((0, -.85), (s * .22, -.5), (s * .25, -.02)), 6)), 6) for s in (-1, 1)]
def tren(c, x, y, L):
    pieza(c, V((x, y - 62), (x + 70, y - 82), (x + L, y - 82), (x + L, y + 62), (x - 170, y + 62), (x - 178, y + 30), (x - 90, y - 22)), BLA, 11, centro=(x + 200, y)); pieza(c, V((x - 176, y + 24), (x + L, y + 24), (x + L, y + 44), (x - 176, y + 44)), hx("#2B55C9"), 0); pieza(c, V((x - 62, y - 30), (x + 6, y - 58), (x + 40, y - 58), (x + 40, y - 26)), hx("#2A2550"), 6)
    for i in range(12): pieza(c, caja(x + 150 + 130 * i, y - 52, x + 225 + 130 * i, y - 6, 14), hx("#8FE6FF"), 7)
def termo(c, x, y, s=1.): pieza(c, caja(x - 20 * s, y - 62 * s, x + 20 * s, y + 40 * s, 9 * s), hx("#2FA866"), 6); pieza(c, caja(x - 15 * s, y - 86 * s, x + 15 * s, y - 62 * s, 5 * s), GRIS, 6)
def mate(c, x, y, s=1.): linea(c, V((x + 4 * s, y - 20 * s), (x + 24 * s, y - 62 * s)), 11 * s + 3); linea(c, V((x + 4 * s, y - 20 * s), (x + 24 * s, y - 62 * s)), 5 * s, hx("#DDE3F2")); pieza(c, circ(x, y, 27 * s, 22), hx("#8A4B2C"), 6); pieza(c, circ(x, y - 19 * s, 20 * s, 16, ry=7 * s), hx("#5FCB7E"), 5)
def laurel(c, f): [pieza(c, f(rot(circ(0, 0, .22, 12, ry=.10), a + 1.2) + (.95 * cos(a), -.30 + .85 * sen(a))), VERDE, 5) for a in np.linspace(pi * 1.05, pi * 1.95, 9)]
def puertita(c, x, y, w, h, ab, marco_=hx("#7A4A2E"), hoja=hx("#F0803C"), dentro=hx("#2A1C5A")):
    """Puerta con bisagra a la izquierda; ab: 0 cerrada, 1 abierta de par en par. (x, y): centro de la base."""
    pieza(c, caja(x - w / 2 - 34, y - h - 34, x + w / 2 + 34, y), marco_, 12); pieza(c, caja(x - w / 2, y - h, x + w / 2, y), dentro, 9)
def hoja_(c, x, y, w, h, ab, col=hx("#F0803C")):
    q = w * cos(ab * 2.3); e = 60 * sen(min(1, ab) * 2.3); x0 = x - w / 2; pieza(c, V((x0, y - h), (x0 + q, y - h - e), (x0 + q, y + e), (x0, y)), mez(col, TINTA, .15 * ab), 11); pieza(c, circ(x0 + q * .86, y - h * .45, 17, 16, ry=17), AMA, 7)


# ------------------------------------------------------------ planos
RONDA = [("IT", -400, -330, .34), ("JP", 390, -420, .27), ("UK", -390, 170, .30), ("FR", 385, 190, .29), ("ES", -300, 690, .34), ("DE", 310, 690, .33), ("GR", 0, 740, .30), ("PT", -470, -90, .30), ("UY", 440, -90, .32), ("CH", 150, 330, .42)]
def ronda(c, t, d, apura=1.):
    for i, (k, x, y, s) in enumerate(RONDA):
        h = abs(sen(t * 8.5 + i * 1.9)); em = 26 * apura * max(0, sen(t * 6 + i * 2.4)); a = math.atan2(y + 50, x); pais(c, k, x - em * cos(a), y - em * sen(a) - 34 * h, s, t, giro=.10 * sen(t * 7 + i), sy=1 + .06 * h, sx=1 - .05 * h, boca=.35 + .6 * h, mx=-np.sign(x) * .9, my=-.6 if y > 0 else .5, ab=1.05, patas=0 if k in ("IT", "JP") else 44, corre=1.)
def p_gancho(t):
    d = t; liso("#FF9A3C", "#FFE14D", AMA, t, rayos=.5, ce=(0, -40)); z = 1.02 + .20 * math.exp(-d * 5) + .03 * d; c = Cam(0, 0, z, .02 * sen(t * 3)); te = 5 * sen(t * 31); pais(c, "AR", -10 + te, -60, .30, t, boca=.7 + .2 * sen(t * 17), mx=1.1 * sen(t * 6.5), my=.4, ab=1.2, pup=.42, sx=1 - .03 * abs(sen(t * 8.5)), brazos=((-170, -420 + 40 * sen(t * 15)), (150, -420 - 40 * sen(t * 15))), triste=.6)
    ronda(c, t, d); cerrar(t, sac=.002); letra("¿CUÁNTOS ENTRAN?", 104, 540, 250, pop(d + .1) * (1 + .03 * sen(t * 9)), -.03, **CAL)


def p_puerta(t):
    d = t - T[1]; ab = ss(PUERTA, PUERTA + .22, t) * (1 + .15 * rebote(t - PUERTA - .2, 20, 6)); e = t - (T[1] + 1.22); q = 1 - math.exp(-max(0, e) * 5); c = Cam(60 * ab, 0, 1.0 + .06 * ab + .03 * (rebote(e, 25, 6) if e > 0 else 0), .02 * sen(t * 4)); cuarto(c, t, "#6FB6EA", "#82C4F2", "#C98350", 400); puertita(c, 170, 400, 420, 800, ab)
    if ab > .05:                            # la cola, del otro lado
        for i, (k, x, y, s) in enumerate((("JP", 270, 60, .20), ("DE", 60, 120, .26), ("FR", 230, 260, .26))): x -= 0; h = abs(sen(t * 9 + i * 2)); pais(c, k, min(300, x), y - 26 * h, s, t, boca=h, mx=-.6, my=.3)
        pieza(c, caja(380, -400, 414, 400), hx("#7A4A2E"), 0)
    puertita_l = 170 - 210; hoja_(c, 170, 400, 420, 800, ab)
    tira = t < PUERTA + .1; pais(c, "AR", -335, 0, .22, t, boca=.25 + .3 * (d > 1), mx=1., my=.1 + .3 * sen(t * 6), brazos=(None, (-60 if tira else -150, 30 if tira else -260 + 20 * sen(t * 20))), sx=1 + .03 * sen(t * 9), sy=1 - .03 * sen(t * 9)); mate(c, -455, -60, 1.25)
    if e > 0: h = abs(sen(e * 9)); f = pais(c, "ES", 200 - 140 * q, 210 + 60 * q - 50 * h, .28 + .27 * q, t, giro=.14 * sen(e * 12), boca=1., mx=.1, ab=1.1, patas=70, corre=1., brazos=((-190, -40 - 40 * sen(t * 22)), (330, -40 + 40 * sen(t * 22))))
    cerrar(t, vel=.0, fl=destello(e, .04) if e > 0 else (1, 1, 1, 0)); letra("¡TOC TOC TOC!", 105, 640, 300, pop(d + .1) * sale(t, PUERTA - .02, PUERTA + .1), -.05 + .03 * sen(t * 40), dentro="#FFFFFF", fuera="#5B3FA8"); e > 0 and letra("¡OLÉ!", 210, 540, 290, pop(e), -.06, **CAL)


def mapa(c, t, caras=True, hueco=0., fino=1.):
    """El mapa que se llena: cada franja mide lo que mide ese país."""
    f = lambda P: np.asarray(P, float) * SC + (X, AY); contorno(c, listo("AR")[1], 15 * fino, f); pinta(c, tri(GEO["AR"])[0] if "g" not in _G else _G["g"], mez(hx("#E9F7FF"), AMA, hueco * (.5 + .5 * sen(t * 12))), f); _G.setdefault("g", tri(GEO["AR"])[0])
    for i, k in enumerate(ENTRAN):
        e = t - CAE[k]
        if e <= 0: continue
        a, b = LIM[k]; u = (1 - math.exp(-e * 11)) * (1 + .22 * rebote(e, 21, 5)) if e < 1.5 else 1.; tope = max([1.] + [1 + 0 for _ in ()]); B_ = banda(k, round(a, 4), round(min(.999, a + (b - a) * min(1.25, u)), 4))
        if not B_: continue
        L, C, (x0, y0, x1, y1), (px, py) = B_; [pinta(c, q, col, f) for col, q in L]; contorno(c, C, 5 * fino, f)
        if not caras: continue
        r = min((y1 - y0) * SC * .62, 84); g = marco(*f(V((px, (y0 + y1) / 2 + 20 * (r > 40))))[0], r, .04 * sen(t * 5 + i), 1 + .12 * rebote(e, 20, 5), 1 - .12 * rebote(e, 20, 5)); prox = [CAE[q] for q in ENTRAN[i + 1:] if t < CAE[q] + .5][:1]; susto = bool(prox) and -.25 < t - prox[0] < .45
        dorm = k == "ES" and F[2] - .75 < t and not (T[5] + .1 < t < T[6]); grito = k == "IT" and t < T[8]; rostro(c, g, r, t, 0., boca=1. if susto else .95 * abs(sen(t * 14)) if grito else 0., mx=.5 * sen(t * 1.7 + i * 2), my=-.9, ab=.05 if dorm else 1.15 if susto else .8, enojo=.8 if (k == "ES" and T[5] + .1 < t < T[6]) or (k in ("FR", "DE") and T[5] + .3 < t < T[6]) else 0., pup=.45, w=7 * fino)
        if k == "ES" and dorm: gorro(c, g)
        if k == "FR": boina(c, g); baguette(c, *g(V((1.7, .75)))[0], 150, -1.1, 16)
    return f
_G = {}
def salto(u, p, q, alto): u = max(0., min(1., u)); return p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u - alto * 4 * u * (1 - u)


def p_mapa(t):
    liso("#46C3EE", "#D6F6FF", t=t); ult = max([CAE[k] for k in ENTRAN if CAE[k] <= t], default=-99); e = t - ult; grito = T[5] + .30 < t < CAE["IT"]; d8 = t - T[8]; z = 1. + .02 * rebote(e, 24, 5); c = Cam(0, 0, z, .012 * rebote(e, 18, 4) + .008 * sen(t * 2)); loma(c, 300, 30, .004, 1., hx("#8BDc7A")); piso(c, 400, PASTO); boca_y = AY + SC * GEO["AR"].bounds[1]; BO = (X - 55, boca_y + 40)
    mapa(c, t, hueco=1. if T[8] < t < F[8] + .1 else 0.)
    if t < CAE["ES"]: u = (t - T[2] + .05) / .55; pais(c, "ES", *salto(u, (420, 150), BO, 260), .285 * (1 - .45 * ss(.6, 1, u)), t, giro=-3 * u, boca=1.)
    k = "FR"
    if T[3] - .1 < t < CAE[k]:
        en = ss(T[3] - .1, T[3] + .3, t); u = (t - CAE[k] + .42) / .42; p = salto(u, (400 + 350 * (1 - en), 190), BO, 240); h = abs(sen(t * 11)) * (u <= 0) * 20; f = pais(c, k, p[0], p[1] - h, .26 * (1 - .4 * ss(.6, 1, u)), t, giro=-2.5 * max(0, u), patas=44, corre=float(en < 1), ab=.75, my=-.1, mx=-.6); r = CARA[k][2]; boina(c, lambda P: f(np.asarray(P) * r + CARA[k][:2])); u <= 0 and baguette(c, p[0] - 140, p[1] + 10 - h, 270, -1.1 + .1 * sen(t * 9), 24)
    k = "DE"
    if T[4] - .15 < t < CAE[k] + .5:
        q = pop(t - T[4] + .15) * sale(t, CAE[k] + .3, CAE[k] + .5); s_ = max(0, CAE[k] - t); hx_, hy = 330, -330; on = t > CAE[k] - .42
        if q > .01:
            g = marco(hx_, hy, 135 * q, .10 * sen(t * 60) * on); pieza(c, g(circ(0, 0, 1.12, 40)), hx("#F0384F"), 10); pieza(c, g(circ(0, 0, .90, 40)), BLA, 7); [linea(c, g(V((.72 * sen(a), -.72 * cos(a)), (.84 * sen(a), -.84 * cos(a)))), 7) for a in np.arange(12) * pi / 6]; a = -2 * pi * max(0, s_ - .42) * .9; linea(c, g(V((0, 0), (.72 * sen(a), -.72 * cos(a)))), 9); linea(c, g(V((0, 0), (.45 * sen(.52), -.45 * cos(.52)))), 11); [pieza(c, g(circ(s * .75, -1.12, .33, 18)), AMA, 8) for s in (-1, 1)]
    if T[4] - .1 < t < CAE[k]: en = ss(T[4] - .1, T[4] + .12, t); u = (t - CAE[k] + .40) / .40; p = salto(u, (400 + 350 * (1 - en), 200), BO, 260); f = pais(c, k, *p, .30 * (1 - .45 * ss(.6, 1, u)), t, giro=3 * max(0, u), patas=44, my=-.9 if u <= 0 else 0, mx=-.2, ab=.9, sonrisa=False); lentes(c, lambda P: f(np.asarray(P) * CARA[k][2] + CARA[k][:2]))
    k = "IT"
    if T[5] - .1 < t < CAE[k]: en = ss(T[5] - .1, T[5] + .2, t); u = (t - CAE[k] + .36) / .36; p = salto(u, (400 + 350 * (1 - en), 60), BO, 240); g_ = 1 + .12 * sen(t * 40) * grito; pais(c, k, p[0], p[1] - 30 * abs(sen(t * 13)) * (u <= 0), .33 * g_ * (1 - .45 * ss(.6, 1, u)), t, giro=.12 * sen(t * 23) - 2.5 * max(0, u), boca=1.15 if grito else .7, ab=.7 if grito else 1, enojo=.5, mx=-.5, brazos=((p[0] - 170, p[1] - 120 + 50 * sen(t * 26)), (p[0] + 90, p[1] - 160 - 50 * sen(t * 26))) if u <= 0 else None)
    k = "UK"
    if T[6] - .1 < t < CAE[k]:
        en = ss(T[6] - .1, T[6] + .35, t); fin = ss(CAE[k] - .42, CAE[k], t); x = (330 + 330 * (1 - en) + 26 * sen(t * 4)) * (1 - fin) + BO[0] * fin; y = -150 * (1 - fin) + BO[1] * fin - 190 * 4 * fin * (1 - fin) * .5; s_ = 1 - .45 * fin; pais(c, k, x, y, .24 * s_, t, giro=.12 * sen(t * 4), ab=.6, my=.2); paraguas(c, x + 62 * s_, y - 205 * s_, 165 * s_, .10 * sen(t * 4)); q = 1 - fin
        for i in range(8): v = (t * 2.6 + i * .37) % 1; q > .5 and linea(c, V((x - 60 + 34 * i, y - 420 + 90 * v), (x - 66 + 34 * i, y - 394 + 90 * v)), 6, hx("#3FA9F0"))
        nubecita(c, x + 60, y - 440, 88 * q, hx("#9AA6C4"))
    k = "JP"
    if T[7] - .05 < t < CAE[k] + .75:
        v = t - CAE[k] + .40; tx = 150 - v * 1750; tren(c, tx, 270, 1700); u = v / .40; p = (tx + 230, 30) if u < 0 else salto(u, (380, 30), BO, 170); v < .40 and pais(c, k, *p, .27 * (1 - .4 * ss(.6, 1, u)), t, giro=-.22 - 3 * max(0, u), boca=.9, mx=-1., ab=1.15); velocidad(t, 8, .7)
    if T[9] - .1 < t < CAE["UY"]:
        for i, (k, x) in enumerate((("PT", 330), ("GR", 400), ("UY", 380))):
            t0 = CAE[k]; en = ss(T[9] - .1 + .12 * i, T[9] + .25 + .12 * i, t)
            if t >= t0: continue
            u = (t - t0 + .36) / .36; p = salto(u, (x + 330 * (1 - en), (-330, -40, 250)[i]), BO, 200); f = pais(c, k, p[0], p[1] - 26 * abs(sen(t * 12 + i)) * (u <= 0), (.33, .30, .42)[i] * (1 - .4 * ss(.6, 1, u)), t, giro=(-2.5) * max(0, u), boca=.5, mx=-.6, patas=36, corre=float(en < 1)); g = lambda P, f=f, k=k: f(np.asarray(P) * CARA[k][2] + CARA[k][:2])
            if k == "GR": laurel(c, g)
            if k == "UY" and u <= 0: termo(c, p[0] + 128, p[1] + 30, 1.5); mate(c, p[0] - 135, p[1] + 60, 1.5)
    for k in ENTRAN: v = t - CAE[k]; 0 < v < .5 and polvo(c, X - 50, boca_y + 40, v, 110, 9, BLA)
    if t > T[8] - .05: flechita(c, (X + 130 + 26 * abs(sen(t * 9)), boca_y + 55), pop(t - T[8]) * sale(t, F[8], F[8] + .15), pi / 2, 1.4)
    cerrar(t, sac=.004 * grito + .005 * exp(e, 9), fl=destello(e, .03))
    m, n = LIM[[k for k in ENTRAN if CAE[k] <= t][-1]] if e < 90 else (0, 0); v = m + (n - m) * min(1, e / .35); v and t < T[10] and letra(f"{100 * v:.0f} % LLENO", 84, 540, 262, 1 + .25 * rebote(e, 20, 6), -.02, **LETRA)
    if F[2] - .8 < t < T[5]:
        for i in range(3): u = ((t - F[2] + .8) * .7 + i / 3) % 1; letra("Z", int(66 + 50 * (i % 2)), 640 + 110 * u + 20 * sen(t * 4 + i), 1130 - 230 * u, min(1, 4 * u) * (1 - u ** 4), .3 * sen(t * 3 + i), dentro="#FFFFFF", fuera="#7D5BE0")
    0 < t - CAE["DE"] + .42 < .8 and letra("¡RIIING!", 105, 845, 420, pop(t - CAE["DE"] + .42), .10 + .05 * sen(t * 50), **CAL)
    if grito: letra("¡MAMMA", 98, 806, 480, pop(t - T[5] - .3) * (1 + .06 * sen(t * 45)), .08, **CAL); letra("MIAAA!", 112, 806, 600, pop(t - T[5] - .5) * (1 + .06 * sen(t * 41)), .08, **CAL)
    0 < t - T[7] < 1.2 and letra("¡FIUUUM!", 130, 700, 560, pop(t - T[7] - .2) * sale(t, T[7] + 1.05, T[7] + 1.2), -.08, dentro="#FFFFFF", fuera="#F0384F")
    if t > T[10] - .02:                     # los cuenta
        f = lambda P: np.asarray(P, float) * SC + (X, AY)
        for i, k in enumerate(ENTRAN):
            a, b = LIM[k]; B_ = banda(k, round(a, 4), round(min(.999, b), 4)); y = (B_[2][1] + B_[2][3]) / 2; q = c([(X + (260 if i % 2 else -290), f(V((0, y)))[0][1])])[0]; letra(str(i + 1), 100, *q, pop(t - T[10] - .085 * i), 0, **(CAL if i == 8 else LETRA))
        letra("¡NUEVE!", 130, 540, 262, pop(t - T[10] - .7), -.03, **CAL)


def p_suiza(t):
    d = t - T[11]; e = t - CHOCA; z = 1 + 1.95 * ss(T[11] - .05, T[11] + .55, t) + .05 * (rebote(e, 26, 5) if e > 0 else 0); by = AY + SC * GEO["AR"].bounds[1]; k = ss(T[11] - .05, T[11] + .55, t); c = Cam(34 * k, (by + 6) * k, z, .015 * sen(t * 3)); liso("#46C3EE", "#D6F6FF", t=t, rayos=1.2 if e > 0 else None); fin = t > CHOCA
    mapa(c, t, hueco=1. if t < F[11] + .2 else .4, fino=1 - .5 * k)
    s = .33; x0, y_ = 128, by - 62; mide = T[12] + .75 < t < SALTA; u = (t - SALTA) / (CHOCA - SALTA); HU = (X - 14, by - 14)
    if t < SALTA: en = ss(T[11] + .35, T[11] + .8, t); x, y = x0 + 220 * (1 - en), y_ - 12 * abs(sen(t * 16)) * (en < 1); gi = -.10 * (t < T[12] + .7); sx = 1.
    elif t < CHOCA: x, y = salto(u, (x0, y_), HU, 150); gi = -6.28 * u; sx = 1.
    else: v = e; x = HU[0] + 10 * sen(t * 60) * exp(v, 4) + 172 * ss(.7, 1.1, v); y = HU[1] - 25 - 60 * abs(rebote(v, 9, 3)) - 22 * ss(.7, 1.1, v); gi = .15 * rebote(v, 14, 2.5); sx = 1 + .35 * rebote(v, 18, 5)
    pieza(c, caja(x0 - 65, by - 9, x0 + 400, by + 14), MADERA, 5)
    br = None
    if mide: L = 190 * ss(T[12] + .75, T[12] + 1.05, t); linea(c, V((x - 40, y + 28), (x - 40 - L, y + 28)), 11); linea(c, V((x - 40, y + 28), (x - 40 - L, y + 28)), 7, AMA); [linea(c, V((x - 48 - 14 * i, y + 22), (x - 48 - 14 * i, y + 29)), 2) for i in range(int(L / 14))]; br = ((x - 40, y + 28), None)
    f = pais(c, "CH", x, y, s, t, giro=gi, sx=sx, sy=2 - sx if sx < 1.5 else .6, mx=-1. if t < SALTA else 0, my=.5 if t < SALTA else 0, ab=.65 if t < SALTA else 1.2, boca=0 if t < SALTA else .9, patas=14 if t < SALTA else 0, brazos=br, pup=.42, sonrisa=False, triste=.8 if fin else 0., w=3.2); g = lambda P: f(np.asarray(P) * CARA["CH"][2] + CARA["CH"][:2]); lentes(c, g, 1.8)
    if fin: [gota(c, x + s_ * (34 + 60 * ((t * 1.8 + i * .5) % 1)), y - 10 + 50 * ((t * 1.8 + i * .5) % 1) ** 2, 6, w=3) for i in range(2) for s_ in (-1, 1)]
    q = pop(t - T[12] - 1.45) * sale(t, SALTA - .05, SALTA)
    if q > .01: g = marco(x - 4, y - 88, 34 * q, .08); pieza(c, g(caja(-1, -1.3, 1, 1.3, .2)), hx("#3A3048"), 4); pieza(c, g(caja(-.8, -1.1, .8, -.45)), PEDO2, 2); [pieza(c, g(circ(-.55 + .55 * i, -.1 + .45 * j, .19, 10)), AMA if (i + j + int(t * 14)) % 4 == 0 else BLA, 2) for i in range(3) for j in range(3)]
    cerrar(t, sac=.012 * exp(e, 6), fl=destello(e, .05))
    if t < T[12] + .6: letra("QUEDA 1 HUEQUITO", 100, 540, 285, pop(d - .15), -.02, **LETRA)
    elif t < SALTA: letra("HUECO: 38.319 km²", 84, 540, 215, pop(t - T[12] - .8), 0, **LETRA); letra("SUIZA: 41.284 km²", 84, 540, 322, pop(t - T[12] - 1.5), 0, dentro="#FFFFFF", fuera="#F0384F")
    elif fin: letra("¡BOING!", 190, 540, 280, pop(e) * sale(t, F[13] - .85, F[13] - .75), -.06, **CAL); letra("¡POR 2.965 km²!", 112, 540, 280, pop(t - F[13] + .8), -.03, dentro="#FFFFFF", fuera="#F0384F")


def p_cocina(t):
    d = t - T[14]; c = Cam(0, 0, 1.03, .015 * sen(t * 3)); cuarto(c, t, "#8FD9C0", "#A2E5CF", "#7A6BD0", 250); pieza(c, caja(-2000, 250, 2000, 330), hx("#F3E3C8"), 11); pieza(c, caja(-470, 175, 470, 262, 26), MADERA, 11)
    n = 5; cort = [T[14] + .35 + .27 * i for i in range(n)]; hechos = sum(t > q for q in cort); s = .56; g = GEO["FR"]; x0, y0, x1, y1 = g.bounds
    if "fr" not in _G:
        _G["fr"] = [];
        for i in range(n + 1):
            for j in range(5): z = g.intersection(box(x0 + (x1 - x0) * i / (n + 1), y0 + (y1 - y0) * j / 5, x0 + (x1 - x0) * (i + 1) / (n + 1), y0 + (y1 - y0) * (j + 1) / 5)); z.area > 300 and _G["fr"].append((i, j, [(col, tri(w_)[0]) for col, w_ in bandera_de("FR", g, z)], tri(z)[1], z.centroid.coords[0]))
    PIC = F[14] - 1.75; pk = max(0., t - PIC); jun = ss(F[14] - .75, F[14] - .45, t) * (1 + .3 * rebote(t - F[14] + .45, 22, 5)); cx, cy = -20, -125
    for i, j, L, C, ce in _G["fr"]:
        corr = 26 * (sum(1 for q in range(hechos) if q < i) - hechos / 2 * 1.) if hechos else 0; v = 1 - math.exp(-pk * 6); ce = np.array(ce); des = V((corr + (i - 2.5) * 34 * v, (j - 2) * 34 * v - 200 * v * max(0, 1 - pk * 1.5) * ((i * 7 + j * 3) % 5) / 5 * (pk > 0)))[0]; des = des * (1 - jun) - ce * s * .16 * jun; a = .25 * v * sen(i * 3 + j * 5) * (1 - jun); f = lambda P, ce=ce, des=des, a=a: rot((np.asarray(P, float) - ce) * s, a) + ce * s + des + (cx, cy)
        contorno(c, C, 11 if not pk else 8, f); [pinta(c, q, col, f) for col, q in L]
    if pk <= 0: r = CARA["FR"][2]; rostro(c, lambda P: np.asarray(P, float) * r * s + (cx + CARA["FR"][0] * s + 26 * 0, cy + CARA["FR"][1] * s), r * s, t, boca=.9, mx=.9 * sen(t * 9), my=-.4, ab=1.25, pup=.35, triste=.8, w=8)
    else: r = CARA["FR"][2]; [ojazo(c, V((cx + s * (CARA["FR"][0] + q * .42 * r) + q * 40 * (1 - jun), cy + s * (CARA["FR"][1] - .18 * r) - 20))[0], r * s * .36, sen(t * 16 + q), cos(t * 13 + q), 1., .4, 8) for q in (-1, 1)]
    prox = [q for q in cort if t < q + .10][:1]
    if prox or t < cort[-1] + .3: q = prox[0] if prox else cort[-1] + 9; i = cort.index(q) if prox else n - 1; x = cx + s * (x0 + (x1 - x0) * (i + 1) / (n + 1)); u = max(0, min(1, (t - q + .16) / .13)) if prox else 0; y = -560 + 420 * u ** 2; y += 60; pieza(c, caja(x + 150, y + 60, x + 420, y + 118, 24), hx("#7A4A2E"), 10); pieza(c, V((x - 150, y + 20), (x + 175, y + 20), (x + 175, y + 215), (x - 150, y + 240)), hx("#DDE3F2"), 11); pieza(c, circ(x - 105, y + 62, 17, 16), hx("#8894B8"), 7); linea(c, V((x - 140, y + 214), (x + 165, y + 192)), 6, BLA)
    e = min([t - q for q in cort if t > q], default=9); cerrar(t, sac=.007 * exp(e, 14)); letra("¡CHAC!", 150, 800 if hechos % 2 else 290, 420, pop(e) * sale(e, .16, .26), .1 * (-1) ** hechos, **CAL) if pk <= 0 else letra("POR SUPERFICIE", 118, 540, 290, pop(pk - .3), -.03, **LETRA)
def bandera_de(k, g, z): return [(col, q.intersection(z)) for col, q in bandera(k, g)]


def p_brasil(t):
    d = t - T[15]; e = t - REVIENTA; on = e > 0; tem = ss(T[15] + .5, REVIENTA, t); paso = max([exp(t - T[15] - .55 - .5 * i, 7) for i in range(5)]) * (not on); q = 1 - math.exp(-max(0, e) * 7); c = Cam(0, 0, 1 + .05 * d - .05 * q, .02 * sen(t * 4)); cuarto(c, t, "#8E7BE0", "#9B8AE8", "#C98350", 400)
    if not on: puertita(c, 170, 400, 420, 800, 0); hoja_(c, 170 + 6 * sen(t * 90) * tem, 400, 420, 800, 0); pieza(c, circ(455, -40, 42, 26), BLA, 9); pieza(c, circ(455, -40, 18, 18), ROJO, 6); flechita(c, (455, -100 - 18 * abs(sen(t * 8))), pop(d - .9) * sale(t, REVIENTA - .3, REVIENTA), 0, .9)
    else:
        pieza(c, estrella((170, 0), 900 * min(1, e * 9), 13, 4, 0, .72), hx("#1E1250"), 16); pais(c, "BR", 330 - 60 * q, 60, .10 + .20 * q, t, giro=.05 * sen(t * 11), boca=1., mx=-.6, my=.4, ab=1., enojo=.7, w=14)
        for i in range(16): a = i * 2.4; v = 500 + 90 * (i % 5); x, y = 170 + cos(a) * v * e * 2, -50 + sen(a) * v * e * 1.6 + 1500 * e * e; pieza(c, rot(caja(-60, -26, 60, 26), a + 9 * e) + (x, y), (hx("#F0803C"), hx("#7A4A2E"), hx("#8E7BE0"))[i % 3], 9)
    v = 30 * abs(sen(t * 30)) * tem; pais(c, "AR", -335 - 60 * q, 0 - 60 * paso - 40 * q, .22, t, giro=-.16 * q, boca=.1 + .9 * max(q, tem * .4), mx=1., my=0, ab=1 + .2 * tem, pup=.5 - .2 * q, triste=tem, brazos=(None, (-190, -330 + v)) if on else None); not on and mate(c, -455, -60 - 60 * paso, 1.25)
    cerrar(t, sac=.008 * paso + .02 * exp(e, 4), fl=destello(e, .06)); not on and [letra("PUM", 100 + 30 * i, 760 - 90 * (i % 2), 330 + 30 * (i % 2), pop(t - T[15] - .55 - .5 * i) * sale(t, T[15] + .85 + .5 * i, T[15] + 1.0 + .5 * i), .1 * (-1) ** i, dentro="#FFFFFF", fuera="#5B3FA8") for i in range(5) if T[15] + .55 + .5 * i < REVIENTA]; on and letra("¡CRASH!", 200, 540, 300, pop(e), -.06, **CAL)


def p_traga(t):
    d = t - T[16]; s, x, y = .225, -20, -20; ult = max([m for m in MUERDE if m <= t], default=-9); e = t - ult; n = sum(m <= t for m in MUERDE); c = Cam(0, 0, 1 + .10 * math.exp(-max(0, d) * 6) + .025 * rebote(e, 24, 5), .02 * sen(t * 3)); liso("#5B3FA8", "#FF5F8A", AMA, t, rayos=.8); sq = .06 * rebote(e, 20, 5); f = lambda P: np.asarray(P, float) * s * (1 + sq, 1 - sq) + (x, y); contorno(c, listo("BR")[1], 17, f); [pinta(c, q, col, f) for col, q in listo("BR")[0]]
    if "br" not in _G:
        g = GEO["BR"]; y0, y1 = g.bounds[1::2]; ys = np.linspace(y0, y1, 300); ar = np.array([g.intersection(box(-9e3, q, 9e3, y1 + 1)).area for q in ys]) / g.area; _G["br"] = lambda u: float(np.interp(-u, -ar, ys))
    NI = _G["br"]; K = SUP["AR"] / SUP["BR"]
    for i in range(n):
        v = t - MUERDE[i]; u = min(1., 1 - math.exp(-v * 12)); g = GEO["BR"].intersection(box(-9e3, NI(K * (i + u)), 9e3, NI(K * i))); g = g if g.area > 99 else None
        if g is None: continue
        [pinta(c, tri(z)[0], col, f) for col, z in bandera("AR", g)]; contorno(c, tri(g)[1], 7, f)
        if u > .5: b = g.bounds; p = max(partes(g), key=lambda p: p.area).centroid.coords[0]; r = min(95, (b[3] - b[1]) * s * .42); i < 2 and rostro(c, marco(*f(V((p[0], p[1])))[0], r, .05 * sen(t * 9 + i)), r, t, boca=.6 * abs(sen(t * 11 + i)), my=-.8, ab=1.1, triste=.8, pup=.4)
    pr = [m for m in MUERDE if m > t]; ab = 0
    r = 900 * s; g = lambda P: f(np.asarray(P, float) * 900 + (300, -480)); ab = max([math.exp(-((t - m + .06) / .13) ** 2) for m in MUERDE]); rostro(c, g, r, t, boca=.15 + 1.05 * ab, my=-.9 * ab, mx=0, ab=1.1 - .3 * (e < .25), enojo=.5, w=13)
    for i, m in enumerate(MUERDE):
        u = (t - m + .42) / .42
        if 0 < u < 1: p = salto(u, ((-480, 500, -480)[i], -760), f(V((300, -40)))[0], 60); pais(c, "AR", *p, s * (1 - .75 * ss(.45, 1, u)), t, giro=(3, -3, 3)[i] * u, boca=1., ab=1.2, triste=.8, pup=.35)
        elif u <= 0: a = pop(d + .1); pais(c, "AR", (-440, 460, -440)[i] if i < 2 else 0, (-770 if i < 2 else -900) + 15 * sen(t * 9 + i), s * a * .8, t, giro=.1 * sen(t * 13 + i), boca=.5, my=.9, triste=.8, ab=1.1) if i < 2 else None
    cerrar(t, sac=.007 * exp(e, 9), fl=destello(e, .03)); n and letra(f"×{n}", 270, 830 if n % 2 else 260, 1230 - 0, pop(e), -.08, **CAL)


def p_final(t):
    d = t - T[17]; u = ss(FIN - .28, FIN, t); liso("#FF9A3C", "#FFE14D", AMA, t, rayos=.5, ce=(0, -40)); c = Cam(0, 0, 1.0 + .22 * u, .02 * sen(t * 3)); ha = 1 - u; pais(c, "AR", -10, -60, .30, t, boca=.35 + .5 * abs(sen(t * 11)), mx=0, my=.2, ab=1.1, brazos=((-190, -260), (120, -160 + 20 * sen(t * 12)))); ronda(c, t, d, .3)
    g = marco(120, -200, 62 * ha + 1, .5); linea(c, g(V((0, 0), (0, 2.2))), 20); linea(c, g(V((0, 0), (0, 2.2))), 11, hx("#3A3048")); pieza(c, g(circ(0, -.2, .75, 24)), GRIS, 9)
    cerrar(t, fl=destello(d, .04)); letra("¿Y EN TU PAÍS?", 125, 540, 250, pop(d) * sale(t, FIN - .16, FIN - .03), -.03, **CAL)


# ------------------------------------------------------------ sonido
def efectos(p, r, R):
    pon, S = R.pon, R.S
    for i in range(9): pon(p, R.vocecita(r.uniform(380, 720), .22, r), .1 + .27 * i, .13, r.uniform(-.8, .8))
    for i in range(3): pon(p, R.bum(.2, 190, 90), T[1] + .02 + .1 * i, .9)
    pon(p, R.desliza(180, 420, .3), PUERTA, .25); R.tada(p, T[1] + 1.22, (72, 76, 79, 84), .18); pon(p, R.boing(230), T[1] + 1.25, .3)
    for k in ENTRAN: pon(p, R.desliza(300, 900, .3), CAE[k] - .34, .18); pon(p, R.splat(260), CAE[k], .55); pon(p, R.bum(.4, 130, 50), CAE[k], .7); pon(p, R.plop(520), CAE[k] + .1, .25)
    for i in range(2): pon(p, R.desliza(140, 90, .5) * .8 + R.snif(.5) * .5, F[2] - .5 + .8 * i, .22)
    for i in range(3): pon(p, R.tic(i % 2 == 0), T[4] + .05 + .2 * i, .6)
    for i in range(12): pon(p, R.campana(1900 if i % 2 else 2300, .2), CAE["DE"] - .42 + .05 * i, .05)
    for i in range(6): pon(p, R.vocecita(520 + 60 * (i % 3), .20, r, 1.3), T[5] + .35 + .2 * i, .24, .3)
    pon(p, S.fil(S.ruido(1.5), 3000, "high") * .5, T[6], .10); pon(p, S.trueno(.8, .4, 4), T[6] + .1, .22)
    pon(p, R.soplo(1.2, 300, 5200, .75), T[7] - .05, 1.0); [pon(p, R.campana(880, .25), T[7] + .02 + .14 * i, .16) for i in range(2)]
    R.tada(p, T[8] + .05, (72, 79, 84), .16); [pon(p, R.plop(420 + 60 * i, .1), T[10] + .085 * i, .4) for i in range(9)]; R.tada(p, T[10] + .7, (76, 79, 84), .16)
    pon(p, R.desliza(900, 300, .5), T[11] - .05, .16); R.pasos(p, T[11] + .35, 4, .11, .4); pon(p, R.soplo(.35, 900, 5000), T[12] + .75, .5); [pon(p, R.tic(i % 3 == 0), T[12] + 1.5 + .09 * i, .45) for i in range(10)]
    pon(p, R.desliza(300, 1100, .4), SALTA, .22); pon(p, R.boing(150, .9), CHOCA, 1.0); pon(p, R.bum(.5, 140, 50), CHOCA, .9); [pon(p, R.campana(R.nota(m), .5), F[13] - .3 + .16 * i, .12) for i, m in enumerate((67, 66, 65))]
    for i in range(5): pon(p, R.crac(), T[14] + .35 + .27 * i, .8); pon(p, R.bum(.2, 220, 90), T[14] + .35 + .27 * i, .7)
    pon(p, R.splat(420), F[14] - 1.75, .5); pon(p, R.splat(300), F[14] - .5, .6); R.glu(p, F[14] - 1.7, 8, r, .2)
    for i in range(5): t = T[15] + .55 + .5 * i; t < REVIENTA and pon(p, R.bum(.7, 90 + 10 * i, 32), t, .8 + .1 * i)
    R.golpe(p, REVIENTA, 1.2); pon(p, R.crac(), REVIENTA, 1.); pon(p, R.crac(), REVIENTA + .08, .8)
    for i, m in enumerate(MUERDE): pon(p, R.desliza(900, 300, .36), m - .38, .2); pon(p, R.crac(), m, .6); pon(p, R.bum(.4, 160, 60), m, .9); pon(p, R.desliza(260, 120, .16), m + .1, .4)
    pon(p, R.boing(260), T[17], .3); [pon(p, R.vocecita(r.uniform(380, 700), .2, r), T[17] + .3 + .25 * i, .1, r.uniform(-.7, .7)) for i in range(5)]


if __name__ == "__main__": motor.correr(__file__, "paises", FIN, VEL, VOZ, planos, efectos, calla=((REVIENTA - .45, REVIENTA + .3), (SALTA, CHOCA + .3)))
