"""Corto "Si lo oliste, ya lo tenés adentro", en dibujo animado y a ritmo de gag. Usa los personajes de terron.py y corto.py.
python pedo.py voz <narracion.wav> | prueba <carpeta> t... | tramo <mp4> desde hasta"""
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
        p = s.split(); l = np.cumsum([0] + [len(w) + 1 + 5 * w.startswith("40") for w in p]); l = l / l[-1] * (b - a); c = []
        for k, w in enumerate(p):
            if c and len(" ".join(v[0] for v in c) + " " + w) > 24: out.append(c); c = []
            c.append((w, t + l[k], t + l[k + 1]))
        out.append(c)
    json.dump(out, open(f"{B}/pedo_tiempos.json", "w"), ensure_ascii=False); x /= abs(x).max() / .95
    with wave.open(f"{B}/pedo_voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32000).astype("<i2").tobytes())
    print([(round(c[0][1], 2), " ".join(w[0] for w in c)) for c in out]); sys.exit()

import terron as Q, corto as K, escenas as E, gl
from gl import W, H
from PIL import Image
from corto import ss, hx, mez, pop, sale, rebote, trazo, forma, estrella, TINTA, lz, ORO, AMA, ROJO, NAR, TUR, VIO, BLA, fondo, cerrar, destello, Cam, pieza, linea, circ, letra, neo
from terron import gente, bolas, iris
E.SUB[:] = [[tuple(w) for w in g] for g in json.load(open(f"{B}/pedo_tiempos.json"))]; E._sub.clear()
PEDO, PEDO2, PEDO3, MOC, CARNE, OSC = hx("#A6DB4F"), hx("#D3F28A"), hx("#6FA82E"), hx("#E8D24E"), hx("#FF9FA8"), hx("#5A1838")
V = lambda *p: np.array(p, float); sen, cos, pi = math.sin, math.cos, math.pi


def rot(P, a): k, s = cos(a), sen(a); return np.asarray(P, float) @ np.array([[k, s], [-s, k]])
def caja(x0, y0, x1, y1, r=0.):
    if not r: return V((x0, y0), (x1, y0), (x1, y1), (x0, y1))
    return np.vstack([circ(x1 - r, y1 - r, r, 8, 0, pi / 2), circ(x0 + r, y1 - r, r, 8, pi / 2, pi), circ(x0 + r, y0 + r, r, 8, pi, 1.5 * pi), circ(x1 - r, y0 + r, r, 8, 1.5 * pi, 2 * pi)])
def curva(P, n=14):
    """Curva suave que pasa por los puntos."""
    P = np.asarray(P, float); q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); u = np.linspace(0, 1, n, endpoint=False)[:, None]; o = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]): o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3))
    return np.vstack(o + [P[-1:]])
def tubo(c, P, w, col, borde=8.): P = curva(P); linea(c, P, w + 2 * borde); linea(c, P, w, col)


# ------------------------------------------------------------ personajes
_NAR = np.array([(-.13, -1.05), (-.24, -.55), (-.34, -.15), (-.62, .05), (-.74, .38), (-.56, .66), (-.28, .66), (0, .80), (.28, .66), (.56, .66), (.74, .38), (.62, .05), (.34, -.15), (.24, -.55), (.13, -1.05)])
def nariz(c, x, y, r, piel, ab=1., giro=0., sx=1., sy=1., w=8, dentro=OSC, alas=True):
    """Nariz de frente; `ab` abre los agujeros."""
    f = lambda P: rot(np.asarray(P) * (r * sx, r * sy), giro) + (x, y); som = mez(piel, hx("#B0446A"), .35)
    P = curva(np.vstack([_NAR, _NAR[:1]])); pieza(c, f(P), piel, w, centro=tuple(f(V((0, .2)))[0])); pieza(c, f(circ(-.10, -.02, .11, 20, ry=.30)), mez(piel, BLA, .65), 0)
    for s in (-1, 1): pieza(c, f(circ(s * .32, .42, .165 * ab ** .5, 26, ry=.125 * ab)), dentro, w * .6)
    for s in (-1, 1): alas and linea(c, f(curva(V((s * .50, .04), (s * .41, .12), (s * .40, .22)))), w * .6, som)


def ceja(c, x, y, l, a, w): linea(c, rot(V((-l, 0), (l, 0)), a) + (x, y), w)


# piel, pelo, ropa
TIPO = [(hx("#FFD2AE"), hx("#D9482F"), hx("#7D5BE0")), (hx("#E9A878"), hx("#3A2440"), hx("#3FA9F0")), (hx("#9A6344"), hx("#2B1B2E"), hx("#FF9A3C")), (hx("#FFC59A"), hx("#5B3426"), hx("#46507A")), (hx("#6E4330"), hx("#241528"), hx("#FF5F8A")), (hx("#FFDDBE"), hx("#FF8A3C"), hx("#2FB88A"))]
def persona(c, x, y, r, tipo, t, verde=0., boca=0., mx=0., my=0., ab=1., enojo=0., nz=1., brazo=None, sx=1., sy=1., giro=0., infla=0., pup=.5):
    """Cabezón con nariz. (x, y): centro de la cabeza. boca: -1 cerrada con asco, 0 neutra, 0 a 1 abierta. brazo: punto al que señala."""
    pi_, pe, ro = TIPO[tipo]; pl = mez(pi_, hx("#9BD35A"), .75 * verde); f = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y); w = max(5, r * .045); g = lambda px, py: tuple(f(V((px, py)))[0])
    cu = curva(V((-.35, .75), (-.95, 1.05), (-1.12, 1.9), (-1.1, 4.5), (1.1, 4.5), (1.12, 1.9), (.95, 1.05), (.35, .75), (-.35, .75)), 8); pieza(c, f(cu), ro, w, centro=g(0, 2))
    if tipo == 3: pieza(c, f(V((-.35, .85), (0, 1.35), (.35, .85))), BLA, w * .7); pieza(c, f(V((-.10, 1.1), (.10, 1.1), (.17, 2.1), (0, 2.35), (-.17, 2.1))), ROJO, w * .7)
    if tipo == 5: pieza(c, f(V((-.12, 1.05), (.12, 1.05), (.12, 4.4), (-.12, 4.4))), BLA, w * .5)
    if tipo == 0: pieza(c, f(circ(0, -1.22, .40, 30)), pe, w); pieza(c, f(curva(V((-.92, .35), (-1.02, -.4), (-.6, -1.05), (0, -1.2), (.6, -1.05), (1.02, -.4), (.92, .35), (0, .6), (-.92, .35)), 8)), pe, w)
    if tipo == 4: a = np.linspace(0, 2 * pi, 90, endpoint=False); q = 1.22 + .13 * np.abs(np.sin(a * 5.5)); pieza(c, f(np.stack([q * np.cos(a) * .98, q * np.sin(a) * .95 - .28], 1)), pe, w, centro=g(0, -.3))
    for s in (-1, 1):
        pieza(c, f(circ(s * .84, .02, .20, 22)), pl, w)
        if tipo in (0, 4): pieza(c, f(circ(s * .90, .33, .10, 16)), ORO, w * .6)
    a = np.linspace(0, 2 * pi, 56, endpoint=False); cb = np.stack([(.82 + .16 * infla * np.exp(-((np.sin(a) - .45) / .4) ** 2)) * np.cos(a), .96 * np.sin(a)], 1); pieza(c, f(cb), pl, w)
    for s in (-1, 1): pieza(c, f(circ(s * (.56 + .1 * infla), .36, .17, 20, ry=.12)), mez(pl, hx("#FF5F7A"), .5 * (1 - .8 * verde)), 0)
    if tipo == 0: pieza(c, f(curva(V((-.80, -.22), (-.62, -.80), (0, -1.0), (.62, -.80), (.80, -.22), (.35, -.62), (-.1, -.60), (-.5, -.42), (-.80, -.22)), 8)), pe, w, centro=g(0, -.8))
    if tipo == 3: pieza(c, f(curva(V((-.84, -.12), (-.88, -.70), (-.3, -1.12), (.5, -1.06), (.88, -.6), (.84, -.12), (.62, -.52), (-.35, -.66), (-.62, -.45), (-.84, -.12)), 8)), pe, w, centro=g(.05, -.85))
    if tipo == 2: pieza(c, f(np.vstack([circ(0, -.42, .86, 26, pi, 2 * pi, ry=.72)])), ROJO, w, centro=g(0, -.7)); pieza(c, f(caja(-.95, -.56, .95, -.36, .1)), hx("#C22F4F"), w)
    if tipo == 5: pieza(c, f(V((-.80, -.25), (-.98, -.95), (-.55, -.86), (-.38, -1.38), (-.02, -.98), (.30, -1.42), (.50, -.90), (.96, -1.0), (.80, -.25), (.45, -.55), (.1, -.42), (-.3, -.60))), pe, w, centro=g(0, -.78))
    # ojos, cejas, nariz y boca
    for s in (-1, 1):
        ry = .23 * max(.10, ab); pieza(c, f(circ(s * .30, -.18, .21, 26, ry=ry)), BLA, w * .75)
        if ab > .25: q = (s * .30 + mx * .085, -.18 + my * .085 * ab); pieza(c, f(circ(*q, .21 * pup, 18)), TINTA, 0); pieza(c, f(circ(q[0] - .03, q[1] - .04, .035, 10)), BLA, 0)
        ceja(c, *g(s * .31, -.50 - .10 * (ab > 1.1) + .05 * enojo), .17 * r, giro + s * (-.42 * enojo if enojo else .22 * (ab > 1.1) - .0), w * 1.5)
    if tipo == 3:
        for s in (-1, 1): P = f(circ(s * .31, -.18, .285, 28)); linea(c, np.vstack([P, P[:1]]), w * .8)
        linea(c, f(V((-.05, -.18), (.05, -.18))), w * .8)
    nx = .24 * nz; nariz(c, *g(0, .15), r * nx, mez(pl, hx("#FF7F7F"), .30), 1 + .4 * (nz > 1.2), giro, w=max(4, r * nx * .08), alas=False)
    yb = .60 + .05 * (nz - 1)
    if tipo == 1:
        for s in (-1, 1): pieza(c, f(curva(V((0, .44), (s * .25, .38), (s * .52, .56), (s * .58, .44), (s * .42, .66), (s * .18, .60), (0, .54), (0, .44)), 6)), pe, w * .6, centro=g(s * .25, .5))
        yb += .10
    if boca < 0: P = np.linspace(-.24, .24, 26); linea(c, f(np.stack([P, yb + .035 * np.sin(P * 38 + t * 22) * -boca], 1)), w)
    elif boca < .06: linea(c, f(V((-.13, yb), (.13, yb))), w)
    else: pieza(c, f(circ(0, yb + .05 * boca, .10 + .15 * boca, 26, ry=.03 + .24 * boca)), OSC, w * .7); boca > .4 and pieza(c, f(circ(0, yb + .16 * boca, .15 * boca, 18, ry=.09 * boca)), hx("#FF6F86"), 0)
    if brazo is not None: dedazo(c, g(.72 if brazo[0] > x else -.72, 1.5), brazo, r, pl, ro)


