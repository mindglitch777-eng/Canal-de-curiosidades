"""Corto "Este camarón tiene una pistola", en dibujo animado y a ritmo de gag. Usa los personajes de personajes.py, terron.py y corto.py.
python camaron.py voz <narracion.wav> | prueba <carpeta> t... | tramo <mp4> desde hasta"""
import sys, os, math, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guion import *
FPS = 30; B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")

if __name__ == "__main__" and sys.argv[1] == "voz":
    import wave, subprocess
    sr = 24000; g = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-af", f"atempo={VEL}", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); x = np.zeros(int(FIN * sr)); out = []
    for i, (s, a, b, t) in enumerate(VOZ):
        pega = i + 1 < len(VOZ) and VOZ[i + 1][1] == b; sigue = i > 0 and VOZ[i - 1][2] == a          # trozos seguidos de la grabación: sin fundido entre ellos
        a, b = a / VEL, b / VEL; i0 = int((a - (0 if sigue else .05)) * sr); q = g[max(0, i0):int((b + (0 if pega else .12)) * sr)].copy(); n = len(q); s and q.__imul__(np.clip(10 ** (-17 / 20) / np.sqrt((q ** 2).mean()), .5, 2.8)); q *= np.minimum(1, np.arange(n) / (40 if sigue else 300)) * np.minimum(1, np.arange(n)[::-1] / (40 if pega else 1500)); j = int((t - (0 if sigue else .05)) * sr); x[j:j + n] += q[:len(x) - j]
        if not s: continue
        p = s.split(); l = np.cumsum([0] + [len(w) + 1 + 5 * w.startswith(("90", "4.700", "5.500")) for w in p]); l = l / l[-1] * (b - a); c = []
        for k, w in enumerate(p):
            if c and (len(" ".join(v[0] for v in c) + " " + w) > 29 or c[-1][0].endswith("...")): out.append(c); c = []
            c.append((w, t + l[k], t + l[k + 1]))
        out.append(c)
    json.dump(out, open(f"{B}/camaron_tiempos.json", "w"), ensure_ascii=False); x /= abs(x).max() / .95
    with wave.open(f"{B}/camaron_voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32000).astype("<i2").tobytes())
    print([(round(c[0][1], 2), " ".join(w[0] for w in c)) for c in out]); sys.exit()

import terron as Q, corto as K, escenas as E, gl
from gl import W, H
from PIL import Image
from corto import ss, hx, mez, pop, sale, rebote, trazo, forma, estrella, TINTA, lz, ORO, AMA, ROJO, NAR, TUR, VIO, BLA, fondo, cerrar, destello, Cam, pieza, linea, circ, letra, neo
from personajes import rot, caja, curva, tubo, ceja, persona, V, sen, cos, pi
E.SUB[:] = [[tuple(w) for w in g] for g in json.load(open(f"{B}/camaron_tiempos.json"))]; E._sub.clear()
OSC, CAM, CAM2, PIN, PIN2 = hx("#5A1838"), hx("#FF8A5C"), hx("#FFC49A"), hx("#F0405E"), hx("#FF8C9A")
AZ, CEL, AGUA, ARENA = hx("#1F5FC4"), hx("#35BFE0"), hx("#8FE6FF"), hx("#F3CF8A"); LETRA = dict(dentro="#FFFFFF", fuera="#2D7FE0")
CAL = dict(dentro="#FFE14D", fuera="#FF4F2D")


# ------------------------------------------------------------ escenario
def mar(c, t, piso=330, hondo=0., rayos=0., burb=1., ce=(0, 0), arena=ARENA):
    a, b = mez(AZ, hx("#12205A"), hondo), mez(CEL, hx("#2B4FA8"), hondo); fondo(lz, c1=a, c2=b, c3=BLA, t=t, modo=1. if rayos else 0., giro=t * rayos, ce=ce)
    if burb:
        for i in range(12): u = (t * .22 * (1 + i % 3 * .4) + i * .618) % 1; x = -560 + (i * 397) % 1120 + 24 * sen(t * 3 + i); r = 9 + 5 * (i % 4); y = 700 - 1700 * u; pieza(c, circ(x, y, r, 18), mez(b, BLA, .45), 4)
    if piso is not None:
        X = np.linspace(-1500, 1500, 80); Y = piso + 16 * np.sin(X * .008 + 1); pieza(c, np.vstack([np.stack([X, Y], 1), [(1500, 2600), (-1500, 2600)]]), mez(arena, hx("#4A4A9A"), hondo * .6), 11, centro=(0, piso + 900))
        for i in range(12): pieza(c, circ(-700 + (i * 311) % 1400, piso + 70 + (i * 83) % 420, 12 + 5 * (i % 3), 14, ry=7), mez(hx("#D9A95E"), hx("#4A4A9A"), hondo * .6), 0)


def alga(c, x, y, h, t, col=hx("#2FB88A"), w=30):
    u = np.linspace(0, 1, 16); P = np.stack([x + h * .13 * np.sin(u * 7 - t * 3 + x) * u, y - h * u], 1); linea(c, P, np.linspace(w + 16, 20, 16)); linea(c, P, np.linspace(w, 6, 16), col)


# ------------------------------------------------------------ personajes
def pinza(c, x, y, s, ang, ab=0., flaca=False, w=9, lado=1):
    """Pinza vista de costado. (x, y): muñeca. Apunta hacia `ang`; ab: 0 cerrada, 1 abierta. lado=-1 la espeja."""
    f = lambda P: rot(np.asarray(P, float) * (s, s * lado), ang) + (x, y); g = .55 if flaca else 1.; col, cl = PIN, PIN2
    # dedo móvil, arriba, con la bisagra en (1.05, -.30)
    h = V((1.0, -.24 * g))[0]; D = curva(V((-.12, .10), (-.06, -.20), (.35, -.30), (.80, -.12), (1.02, .22), (.72, .14), (.35, .12), (-.12, .10)), 6) * (1, g); D = rot(D, -1.05 * ab) + h; ab > .15 and pieza(c, f(circ(1.12, .02, .22 * g, 16)), OSC, 0); pieza(c, f(D), cl, w)
    P = curva(V((0, -.16), (.25, -.50), (.70, -.60), (1.05, -.42), (1.16, -.10), (1.30, .10), (1.72, .13), (2.08, .02), (1.95, .30), (1.45, .52), (.75, .58), (.25, .42), (0, .16), (0, -.16)), 7) * (1, g); pieza(c, f(P), col, w, centro=tuple(f(V((.7, 0)))[0]))
    pieza(c, f(circ(.48, -.28 * g, .19, 18, ry=.09 * g)), mez(col, BLA, .7), 0)
    for i in range(3): pieza(c, f(circ(.42 + .27 * i, .20 * g, .075, 12)), mez(col, OSC, .35), 0)


def ojazo(c, p, r, mx, my, ab, pup, w):
    pieza(c, circ(*p, r, 28, ry=r * max(.10, ab)), BLA, w)
    if ab > .2: q = p + V((mx * r * .42, my * r * .42 * ab))[0]; k = min(1, ab * 1.15); pieza(c, circ(*q, r * pup, 20, ry=r * pup * k), TINTA, 0); pieza(c, circ(q[0] - r * .14, q[1] - r * .16 * k, r * .15, 10), BLA, 0)


def sombrero(c, x, y, r, giro=0.):
    f = lambda P: rot(np.asarray(P, float) * r, giro) + (x, y); w = max(1.6, r * .07); pieza(c, f(curva(V((-.52, 0), (-.46, -.62), (-.25, -.84), (0, -.70), (.25, -.84), (.46, -.62), (.52, 0), (-.52, 0)), 6)), hx("#A9683C"), w, centro=tuple(f(V((0, -.3)))[0])); pieza(c, f(caja(-.51, -.24, .51, -.05)), hx("#5B3426"), w * .6)
    pieza(c, f(curva(V((-1.15, -.28), (-.6, .06), (0, .10), (.6, .06), (1.15, -.28), (.85, .16), (0, .28), (-.85, .16), (-1.15, -.28)), 6)), hx("#C98350"), w, centro=tuple(f(V((0, .12)))[0]))


def camaron(c, x, y, r, t, mx=.6, my=0., ab=1., pup=.52, enojo=0., boca=.1, pz=.62, ang=-.15, abre=0., chica=.24, ang2=.35, abre2=0., sin=False, sin2=False, gorro=1., giro=0., sx=1., sy=1., lado=1, babero=False, susto=0., mano=None, mano2=None):
    """Mira a la derecha (lado=-1: a la izquierda). pz y chica: tamaño de la pinza pistola y de la otra. mano: muñeca, en unidades del cuerpo."""
    f = lambda P: rot(np.asarray(P, float) * (r * sx * lado, r * sy), giro) + (x, y); g = lambda *p: f(V(p))[0]; w = max(4 if r > 55 else 1.6, r * .05); aa = lambda a: giro + (a if lado > 0 else pi - a)
    for i in (0, 1): a = sen(t * 5 + i * 1.7); linea(c, f(curva(V((.95, -.45), (1.35, -1.15 - .2 * i + .08 * a), (1.05 - .5 * i, -1.85 - .1 * i + .1 * a), (.35 - .8 * i, -2.05 + .16 * a)))), np.linspace(w * 1.5, w * .6, 43), mez(CAM, OSC, .35))
    # brazo flaco, detrás
    M2 = V((1.18, .62) if mano2 is None else mano2)[0]
    if not sin2: tubo(c, f(V((.55, .30), (.85, .72), M2)), r * .12, CAM2, w * .8); pinza(c, *g(*M2), r * chica, aa(ang2), abre2, chica < .45, w * .8, lado)
    for i in range(4): q = .10 * sen(t * 9 + i * 1.6); tubo(c, f(V((-.35 + .25 * i, .42), (-.42 + .27 * i + q, .78), (-.55 + .30 * i + q, 1.06))), r * .07, CAM, w * .7)
    co = .08 * sen(t * 4)
    for a in (2.35, 1.75, 1.15): pieza(c, f(rot(circ(.36, 0, .36, 22, ry=.17), a + co) + (-1.42, .82)), PIN, w)
    for i, (px, py, q) in enumerate(((-1.45, .62, .30), (-1.35, .30, .38), (-1.08, .06, .46), (-.72, -.06, .53), (-.34, -.08, .58))): pieza(c, f(circ(px, py + co * (4 - i) * .3, q, 30)), CAM if i % 2 else mez(CAM, CAM2, .55), w)
    B_ = curva(V((-.45, .42), (-.55, -.10), (-.20, -.62), (.40, -.74), (.92, -.55), (1.22, -.10), (1.08, .32), (.60, .55), (0, .56), (-.45, .42)), 7); pieza(c, f(B_), CAM, w, centro=tuple(g(.35, 0))); pieza(c, f(curva(V((-.30, .44), (.2, .34), (.75, .32), (1.08, .22), (.98, .36), (.58, .50), (0, .51), (-.30, .44)), 5)), CAM2, 0, centro=tuple(g(.5, .42))); pieza(c, f(circ(-.05, -.42, .20, 16, ry=.08)), mez(CAM, BLA, .6), 0)
    for ox, oy, q in ((.42, -.36, .29), (.92, -.36, .27)):
        ojazo(c, g(ox, oy), r * q, mx * lado, my, ab, pup, w); e = (-.40 if ox < .7 else .40) * -enojo + (-.25 if ox < .7 else .25) * susto; p = g(ox, oy - .33 * max(.55, ab) - .08 * susto); ab < 2 and (enojo > 0 or susto > 0) and ceja(c, *p, .22 * r, giro + e * lado, w * 1.7)
    pieza(c, f(circ(.22, .08, .13, 16, ry=.08)), hx("#FF5F7A"), 0)
    if boca < 0: P = np.linspace(-.20, .20, 24); linea(c, f(np.stack([.80 + P, .16 + .03 * np.sin(P * 40 + t * 22)], 1)), w)
    elif boca < .08: linea(c, f(curva(V((.60, .12), (.80, .18), (.98, .08)))), w)
    else: pieza(c, f(circ(.80, .16, .08 + .13 * boca, 22, ry=.03 + .19 * boca)), OSC, w * .7); boca > .4 and pieza(c, f(circ(.80, .16 + .12 * boca, .11 * boca, 14, ry=.07 * boca)), hx("#FF6F86"), 0)
    if babero: pieza(c, f(V((.45, .36), (1.12, .30), (.95, .95), (.68, 1.0))), BLA, w); [pieza(c, f(circ(.68 + .14 * i, .62, .045, 10)), ROJO, 0) for i in range(3)]
    if gorro: sombrero(c, *g(.56, -.72 - .9 * (1 - gorro)), r * .72, giro - .10 * lado)
    M = V((.95, .62) if mano is None else mano)[0]
    if not sin: tubo(c, f(V((.30, .34), (.50, .68), M)), r * .20, CAM, w * .8); pinza(c, *g(*M), r * pz, aa(ang), abre, False, w, lado)
    else: tubo(c, f(V((.30, .34), (.46, .60), (.62, .62))), r * .20, CAM, w * .8)


def burbuja(c, x, y, r, t, calor=0., boca=.3, mx=0., my=0., ab=1., sx=1., sy=1., giro=0., enojo=0., cara=True):
    if r < 2: return
    a = np.linspace(0, 2 * pi, 60, endpoint=False); q = 1 + .025 * np.sin(a * 3 + t * 9) + .02 * np.sin(a * 5 - t * 7); f = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y); w = max(3, r * .05); col = mez(mez(hx("#C9F5FF"), ORO, min(1, calor * 2)), hx("#FF7A3C"), max(0, calor * 2 - 1))
    if calor > .1:
        for k, cc in ((1.55, NAR), (1.30, AMA)): P = estrella((0, 0), k * (.75 + .25 * calor), 13, 7, t * (3 if k > 1.4 else -2.4), .78); pieza(c, f(P), cc, w if k > 1.4 else 0, centro=(x, y))
    pieza(c, f(np.stack([q * np.cos(a), q * np.sin(a)], 1)), col, w); linea(c, f(circ(0, 0, .80, 18, 3.4, 4.3)), w * 1.6, BLA); pieza(c, f(circ(.52, .55, .09, 12)), BLA, 0)
    if not cara: return
    for s in (-1, 1): p = f(V((s * .32, -.10)))[0]; ojazo(c, p, r * .24, mx, my, ab, .5, w * .8); enojo and ceja(c, *f(V((s * .34, -.44)))[0], .20 * r, giro + s * -.45 * enojo, w * 1.4)
    if boca < 0: P = np.linspace(-.24, .24, 24); linea(c, f(np.stack([P, .38 + .05 * np.sin(P * 34 + t * 25)], 1)), w)
    else: pieza(c, f(circ(0, .38, .10 + .14 * boca, 22, ry=.03 + .22 * boca)), OSC, w * .7)


