"""Piezas de los videos 13 (dedos), 14 (estornudo) y 15 (arena), arriba de piezas.py."""
from piezas import *
import personajes as PJ
_hx = hx
def hx(s): return _hx(s) if isinstance(s, str) else tuple(s)          # acepta también un color ya mezclado
TX = dict(cal=CAL, blanco=LETRA, turq=dict(dentro="#FFFFFF", fuera="#1FA9A2"), rojo=dict(dentro="#FFFFFF", fuera="#FF3B4E"), verde=dict(dentro="#FFFFFF", fuera="#2FA45A"), viol=dict(dentro="#FFFFFF", fuera="#7A3FD0"))
_cola = []


def cartelon(s, px, y, d, x=540, giro=-.04, col="cal", c=None, tiembla=0., t=0., fin=None):
    """Letrero de historieta que se dibuja al cerrar el plano. d: segundos desde que aparece. c: cámara, si x e y son del dibujo. fin: segundos hasta que se va."""
    if d <= 0: return
    l = E.FT(px).getlength(s) + 60 * px / 235; px = int(px * min(1, 1000 / l)) if c is None else px; e = pop(d) * (1 + tiembla * sen(t * 40))
    if fin is not None: e *= sale(d, fin - .10, fin)
    if c is not None: x, y = c([(x, y)])[0]; px = int(px * c.z); m = min(500, l * c.z / 2 + 24); x = min(1056 - m, max(24 + m, x))
    _cola.append(lambda: letra(s, max(10, px), x, y, e, giro, **TX[col]))
def cierra(t, **k):
    cerrar(t, **k); [f() for f in _cola]; _cola.clear()


def cabeza(c, x, y, r, tipo, t, piel=None, pelo=None, ropa=None, **k):
    """persona() con otros colores; por ejemplo, el mismo señor con canas."""
    v = PJ.TIPO[tipo]; PJ.TIPO[tipo] = tuple(b if a is None else (hx(a) if isinstance(a, str) else a) for a, b in zip((piel, pelo, ropa), v)); persona(c, x, y, r, tipo, t, **k); PJ.TIPO[tipo] = v
def muneco(c, x, y, r, tipo, t, manos=((-1.5, 2.3), (1.5, 2.3)), pies=((-.42, 3.9), (.42, 3.9)), giro=0., sx=1., sy=1., largo=1., pantalon="#2B3F7E", zapas="#FF4F5E", codo=.35, sombr=False, ropa=None, piernas=True, **k):
    """Personaje de cuerpo entero. (x, y): centro de la cabeza; manos y pies, en cabezas (r = 1). largo: estira el torso. zapas: None = en medias."""
    f = marco(x, y, r, giro, sx, sy); w = max(4, r * .06); pi_, _, ro = PJ.TIPO[tipo]; ro = ro if ropa is None else hx(ropa); yc = .95 + 1.35 * largo
    if piernas:
        for s, p in zip((-1, 1), pies):
            m = V((s * .34, yc))[0]; p = np.asarray(p, float); tubo(c, f(np.stack([m, (m + p) / 2 + (s * .10, 0), p])), r * .46, hx(pantalon), w)
            q = p + (s * .14, .12); pieza(c, f(circ(*q, .36, 24, ry=.24)), hx(zapas) if zapas else BLA, w)
            zapas and linea(c, f(V(q + (-.34, .14), q + (.34, .14))), w * 1.5, BLA)
    pieza(c, f(curva(V((-.35, .75), (-.80, 1.05), (-.78, yc), (-.62, yc + .30), (.62, yc + .30), (.78, yc), (.80, 1.05), (.35, .75), (-.35, .75)), 8)), ro, w, centro=uno(f, 0, 1 + .7 * largo))
    pieza(c, f(caja(-.72, yc - .02, .72, yc + .30, .1)), hx(pantalon), w * .8)
    cabeza(c, x, y, r, tipo, t, giro=giro, sx=sx, sy=sy, cuerpo=False, **k)
    if sombr: sombrero(c, *uno(f, 0, -.62), r * 1.02, giro)
    for s, p in zip((-1, 1), manos):
        a = V((s * .72, 1.25))[0]; p = np.asarray(p, float); m = (a + p) / 2 + (s * codo, codo * .4); brazo(c, f(np.stack([a, m, p])), r * .36, pi_, ro)