def dedazo(c, a, b, r, piel, ropa):
    """Brazo que señala de `a` hacia `b`."""
    a, b = np.array(a), np.array(b); u = (b - a) / np.linalg.norm(b - a); an = math.atan2(u[1], u[0]); w = r * .05; linea(c, V(a, b - u * r * .3), r * .42 + 2 * w); linea(c, V(a, b - u * r * .3), r * .42, ropa); f = lambda P: rot(np.asarray(P) * r, an) + b
    pieza(c, f(caja(.10, -.24, .66, -.04, .10)), piel, w); pieza(c, f(caja(-.36, -.27, .24, .27, .2)), piel, w)
    for i in range(3): linea(c, f(V((.04, -.02 + .10 * i), (.20, -.02 + .10 * i))), w * .7)


def nube(c, x, y, r, t, gesto="risa", mx=0., my=0., sx=1., sy=1., giro=0., mira=1., fase=0.):
    """El pedo: nubecita verde con cara de culpable."""
    a = np.linspace(0, 2 * pi, 110, endpoint=False); q = .80 + .26 * np.abs(np.sin(a * 3.5 + .35 * np.sin(t * 5 + fase) + fase)); P0 = np.stack([q * np.cos(a) * 1.10, q * np.sin(a) * .92], 1); f = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y); w = max(2, r * .05)
    pieza(c, f(P0), PEDO3, w, centro=(x, y)); pieza(c, f(P0 * .90 + (-.04, -.06)), PEDO, 0, centro=(x, y)); pieza(c, f(circ(-.42, -.52, .20, 20, ry=.11)), PEDO2, 0)
    for s in (-1, 1):
        ry = .23 * (1. if gesto != "risa" else .62); pieza(c, f(circ(s * .30, -.10, .22, 24, ry=ry)), BLA, w * .8); pieza(c, f(circ(s * .30 + .09 * mx, -.10 + .07 * my, .11, 16)), TINTA, 0); e = {"risa": -.25, "susto": .38, "culpa": .34}[gesto]; ceja(c, *f(V((s * .31, -.42)))[0], .17 * r, giro + s * e, w * 1.3); pieza(c, f(circ(s * .58, .16, .12, 16, ry=.08)), hx("#F2A65A"), 0)
    if gesto == "risa": pieza(c, f(np.vstack([circ(0, .20, .27, 20, 0, pi, ry=.30 + .05 * sen(t * 30))])), OSC, w * .8, centro=tuple(f(V((0, .28)))[0])); pieza(c, f(circ(0, .38, .13, 14, ry=.07)), hx("#FF6F86"), 0)
    elif gesto == "culpa": P = np.linspace(-.2, .2, 20); linea(c, f(np.stack([P, .30 + .03 * np.sin(P * 40 + t * 20)], 1)), w)
    else: pieza(c, f(circ(0, .34, .16, 20, ry=.20)), OSC, w * .8)


def vaho(c, x, y, h, t, n=3, sep=60, col=PEDO, w=13):
    """Olor: rayitas onduladas que suben."""
    for i in range(n):
        u = np.linspace(0, 1, 18); P = np.stack([x + (i - (n - 1) / 2) * sep + .16 * h * np.sin(u * 7 - t * 9 + i * 2), y - h * (u + .12 * sen(t * 4 + i))], 1); linea(c, P, w + 8); linea(c, P, w, col)


def mole(x, y, r, t, boca=.3, giro=0., mx=0., my=0., par=0., lentes=0., brazos=None, sx=1., sy=1., col=PEDO, hs=True, k=0):
    """El gas que huele: un azufre con dos hidrógenos. En píxeles de pantalla. lentes: 0 a 1 (bajan a la cara)."""
    u = Cam(0, 0, 1.); f = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x - 540, y - 960); w = max(3., r * .06)
    if brazos is not None:
        for s in (-1, 1): a = brazos + .18 * sen(t * 17 + k + s); tubo(u, f(V((s * .7, .1), (s * 1.15, .1 - .35 * a), (s * 1.30, .1 - 1.05 * a))), r * .15, col, w * .8)
    if hs:
        for s in (-1, 1): p = f(V((s * .82, .78)))[0] + (540, 960); bolas(0, p[0], p[1], r * .46, hx("#FFF6EC"), t, cara=0., rot=giro)
    bolas(0, x, y, r, col, t, boca=boca, rot=giro, mx=mx, my=my, par=par, sx=sx, sy=sy)
    if lentes > 0:
        dy = -.14 - 1.9 * (1 - lentes); linea(u, f(V((-.9, dy - .06), (.9, dy - .06))), w * 1.6)
        for s in (-1, 1): pieza(u, f(V((s * .05, dy - .20), (s * .70, dy - .20), (s * .66, dy + .10), (s * .46, dy + .26), (s * .22, dy + .24), (s * .08, dy + .06))), TINTA, w); pieza(u, f(V((s * .38 - .17, dy - .13), (s * .38 - .02, dy - .13), (s * .38 - .13, dy + .10), (s * .38 - .24, dy + .05))), hx("#7C6BD8"), 0)