def pez(c, x, y, r, t, col=hx("#FFD23F"), lado=1, mx=.5, my=0., ab=1., pup=.5, boca=.1, giro=0., sx=1., sy=1., gorra=False, mareo=0., enojo=0.):
    f = lambda P: rot(np.asarray(P, float) * (r * sx * lado, r * sy), giro) + (x, y); g = lambda *p: f(V(p))[0]; w = max(4, r * .055); a = .16 * sen(t * 11); os_ = mez(col, NAR, .55)
    pieza(c, f(curva(V((-.80, 0), (-1.55, -.55 + a), (-1.35, a * .6), (-1.55, .55 + a), (-.80, 0)), 6)), os_, w); pieza(c, f(curva(V((-.35, -.60), (0, -1.10), (.45, -.95), (.40, -.55), (-.35, -.60)), 6)), os_, w)
    pieza(c, f(circ(0, 0, 1., 50, ry=.76)), col, w); pieza(c, f(circ(-.25, -.45, .24, 16, ry=.09)), mez(col, BLA, .7), 0); [linea(c, f(circ(-.62 + .22 * i, .05, .20, 8, -1.1, 1.1)), w * .6, os_) for i in range(2)]
    for ox in (.28, .74):
        p = g(ox, -.18); q = r * .24
        if mareo:                          # ojos en espiral
            pieza(c, circ(*p, q, 26), BLA, w); u = np.linspace(.4, 13, 50); linea(c, p + (q * .82 * u / 13)[:, None] * np.stack([np.cos(u + t * 14), np.sin(u + t * 14)], 1), w * .7)
        else: ojazo(c, p, q, mx * lado, my, ab, pup, w * .8)
        if enojo: ceja(c, *g(ox, -.50), .20 * r, giro + (.4 if ox < .5 else -.4) * enojo * lado, w * 1.4)
    if boca < 0: P = np.linspace(-.20, .20, 24); linea(c, f(np.stack([.56 + P, .30 + .04 * np.sin(P * 38 + t * 22)], 1)), w)
    else: pieza(c, f(circ(.58, .28, .08 + .13 * boca, 20, ry=.03 + .22 * boca)), OSC, w * .7)
    pieza(c, f(curva(V((-.20, .20), (-.55, .50 + a), (-.15, .62 + a), (.05, .35), (-.20, .20)), 5)), os_, w)
    if gorra: pieza(c, f(curva(V((-.05, -.62), (-.15, -1.10), (.45, -1.28), (1.0, -1.05), (.95, -.58), (-.05, -.62)), 6)), hx("#2A3F9E"), w); pieza(c, f(V((-.05, -.72), (1.02, -.68), (1.32, -.52), (-.05, -.55))), TINTA, w); pieza(c, estrella(tuple(g(.45, -.93)), r * .15, 5, 2, giro - 1.57, .45), ORO, w * .5)