def mano(c, x, y, r, t, lado=-1, dobla=(0, 0, 0, 0), est=(1, 1, 1, 1), pulgar=0., giro=0., piel="#FFC59A", sx=1., sy=1., manga="#46507A", arrugas=0., cara=True, corona=False, brazo_l=6, **k):
    """Mano abierta, vista de palma, con cara. lado -1: izquierda (pulgar a la izquierda); 1: derecha. dobla: cuánto se dobla cada dedo (0 a 1); est: largo. Devuelve las puntas."""
    P_ = hx(piel); som = mez(P_, hx("#B0446A"), .30); f = lambda P: rot(np.asarray(P, float) * (r * sx * lado, r * sy), giro) + (x, y); w = max(5, r * .055); an = r * .43; puntas = []
    pieza(c, f(caja(-.62, .95, .62, brazo_l)), hx(manga), w, centro=uno(f, 0, .5 + brazo_l / 2)); pieza(c, f(caja(-.56, .55, .56, 1.45, .1)), P_, w); pieza(c, f(caja(-.74, 1.30, .74, 1.72, .12)), BLA, w)
    for i, (bx, l) in enumerate(zip((.70, .245, -.22, -.68), (1.28, 1.52, 1.44, 1.12))):
        b, q = dobla[i], l * est[i]; ab = (.30, .08, -.10, -.34)[i]; m = V((bx + ab * .55 * q - .10 * b, -.62 - .52 * q * (1 - .15 * b)))[0]; p = m + V((ab * .45 * q + (.30 * b if i < 2 else -.30 * b), -.52 * q * (1 - 1.15 * b)))[0]; L = f(np.stack([V((bx, -.45))[0], m, p])); tubo(c, L, an, P_, w); puntas.append(L[-1])
        for u in (.42, .47): j = V((bx, -.45))[0] * (1 - u) * 1. + p * u; linea(c, f(V(j + (-.13, 0), j + (.13, 0))), w * .55, som)
        if arrugas: [linea(c, f(V(m + (-.12, .1 * q_), m + (.12, .1 * q_ + .03))), w * .5, som) for q_ in (-1.2, 1.2)]
    a = pulgar; L = f(V((.62, .45), (1.18, .10 - .25 * a), (1.42 - .15 * a, -.42 - .5 * a))); tubo(c, L, an * 1.08, P_, w); puntas.append(L[-1])
    pieza(c, f(caja(-.95, -.78, .95, .98, .42)), P_, w); linea(c, f(V((.62, .30), (.72, .05), (.70, -.12))), an * .9, P_)
    linea(c, f(curva(V((.62, -.25), (.42, .20), (.52, .72)))), w * .6, som)
    if cara:
        g = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y); kb = dict(boca=.1, triste=0.); kb.update({q: k.pop(q) for q in ("boca", "triste") if q in k}); par_ojos(c, g, r, w, y=-.12, tam=.25, sep=.33, giro=giro, triste=kb["triste"], **k); boca_(c, g, w, .42, kb["boca"], .24, kb["triste"])
        for s in (-1, 1): pieza(c, g(circ(s * .66, .28, .15, 16, ry=.09)), mez(P_, hx("#FF5F7A"), .55), 0)
    if corona: f2 = marco(*(np.mean(puntas[:4], 0) - rot(V((0, r * .02)), giro)[0]), r, giro); pieza(c, f2(V((-.75, .30), (-.95, -.55), (-.45, -.10), (0, -.75), (.45, -.10), (.95, -.55), (.75, .30))), ORO, w, centro=uno(f2, 0, .1)); [pieza(c, f2(circ(q, -.0 if q else -.02, .10, 14)), ROJO if q else TUR, w * .6) for q in (-.4, 0, .4)]
    return puntas