# ------------------------------------------------------------ el ascensor
GEN = [(-335, -215, 150, 1), (15, -300, 158, 3), (345, -205, 150, 4), (-190, 105, 165, 0), (150, 150, 128, 2)]        # x, y, tamaño, quién es
def cabina(c, t, piso="7", luz=1.):
    b = lambda a: mez(hx("#2A1C5A"), hx(a), luz); pieza(c, caja(-900, -1300, 900, 1300), b("#7F93D9"), 0)
    for i in range(-4, 5): pieza(c, caja(i * 190 - 86, -720, i * 190 + 86, 560, 16), b("#93A8EA" if i % 2 else "#A3B7F3"), 6)
    pieza(c, V((-900, 560), (900, 560), (1200, 1300), (-1200, 1300)), b("#4B3F9E"), 9); linea(c, V((-900, 60), (900, 60)), 34); linea(c, V((-900, 60), (900, 60)), 20, b("#E8EDFF")); pieza(c, caja(-900, -1300, 900, -745), b("#5A66B8"), 9)
    for i in (-1, 0, 1): pieza(c, caja(i * 330 - 120, -840, i * 330 + 120, -785, 24), b("#FFF3B8"), 7)
    for s in (-1, 1): pieza(c, caja(s * 560 - 70, -1300, s * 560 + 70, 1300), b("#C9D3FA"), 10); linea(c, V((s * 520, -1300), (s * 520, 1300)), 7, b("#8C9AD6"))


def elenco(c, t, cada, nx=395, con_neo=1., cuadro=None, giro_neo=0.):
    """cada(i) devuelve los gestos de la persona i."""
    for i, (x, y, r, k) in enumerate(GEN): d = dict(cada(i)); dx, dy = d.pop("dx", 0), d.pop("dy", 0); persona(c, x + dx, y + dy + 5 * sen(t * 5 + i * 2), r, k, t, **d)
    if con_neo: p = c([(nx, 520)])[0]; neo("J", cuadro if cuadro else 47.6 * 24 + (t * 14) % 40, p[0], p[1], 285 * c.z, .05 * sen(t * 6) + giro_neo + c.g)


def plano_ascensor(t):
    """t negativo: el instante anterior al ruido, con el que cierra y vuelve a empezar el video."""
    e = max(0, t); q = pop(t + .12, 15) if t > -.05 else 0.; z = 1.02 + .10 * e; c = Cam(0, -40, z, .012 * sen(t * 3)); cabina(c, t); sus = ss(.02, .16, t)
    def cada(i): s = ss(.05 + .06 * i, .14 + .06 * i, t); return dict(ab=1 + .35 * s, my=.9 * s * (1 if i < 3 else .2), mx=(.8 if GEN[i][0] < -100 else -.8 if GEN[i][0] > 200 else -.2) * s + .9 * (1 - s) * sen(t * 2 + i * 2.4), boca=-1. if s > .5 else 0., verde=.55 * ss(.5, 1.3, t - .06 * i), nz=1 + .25 * s * sen(t * 26 + i), dy=-26 * sus * math.exp(-e * 5), pup=.5 - .16 * s)
    elenco(c, t, cada, cuadro=(28.2 if t < .1 else 47.6) * 24)
    if q > 0:
        x, y = -15 + 70 * sen(e * 3.2), 330 - 160 * e; vaho(c, x, y - 60, 130 * q, t, 3, 90); nube(c, x, y, 205 * q * (1 + .08 * e), t, "culpa" if t < .80 else "risa", mx=.9 * sen(e * 8) * (t < .8), my=-.3, sy=1 + .06 * sen(t * 34) * (t > .8), sx=1 - .05 * sen(t * 34) * (t > .8))
    cerrar(t, sac=.022 * math.exp(-e * 7) * (t > 0), vel=.6 * math.exp(-e * 12) * (t > 0)); letra("¡PRRRT!", 215, 540, 330, pop(t + .10) * (1 + .05 * sen(t * 40) * math.exp(-e * 2)), -.08 + .05 * sen(t * 45) * math.exp(-e * 3), sale(t, .72, .85), dentro="#EAFFB0", fuera="#5E9A22")


def plano_nariz(t):
    d = t - NARIZ; e = t - ENTRA; k = ss(HUECO, HUECO + .92, t); inh = ss(ENTRA - .35, ENTRA, t) * sale(t, ENTRA + .5, ENTRA + .8); z = math.exp((.10 * d) * (1 - k) + 3.35 * k); tx, ty = -66, 118; c = Cam(tx * ss(0, .5, k), ty * ss(0, .5, k) - 40 * (1 - k), z, .03 * sen(d * 4) * (1 - k)); fondo(lz, c1=hx("#7A4FD0"), c2=hx("#2FB7D6"), c3=BLA, t=t, modo=1., giro=t * (.6 + 4 * inh), ce=(0, 60))
    bi = sen(t * 40) * .5; ve = ss(ENTRA + .15, ENTRA + .7, t); persona(c, 0, -40, 480, 5, t, verde=ve, boca=-1. if e < .1 else .55 * math.exp(-max(0, e - .1) * 5) - (1. if e > .5 else 0), my=1., mx=0 if e < .1 else (.6 * bi if e < .6 else 0), ab=1.25 + .2 * rebote(e, 14, 4) * (e > 0), nz=1.55 + .30 * inh + .12 * rebote(e, 20, 5) * (e > 0), infla=.9 * ss(ENTRA - .1, ENTRA + .1, t) * sale(t, 2.8, 3.1), sy=1 + .05 * rebote(e, 16, 4) * (e > 0), pup=.40)
    if e < 0:                              # la nube se estira y entra partida en dos
        u = ss(NARIZ + .28, ENTRA, t); y = 560 - 60 * sen(d * 9) * (1 - u); a = 1 - u
        if u < .55: nube(c, 170 * sen(d * 5) * (1 - u), y - 230 * u, 185 * (1 - .5 * u), t, "risa", my=-1, sx=1 - .6 * u, sy=1 + 1.5 * u)
        for s in (-1, 1):
            if u > .25:
                for j in range(7): v = (j / 7 + t * 3) % 1; p = V((s * (160 * (1 - v) ** 1.5 + 64), 520 - 385 * v))[0]; pieza(c, circ(*p, (34 * (1 - v) + 9) * ss(.25, .5, u), 18), PEDO, 5)
    if e > .55: vaho(c, 0, -470, 150 * ss(.55, .8, e) * (1 - k), t, 3, 170)
    cerrar(t, sac=.024 * math.exp(-max(0, e) * 7) * (e > 0) + .006 * inh * (e < 0), vel=.9 * inh * (e < 0) + 1.0 * k * (1 - k) * 2, fl=destello(d, .03)); letra("¡ADENTRO!", 160, 540, 330, pop(e) * (1 + .05 * e), -.06 + .03 * sen(t * 30) * math.exp(-max(0, e) * 3), sale(t, HUECO, HUECO + .12)); letra("¡SNIIIF!", 150, 540, 330, pop(t - ENTRA + .5), .06 + .03 * sen(t * 40), sale(t, ENTRA - .06, ENTRA), dentro="#FFFFFF", fuera="#2D7FE0")