def onda(c, x, y, r, w, col=BLA):
    if r > 4 and w > 1: P = circ(x, y, r, 60); P = np.vstack([P, P[:1]]); linea(c, P, w + 16); linea(c, P, w, col)
def fogonazo(c, x, y, r, t, g=0): pieza(c, estrella((x, y), r, 12, 3, g, .52), ROJO, min(11, r * .07)); pieza(c, estrella((x, y), r * .74, 12, 5, g, .52), AMA, 0); pieza(c, estrella((x, y), r * .42, 9, 6, g, .6), BLA, 0)
def flechita(c, p, q, giro=0., esc=.8): q > 0 and pieza(c, rot(q * esc * V((0, 0), (-42, -52), (-17, -52), (-17, -125), (17, -125), (17, -52), (42, -52)), giro) + p, ROJO, 8)


# ------------------------------------------------------------ planos
def duelo(c, t, **k):
    d = dict(pz=.80, ang=-.18 + .03 * sen(t * 3), mano=(.95, .58), ab=.52, enojo=1., boca=0., mx=.9, gorro=1., pup=.5); d.update(k); alga(c, -430, 380, 620, t); alga(c, 450, 360, 470, t, hx("#5FCB7E")); alga(c, -330, 420, 330, t, hx("#5FCB7E")); camaron(c, -105, 125, 208, t, **d)


def plano_gancho(t):
    """t negativo: el instante anterior, con el que cierra y vuelve a empezar el video."""
    e = t - PUM + .06; u = max(0, t); z = 1.04 + .16 * ss(0, 1.2, t); c = Cam(20 * ss(0, 1.2, t), 40, z, .02 * sen(t * 2)); mar(c, t, 330, rayos=.35 if e < 0 else 2., ce=(0, 60))
    x = -900 + 1750 * ((t + .25) / 1.5); y = 330 - 120 * abs(sen(t * 5.5))                        # bola de algas, como en el oeste
    if e < 0:
        duelo(c, t, abre=1.05 * ss(.45, 1.1, t), my=.0, ab=.52 - .22 * ss(.5, 1.1, t), sy=1 + .015 * sen(t * 9))
        for i in range(5): P = circ(x, y, 74 - 9 * i, 26, ry=(74 - 9 * i) * (.55 + .1 * i)); linea(c, rot(np.vstack([P, P[:1]]) - (x, y), t * 7 + i * .7) + (x, y), 11, hx("#1E7F62") if i % 2 else hx("#2FB88A"))
    else:
        k = e - .06; duelo(c, t, abre=0., boca=.7, ab=1.1, giro=-.16 * math.exp(-e * 5), ang=-.18 - .5 * math.exp(-e * 6), sx=1 - .08 * math.exp(-e * 8)); b = c.c; X, Y = 320, 165
        e < .28 and fogonazo(c, X + 40, Y - 20, 260 * pop(e + .04), t, e * 3)
        v = ss(0, 1.62, e); r = 40 + 330 * v ** 1.7; bx, by = X + 40 - 300 * v, Y - 20 - 160 * v; burbuja(c, bx, by, r, t, .9 * ss(.35, 1.1, e), .5 + .4 * v, mx=.2 * sen(t * 9), my=.1, sx=1 + .09 * sen(t * 13), sy=1 - .09 * sen(t * 13), enojo=1.)
    cerrar(t, sac=.030 * math.exp(-max(0, e) * 6) * (e > 0), vel=.5 * math.exp(-max(0, e) * 6) * (e > 0), fl=destello(e, .05)); q = sale(e, -.05, .0); letra("ARMADO", 190, 540, 300, pop(t - .06), -.05, q, **CAL); letra("Y PELIGROSO", 138, 540, 470, pop(t - .28), -.03, q, **LETRA); letra("¡PUM!", 270, 540, 350, pop(e) * (1 + .04 * sen(t * 40) * math.exp(-max(0, e) * 3)), -.08, sale(e, .62, .74), **CAL); letra("¡QUEMA!", 200, 540, 350, pop(e - .85), .06 + .03 * sen(t * 25), **CAL)


def plano_solc(t):
    d = t - SOLC; e = d - .78; c = Cam(0, 0, 1 + .05 * d, .02 * sen(d * 3)); fondo(lz, c1=hx("#101B4B"), c2=hx("#3A2A8A"), c3=BLA, t=t, modo=2.); k = 1 - math.exp(-d * 9); K.sol(c, -150, 210 + 900 * (1 - k), 330 * (1 + .05 * rebote(e, 14, 4) * (e > 0)), t, .9 * ss(.4, .55, d) + .2, -.8 * ss(.4, .55, d), .15 if e < 0 else .9, 1. * (e > 0))
    x, y = 285 + 600 * math.exp(-max(0, d - .15) * 9), -250 + 18 * sen(t * 6); burbuja(c, x, y, 118 * (1 + .06 * sen(t * 11)), t, 1., .5 + .4 * abs(sen(t * 8)), mx=-.8, my=.6, enojo=1.); camaron(c, x - 10, y - 218, 82, t, mx=-.7, my=.6, lado=-1, pz=.8, ang=-.9, abre=.6 + .4 * sen(t * 16), boca=.7, mano=(.9, .4), giro=.06 * sen(t * 9))
    cerrar(t, sac=.012 * math.exp(-max(0, e) * 7) * (e > 0), fl=destello(d, .05)); letra("¿¡QUÉ!?", 140, 335, 420, pop(e) * (1 + .04 * sen(t * 26)), -.08, **CAL)