def hueso(c, x, y, L, r, giro=0., cara=True, col="#FFF6E3", w=9, **k):
    """Hueso vertical; (x, y): centro."""
    f = marco(x, y, 1., giro); C = hx(col); h = L / 2; B_ = [(s * r * .62, u * h) for u in (-1, 1) for s in (-1, 1)]
    for p in B_: pieza(c, f(circ(*p, r * .72 + w * .5, 24)), TINTA, 0)
    pieza(c, f(caja(-r * .60, -h, r * .60, h)), C, w)
    for p in B_: pieza(c, f(circ(*p, r * .72 - w * .5, 24)), C, 0)
    pieza(c, f(caja(-r * .60 + w * .5, -h, r * .60 - w * .5, h)), C, 0); pieza(c, f(caja(-r * .42, -h * .75, -r * .26, h * .6, r * .07)), BLA, 0)
    if cara: b, tr = k.pop("boca", .1), k.pop("triste", 0.); g = marco(x, y, r * 1.5, giro); par_ojos(c, g, r * 1.5, w * .8, y=-.12, tam=.24, sep=.26, triste=tr, giro=giro, **k); boca_(c, g, w * .8, .36, b, .20, tr)
def burbu(c, x, y, r, t, cara=True, lentes=False, col="#D8F6FF", al=1., sx=1., sy=1., **k):
    """Burbuja con cara."""
    f = marco(x, y, r, 0, sx, sy); w = max(5, r * .06); pieza(c, f(circ(0, 0, 1, 50)), hx(col), w); linea(c, f(circ(0, 0, .80, 14, 3.5, 4.5)), w * 1.6, BLA); pieza(c, f(circ(.52, .56, .09, 12)), BLA, 0)
    if cara: b, tr = k.pop("boca", .2), k.pop("triste", 0.); par_ojos(c, f, r, w * .8, y=-.12, tam=.22, sep=.30, triste=tr, cejas=not lentes, **k); boca_(c, f, w * .8, .34, b, .22, tr)
    if lentes: anteojos(c, f, -.14, w)
def anteojos(c, f, y, w):
    linea(c, f(V((-.85, y - .10), (.85, y - .10))), w * 1.4)
    for s in (-1, 1): pieza(c, f(caja(s * .34 - .27, y - .16, s * .34 + .27, y + .20, .12)), TINTA, w * .7); linea(c, f(V((s * .34 - .14, y + .08), (s * .34 - .02, y - .08))), w, hx("#7C6BD8"))
def golpazo(c, p, d, r=120, n=8):
    """Estrellita de golpe que se abre y desaparece."""
    if 0 < d < .28: u = d / .28; [linea(c, V(np.array(p) + r * (.45 + .8 * u) * V((cos(a), sin_(a)))[0], np.array(p) + r * (.75 + 1.1 * u) * V((cos(a), sin_(a)))[0]), 16 * (1 - u) + 3, AMA) for a in (2 * pi * i / n + .2 for i in range(n))]
sin_ = sen
def papelitos(c, d, n=34, y0=-900):
    if d > 0:
        for i in range(n): r = np.random.default_rng(i); u = d * .9 + r.uniform(0, .25); p = V((r.uniform(-540, 540), y0 + 900 * u * r.uniform(.7, 1.4)))[0]; pieza(c, p + rot(caja(-15, -9, 15, 9), d * 9 * r.uniform(-1, 1) + i), (AMA, TUR, ROJO, BLA)[i % 4], 5)
def reloj(c, x, y, r, u, w=11):
    """Reloj redondo; u: vueltas de la aguja."""
    pieza(c, circ(x, y, r, 50), BLA, w); pieza(c, circ(x, y, r * .07, 14), TINTA, 0); a = 2 * pi * u - pi / 2
    if u > .01: q = np.linspace(-pi / 2, -pi / 2 + 2 * pi * min(u, .9999), 40); pieza(c, np.vstack([[(x, y)], np.stack([x + r * .84 * np.cos(q), y + r * .84 * np.sin(q)], 1)]), hx("#FFB9A8"), 0, centro=(x, y))
    for i in range(12): b = pi * i / 6; linea(c, V((x + r * .78 * cos(b), y + r * .78 * sen(b)), (x + r * .90 * cos(b), y + r * .90 * sen(b))), w * .7)
    linea(c, V((x, y), (x + r * .70 * cos(a), y + r * .70 * sen(a))), w * 1.3, ROJO); pieza(c, circ(x, y, r * .08, 14), TINTA, 0)