def plano_salto(t):
    """Trampolín: los pedacitos entran de cabeza."""
    d = t - SALTO; c = Cam(0, 0, 1 + .05 * d, .03 * sen(d * 3)); fondo(lz, c1=hx("#FF9A5A"), c2=hx("#C2508F"), c3=AMA, t=t, modo=1., giro=t * 1.4, ce=(0, -560)); nariz(c, 0, -640, 640, hx("#FFB58E"), 1.25 + .12 * sen(d * 22), sx=1.05, sy=.9 + .02 * sen(d * 22), w=14)
    P = lambda s, u: V((s * (420 - 215 * u ** 1.2), 620 - 1000 * u - 260 * u * (1 - u)))[0]; hun = 0.; L = []
    for i in range(9):
        t0 = -.25 + .20 * i; u = (d - t0) / .62; s = -1 if i % 2 else 1
        if 0 < u < 1: L.append((u, s, i))
        if abs(d - t0) < .12: hun = 1 - abs(d - t0) / .12
    for s in (-1, 1):
        for x in (-130, 130): linea(c, V((s * 400 + x, 640), (s * 400 + x * 1.2, 830)), 18)
        a = np.linspace(-1, 1, 20); linea(c, np.stack([s * 400 + a * 165, 640 + 40 * hun * (1 - a ** 2)], 1), 40); linea(c, np.stack([s * 400 + a * 160, 640 + 40 * hun * (1 - a ** 2)], 1), 22, TUR)
    for u, s, i in L: p = c([P(s, u)])[0]; mole(p[0], p[1], 118 * (1 - .52 * ss(.6, 1, u)), t, .85, giro=s * -(pi * ss(.15, .6, u) + .12 * sen(t * 18)), brazos=1., my=.5, k=i, sx=1 - .12 * sen(u * pi), sy=1 + .14 * sen(u * pi))
    cerrar(t, vel=.5 * math.exp(-d * 9), fl=destello(d, .05)); letra("¡YUJU!", 170, 330, 950, pop(d - .12), -.12 + .05 * sen(t * 20), sale(d, .62, .70), dentro="#FFFFFF", fuera="#E0622D"); letra("¡DE CABEZA!", 128, 540, 1090, pop(d - .72), .05)


def plano_tunel(t):
    """Tobogán de la nariz, desde arriba del pedacito."""
    d = t - TUNEL; v = 13 * d + 2.5 * d * d; X = lambda z: 1.05 * sen(z * .30) + .5 * sen(z * .13 + 1); Y = lambda z: .55 * sen(z * .21 + .7); cx, cy = X(v), Y(v); fondo(lz, c1=OSC, c2=OSC, c3=OSC, t=t, modo=0.); u = Cam(0, 0, 1., .30 * sen(v * .16)); n0 = math.floor(v) + 1; pr = lambda x, y, z: V(((x - cx) * 620 / (z - v), (y - cy) * 620 / (z - v)))[0]; cols = [hx(a) for a in ("#FF8FA0", "#F77A92", "#FFA3AC", "#F2708A")]
    for j in range(30, -1, -1):
        z = n0 + j
        if z - v < .12: continue
        fz = min(1, (z - v) / 26); r = 2.1 * 620 / (z - v); p = pr(X(z), Y(z), z); col = mez(cols[z % 4], OSC, fz ** .6)
        if j == 30: pieza(u, circ(*p, r, 40), OSC, 0)
        z2 = max(z - 1, v + .10);          # la pared entre este corte y el anterior
        p2 = pr(X(z2), Y(z2), z2); r2 = 2.1 * 620 / (z2 - v)
        for m in range(14):
            a0, a1 = m * 2 * pi / 14, (m + 1) * 2 * pi / 14 + .01; A = lambda q, rr, a: (q[0] + rr * cos(a), q[1] + rr * sen(a)); pieza(u, V(A(p, r, a0), A(p, r, a1), A(p2, r2, a1), A(p2, r2, a0)), mez(col, hx("#FFD0C8") if m in (3, 4) else OSC, .30 if m in (3, 4) else .22 * (m % 2)), 0)
        if z % 3 == 0:                     # pelos de la nariz
            for m in range(4): a = z * 1.3 + m * 1.6; b = p + r * V((cos(a), sen(a)))[0]; pu = p + r * .52 * V((cos(a + .5 + .1 * sen(t * 9 + m)), sen(a + .5 + .1 * sen(t * 9 + m))))[0]; me = (b + pu) / 2 + r * .10 * V((-sen(a), cos(a)))[0]; linea(u, curva(V(b, me, pu)), np.linspace(.05 * r, .008 * r, 29), hx("#4A1C3A"))
        for i in range(8):                 # los demás pedacitos
            zi = v + 2.1 + 1.45 * i + .4 * sen(t * 3 + i * 2)
            if z - 1 <= zi < z: a = 1.57 + .95 * sen(t * 2.6 + i * 1.9); q = pr(X(zi) + 1.35 * cos(a), Y(zi) + 1.35 * sen(a), zi); q = u([q])[0]; R = .62 * 620 / (zi - v); mole(q[0], q[1], R, t, .9, giro=a - 1.57 + u.g + .2 * sen(t * 9 + i), brazos=1., mx=.4 * sen(t * 5 + i), my=-.3, k=i * 2)
    cerrar(t, vel=.75 + .3 * sen(d * 6), fl=destello(d, .04)); letra("¡WIIIIIII!", 200, 540, 340, pop(d - .12) * (1 + .06 * sen(t * 26)), .10 * sen(t * 7), sale(t, MOCO - .15, MOCO), dentro="#FFFFFF", fuera="#E0407A")


_mo = [(-250, 250, 118, .08), (190, 330, 135, .30), (-40, 130, 105, .55), (330, 120, 96, .75), (-360, 480, 92, .95), (60, 520, 104, 1.1)]
def plano_moco(t):
    d = t - MOCO; c = Cam(0, 0, 1.02 + .05 * d, .03 * sen(d * 2)); fondo(lz, c1=hx("#FF8FA0"), c2=hx("#C2508F"), c3=BLA, t=t, modo=0.); X = np.linspace(-700, 700, 90); on = sum(26 * np.exp(-((X - x) / 120) ** 2) * rebote(d - t0, 13, 2.5) * (d > t0) for x, y, r, t0 in _mo); y0 = 40 + 26 * np.sin(X * .011 + t * 3) + 14 * np.sin(X * .023 - t * 4) + on
    g = 960 + 0 * X; T = -960 + 210 + 150 * np.abs(np.sin(X * .0075 + 1)) ** 3 * (1 + .2 * sen(t * 5)); pieza(c, np.vstack([np.stack([X, T], 1), [(700, -1200), (-700, -1200)]]), MOC, 13, centro=(0, -950)); pieza(c, np.vstack([np.stack([X, y0], 1), [(700, 1300), (-700, 1300)]]), MOC, 13, centro=(0, 700)); linea(c, np.stack([X[12:40], y0[12:40] + 34], 1), 15, hx("#FFF6B8")); linea(c, np.stack([X[55:62], y0[55:62] + 34], 1), 15, hx("#FFF6B8"))
    for i in range(9): x = -480 + 120 * i; y = 760 - ((t * 60 + i * 97) % 500); pieza(c, circ(x, y, 16 + 5 * (i % 3), 18), hx("#F6E886"), 5)
    for i, (x, y, r, t0) in enumerate(_mo):
        e = d - t0
        if e < -.25: continue
        if e < 0: u = 1 + e / .25; p = c([(x * (.4 + .6 * u), -1000 + (y + 1000) * u)])[0]; mole(p[0], p[1], r, t, .9, giro=9 * e, brazos=1., k=i); continue
        q = rebote(e, 15, 4); ti = max(0, sen(t * 7 + i * 2)) * (e > .4); yy = y - 34 * ti; p = c([(x, yy)])[0]
        for s in (-1, 1): ti > .15 and tubo(c, V((x + s * r * .7, yy + r * .45), (x + s * r * (.75 - .25 * ti), yy + r * 1.05), (x + s * r * .95, yy + r * 1.6)), r * (.30 - .10 * ti), hx("#F6E886"), 6)
        mole(p[0], p[1], r * c.z, t, .55 if e < .25 else .12 + .3 * ti, giro=.10 * sen(t * 9 + i), sx=1 + .30 * q, sy=1 - .32 * q + .10 * ti, brazos=.2 + .8 * ti, my=-.7, mx=.5 * sen(t * 4 + i), k=i)
        a = np.linspace(-1.25, 1.25, 30); y_ = yy + r * (.52 + .07 * np.sin(a * 9 + t * 5 + i)) + r * .55 * np.abs(a) ** 3 * .4; pieza(c, np.vstack([np.stack([x + a * r, y_], 1), circ(x, yy + r * .75, r * 1.25, 20, 0, pi, ry=r * .75)]), MOC, 0, centro=(x, yy + r)); linea(c, np.stack([x + a * r, y_], 1), 8)
        if e < .4:
            for j in range(8): a = -pi * j / 7; k = 1 - math.exp(-e * 7); pieza(c, circ(x + (r + 230 * k) * cos(a), y + (r + 200 * k) * sen(a) * .9 + 500 * e * e, 20 * (1 - e / .4) + 2, 14), MOC, 5)
    ul = max([t0 for *_, t0 in _mo if d > t0], default=9); cerrar(t, sac=.016 * math.exp(-(d - ul) * 10) if d > ul else 0, fl=destello(d, .04)); letra("¡PLAF!", 220, 540, 420, pop(d - .08), -.08 + .03 * sen(t * 25) * math.exp(-d * 2), sale(d, .8, .95), dentro="#EAFFB0", fuera="#A8821A"); letra("MOCO", 190, 540, 420, pop(d - 1.12), .06, dentro="#EAFFB0", fuera="#A8821A")