def plano_dedo(t):
    d = t - DEDO; e = d - .95; c = Cam(0, -40, 1.02 + .06 * d, .02 * sen(d * 4)); mar(c, t, None, rayos=.8, ce=(0, -100)); y = 40 + 900 * math.exp(-d * 11); g = .5 * sen(t * 34) * (e > 0); Q.dedo(c, -40 + 20 * g, y, 270, t, 26 * (e > 0))
    if e > .05: pieza(c, circ(-40 + 20 * g, y + 105, 78, 24, ry=66), hx("#FF5F6F"), 0)
    camaron(c, -50, y - 145 - 36 * abs(sen(d * 9)) * (e < 0), 140, t, lado=1, pz=.75, ang=.95 if e > -.12 else -.5, abre=1. if e < 0 else 0., mano=(1.0, .35), my=.7 * (e > -.2), mx=.5, boca=.15 if e < 0 else .8, enojo=1. * (e > 0), ab=1.)
    if e < 0: q = pop(d - .30); a, b = -50 - 260 * q, -50 + 260 * q; yy = y + 150; linea(c, V((a, yy), (b, yy)), 26 * q); linea(c, V((a, yy), (b, yy)), 11 * q, AMA); [(linea(c, V((x, yy - 42), (x, yy + 42)), 26 * q), linea(c, V((x, yy - 35), (x, yy + 35)), 11 * q, AMA)) for x in (a, b)]
    0 <= e < .2 and fogonazo(c, 75, y + 10, 150 * pop(e + .03), t, e * 4)
    cerrar(t, sac=.02 * math.exp(-max(0, e) * 7) * (e > 0), fl=destello(d, .04)); letra("4 CM", 230, 540, 350, pop(d - .32), -.05, sale(e, -.06, 0), dentro="#FFFFFF", fuera="#2D7FE0"); letra("¡AUCH!", 220, 540, 350, pop(e), .07 + .03 * sen(t * 40), **CAL)


def plano_gym(t):
    d = t - GYM; T = (.42, .86, 1.30); n = sum(d > a for a in T); u = max([a for a in T if d > a], default=-9); f = d - u; lev = max(0, 1 - f / .34) if n else 0; up = sen(min(1, max(0, (d - (T[0] - .30)) % .44 / .44)) * pi) if d < 1.62 else ss(1.62, 1.75, d); s = .34 + .19 * sum(ss(a, a + .12, d) for a in T) + .05 * rebote(f, 16, 5) * (n > 0)
    c = Cam(0, -20, 1.0 + .03 * d, .015 * sen(d * 5)); pieza(c, caja(-900, -1300, 900, 1300), hx("#5B4BC4"), 0)
    for i in range(-6, 7): pieza(c, caja(i * 210 - 95, -760, i * 210 + 95, 330, 14), hx("#6A5AD6" if i % 2 else "#7565DE"), 6)
    pieza(c, V((-900, 330), (900, 330), (900, 1300), (-900, 1300)), hx("#2E2468"), 10); [linea(c, V((-900, 330 + i * 130), (900, 330 + i * 130)), 6, hx("#46389A")) for i in range(1, 6)]
    x, y = -235, 150; M = (1.42, .42 - .60 * up); r = 190; mx_, my_ = x + r * M[0], y + r * M[1]; an = -.95 - .35 * up
    camaron(c, x, y, r, t, pz=s, ang=an, abre=.0, mano=M, gorro=0., ab=.35 + .9 * (d > 1.62), enojo=1. * (d < 1.62), boca=-1. if d < 1.62 else .8, mx=.6, my=-.8, giro=.03 * sen(t * 40) * (d < 1.62), chica=.17, mano2=(1.35, .80), ang2=.2 + .4 * sen(t * 12))
    pieza(c, rot(caja(-.52, -.09, .50, .09, .08) * r, .04) + (x + r * .62, y - r * .74), ROJO, 9)
    tip = V((mx_, my_))[0] + r * s * 1.55 * V((cos(an), sen(an)))[0]; L = 250                    # la barra, apoyada en la pinza
    linea(c, tip + V((-L, 0), (L, 0)), 34); linea(c, tip + V((-L, 0), (L, 0)), 18, hx("#E8EDFF"))
    for q in (-1, 1):
        for j, h in enumerate((150, 112, 74)): xx = tip[0] + q * (L - 95 + 44 * j); pieza(c, caja(xx - 21, tip[1] - h, xx + 21, tip[1] + h, 12), (ROJO, NAR, TUR)[j], 9)
    p = c([(375, 520)])[0]; neo("J", 47.6 * 24 + (t * 26) % 40, p[0], p[1] - 40 * abs(sen(d * 7.1)), 270 * c.z, .07 * sen(t * 9))
    cerrar(t, sac=.012 * math.exp(-f * 9) * (n > 0), fl=destello(d, .04))
    if d < 1.62 and n: letra(("¡UNA!", "¡DOS!", "¡TRES!")[n - 1], 230, 540, 350, pop(f + .01), (-.07, .06, -.05)[n - 1], **LETRA)
    letra("¡QUÉ BESTIA!", 138, 540, 350, pop(d - 1.62) * (1 + .03 * sen(t * 30)), -.05, **CAL)


def plano_rapido(t):
    d = t - RAP; e = t - CLAC; k = ss(0, 1.1, d); c = Cam(30 * k, 0, 1.02 + .20 * k, -.05 * k + .02 * sen(t * 30) * k * (e < 0)); fondo(lz, c1=hx("#FF9A3C"), c2=hx("#C2308F"), c3=AMA, t=t, modo=1., giro=t * .7 if e < 0 else t * 5, ce=(120, -60)); ab = 1.15 * ss(0, .55, d) * (1 - ss(-.03, .0, e)) + .04 * sen(t * 60) * (e < 0) * k; tubo(c, V((-900, 700), (-560, 420), (-330, 190)), 170, CAM, 14); pinza(c, -350, 180, 400 * (1 + .04 * rebote(e, 20, 5) * (e > 0)), -.32, ab, w=16)
    if e < 0:
        for i in range(5): u = (t * 1.6 + i * .37) % 1; gx, gy = -230 + 110 * i, -170 - 30 * (i % 2) + 260 * u * u; pieza(c, np.vstack([circ(gx, gy, 16, 16, -.3, pi + .3), [(gx, gy - 40)]]), AGUA, 6)
    else: fogonazo(c, 420, -80, 330 * pop(e + .05), t, e * 3)
    cerrar(t, sac=.034 * math.exp(-max(0, e) * 6) * (e > 0) + .003 * k * (e < 0), vel=.2 + .8 * (e > 0), fl=destello(d, .04) if e < 0 else destello(e, .05)); letra("CLIC...", 170, 540, 350, pop(d - .42), -.04, sale(e, -.06, 0), **LETRA); letra("¡CLAC!", 270, 540, 350, pop(e), -.08 + .04 * sen(t * 50), **CAL)