GASES = [("NITRÓGENO", hx("#6FB7FF"), -240, 165), ("HIDRÓGENO", hx("#FFB0C8"), 240, 140), ("CO2", hx("#FFC46B"), -240, 150), ("METANO", hx("#A58CF5"), 240, 160)]
def plano_inocentes(t):
    """Rueda de reconocimiento."""
    d = t - INOC; e = t - SELLO; c = Cam(0, 0, 1 + .02 * d + .05 * (1 - math.exp(-max(0, e) * 9))); pieza(c, caja(-800, -1300, 800, 1300), hx("#E9DDF7"), 0)
    for i in range(-9, 5): linea(c, V((-800, i * 105), (800, i * 105)), 4 if i % 2 else 10, hx("#B7A3DC"))
    pieza(c, V((-800, 330), (800, 330), (800, 1300), (-800, 1300)), hx("#6A54B5"), 10); pieza(c, caja(-470, -20, 470, 340), hx("#8A74D6"), 10); fl = max([math.exp(-(d - a) / .07) for a in (.95, 1.55) if d > a], default=0)
    for i, (n, col, x, r) in enumerate(GASES):
        q = pop(d - .02 - .13 * i, 17); 
        if q <= 0: continue
        y = (-235 if i < 2 else 150) - 40 * abs(sen(max(0, e) * 9 + i)) * (e > 0); s = .05 * sen(t * 6 + i * 2); u = Cam(0, 0, 1.); p = c([(x, y)])[0]; X, Y = p[0] - 540, p[1] - 960
        for m in (-1, 1): linea(u, V((X + m * 35, Y + r * .8), (X + m * 38, Y + r + 48)), 16); a = .12 * sen(t * 15 + i); pieza(u, curva(V((X + m * r * .7, Y - 10), (X + m * r * 1.35, Y - r * (.85 + a)), (X + m * r * 1.55, Y - r * .3), (X + m * r * 1.25, Y + r * .15), (X + m * r * .7, Y - 10)), 6), BLA, 6)
        bolas(0, p[0], p[1], r * q, col, t, boca=.12 if e < 0 else .5, sx=1 + s, sy=1 - s, my=-.8 if e < 0 else .1, mx=.5 * sen(t * 3 + i), par=1. * (d % 1.1 < .08))
        P = circ(X, Y - r * 1.42 - 6 * sen(t * 6 + i), r * .55, 40, ry=r * .16); P = np.vstack([P, P[:1]]); linea(u, P, 30); linea(u, P, 17, ORO)
    cerrar(t, sac=.026 * math.exp(-e * 9) * (e > 0), fl=(1, 1, 1, .85 * fl) if fl > .02 else destello(d, .03))
    for i, (n, col, x, r) in enumerate(GASES): p = c([(x, (-235 if i < 2 else 150) + r * .98)])[0]; letra(n, 58, p[0], p[1], pop(d - .10 - .13 * i), .03 * (-1) ** i, dentro="#FFFFFF", fuera="#3A2A7A")
    letra("99 %", 260, 540, 290, pop(d - .75) * (1 + .03 * sen(t * 8)), -.05, sale(t, SELLO - .1, SELLO), dentro="#FFFFFF", fuera="#2D7FE0"); k = ss(0, .10, e); e > 0 and letra("INOCENTES", 150, 540, 300, 2.6 - 1.6 * k + .06 * rebote(e - .1, 22, 6) * (e > .1), -.10, dentro="#EAFFB0", fuera="#2F9A5A")


# 40.000 partículas de verdad: 140 por fila y 286 filas (menos 40), una sola es la culpable
_G = np.array([(i - 69.5 + (j % 2) * .5 - .25, (j - 143) * .8666) for j in range(286) for i in range(140)], float); _G -= _G[int(np.argmin(np.hypot(*(_G - (0, 0)).T)))]; _G = _G[np.argsort(np.hypot(_G[:, 0], _G[:, 1] * .56))][:40000]; _gc = np.array([g[1] for g in GASES])[np.arange(40000) * 7 % 4]
def plano_culpable(t):
    d = t - CULP; k = t - ZUMO
    if k < 0:
        g = pop(d - .02, 14); e = d - .62; c = Cam(0, 0, 1.); fondo(lz, c1=hx("#1A1238"), c2=hx("#3A1F6E"), c3=BLA, t=t, modo=0.); a = .10 * sen(d * 6) * math.exp(-d * 3); pieza(c, V((-60, -1000), (60, -1000), (430 + 600 * a, 330), (-430 + 600 * a, 330)), hx("#6A4FB0"), 0); pieza(c, circ(600 * a, 330, 430, 60, ry=95), hx("#F4E7A8"), 9); vaho(c, 0, -190, 210 * ss(.7, 1., d), t, 3, 150)
        mole(540, 990 - 700 * math.exp(-d * 13), 235 * g, t, .12 if e < .1 else .28, mx=.6 * sen(d * 14) * (e < 0), lentes=ss(.30, .62, d) if d > .3 else 0, sx=1 + .12 * rebote(d - .2, 14, 5), sy=1 - .12 * rebote(d - .2, 14, 5), giro=.06 * sen(t * 4) * (e > 0)); cerrar(t, sac=.02 * math.exp(-max(0, e) * 9) * (e > 0), fl=destello(d, .03)); letra("EL CULPABLE", 142, 540, 420, pop(d - .66), -.05, fuera="#C22F4F"); return
    u = ss(0, .95, k); z = math.exp(math.log(520) * (1 - u) + math.log(7.8) * u); g = .5 * (1 - u); fondo(lz, c1=hx("#1D2A7A"), c2=hx("#1D2A7A"), c3=BLA, t=t, modo=0.); c = Cam(0, 0, z, g); P = c(_G[1:]); r = z * .47; m = (P[:, 0] > -r) & (P[:, 0] < W + r) & (P[:, 1] > -r) & (P[:, 1] < H + r); n = np.arange(1, 40000)[m]
    bolas(0, P[m, 0], P[m, 1], r, _gc[n], t, boca=np.where(n % 3, .1, .5), mx=-np.sign(P[m, 0] - 540) * .8, my=np.sign(P[m, 1] - 960) * .8, par=(np.sin(t * 2.3 + n * 1.7) > .97) * 1., rot=.1 * np.sin(t * 5 + n), cara=1. if r > 12 else 0.)
    mole(540, 960, max(r, 9), t, .28, lentes=1., hs=r > 60)
    if u > .45:
        q = ss(.45, .7, u); R = 78 + 12 * sen(t * 16); v = np.vstack([circ(0, 0, R, 40), circ(0, 0, R, 40)[:1]]); w = Cam(0, 0, 1.); linea(w, v, 26 * q); linea(w, v, 14 * q, ROJO)
    cerrar(t, vel=1.2 * u * (1 - u) * 2, fl=destello(k, .03)); letra("1 CADA 40.000", 118, 540, 400, pop(k - .30) * (1 + .03 * sen(t * 12)), -.04, dentro="#FFFFFF", fuera="#C22F4F")


_S = np.array([(i + (j % 2) * .5, j) for j in range(-9, 8) for i in range(-9, 10)], float); _S = _S[np.hypot(_S[:, 0], _S[:, 1]) > .1]; _S = _S[np.argsort(_S[:, 1], kind="stable")]
def plano_estadio(t):
    d = t - ESTAD; e = t - UNO + .12; k = ss(0, .28, e); z = math.exp(math.log(.62 + .04 * d) * (1 - k) + math.log(1.62 + .06 * max(0, e)) * k); c = Cam(0, -60 * k + 60 * (1 - k), z, .10 * (1 - k) * sen(d * 2) - .05 * k); fondo(lz, c1=hx("#3A2A9A"), c2=hx("#3A2A9A"), c3=BLA, t=t, modo=0.); a, b = 178., 205.
    n = np.arange(len(_S)); di = np.hypot(_S[:, 0], _S[:, 1]); hu = ss(.02, .30, e); P = _S * (a, b); D = _S / di[:, None]; P = P + D * (260 * np.exp(-(di - 1) * .55) * hu)[:, None]
    for j in range(-9, 8): y = j * b + 95; pieza(c, caja(-2200, y, 2200, y + b), hx("#7E63D6" if j % 2 else "#6E54C6"), 7)
    ola = np.exp(-(((_S[:, 0] * .22 - 6.5 * d + 2.2 + 3) % 4.2 - 2.1) / .55) ** 2) * (1 - hu)
    def fila(m): Z = c(P[m]); gente(Z[:, 0], Z[:, 1] - 45 * z * ola[m], 84 * z, (n[m] * .618) % 1, t, c.g + .22 * hu * np.sign(D[m, 0]) * np.exp(-(di[m] - 1) * .5), 1, 1, np.where(hu > .5, .35 * (n[m] % 2) + .1, .15 + .7 * ola[m]), np.where(hu > .5, .1, ola[m]), -np.sign(D[m, 0]) * .9 * hu, 0, (np.sin(t * 2.3 + n[m] * 1.7) > .97) * 1.)
    fila(_S[:, 1] <= 0); q = c([(0, 0)])[0]; k > .02 and vaho(c, 0, -105, 150 * k, t, 3, 62, w=10)
    gente(*q, 84 * z * (1 + .12 * k), .33, t, .06 * sen(t * 5) + c.g, 1, 1, .45 if k > .5 else .2, 1. * (hu > .5) * (.8 + .2 * sen(t * 9)), 0, .3, 0)
    if k > .5:
        for i in range(5): u_ = t * (5 + i) + i * 1.9; p = (120 * cos(u_) * (1 + .2 * i / 5), -50 + 80 * sen(u_ * 1.3 + i)); pieza(c, circ(*p, 6, 10), TINTA, 0); [pieza(c, circ(p[0] + s * 6, p[1] - 6, 5, 8), BLA, 2) for s in (-1, 1)]
        for x, y, r in ((-26, 58, 9), (20, 70, 11), (34, -22, 7), (-40, -8, 8)): pieza(c, circ(x, y, r, 12, ry=r * .7), hx("#7A5A2A"), 0)
    fila(_S[:, 1] > 0); cerrar(t, vel=1.1 * k * (1 - k) * 2, sac=.02 * math.exp(-max(0, e - .28) * 8) * (e > .28), fl=destello(d, .04)); letra("40.000 PERSONAS", 98, 540, 330, pop(d - .12), -.03, sale(e, 0, .08), dentro="#FFFFFF", fuera="#2D7FE0"); letra("¡ÉL!", 270, 540, 370, pop(e - .28), -.08 + .03 * sen(t * 28) * math.exp(-max(0, e - .28) * 3), dentro="#EAFFB0", fuera="#5E9A22")


def narizota(c, x, y, r, t, paso=0., enojo=0., mx=1., inh=0., giro=0., sirena=True, brazo=None, sy=1.):
    """La nariz detective: patitas, ojos y sirena."""
    piel = hx("#FFB58E"); f = lambda P: rot(np.asarray(P, float) * r, giro) + (x, y)
    for s in (-1, 1): a = paso * s; p0, p2 = V((s * .30, .62), (s * .30 + .35 * sen(a), 1.22 - .16 * max(0, cos(a)))); tubo(c, f(V(p0, (p0 + p2) / 2 + (.10, 0), p2)), r * .13, piel, 8); pieza(c, f(circ(p2[0] + .12, p2[1] + .04, .24, 20, ry=.13)), ROJO, 8)
    if sirena:
        l = sen(t * 24) > 0; pieza(c, f(caja(-.30, -1.22, .30, -1.02, .06)), hx("#46507A"), 8); pieza(c, f(np.vstack([circ(0, -1.20, .21, 20, pi, 2 * pi, ry=.30)])), ROJO if l else hx("#4F8CFF"), 8)
        for i in range(5): a = -pi / 2 + (i - 2) * .55; b = f(V((.42 * cos(a), -1.25 + .42 * sen(a)), (.62 * cos(a), -1.25 + .62 * sen(a)))); linea(c, b, 18); linea(c, b, 9, AMA if l else BLA)
    nariz(c, x, y, r, piel, 1 + .9 * inh, giro, 1 + .06 * inh, sy, w=11)
    for s in (-1, 1): pieza(c, f(circ(s * .23, -.42, .22, 26, ry=.24)), BLA, 9); pieza(c, f(circ(s * .23 + .08 * mx, -.41, .10, 16)), TINTA, 0); ceja(c, *f(V((s * .25, -.75)))[0], .18 * r, giro + s * (.12 - .5 * enojo), 14)
    if brazo is not None: dedazo(c, f(V((.72, .12)))[0], brazo, r * .52, piel, piel)


def plano_buchona(t):
    d = t - BUCH; e = t - CORRE; f = e - .42; k = ss(0, .42, e); c = Cam(0, -20, 1 + .10 * (1 - math.exp(-max(0, f) * 9)), .02 * sen(d * 3)); fondo(lz, c1=hx("#2A2380"), c2=hx("#B34A96"), c3=hx("#FFD9F0"), t=t, modo=1., giro=t * (.5 + 1.5 * (e > 0)), ce=(230, 150)); pieza(c, V((-900, 330), (900, 330), (900, 1300), (-900, 1300)), hx("#3E2A86"), 10)
    # el culpable, escondido detrás de una maceta
    su = f > 0; p = c([(285, 75 - 40 * ss(.25, .45, d) - 95 * su - 40 * rebote(f, 12, 3) * su)])[0]; mole(p[0], p[1], 125, t, .1 if not su else .85, lentes=1. if not su else 1., giro=.10 * sen(t * (30 if su else 5)), brazos=1. if su else None, sx=1 + .1 * sen(t * 34) * (e > 0 and not su))
    pieza(c, V((165, 200), (405, 200), (375, 380), (195, 380)), hx("#D9713A"), 10); pieza(c, caja(150, 165, 420, 215, 12), hx("#E98A4E"), 10)
    for i in range(5): a = -pi / 2 + (i - 2) * .52; b = V((285, 170))[0]; h = 175 + 25 * (i % 2); pu = b + h * V((cos(a), sen(a)))[0]; n = V((-sen(a), cos(a)))[0]; pieza(c, curva(V(b, b + (pu - b) * .5 + n * 30, pu, b + (pu - b) * .5 - n * 30, b), 6), PASTO_[i % 2], 8, centro=tuple((b + pu) / 2))
    x = -190 + (30) * k - 120 * math.exp(-d * 12) * (d < .5); sal = -70 * abs(sen(max(0, d - .1) * 7)) * (e < 0) ; narizota(c, x - 60 * (1 - k), 40 + sal * .6, 285, t, paso=t * 26 if 0 < f + .42 < .42 or d < .12 else 0, enojo=1. * (e > 0), mx=1. if e > 0 else .8 * sen(d * 11), inh=.5 + .5 * sen(t * 20) if f < 0 else .1, giro=.10 * k * (f < 0) + .03 * sen(t * 5), brazo=(150, -45 + 6 * sen(t * 40)) if su else None)
    cerrar(t, sac=.028 * math.exp(-max(0, f) * 7) * su, fl=destello(d, .04) if not su else destello(f, .04)); letra("¿?", 230, 330, 330, pop(d - .08), -.1 + .06 * sen(t * 12), sale(e, -.05, .05), dentro="#FFFFFF", fuera="#2D7FE0"); letra("SNIF SNIF", 120, 540, 330, pop(e - .02), .05 * sen(t * 30), sale(f, -.05, 0), dentro="#FFFFFF", fuera="#2D7FE0"); letra("¡FUE ESTE!", 175, 540, 340, pop(f), -.07 + .03 * sen(t * 30) * math.exp(-max(0, f) * 3))