def plano_multa(t):
    d = t - CLAC - .30; e = t - MULTA; q = d / .40; c = Cam(20 * sen(d * 3), 0, 1.03 + .04 * d, .02 * sen(d * 4)); mar(c, t, 210); pieza(c, V((-900, 330), (900, 330), (900, 590), (-900, 590)), hx("#46507A"), 11); [pieza(c, caja(-1000 + i * 220 - (t * 0) % 220, 448, -880 + i * 220, 472), AMA, 0) for i in range(10)]
    gi = max(0, d - .30); w_ = 13 * gi if gi < .48 else 13 * .48; a = w_ * 1. - 2 * pi * (gi >= .48); pez(c, 260, 20 + 12 * sen(t * 5), 185, t, hx("#5FA8FF"), -1 if gi < .1 or gi > .45 else 1, mx=.9, ab=1.15, pup=.36 if gi < .5 else .5, boca=.8 if gi < .7 else .5, giro=.16 * rebote(gi, 14, 3) * (gi > 0), gorra=True, enojo=1. * (e > -.2), sx=abs(cos(w_)) * .7 + .3 if 0 < gi < .48 else 1.)
    pieza(c, caja(-440, -330, 20, -30, 34), hx("#1D2450"), 12); linea(c, V((-210, -30), (-210, 335)), 40); linea(c, V((-210, -30), (-210, 335)), 22, hx("#C9D3FA"))
    x = -950 + 2100 * q                    # el chorro de agua, a toda velocidad
    if q < 1.2:
        for j in range(6): yy = 350 + 32 * j; linea(c, V((x - 900 - 90 * (j % 3), yy), (x - 60, yy)), 16, BLA)
        P = curva(V((1.1, 0), (.55, -.62), (-.3, -.62), (-1.6, -.2), (-2.6, -.35), (-1.9, .05), (-2.7, .35), (-1.4, .32), (-.3, .62), (.55, .62), (1.1, 0)), 6) * 150 + (x, 420); pieza(c, P, AGUA, 11, centro=(x, 420)); [ojazo(c, V((x + 20 + 80 * s, 385))[0], 36, .8, 0, 1., .4, 7) for s in (0, 1)]; pieza(c, circ(x + 75, 455, 34, 18, ry=26), OSC, 7)
    else:
        for i in range(8): u = min(1, max(0, d - .48) / .7); pieza(c, circ(-500 + 140 * i + 60 * u, 420 - (60 + 40 * (i % 3)) * sen(u * pi), 22 * (1 - u) + 1, 14), AGUA, 5)
    if e > -.05: h = pop(e); P = rot(caja(-105, -140, 105, 140, 6) * h, -.14) + (75, 215); pieza(c, P, BLA, 9); [linea(c, rot(V((-70, yy), (70 - 40 * (i == 3), yy)) * h, -.14) + (75, 215), 9 * h, hx("#8C9AD6")) for i, yy in enumerate((-60, -20, 20, 60))]
    n = int(90 * min(1, max(0, q - .1) / .6)); cerrar(t, sac=.022 * math.exp(-abs(q - .6) * 4) * (q < 1.6), fl=destello(d, .03), vel=.4 * (q < 1)); p = c([(-210, -195)])[0]; letra(str(n), 185, p[0], p[1] - 18, 1 + .10 * rebote(d - .3, 18, 5) * (d > .3), 0, **dict(dentro="#FFE14D", fuera="#C22F4F")); letra("KM/H", 62, p[0], p[1] + 98, 1., 0, **LETRA); letra("¡MULTA!", 215, 540, 350, pop(e), -.07 + .03 * sen(t * 28) * math.exp(-max(0, e) * 2), **CAL)


def plano_burbuja(t):
    d = t - BURB; q = ss(0, .20, d); g = pop(d - .20, 13); c = Cam(0, 0, 1 + .05 * d); mar(c, t, None, rayos=.5 + 1.5 * g, hondo=.35)
    if g < .45: P = np.array([(-420 + 840 * i / 12, (1 if i % 2 else -1) * 46 * q) for i in range(13)]) * (q, 1); A = P + (0, -40 * q); B2 = P[::-1] + (0, 40 * q); pieza(c, np.vstack([A, B2]), hx("#0E1640"), 13, centro=(0, 0))
    burbuja(c, 0, 0, 330 * g, t, 0., .9 if d < .95 else .3, mx=.5 * sen(d * 9), my=-.2, sx=1 + .08 * sen(t * 14), sy=1 - .08 * sen(t * 14))
    if g > 0: v = ss(.35, .5, d); a = .5 * sen(t * 20); [tubo(c, V((s * 300, 40), (s * 400, -60), (s * (440 + 40 * a), -190)) * (v, 1), 34, hx("#C9F5FF"), 9) for s in (-1, 1) if v > .3]
    cerrar(t, sac=.014 * math.exp(-max(0, d - .2) * 7) * (d > .2), fl=destello(d, .04)); letra("¡HOLA!", 230, 540, 350, pop(d - .34), -.06 + .04 * sen(t * 18), **LETRA)


def puno(c, x, y, r, an):
    f = lambda P: rot(np.asarray(P, float) * r, an) + (x, y); C_ = hx("#2F86E8"); linea(c, f(V((-9, 0), (-.5, 0))), r * 1.15 + 22); linea(c, f(V((-9, 0), (-.5, 0))), r * 1.15, C_); pieza(c, f(caja(-1., -.85, .55, .85, .4)), C_, 11); [pieza(c, f(caja(.05, -.86 + .43 * i, .82, -.43 + .43 * i, .19)), hx("#5AA6F5"), 9) for i in range(4)]; pieza(c, f(caja(-.55, .35, .45, .80, .2)), hx("#5AA6F5"), 9)


def plano_aplasta(t):
    d = t - APLA; k = ss(.05, .95, d); golpes = .5 + .5 * sen(d * 26); c = Cam(0, 0, 1.0 + .25 * k, .04 * sen(d * 9)); mar(c, t, None, hondo=.5); R = 300 * (1 - k) + 34; burbuja(c, 0, 0, R, t, .8 * ss(.6, 1., d), -1., mx=.9 * sen(t * 17), my=.4 * cos(t * 13), ab=1.2, sx=1 + .13 * sen(t * 26), sy=1 - .13 * sen(t * 26))
    for i in range(6): a = i * pi / 3 + .35; D = R + 135 + 420 * math.exp(-d * 11) + 26 * golpes * (1 if i % 2 else -1); puno(c, D * cos(a), D * sen(a) * 1.05, 125, a + pi)
    cerrar(t, sac=.012 * (d > .1), fl=destello(d, .03), vel=.3 * k); letra("¡AY, AY, AY!", 145, 540, 350, pop(d - .10), .05 * sen(t * 26), **LETRA)


def termometro(c, x, y, h, n, t, roto=False):
    pieza(c, np.vstack([circ(x, y - h, 48, 20, pi, 2 * pi), circ(x, y, 84, 30, -.95, pi + .95)]), BLA, 12, centro=(x, y - h * .4)); pieza(c, circ(x, y, 58, 26), ROJO, 0); linea(c, V((x, y), (x, y - (h + 6) * min(1, n))), 42, ROJO)
    for i in range(7): linea(c, V((x + 14, y - 110 - i * (h - 110) / 7), (x + 42, y - 110 - i * (h - 110) / 7)), 7)