PASTO_ = (hx("#43B66B"), hx("#5FCB7E"))


def cuchara(c, x, y, r, giro=0., llena=.55, t=0., cara=True):
    f = lambda P: rot(np.asarray(P, float) * r, giro) + (x, y); w = max(3, 10 * r / 230); pieza(c, f(curva(V((.9, -.10), (2.2, -.22), (4.6, -.55), (4.7, -.25), (2.2, .06), (.9, .12), (.9, -.10)), 8)), hx("#C9D3FA"), w)
    pieza(c, f(np.vstack([circ(0, 0, 1.05, 40, 0, pi, ry=.62), circ(0, 0, 1.05, 40, pi, 2 * pi, ry=.16)])), hx("#C9D3FA"), w); pieza(c, f(circ(0, 0, .96, 40, ry=.12)), hx("#7F8FCB"), 0); linea(c, f(circ(0, 0, .80, 18, 1.9, 2.8, ry=.44)), w * 1.4, BLA)
    if llena > 0: p = f(V((0, -.42)))[0]; nube(c, *p, r * llena * (1 + .02 * sen(t * 8)), t, "risa", mx=.3 * sen(t * 5), sx=1.15, sy=.9)


def pileta(c, t, y0=-250, y1=430, x0=250, x1=900):
    """Pileta olímpica vacía de agua y llena de aire, en perspectiva."""
    X = lambda u, v: V((u * (x0 + (x1 - x0) * v), y0 + (y1 - y0) * v))[0]; pieza(c, V(X(-1.12, -.06), X(1.12, -.06), X(1.12, 1.15), X(-1.12, 1.15)), hx("#FFE3B0"), 10); pieza(c, V(X(-1, 0), X(1, 0), X(1, 1.3), X(-1, 1.3)), hx("#6FD3F5"), 10)
    pieza(c, V(X(-.88, .10), X(.88, .10), X(.88, 1.3), X(-.88, 1.3)), hx("#A9E9FA"), 6)
    for i in range(1, 8): u = -.88 + 1.76 * i / 8; linea(c, V(X(u, .10), X(u, 1.3)), 13, hx("#2D7FE0"))
    for i in range(6):                     # aire que corre
        u = (t * .55 + i * .37) % 1; v = .15 + .13 * i; a = np.linspace(0, 1, 26); P = np.array([X(-1 + 2 * (u + .28 * q - .14), v + .025 * sen(q * 9 + i)) for q in a]); linea(c, P, 11 * np.sin(a * pi) ** .5 * sen(u * pi), BLA)


def plano_cucharita(t):
    d = t - CUCH; e = t - PILE; k = ss(-.12, .25, e)
    if e < -.02:
        c = Cam(0, 0, 1 + .05 * d, .03 * sen(d * 3)); fondo(lz, c1=hx("#FFB347"), c2=hx("#E0527A"), c3=hx("#FFF1C9"), t=t, modo=1., giro=t * .8, ce=(-80, 0)); q = pop(d + .03, 15); cuchara(c, -120 + 900 * math.exp(-d * 11), 250 + 16 * sen(d * 6), 330, -.05 + .05 * sen(d * 5), .62 * q, t); vaho(c, -120, -170, 130 * ss(.2, .5, d), t, 3, 130); cerrar(t, vel=.7 * ss(.0, 1, 1 + e / .15) if e > -.15 else 0, fl=destello(d, .04)); letra("½", 300, 540, 270, pop(d - .28), -.06, dentro="#FFFFFF"); letra("CUCHARADITA", 122, 540, 490, pop(d - .42), -.04, dentro="#FFFFFF"); return
    z = 1.9 - .95 * (1 - math.exp(-max(0, e + .02) * 7)); c = Cam(0, -40, z, .04 * sen(d * 1.5)); fondo(lz, c1=hx("#2FB7D6"), c2=hx("#7FE0F0"), c3=BLA, t=t, modo=1., giro=t * .4, ce=(0, -300))
    for s in (-1, 1): pieza(c, caja(-700, -470, 700, -300), hx("#7E63D6"), 9)
    n = np.arange(44); Z = c(np.stack([-690 + 1380 * (n % 22) / 21, -420 + 62 * (n // 22)], 1)); gente(Z[:, 0], Z[:, 1] - 12 * z * abs(np.sin(t * 8 + n)), 34 * z, (n * .618) % 1, t, 0, 1, 1, .3 * (n % 3 == 0), 1. * (n % 4 == 0), 0, .8); pileta(c, t)
    ca = ss(.35, .75, e); x, y = 60, -40 + 190 * ca; cuchara(c, 190, -90 - 40 * ss(.8, 1.2, e), 30, .35 * ss(.2, .4, e) * -1, 0. if e > .33 else .6, t); e > .33 and nube(c, 190 - 130 * ca, y - 60 * sen(ca * pi), 30 * (1 + .25 * rebote(e - .75, 14, 4) * (e > .75)), t, "risa")
    if e > .55:                            # flecha que señala dónde quedó
        q = pop(e - .85); p = V((60, 85 - 12 * abs(sen(t * 9))))[0]; q > 0 and pieza(c, p + q * V((0, 0), (-42, -52), (-17, -52), (-17, -125), (17, -125), (17, -52), (42, -52)), ROJO, 9)
    cerrar(t, vel=1.0 * math.exp(-max(0, e) * 7), fl=destello(e, .03) if e > 0 else (1, 1, 1, 0)); letra("2.500.000 LITROS", 104, 540, 330, pop(e - .28), -.03, sale(e, 1.2, 1.28), dentro="#FFFFFF", fuera="#2D7FE0"); letra("DE AIRE", 200, 540, 330, pop(e - 1.28), .04, dentro="#FFFFFF", fuera="#2D7FE0")


def plano_tiburon(t):
    d = t - TIBU; e = t - SNIF; k = ss(-.10, .16, e); c = Cam(0, 0, 1 + .05 * d + .1 * k, .03 * sen(d * 5)); fondo(lz, c1=hx("#1F5FA8"), c2=hx("#2FB7D6"), c3=BLA, t=t, modo=0.); pieza(c, V((-900, -190), (900, -190), (900, 1300), (-900, 1300)), hx("#8ADDF2"), 10)
    for i in range(-9, 10): linea(c, V((i * 75, -185), (i * 330, 1000)), 8 if i % 2 else 13, hx("#4FB4DC") if i % 2 else hx("#2D7FE0"))
    for i in range(7): y = -185 + 1150 * ((i + (t * .8) % 1) / 7) ** 2.2; linea(c, V((-900, y), (900, y)), 7, hx("#4FB4DC"))
    fx, fy = 0, 430 - 60 * k; su = 1 - ss(.10, .42, e)
    if e < .02:                            # aleta: la nariz viene de lejos, en zigzag
        u = ss(0, 1.0, d) ** 1.4; x = 330 * sen(d * 9) * (1 - .6 * u); y = -150 + 330 * u; r = 75 + 235 * u
        for j in range(5): v = j * .10; q = max(0, u - v); xx = 330 * sen((d - v * .8) * 9) * (1 - .6 * q); s = (30 + 130 * u) * (1 + .5 * j); yy = -150 + 330 * q + r * .55; linea(c, V((xx - s, yy + 10), (xx, yy - 16), (xx + s, yy + 10)), 13 * (1 - j / 5) + 2, BLA)
        piel = hx("#FFB58E"); P = curva(V((-.60, .55), (-.32, -.1), (.05, -1.0), (.55, -.75), (.62, -.1), (.72, .55)), 10); f = lambda P: P * r + (x, y); pieza(c, f(P), piel, 11, centro=(x + .1 * r, y)); pieza(c, f(circ(.02, -.45, .08, 16, ry=.26)), mez(piel, BLA, .6), 0); pieza(c, f(circ(.28, .18, .17, 20, ry=.12)), OSC, 7)
        nube(c, fx + 9 * sen(t * 50) * (d > .3), fy, 130, t, "risa" if d < .28 else "susto", mx=0, my=-1. if d > .28 else .3, sy=1 + .04 * sen(t * 30))
    else:
        r = 380 + 260 * k + 30 * sen(t * 45) * su; nariz(c, 0, -190 - 60 * k, r * 1.35, hx("#FFB58E"), 1.05 + .2 * sen(t * 30) * su, sx=1.05, w=15); R_ = V((-215 * 1.35 * (r / 640), 120))[0]
        for i in range(12): a = i * .52 + t * 3; v = (t * 3.5 + i * .29) % 1; q = V((cos(a), sen(a)))[0]; linea(c, R_ + V(q * (330 * (1 - v) + 60), q * (330 * (1 - v) + 190)) * (1.4, 1), 14 * v * su, BLA)
        if e < .50: v = ss(.02, .48, e); p = V((fx, fy))[0] * (1 - v) + R_ * v + V((110 * sen(v * 6) * (1 - v), 0))[0]; nube(c, *p, 130 * (1 - .82 * v), t, "susto", my=-1, giro=11 * v * v, sx=1 - .3 * v, sy=1 + .5 * sen(v * pi))
    cerrar(t, sac=.012 * su * (e > 0) + .02 * math.exp(-max(0, e) * 8) * (e > 0), vel=.9 * su * (e > 0), fl=destello(d, .04) if e < 0 else destello(e, .04)); letra("TAN... TAN...", 125, 540, 330, pop(d - .12) * (1 + .05 * sen(t * 20)), .04 * sen(t * 10), sale(e, -.15, -.05), dentro="#FFFFFF", fuera="#1F3FA8"); letra("¡SNIIIIF!", 200, 540, 330, pop(e) * (1 + .05 * sen(t * 36) * su), -.07, dentro="#FFFFFF", fuera="#C22F4F")


def plano_quien(t):
    d = t - QUIEN; e = t - TODOS; f = t - NEOS
    if t >= OTRAVEZ: plano_ascensor(t - FIN); return
    k = ss(0, .22, f); q = int(d / .26); al = (d % .26) / .26; c = Cam(330 * k + 10 * sen(t * 37) * (e < 0), (-40) * (1 - k) + 250 * k, (1.04 + .02 * d) * (1 - k) + 2.15 * k, .03 * sen(t * 6) * (e < 0) + .02 * k); cabina(c, t)
    def cada(i):
        if e < 0:                          # todos señalan a todos
            j = (i + 1 + (q * 3 + i) % 4) % 5; x, y, r = GEN[i][:3]; u = V((GEN[j][0] - x, GEN[j][1] - y - 60))[0]; u /= np.linalg.norm(u); L = r * (1.9 + .35 * math.exp(-al * 6)); s = 1 if u[0] > 0 else -1; return dict(brazo=(x + s * .6 * r + u[0] * L * .75, y + 1.15 * r + min(u[1], -.15) * L * .8), mx=u[0], my=u[1], enojo=1., boca=.35 + .6 * abs(sen(t * 19 + i * 2)), verde=.25, dy=-24 * math.exp(-al * 7), giro=.10 * u[0], ab=1.1)
        g = ss(.03 + .10 * i, .12 + .10 * i, e); return dict(verde=.30 + .6 * g, my=.9 * g, boca=-1. * (g > .5) or .5, infla=g, ab=1.25, pup=.38, dy=-20 * rebote(e - .1 * i, 14, 5) * (g > 0))
    elenco(c, t, cada, con_neo=0.)
    if e > 0:                              # radiografía: la nubecita adentro de cada uno
        for i, (x, y, r, _) in enumerate(GEN):
            s = pop(e - .05 - .10 * i, 18)
            if s > 0: yy = y + r * 1.62; pieza(c, circ(x, yy, r * .60 * s, 40), hx("#2A1C5A"), 11); v = circ(x, yy, r * .60 * s, 40); linea(c, np.vstack([v, v[:1]]), 9, hx("#D3F28A")); nube(c, x, yy, r * .40 * s, t + i, "risa", fase=i, sy=1 + .06 * sen(t * 30 + i))
    n = f > 0; p = c([(395, 520 - 30 * abs(sen(max(0, f) * 9)) * n)])[0]; neo("J", 41.2 * 24 + d * 20 if e < 0 else 47.9 * 24 + (t * 18) % 40, p[0], p[1], 285 * c.z, .06 * sen(t * 7), 1 + .05 * rebote(f, 14, 4) * n, 1 - .05 * rebote(f, 14, 4) * n)
    if f > .16: g = pop(f - .16); q_ = V((395 + 0, 205 - 14 * abs(sen(t * 9))))[0]; pieza(c, q_ + .55 * g * V((0, 0), (-42, -52), (-17, -52), (-17, -115), (17, -115), (17, -52), (42, -52)), ROJO, 5)
    cerrar(t, sac=.004 * (e < 0) + .022 * math.exp(-max(0, e) * 8) * (e > 0), vel=.8 * k * (1 - k) * 2, fl=destello(d, .04) if e < 0 else destello(e, .04)); letra("¡FUE ÉL!", 190, 540, 320, pop(d - .05) * (1 + .06 * sen(t * 30)), .05 * sen(t * 22), sale(e, -.08, 0)); letra("¡TODOS!", 205, 540, 320, pop(e), -.06, sale(f, -.02, .1), dentro="#EAFFB0", fuera="#5E9A22"); letra("SIN NARIZ", 165, 540, 400, pop(f - .16), -.05 + .02 * sen(t * 14), dentro="#FFFFFF", fuera="#1FA9A2")


PL = [(0, plano_ascensor), (NARIZ, plano_nariz), (SALTO, plano_salto), (TUNEL, plano_tunel), (MOCO, plano_moco), (INOC, plano_inocentes), (CULP, plano_culpable), (ESTAD, plano_estadio), (BUCH, plano_buchona), (CUCH, plano_cucharita), (TIBU, plano_tiburon), (QUIEN, plano_quien)]


def cuadro(t):
    [p for a, p in PL if t >= a - 1e-6][-1](t); E.subtitulo(t); return np.frombuffer(E.sal.read(components=3), "u1").reshape(H, W, 3)[::-1]


if __name__ == "__main__" and sys.argv[1] == "prueba":
    for x in sys.argv[3:]: Image.fromarray(cuadro(float(x))).resize((540, 960)).save(f"{sys.argv[2]}/{float(x):05.2f}.jpg", quality=88)
elif __name__ == "__main__" and sys.argv[1] == "tramo":
    import subprocess; q0, q1 = (round(float(x) * FPS) for x in sys.argv[3:5]); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "16M", "-bufsize", "32M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(cuadro(q / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