def plano_calor(t):
    d = t - CALOR; e = t - TERMO; k = ss(0, .30, d); sac = .0; c = Cam(0, 0, 1 + .04 * d, .02 * sen(t * 7)); fondo(lz, c1=hx("#C22F2F"), c2=hx("#FF7A2D"), c3=AMA, t=t, modo=1., giro=t * 2.2, ce=(130, 60)); r = 34 + 236 * k + 45 * ss(.8, 1.4, d); burbuja(c, 130, 80, r * (1 + .03 * sen(t * 40)), t, 1., .5 + .5 * abs(sen(t * 11)), mx=.2 * sen(t * 7), ab=1., enojo=1.)
    n = .10 + .95 * ss(.25, 1.35, d) ** 1.3; tx = -340 + (6 + 14 * n) * sen(t * 55) * (e < 0); ti = -340 + 0.
    if e < 0: termometro(c, tx * pop(d - .02, 12) if d < .3 else tx, 330, 640, n, t)
    else:
        for i in range(16): a = -pi * (i + .5) / 16; v = 900 + 260 * (i % 3); x_, y_ = -340 + v * e * cos(a) * .7, -300 + v * e * sen(a) + 1500 * e * e; pieza(c, rot(V((-26, -34), (30, -20), (18, 36)) * (1 + .3 * (i % 2)), t * 11 + i) + (x_, y_), BLA if i % 2 else ROJO, 7)
        pieza(c, V((-388, -80), (-360, -120), (-338, -70), (-315, -130), (-292, -75), (-292, 272), (-388, 272)), BLA, 12); pieza(c, circ(-340, 330, 84, 30), BLA, 12); pieza(c, circ(-340, 330, 58, 26), ROJO, 0); linea(c, V((-340, 330), (-340, -40)), 42, ROJO)
        for i in range(5): u = (t * 2 + i * .2) % 1; pieza(c, circ(-340 + 60 * sen(i * 9 + t * 3), -80 - 330 * u, 34 * (1 - u) + 4, 16), hx("#FFE9C9"), 6)
    letr = lambda: letra("4.700 °C", 205, 540, 350, pop(e) * (1 + .03 * sen(t * 24)), -.05, **CAL)
    cerrar(t, sac=.003 + .028 * math.exp(-max(0, e) * 6) * (e > 0), fl=destello(d, .10, (1, 1, 1)) if e < 0 else destello(e, .05), vel=.25); letra("¡FSSSS!", 190, 540, 350, pop(d - .22), .05 * sen(t * 23), sale(e, -.08, 0), **CAL); letr()


def plano_sol(t):
    d = t - SOL; e = d - 1.35; c = Cam(0, 0, 1 + .03 * d, .015 * sen(d * 3)); fondo(lz, c1=hx("#101B4B"), c2=hx("#5A3AA8"), c3=BLA, t=t, modo=2.); y = 90
    # reposera
    linea(c, V((-430, 450), (-250, 330), (240, 330), (430, 40)), 62); linea(c, V((-430, 450), (-250, 330), (240, 330), (430, 40)), 40, TUR); [linea(c, V((a, 340), (b, 520)), 26) for a, b in ((-200, -290), (200, 290))]
    K.sol(c, -40, y, 270, t * .6, .9 * (e > 0) + .1, -.5 * (e > 0), .15 if e < 0 else .75, 1. * (e > 0)); lb = ss(-.05, .12, e); yy = y - 48 - 200 * lb                           # lentes, que se le suben del susto
    linea(c, V((-240, yy - 28), (160, yy - 28)), 20); [pieza(c, V((-40 + s * 14, yy - 48), (-40 + s * 170, yy - 48), (-40 + s * 155, yy + 40), (-40 + s * 100, yy + 74), (-40 + s * 34, yy + 60)), TINTA, 9) for s in (-1, 1)]; [pieza(c, V((-40 + s * 95 - 40, yy - 30), (-40 + s * 95 - 8, yy - 30), (-40 + s * 95 - 34, yy + 30), (-40 + s * 95 - 58, yy + 22)), hx("#7C6BD8"), 0) for s in (-1, 1)]
    q = pop(d - .25); X, Y = -330, 150; pieza(c, V((X - 52 * q, Y - 100), (X + 52 * q, Y - 100), (X + 36 * q, Y + 70), (X - 36 * q, Y + 70)), hx("#FFB347"), 10); linea(c, V((X + 5, Y - 90), (X + 40 * q, Y - 190)), 15, ROJO); pieza(c, circ(X - 48 * q, Y - 100, 34 * q, 20), hx("#B6E34F"), 8)
    if e > -.15: k = 1 - math.exp(-(e + .15) * 9); bx = 330 + 500 * (1 - k); burbuja(c, bx, -180 + 14 * sen(t * 9), 88, t, 1., .3 + .5 * abs(sen(t * 9)), mx=-.8, my=.5, enojo=1.)
    cerrar(t, sac=.012 * math.exp(-max(0, e) * 7) * (e > 0), fl=destello(d, .05)); letra("5.500 °C", 200, 540, 350, pop(d - .75), -.04, sale(e, -.02, .06), dentro="#FFFFFF", fuera="#E0622D"); letra("¡CASI ME GANA!", 108, 540, 350, pop(e), .04 + .02 * sen(t * 28), **CAL)


def plano_entera(t):
    d = t - ENTERA; e = d - .85; c = Cam(0, 0, 1.0 + .05 * d); mar(c, t, 330); alga(c, -440, 380, 560, t); alga(c, 460, 400, 420, t, hx("#5FCB7E"))
    s = ss(.30, .50, d) * sale(d, 1.05, 1.2); pez(c, 60, 60 + 14 * sen(t * 3), 255, t, hx("#FFD23F"), -1, mx=.9 if e > -.1 else .1, my=.1, ab=.45 if e < 0 else 1.1 - .55 * ss(.6, .8, e), boca=.08, giro=.02 * sen(t * 3))
    mx_, my_ = -225, 190 + 8 * sen(t * 3); linea(c, V((mx_ + 6, my_ - 80), (-100, 128)), 26); linea(c, V((mx_ + 6, my_ - 80), (-100, 128)), 13, hx("#E8EDFF")); pieza(c, curva(V((-70, -70), (-88, 10), (-48, 84), (48, 84), (88, 10), (70, -70), (-70, -70)), 6) + (mx_, my_), hx("#8A4B2D"), 11, centro=(mx_, my_)); pieza(c, circ(mx_, my_ - 72, 70, 26, ry=20), hx("#5FA83A"), 9); tubo(c, V((40, 200), (-60, 240), (mx_ + 78, my_ + 20)), 44, hx("#FFB03F"), 9)
    if 0 < e < .30: fogonazo(c, -350, -210, 62 * pop(e + .05) * sale(e, .16, .30), t, e * 4)
    if e < 0: burbuja(c, -350, -210 , 40 * pop(d - .2), t, 0., .2)
    p = d * 1.; cerrar(t, fl=destello(d, .04)); q = c([(-350, -330)])[0]; letra("pif", 95, q[0], q[1], pop(e), -.1, sale(e, .45, .6), **LETRA); letra("¿PASÓ ALGO?", 124, 550, 350, pop(e - .42), .03, **LETRA)


def plano_golpe(t):
    d = t - GOLPE; e = t - ZAS; f = d - 1.75; c = Cam(20, 0, 1.0 + .06 * d, .02 * sen(d * 3)); mar(c, t, 330, rayos=0. if e < 0 else 1.2, ce=(150, 0)); R = max(0, e) * 1500
    ca = ss(.75, 1.15, e); px, py = 270 + 40 * (1 - math.exp(-max(0, e) * 8)), -20 + 210 * ca; sq = rebote(e, 17, 4) * (e > 0)
    pez(c, px, py, 175, t, hx("#7BE07B"), -1, mx=.3 if e < -.25 else .95, ab=1. if e < -.25 else 1.3, pup=.5 if e < -.25 else .28, boca=.1 if e < -.25 else .6 if e < 0 else -1., mareo=1. * (e > 0), giro=.14 * sen(t * 9) * (e > 0) + 2.7 * ca, sx=1 - .35 * sq, sy=1 + .28 * sq)
    if e > .12:
        for i in range(5): a = t * 5.5 + i * 2 * pi / 5; P = estrella((px + 195 * cos(a), py - 200 + 80 * ca + 52 * sen(a)), 48 * (1 + .25 * sen(a)), 5, 2, t * 3 + i, .46); pieza(c, P, AMA, 6)
    camaron(c, -245, 90, 160, t, pz=.80, ang=-.22 - .5 * math.exp(-max(0, e) * 6) * (e > 0), abre=1.05 * (e < 0) * ss(.1, .5, d), mano=(.95, .55), ab=.45 if e < 0 else 1., enojo=1. * (f < 0), mx=.9, boca=0. if e < 0 else .7, giro=-.14 * math.exp(-max(0, e) * 5) * (e > 0), babero=f > 0, gorro=1.)
    if e > 0:
        e < .22 and fogonazo(c, 60, 60, 170 * pop(e + .04), t, e * 4)
        for j in range(3): onda(c, 60, 60, R - 170 * j, 34 * math.exp(-e * 2.4) - 5 * j, (BLA, AGUA, BLA)[j])
    cerrar(t, sac=.030 * math.exp(-max(0, e) * 6) * (e > 0), vel=.5 * math.exp(-max(0, e) * 5) * (e > 0), fl=destello(d, .04) if e < 0 else destello(e, .05)); letra("¡TOING!", 230, 540, 350, pop(e), -.07 + .05 * sen(t * 38) * math.exp(-max(0, e) * 2), sale(f, -.06, 0), **CAL); letra("¡A COMER!", 160, 540, 350, pop(f), .05, **LETRA)


_CO = [(-420, 330, 78, 1), (-200, 420, 92, 1), (60, 355, 80, -1), (300, 430, 96, -1), (450, 330, 74, -1), (-80, 520, 100, 1), (190, 545, 98, -1), (-360, 545, 98, 1)]
def plano_guerra(t):
    d = t - GUERRA; c = Cam(0, 20, 1.02 + .04 * d, .012 * sen(t * 30) * (d > .9)); mar(c, t, 200, hondo=.75); m = d > .85; x, y = 700 * math.exp(-d * 5) + 10 + 9 * sen(t * 50) * m, -190 + 14 * sen(t * 3); G = hx("#8894B8"); f = lambda P: np.asarray(P, float) * 1.12 + (x, y)
    pieza(c, f(caja(-70, -215, 90, -90, 26)), G, 12); linea(c, f(V((30, -210), (30, -290), (-26, -290))), 34); linea(c, f(V((30, -210), (30, -290), (-20, -290))), 16, G); pieza(c, f(rot(caja(-14, -78, 14, 78, 12), 0) * (1, abs(cos(t * 18)) + .1) + (392, 0)), ORO, 9); pieza(c, f(np.vstack([circ(-190, 0, 135, 30, pi / 2, 1.5 * pi, ry=118), curva(V((-190, -118), (120, -118), (300, -60), (375, 0), (300, 60), (120, 118), (-190, 118)), 6)])), G, 13, centro=(x, y)); pieza(c, f(caja(-240, 40, 230, 74, 16)), mez(G, OSC, .3), 0)
    [pieza(c, f(circ(80 + 95 * i, -14, 28, 22)), AMA, 9) for i in range(2)]; [ojazo(c, f(V((-232 + 100 * s, -34)))[0], 46, -.5 if not m else .6 * sen(t * 21 + s), .8, 1.2, .42 if not m else .3, 9) for s in (0, 1)]; P = np.linspace(-46, 46, 24); linea(c, f(np.stack([-186 + P, 52 + (7 if m else 0) * np.sin(P * .22 + t * 24)], 1)), 12)
    pum = []
    for i, (a, b, r, l) in enumerate(_CO):
        q = pop(d - .10 - .05 * i, 16); ph = (t * 2.7 + i * .381) % 1; 
        if q > 0: b -= 115; camaron(c, a, b + 6 * sen(t * 9 + i), r * q, t + i, lado=l, pz=.9, ang=-.75, mano=(.9, .30), abre=1. * (ph < .75) * m, ab=.9, my=-.6, boca=.7 * m, enojo=1. * m, gorro=1. * (i % 3 == 0))
        if m and ph > .75: pum.append((a + l * r * 1.9, b - 115 * (q <= 0) - r * 1.4, i))
    for X, Y, i in pum: fogonazo(c, X, Y, 62, t, i)
    cerrar(t, sac=.007 * m, fl=destello(d, .05)); letra("¡ALERTA!", 165, 540, 300, pop(d - .1), -.04, sale(d, .78, .86), dentro="#FFFFFF", fuera="#46507A")
    if m:
        n = int((d - .85) / .115)
        for j in range(max(0, n - 4), n + 1): u = d - .85 - j * .115; X, Y = [(250, 330), (800, 400), (520, 300), (270, 640), (820, 960), (300, 980), (560, 1010)][j % 7]; letra("¡CLAC!", 105 + 15 * (j % 2), X, Y, pop(u), (-.15, .12, -.05, .16)[j % 4], sale(u, .34, .46), **(CAL if j % 2 else LETRA))


def plano_sonar(t):
    d = t - SONAR; e = d - 1.05; c = Cam(0, 0, 1.0 + .06 * d, .02 * sen(t * 26) * ss(.2, 1., d)); pieza(c, caja(-900, -1300, 900, 1300), hx("#24305E"), 0); [pieza(c, circ(-460 + 184 * i, y, 13, 14), hx("#46589A"), 5) for i in range(6) for y in (-560, 360)]; [linea(c, V((-900, y), (900, y)), 22, hx("#34437C")) for y in (-600, 400)]
    X, Y, R = 170, -250, 285; pieza(c, circ(X, Y, R + 34, 60), hx("#8894B8"), 13); pieza(c, circ(X, Y, R, 60), hx("#0C4A3A"), 9); [linea(c, np.vstack([circ(X, Y, R * k, 50), circ(X, Y, R * k, 50)[:1]]), 5, hx("#2FB88A")) for k in (.33, .66)]; linea(c, V((X - R, Y), (X + R, Y)), 5, hx("#2FB88A")); linea(c, V((X, Y - R), (X, Y + R)), 5, hx("#2FB88A")); a = t * 7; pieza(c, np.vstack([[(X, Y)], circ(X, Y, R * .97, 16, a - .7, a)]), hx("#3FD98A"), 0, centro=(X, Y))
    for i in range(15):                    # donde tendría que haber submarinos, camarones
        q = pop(d - .08 - .055 * i, 18); an = i * 2.4; h = R * .80 * math.sqrt((i + .6) / 15); q > 0 and camaron(c, X + h * cos(an), Y + h * sen(an), 27 * q, t + i, pz=.9, abre=.9 * ((t * 3 + i * .4) % 1 < .6), gorro=0., lado=1 if i % 2 else -1, boca=.5)
    lo = ss(.35, .9, d); persona(c, -170, 210, 200, 3, t, boca=.3 + .7 * lo, mx=cos(t * 19) * lo + .6 * (1 - lo), my=sen(t * 19) * lo - .7 * (1 - lo), ab=1.25, pup=.36, giro=.09 * sen(t * 31) * lo)
    f = lambda P: rot(np.asarray(P, float) * 200, .09 * sen(t * 31) * lo) + (-170, 210); linea(c, f(circ(0, -.05, 1.10, 24, pi + .1, 2 * pi - .1)), 46); linea(c, f(circ(0, -.05, 1.10, 24, pi + .1, 2 * pi - .1)), 26, hx("#46507A")); [pieza(c, f(caja(s * 1.02 - .20, -.30, s * 1.02 + .20, .36, .15)), ROJO, 11) for s in (-1, 1)]
    for s in (-1, 1):
        for j in range(3): u = (t * 3 + j / 3) % 1; p = f(V((s * (1.35 + .55 * u), .02)))[0]; linea(c, circ(p[0] - s * 30, p[1], 40 + 40 * u, 10, -.8 if s > 0 else pi - .8, .8 if s > 0 else pi + .8), 13 * (1 - u) + 3, AMA)
    cerrar(t, sac=.004 + .010 * lo, fl=destello(d, .04)); letra("¡CLAC CLAC CLAC!", 90, 540, 320, pop(d - .12) * (1 + .06 * sen(t * 45)), .03 * sen(t * 33), sale(e, -.05, .02), **CAL); letra("¡BASTA!", 200, 540, 320, pop(e), -.06 + .03 * sen(t * 40), **LETRA)


def plano_robo(t):
    d = t - ROBO; e = d - .55; c = Cam(0, 0, 1.02 + .05 * d, .02 * sen(d * 5)); mar(c, t, 330); alga(c, 430, 380, 520, t); s = e > 0; hu = 1 - math.exp(-max(0, e) * 5); ti = 14 * sen(t * 60) * (not s) * (d > .1)
    camaron(c, -200 + ti - 30 * hu, 110, 200, t, pz=.80, ang=-.10, sin=s, mano=(.98 + .10 * ss(.1, .5, d), .52), ab=1.25, pup=.36 if s else .45, susto=1., boca=.9 if not s else -1., mx=.9, gorro=1. if not s else 1 - .5 * rebote(e, 10, 3), sx=1 + .05 * ss(.1, .5, d) * (not s))
    X = 330 + 700 * max(0, e) ** 1.4 + ti; Yp = -10 - 260 * max(0, e); 
    if s: pinza(c, X - 330 + 40, Yp + 200 - 40, 165, -.15 + .5 * sen(t * 20), .5 + .5 * sen(t * 40))
    pez(c, X, Yp + 30, 150, t, hx("#B78CFF"), -1 if not s else 1, mx=.9 if not s else -.8, enojo=1., boca=.5, ab=.9)
    if s:
        for i in range(6): a = -1.0 + i * .42; v = 1 - math.exp(-e * 6); linea(c, V((-50 + 70 * cos(a) + 120 * v * cos(a), 230 + (70 + 120 * v) * sen(a)), (-50 + (130 + 150 * v) * cos(a), 230 + (130 + 150 * v) * sen(a))), 18 * math.exp(-e * 5) + 1, BLA)
    cerrar(t, sac=.020 * math.exp(-max(0, e) * 7) * s, fl=destello(d, .04) if not s else destello(e, .03)); letra("¡PLOP!", 230, 540, 350, pop(e), -.08, **CAL)


def plano_otra(t):
    d = t - OTRA; T = (.12, .38, .64); n = sum(d > a for a in T); u = max([a for a in T if d > a], default=9); f = d - u; s = .24 + sum(ss(a, a + .09, d) for a in T) * .22 + .06 * rebote(f, 18, 5) * (n > 0); g = d - .84; c = Cam(0, 0, 1.03 + .05 * d, .02 * sen(d * 5)); mar(c, t, 330, rayos=1. + 2 * (n > 2), ce=(60, 60))
    camaron(c, -190, 100, 210, t, sin=True, chica=s, mano2=(1.02, .50), ang2=-.22 - .25 * (n > 2), abre2=.2 + .8 * abs(sen(t * 14)) * (n > 2), ab=1.25 if n < 3 else .6, enojo=1. * (n > 2), susto=1. * (n < 3), boca=.3 + .2 * n, mx=.9, my=.2, gorro=1.)
    if g > 0: q = pop(g, 14); p = V((-190 + 210 * .62, 100 + 210 * .66))[0]; pinza(c, p[0], p[1], 70 * q, .75, .5 + .5 * sen(t * 20), False, 6); flechita(c, V((p[0] + 20, p[1] + 190))[0], pop(g - .08), pi, .62)
    cerrar(t, sac=.014 * math.exp(-f * 9) * (n > 0), fl=destello(d, .04)); letra(("", "¡PUF!", "¡PUF!", "¡PISTOLÓN!")[n], (1, 170, 215, 152)[n], 540, 350, pop(f + .01) if n else 0, (0, .06, -.07, -.04)[n], **CAL); letra("(al cambiar el caparazón)", 52, 540, 480, pop(d - .74), 0, **LETRA)


def plano_final(t):
    d = t - FINAL; e = t - FIN + .42
    if e > 0: plano_gancho(t - FIN); return
    z = 1.0 + .04 * d; c = Cam(20, 40, z, .015 * sen(d * 4)); mar(c, t, 330, rayos=.35, ce=(0, 60)); hu = ss(.62, .85, d)
    alga(c, -430, 380, 620, t); alga(c, 450, 360, 470, t, hx("#5FCB7E")); alga(c, -330, 420, 330, t, hx("#5FCB7E"))
    for i, (x, y, r, col) in enumerate(((330, -330, 105, hx("#B78CFF")), (380, -60, 120, hx("#7BE07B")), (170, -480, 92, hx("#FFD23F")))): pez(c, x + 900 * hu + 5 * sen(t * 50 + i), y, r, t, col, -1 if d < .55 else 1, mx=.9 if d < .55 else -.9, ab=1.25, pup=.30, boca=.7, sx=1 + .3 * hu)
    camaron(c, -105, 125, 208, t, pz=.80, ang=-.18, mano=(.95, .58), ab=.52, enojo=1., boca=.05 if d > .5 else .6, mx=.9, my=-.3, abre=.9 * abs(sen(d * 9)) * (d < .7), gorro=1.)
    cerrar(t, vel=.3 * hu, fl=destello(d, .04)); letra("¡RAJEMOS!", 170, 540, 350, pop(d - .50), -.05, **LETRA)


PL = [(0, plano_gancho), (SOLC, plano_solc), (DEDO, plano_dedo), (GYM, plano_gym), (RAP, plano_rapido), (CLAC + .30, plano_multa), (BURB, plano_burbuja), (APLA, plano_aplasta), (CALOR, plano_calor), (SOL, plano_sol), (ENTERA, plano_entera), (GOLPE, plano_golpe), (GUERRA, plano_guerra), (SONAR, plano_sonar), (ROBO, plano_robo), (OTRA, plano_otra), (FINAL, plano_final)]


def cuadro(t):
    [p for a, p in PL if t >= a - 1e-6][-1](t); E.subtitulo(t); return np.frombuffer(E.sal.read(components=3), "u1").reshape(H, W, 3)[::-1]


if __name__ == "__main__" and sys.argv[1] == "prueba":
    for x in sys.argv[3:]: Image.fromarray(cuadro(float(x))).resize((540, 960)).save(f"{sys.argv[2]}/{float(x):05.2f}.jpg", quality=88)
elif __name__ == "__main__" and sys.argv[1] == "tramo":
    import subprocess; q0, q1 = (round(float(x) * FPS) for x in sys.argv[3:5]); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "16M", "-bufsize", "32M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(cuadro(q / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
