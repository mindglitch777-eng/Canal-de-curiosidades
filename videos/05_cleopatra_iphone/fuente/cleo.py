"""Corto "Cleopatra y el iPhone", en dibujo animado y a ritmo de gag. Usa los personajes y las herramientas de pedo.py.
python cleo.py voz <narracion.wav> | prueba <carpeta> t... | tramo <mp4> desde hasta"""
import sys, os, math, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guion_cleo import *
FPS = 30; B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")

if __name__ == "__main__" and sys.argv[1] == "voz":
    import wave, subprocess
    sr = 24000; g = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-af", f"atempo={VEL}", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); x = np.zeros(int(FIN * sr)); out = []
    for i, (s, a, b, t) in enumerate(VOZ):
        pega = i + 1 < len(VOZ) and VOZ[i + 1][1] == b; sigue = i > 0 and VOZ[i - 1][2] == a          # trozos seguidos de la grabación: sin fundido entre ellos
        a, b = a / VEL, b / VEL; i0 = int((a - (0 if sigue else .05)) * sr); q = g[max(0, i0):int((b + (0 if pega else .12)) * sr)].copy(); n = len(q); q *= np.clip(10 ** (-17 / 20) / np.sqrt((q ** 2).mean()), .5, 2.8); q *= np.minimum(1, np.arange(n) / (40 if sigue else 300)) * np.minimum(1, np.arange(n)[::-1] / (40 if pega else 1500)); j = int((t - (0 if sigue else .05)) * sr); x[j:j + n] += q[:len(x) - j]
        p = s.split(); l = np.cumsum([0] + [len(w) + 1 + 9 * w.startswith("2.") for w in p]); l = l / l[-1] * (b - a); c = []
        for k, w in enumerate(p):
            if c and len(" ".join(v[0] for v in c) + " " + w) > 24: out.append(c); c = []
            c.append((w, t + l[k], t + l[k + 1]))
        out.append(c)
    json.dump(out, open(f"{B}/cleo_tiempos.json", "w"), ensure_ascii=False); x /= abs(x).max() / .95
    with wave.open(f"{B}/cleo_voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32000).astype("<i2").tobytes())
    print([(round(c[0][1], 2), " ".join(w[0] for w in c)) for c in out]); sys.exit()

import pedo as P_, escenas as E
from gl import W, H
from PIL import Image
from corto import ss, hx, mez, pop, sale, rebote, estrella, TINTA, lz, ORO, AMA, ROJO, NAR, TUR, VIO, BLA, fondo, cerrar, destello, Cam, pieza, linea, circ, letra, neo, loma
from pedo import V, sen, cos, pi, rot, caja, curva, tubo, ceja, persona, OSC
from terron import gente
E.SUB[:] = [[tuple(w) for w in g] for g in json.load(open(f"{B}/cleo_tiempos.json"))]; E._sub.clear()
PIEL, PELO, ARENA, ARENA2, PIE1, PIE2, PIE3 = map(hx, ("#D9976A", "#2A1A44", "#F2B65E", "#D98A45", "#FFD66B", "#E0A03E", "#B8742E"))
CELU, VERDE, VERDE2, LANA, LANA2 = map(hx, ("#2B2F55", "#7CC95A", "#D9F0A0", "#A8623A", "#7A4226"))
AZUL = dict(dentro="#FFFFFF", fuera="#2D7FE0"); ROJA = dict(dentro="#FFFFFF", fuera="#C22F4F"); DORA = dict(dentro="#FFFFFF", fuera="#D9763A")


def marco(x, y, r, giro=0., sx=1., sy=1.): return lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y)
def uno(f, x, y): return tuple(f(V((x, y)))[0])
def par_ojos(c, f, r, w, sep=.30, y=-.18, tam=.21, mx=0., my=0., ab=1., pup=.5, enojo=0., giro=0., cejas=True, triste=0.):
    for s in (-1, 1):
        ry = tam * 1.08 * max(.10, ab); pieza(c, f(circ(s * sep, y, tam, 26, ry=ry)), BLA, w * .75)
        if ab > .25: q = (s * sep + mx * tam * .4, y + my * tam * .4 * ab); pieza(c, f(circ(*q, tam * pup, 18)), TINTA, 0); pieza(c, f(circ(q[0] - tam * .15, q[1] - tam * .2, tam * .17, 10)), BLA, 0)
        cejas and ceja(c, *uno(f, s * sep * 1.03, y - tam * 1.6), tam * .8 * r, giro + s * (-.42 * enojo + .42 * triste), w * 1.5)
def boca_(c, f, w, y, a, ancho=.22, triste=0.):
    """a: 0 cerrada, 1 bien abierta. triste: curva hacia abajo."""
    if a > .06: pieza(c, f(circ(0, y, ancho * (.45 + .6 * a), 26, ry=.03 + .24 * a)), OSC, w * .7); a > .4 and pieza(c, f(circ(0, y + .11 * a, ancho * .6 * a, 18, ry=.09 * a)), hx("#FF6F86"), 0)
    else: u = np.linspace(-1, 1, 16); linea(c, f(np.stack([u * ancho, y + (.10 * u ** 2) * (1 if triste else -1)], 1)), w)
def corazon(c, x, y, r, giro=0., col=ROJO, w=7, roto=0.):
    a = np.linspace(0, 2 * pi, 44, endpoint=False); P = np.stack([16 * np.sin(a) ** 3, -(13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a))], 1) / 16; f = marco(x, y, r, giro); pieza(c, f(P), col, w, centro=(x, y))
    if roto: linea(c, f(V((0, -.6), (-.2, -.25), (.15, .05), (-.12, .4), (0, 1.0))), w * 1.3)


# ------------------------------------------------------------ personajes
def mano(c, x, y, r, w=8, col=PIEL): pieza(c, circ(x, y, r, 22), col, w)
def cleo(c, x, y, r, t, mx=0., my=0., ab=1., boca=0., beso=0., enojo=0., giro=0., sx=1., sy=1., pup=.55, sombrero=False, brazos=(), guino=0.):
    """Cleopatra: cabezona, con peluca negra y vincha de oro. brazos: lista de (codo, mano) en unidades del cuerpo; se dibujan delante."""
    f = marco(x, y, r, giro, sx, sy); w = max(5, r * .045); g = lambda a, b: uno(f, a, b)
    on = .04 * sen(t * 6)
    pieza(c, f(curva(V((-1.0, -.55), (-1.28 + on, .30), (-1.22 + on, 1.12), (-.62, 1.18), (0, .9), (.62, 1.18), (1.22 + on, 1.12), (1.28 + on, .30), (1.0, -.55), (0, -1.25), (-1.0, -.55)), 8)), PELO, w, centro=g(0, 0))
    pieza(c, f(curva(V((-.30, .8), (-.98, 1.22), (-1.05, 2.1), (-1.15, 4.6), (1.15, 4.6), (1.05, 2.1), (.98, 1.22), (.30, .8), (-.30, .8)), 8)), BLA, w, centro=g(0, 2.2))
    for ra, co in ((1.02, ORO), (.83, TUR), (.64, ROJO), (.45, ORO)): pieza(c, f(circ(0, .86, ra, 30, -.05, pi + .05, ry=ra * .78)), co, w * .7, centro=g(0, 1.0))
    pieza(c, f(caja(-.20, .7, .20, 1.10, .08)), PIEL, w * .8)
    a = np.linspace(0, 2 * pi, 56, endpoint=False); pieza(c, f(np.stack([.80 * np.cos(a), .95 * np.sin(a) - .02], 1)), PIEL, w)
    for s in (-1, 1): pieza(c, f(circ(s * .55, .34, .15, 20, ry=.10)), hx("#F0705F"), 0)
    # flequillo, vincha y cobra
    pieza(c, f(curva(V((-.92, .10), (-1.0, -.55), (-.55, -1.12), (0, -1.22), (.55, -1.12), (1.0, -.55), (.92, .10), (.78, -.42), (.4, -.50), (0, -.52), (-.4, -.50), (-.78, -.42), (-.92, .10)), 8)), PELO, w, centro=g(0, -.85))
    for i in range(-3, 4): linea(c, f(V((i * .20, -.98), (i * .22, -.60))), w * .5, hx("#5A3F8A"))
    u = np.linspace(-1, 1, 24); B1 = np.stack([u * .99, -.86 + .22 * u ** 2], 1); pieza(c, f(np.vstack([B1, (B1 + (0, .17))[::-1]])), ORO, w * .8, centro=g(0, -.78))
    if not sombrero: pieza(c, f(curva(V((-.10, -.80), (-.16, -1.10), (-.05, -1.42), (.12, -1.40), (.17, -1.26), (.05, -1.18), (.10, -.80), (-.10, -.80)), 6)), ORO, w * .8, centro=g(-.02, -1.1)); pieza(c, f(circ(.05, -1.32, .035, 10)), ROJO, w * .3)
    # ojos con kohl y sombra turquesa
    for s in (-1, 1):
        k = ab * (1 - guino * (s > 0)); pieza(c, f(circ(s * .32, -.15, .28, 26, ry=.29 * max(.35, k))), TUR, w * .7); linea(c, f(curva(V((s * .50, -.10), (s * .66, -.06), (s * .80, -.16)))), w * 1.6); linea(c, f(V((s * .34, .08), (s * .42, .24))), w * .9)
    par_ojos(c, f, r, w, .32, -.10, .20, mx, my, ab * 1., pup, enojo, giro, cejas=False)
    if guino > .5: pieza(c, f(circ(.32, -.10, .24, 24, ry=.21)), TUR, w * .7); linea(c, f(curva(V((.12, -.08), (.32, .02), (.54, -.10)))), w * 1.4)
    for s in (-1, 1): ceja(c, *g(s * .34, -.43 + .05 * enojo - .05 * (ab > 1.1)), .17 * r, giro + s * (-.12 - .35 * enojo), w * 1.5)
    linea(c, f(curva(V((-.03, .10), (.07, .28), (-.05, .32)))), w * .9, hx("#8A4A3A"))
    if beso > .1: pieza(c, f(np.vstack([circ(-.055, .54, .10, 14, pi * .5, pi * 1.9, ry=.09), circ(.055, .54, .10, 14, pi * 1.1, pi * 2.5, ry=.09)])), ROJO, w * .7, centro=g(0, .55)); linea(c, f(V((-.06, .55), (.06, .55))), w * .6)
    elif boca > .06: pieza(c, f(circ(0, .55 + .04 * boca, .15 + .13 * boca, 26, ry=.07 + .24 * boca)), ROJO, w * .7); pieza(c, f(circ(0, .55 + .04 * boca, .09 + .12 * boca, 26, ry=.02 + .19 * boca)), OSC, 0); boca > .4 and pieza(c, f(circ(0, .60 + .13 * boca, .13 * boca, 18, ry=.07 * boca)), hx("#FF6F86"), 0)
    else: pieza(c, f(curva(V((-.20, .52), (0, .50), (.20, .50), (.02, .64), (-.20, .52)), 6)), ROJO, w * .6)
    for s in (-1, 1): pieza(c, f(circ(s * .86, .62 + .02 * sen(t * 9), .09, 14, ry=.14)), ORO, w * .6)
    if sombrero: pieza(c, f(circ(0, -.72, 1.55, 40, ry=.30)), hx("#FFE9A8"), w); pieza(c, f(curva(V((-.72, -.78), (-.60, -1.45), (0, -1.60), (.60, -1.45), (.72, -.78), (0, -.66), (-.72, -.78)), 8)), hx("#FFE9A8"), w); pieza(c, f(curva(V((-.73, -.76), (-.70, -.98), (0, -.86), (.70, -.98), (.73, -.76), (0, -.62), (-.73, -.76)), 8)), ROJO, w * .7)
    for hombro, codo, m in brazos: brazo(c, f(V(hombro, codo, m)), r)
def brazo(c, P, r, col=PIEL): tubo(c, P, r * .27, col, max(5, r * .045)); a, b = P[-2], P[-1]; u = (b - a) / (np.linalg.norm(b - a) + 1e-6); q = b - u * r * .30; n = V((-u[1], u[0]))[0] * r * .17; linea(c, V(q - n, q + n), r * .16); linea(c, V(q - n, q + n), r * .09, ORO)


def celu(c, x, y, h, t, giro=0., dorso=False, boca=.4, mx=0., my=0., ab=1., sx=1., sy=1., medalla=False, brazos=None, pantalla=TUR, enojo=0.):
    """Un celular cualquiera, sin marca. De frente tiene cara; de dorso, dos lentes."""
    f = marco(x, y, h / 2, giro, sx, sy); w = max(4, h * .024)
    if brazos is not None:
        for s in (-1, 1): a = brazos + .12 * sen(t * 17 + s); tubo(c, f(V((s * .45, .15), (s * .78, .15 - .3 * a), (s * .85, .15 - .85 * a))), h * .06, CELU, w * .8)
        for s in (-1, 1): linea(c, f(V((s * .22, .95), (s * .24, 1.28))), h * .05); pieza(c, f(circ(s * .29, 1.28, .13, 16, ry=.08)), ROJO, w * .8)
    pieza(c, f(caja(-.52, -1, .52, 1, .15)), CELU, w)
    if dorso: pieza(c, f(caja(-.44, -.92, .44, .92, .10)), hx("#4A5190"), 0); pieza(c, f(caja(-.38, -.86, .10, -.34, .10)), hx("#3A4078"), w * .7); [pieza(c, f(circ(-.25 + .22 * i, -.72 + .24 * i, .10, 18)), hx("#101B2B"), w * .7) for i in (0, 1)]; [pieza(c, f(circ(-.28 + .22 * i, -.75 + .24 * i, .03, 10)), BLA, 0) for i in (0, 1)]; return
    pieza(c, f(caja(-.44, -.90, .44, .90, .09)), pantalla, w * .6); pieza(c, f(V((.44, -.90), (.44, -.2), (-.1, .9), (-.44, .9), (-.44, .75))), mez(pantalla, BLA, .22), 0); pieza(c, f(caja(-.13, -.85, .13, -.76, .04)), CELU, 0)
    par_ojos(c, f, h / 2, w, .21, -.20, .16, mx, my, ab, .55, enojo, giro); boca_(c, f, w, .22, boca, .18); [pieza(c, f(circ(s * .32, .10, .07, 14, ry=.05)), hx("#FF8FA0"), 0) for s in (-1, 1)]
    if medalla: linea(c, f(V((-.30, .30), (0, .62), (.30, .30))), h * .05, ROJO); pieza(c, f(circ(0, .68, .20, 26)), ORO, w); pieza(c, f(estrella((0, .68), .12, 5, 1, -pi / 2)), BLA, 0)


def piramide(c, x, y, b, t, k=1., cara=True, boca=0., triste=0., mx=0., my=0., ab=1., vieja=0., giro=0., sx=1., sy=1., enojo=0.):
    """(x, y): centro de la base; b: media base. k: cuánto está construida (0 a 1). vieja: barba, anteojos y bastón."""
    f = marco(x, y, b, giro, sx, sy); w = max(5, b * .028); n = 8; al = 1.27 / n; L = k * n
    for i in range(n):
        q = min(1, L - i)
        if q <= 0: break
        a0, a1 = 1 - i / n, 1 - (i + 1) / n; y0 = -i * al - 2.2 * (1 - q) ** 2 * (q < 1); y1 = y0 - al; m0, m1 = a0 * .45, a1 * .45
        pieza(c, f(V((-a0, y0), (m0, y0), (m1, y1), (-a1, y1))), mez(PIE1, PIE2, .16 * (i % 2)), 0); pieza(c, f(V((m0, y0), (a0, y0), (a1, y1), (m1, y1))), mez(PIE2, PIE3, .20 * (i % 2)), 0)
        i and linea(c, f(V((-a0, y0), (a0, y0))), w * .45, PIE3); linea(c, f(V((-a1, y1), (-a0, y0), (a0, y0), (a1, y1)) if q >= 1 else V((-a1, y1), (-a0, y0), (a0, y0), (a1, y1), (-a1, y1))), w)
        j = np.arange(-n, n) * .22 + .11 * (i % 2); [linea(c, f(V((v, y0), (v, y1))), w * .35, PIE3) for v in j if -a1 < v < m1]
    if not cara: return
    if vieja:
        ba = [(-.44, -.34)]; [ba.extend([(-.40 + .115 * i, .06 + .16 * (1 - abs(i - 3) / 3) + .03 * sen(t * 7 + i)), (-.34 + .115 * i, -.02)]) for i in range(7)]; ba.append((.42, -.34)); pieza(c, f(np.array(ba)), BLA, w, centro=uno(f, 0, -.2))
    e = lambda P: f(np.asarray(P) * .62 + (0, -.44)); par_ojos(c, e, b * .62, w, .27, -.10, .22, mx, my, ab, .5, enojo, giro, triste=triste, cejas=not vieja); boca_(c, e, w, .34, boca, .22, triste)
    if vieja:
        for s in (-1, 1): v = e(circ(s * .29, -.10, .30, 26)); linea(c, np.vstack([v, v[:1]]), w * .9); linea(c, e(curva(V((s * .10, -.50), (s * .28, -.60), (s * .52, -.44)))), w * 2.6, BLA)
        pieza(c, e(curva(V((0, .16), (.26, .10), (.50, .30), (.22, .28), (0, .22), (-.22, .28), (-.50, .30), (-.26, .10), (0, .16)), 6)), BLA, w * .8)
        linea(c, f(curva(V((.80, .10), (.80, -.62), (.90, -.78), (1.04, -.66)))), b * .10); linea(c, f(curva(V((.80, .10), (.80, -.62), (.90, -.78), (1.04, -.66)))), b * .055, ROJO)
    if triste:
        for s in (-1, 1):
            for i in range(3): u = (t * 1.6 + i / 3 + .2 * s) % 1; q = e(V((s * (.36 + .30 * u), .10 + .9 * u ** 2)))[0]; pieza(c, circ(*q, b * .045 * (1 - .4 * u), 14, ry=b * .06), hx("#5FD0FF"), w * .6)


def momia(c, x, y, r, t, giro=0., boca=.6, patineta=True):
    f = marco(x, y, r, giro); w = max(5, r * .05); col = hx("#F4EBD0")
    if patineta: pieza(c, f(curva(V((-1.3, 1.95), (-1.1, 2.12), (1.1, 2.12), (1.3, 1.95), (1.15, 2.28), (-1.15, 2.28), (-1.3, 1.95)), 6)), ROJO, w); [pieza(c, f(circ(s * .8, 2.42, .2, 16)), AMA, w) for s in (-1, 1)]
    for s in (-1, 1): tubo(c, f(V((s * .25, 1.3), (s * .5, 1.65), (s * .55, 2.0))), r * .28, col, w)
    pieza(c, f(caja(-.5, .6, .5, 1.5, .25)), col, w); [tubo(c, f(V((.3, .85 + .12 * s), (.95, .75 + .25 * s + .05 * sen(t * 20 + s)), (1.5, .72 + .22 * s))), r * .24, col, w) for s in (-1, 1)]
    pieza(c, f(circ(0, 0, .85, 40, ry=.88)), col, w); par_ojos(c, f, r, w, .30, -.10, .22, .8, 0, 1.15, .45, cejas=False); boca_(c, f, w, .42, boca, .24)
    for a, b in ((-.62, -.50), (-.45, -.62), (.62, .50), (1.0, 1.1), (1.25, 1.2)): m = (.85 ** 2 - min(a, .8) ** 2) ** .5 if a < .8 else .5; linea(c, f(V((-m * .95, a), (m * .95, b))), w * .6, hx("#B9A97C"))
    P = f(np.stack([-.75 - np.linspace(0, 1.7, 20), -.4 + .22 * np.sin(np.linspace(0, 9, 20) - t * 22)], 1)); linea(c, P, r * .20); linea(c, P, r * .11, col)


def mamut(c, x, y, r, t, mx=0., my=0., boca=.3, ab=1., largavista=False, giro=0., sx=1., sy=1.):
    f = marco(x, y, r, giro, sx, sy); w = max(5, r * .04)
    for s in (-.75, .75): pieza(c, f(caja(s - .28, .9, s + .28, 1.9, .16)), LANA2, w); [pieza(c, f(circ(s - .15 + .15 * i, 1.84, .08, 12)), BLA, w * .5) for i in range(3)]
    a = np.linspace(0, 2 * pi, 90, endpoint=False); q = 1 + .06 * np.abs(np.sin(a * 9)); pieza(c, f(np.stack([1.35 * q * np.cos(a), .30 + 1.08 * q * np.sin(a)], 1)), LANA2, w)
    for s in (-1, 1): pieza(c, f(circ(s * 1.0, -.30, .34, 26, ry=.44 + .03 * sen(t * 8))), LANA, w); pieza(c, f(circ(s * 1.0, -.26, .18, 20, ry=.26)), hx("#E8A088"), 0)
    q = 1 + .05 * np.abs(np.sin(a * 8)); pieza(c, f(np.stack([.92 * q * np.cos(a), -.25 + .95 * q * np.sin(a)], 1)), LANA, w)
    pieza(c, f(curva(V((-.52, -.98), (-.40, -1.55), (-.05, -1.32), (.10, -1.72), (.28, -1.32), (.62, -1.45), (.50, -.92), (.22, -.68), (0, -.82), (-.25, -.66), (-.52, -.98)), 7)), LANA2, w, centro=uno(f, 0, -1.1))
    for s in (-1, 1): pieza(c, f(curva(V((s * .32, .22), (s * .60, .80), (s * 1.10, .95), (s * 1.38, .55), (s * 1.12, .72), (s * .78, .58), (s * .58, .16), (s * .32, .22)), 7)), hx("#FFF6E0"), w, centro=uno(f, s * .75, .65))
    if boca > .1: pieza(c, f(circ(0, .62, .22, 20, ry=.10 + .15 * boca)), OSC, w * .8)
    z = .10 * sen(t * 7); T = f(V((0, .05), (0, .55), (.05 + z, 1.0), (.30 + z, 1.15), (.46 + z, .95))); tubo(c, T, r * .26, LANA, w)
    par_ojos(c, f, r, w, .32, -.32, .23, mx, my, ab, .5)
    if largavista: [pieza(c, f(caja(s * .32 - .26, -.56, s * .32 + .26, -.06, .12)), CELU, w) for s in (-1, 1)]; [pieza(c, f(circ(s * .32, -.31, .19, 22)), hx("#8ADDF2"), w * .7) for s in (-1, 1)]; [pieza(c, f(circ(s * .32 + .05 * mx, -.31, .09, 14)), TINTA, 0) for s in (-1, 1)]


def rex(c, x, y, r, t, mx=0., my=0., boca=.5, ab=1., giro=0., estira=0., sx=1., sy=1., celular=True, enojo=0.):
    """Tiranosaurio de frente, con los bracitos de siempre. estira: cuánto se esfuerza por alejar el celular."""
    f = marco(x, y, r, giro, sx, sy); w = max(5, r * .04)
    pieza(c, f(curva(V((-.55, .55), (-1.05, 1.3), (-1.25, 2.4), (-1.3, 4.2), (1.3, 4.2), (1.25, 2.4), (1.05, 1.3), (.55, .55), (-.55, .55)), 8)), VERDE, w, centro=uno(f, 0, 2)); pieza(c, f(curva(V((-.45, .85), (-.72, 1.7), (-.8, 4.2), (.8, 4.2), (.72, 1.7), (.45, .85), (-.45, .85)), 8)), VERDE2, w * .7, centro=uno(f, 0, 2))
    [linea(c, f(V((-.66 - .02 * i, 1.55 + .30 * i), (.66 + .02 * i, 1.55 + .30 * i))), w * .6, hx("#A9CF7A")) for i in range(7)]
    pieza(c, f(curva(V((-.62, -1.05), (-.95, -.55), (-.90, 0), (-1.12, .35), (-.98, .82), (0, 1.0), (.98, .82), (1.12, .35), (.90, 0), (.95, -.55), (.62, -1.05), (0, -1.18), (-.62, -1.05)), 8)), VERDE, w)
    for i in range(3): pieza(c, f(circ((-.35, .05, .42)[i], (-.92, -1.0, -.90)[i], .10, 16, ry=.07)), hx("#4E9A3F"), 0)
    [pieza(c, f(circ(s * .22, .20, .07, 14, ry=.05)), TINTA, 0) for s in (-1, 1)]
    ap = .10 + .34 * boca; M = np.vstack([circ(0, .48, .86, 24, pi, 0, ry=.04), circ(0, .48, .86, 24, 0, pi, ry=ap)]); pieza(c, f(M), OSC, w, centro=uno(f, 0, .5)); boca > .3 and pieza(c, f(circ(0, .48 + ap * .72, .42, 24, ry=ap * .26)), hx("#FF6F86"), 0)
    for i in range(8): u = -.74 + .21 * i; pieza(c, f(V((u - .09, .46), (u + .09, .46), (u, .64))), BLA, w * .5)
    par_ojos(c, f, r, w, .42, -.45, .25, mx, my, ab, .5, enojo, giro)
    for s in (-1, 1): z = .06 * sen(t * 30 + s) * estira; Q = f(V((s * .62, 1.42), (s * (.90 + .1 * estira), 1.55), (s * (.86 + .12 * estira) + z, 1.32 - .12 * estira))); tubo(c, Q, r * .19, VERDE, w); [pieza(c, Q[-1] + rot(V((0, -r * .27), (r * .07, -r * .07), (-r * .07, -r * .07)), a), BLA, w * .6) for a in (-.65, .65)]
    if celular: q = uno(f, .98 + .06 * sen(t * 30) * estira, 1.02 - .12 * estira); celu(c, *q, r * .52, t, .15 + .1 * sen(t * 12), dorso=True)


def estego(c, x, y, r, t, triste=0., boca=0., viejo=True, giro=0., mx=0., my=0.):
    """Estegosaurio de costado, mirando a la izquierda."""
    f = marco(x, y, r, giro); w = max(5, r * .04); col, cp = hx("#5FB6C9"), NAR
    for i in range(8): a = i / 7; u = -1.05 + 2.25 * a; h = .34 + .42 * sen(pi * a); yy = -.62 * sen(pi * (.12 + .80 * a)) - .10 + .03 * sen(t * 7 + i); pieza(c, f(V((u - .20, yy + .12), (u - .24, yy - h * .55), (u, yy - h), (u + .24, yy - h * .55), (u + .20, yy + .12))), cp, w)
    tubo(c, f(V((-.7, .15), (-1.2, .15), (-1.75, .22))), r * .50, col, w)
    pieza(c, f(curva(V((-1.45, .28), (-1.15, -.08), (-.75, -.42), (.1, -.72), (.85, -.35), (1.45, .15), (2.15, .10), (1.45, .55), (.7, .75), (-.5, .75), (-1.1, .55), (-1.45, .28)), 9)), col, w, centro=uno(f, 0, .1))
    [pieza(c, f(V((1.75 + .22 * i, .12), (1.92 + .22 * i, .10), (1.98 + .24 * i, -.32))), BLA, w * .7) for i in (0, 1)]
    for u in (-.62, -.25, .55, .90): pieza(c, f(caja(u - .15, .5, u + .15, 1.22, .08)), mez(col, TINTA, .12 * (u in (-.25, .90))), w)
    g = marco(*uno(f, -1.75, .22), r * .62, giro + .05 * sen(t * 5)); pieza(c, g(curva(V((-.85, .25), (-.70, -.25), (0, -.62), (.55, -.35), (.60, .30), (0, .60), (-.60, .55), (-.85, .25)), 8)), col, w)
    par_ojos(c, g, r * .62, w, .27, -.18, .23, mx, my, 1., .5, 0, giro, triste=triste); h = lambda P: g(np.asarray(P) + (-.12, 0)); boca_(c, h, w, .30, boca, .22, triste)
    if triste: [pieza(c, circ(*g(V((s * (.36 + .2 * u), .08 + .9 * u * u)))[0], r * .045, 12, ry=r * .06), hx("#5FD0FF"), w * .6) for s in (-1, 1) for u in ((t * 1.6 + .25 * s) % 1, (t * 1.6 + .5 + .25 * s) % 1)]


def desierto(t, c, y=330, cielo=("#2FB7D6", "#FFC47A"), sol=True):
    fondo(lz, c1=hx(cielo[0]), c2=hx(cielo[1]), c3=BLA, t=t, modo=1., giro=t * .5, ce=(260, -430)); q = c([(300, -480)])[0]; u = Cam(0, 0, 1.); sol and pieza(u, circ(q[0] - 540, q[1] - 960, 105 * c.z ** .4, 40), AMA, 10); loma(c, y, 26, .004, .6, ARENA2); loma(c, y + 85, 20, .005, 2.2, ARENA)


# ------------------------------------------------------------ planos
def plano_gancho(t):
    """t negativo: el instante anterior, con el que el video cierra y vuelve a empezar."""
    CLIC = .62; ABR = 1.35; e = t - CLIC; a = t - ABR; k = ss(-.08, .16, a); z = 1.03 + .05 * max(0, t) + .14 * k; c = Cam(0, -30 * k, z, .03 * sen(t * 2.4)); desierto(t, c)
    piramide(c, -345, 320, 285, t, 1, boca=0 if e < 0 else .25, mx=.9, my=-.1, ab=1 if a < 0 else 1.15, triste=1. * (a > .5))
    en = pop(t + .62, 12) if t < .5 else 1.; x, y = 95 - 55 * k, 70 + 900 * (1 - min(1, en)); po = .06 * sen(t * 3)
    if a < 0:
        cleo(c, x, y, 250, t, mx=.75, my=-.55, beso=1. if t > .12 else 0, boca=.35, giro=-.10 + po, guino=1. * (t > .30))
        f = marco(x, y, 250, -.10); q = f(V((.92, 1.5), (1.38, .95), (1.24, .10))); brazo(c, q, 250); celu(c, q[-1][0] + 5, q[-1][1] - 95, 285, t, .16 + po, dorso=True); mano(c, q[-1][0] - 20, q[-1][1] + 6, 40)
        if 0 < e < .3: s = c([(q[-1][0] - 58, q[-1][1] - 195)])[0]; u = Cam(0, 0, 1.); pieza(u, estrella(s - (540, 960), 330 * (1 - e / .3), 8, 3, t * 3), BLA, 9)
    else:                                  # cachete con cachete con el celular
        ap = 1 + .05 * rebote(a, 15, 4); cleo(c, x - 90, y, 285, t, mx=.6, boca=.65, giro=.10 + .04 * sen(t * 8), ab=.55, sx=1 / ap, sy=ap); celu(c, x + 265 - 40 * k, y + 10, 500, t, -.12 + .04 * sen(t * 8), boca=.6, mx=-.7, ab=.6 if a > .25 else 1.2, sx=1 / ap, sy=ap)
        f = marco(x - 90, y, 285, .10); brazo(c, f(V((.75, 1.55), (1.45, 1.62), (1.82, .82))), 285)
        for i in range(7): u = (a * .9 + i / 7) % 1; q = V((70 + 330 * sen(i * 2.4) + 30 * sen(t * 5 + i), 60 - 560 * u))[0]; corazon(c, *q, (30 + 14 * (i % 3)) * sen(pi * u) ** .5 * k, .25 * sen(t * 4 + i))
    cerrar(t, sac=.014 * math.exp(-max(0, e) * 9) * (e > 0), fl=(1, 1, 1, .95 * math.exp(-e / .07)) if e > 0 else (1, 1, 1, 0)); letra("¡CLIC!", 190, 330, 330, pop(e), -.10, sale(e, .5, .62), **AZUL); letra("RE CERCA", 180, 540, 300, pop(a - .12) * (1 + .03 * sen(t * 12)), -.04)


def obreros(c, x0, y, t, n, r, tira=True, paso=62):
    """Fila que arrastra un bloque hacia la derecha."""
    j = np.arange(n); X = x0 + j * paso + 7 * np.sin(t * 9); Y = y - 7 * np.abs(np.sin(t * 9 + j * .9)); linea(c, V((x0 - 150, y + 10), (X[-1] + 20, y + 8)), 15); linea(c, V((x0 - 150, y + 10), (X[-1] + 20, y + 8)), 7, hx("#E8C48A")); Q = c(np.stack([X, Y], 1)); gente(Q[:, 0], Q[:, 1], r * c.z, (j * .618 + .1) % 1, t, .28 + c.g, 1, 1, .35 + .3 * np.sin(t * 9 + j), .55, .6, 0, 0)
    w = 8; bx = x0 - 205 + 7 * sen(t * 9); pieza(c, caja(bx - 70, y - 62, bx + 70, y + 48, 8), PIE1, w); linea(c, V((bx - 45, y - 30), (bx + 5, y - 30)), 6, PIE3); [pieza(c, circ(bx - 50 + 50 * i, y + 62, 17, 16), hx("#A86B3C"), 6) for i in range(3)]


def plano_yoyo(t):
    d = t - YOYO; z = 1.55 - .55 * (1 - math.exp(-d * 9)); c = Cam(0, 60, z * (1 + .05 * d), .02 * sen(d * 4)); desierto(t, c, 300); k = .50 + .5 * ss(.05, 1.05, d); f = d - 1.15
    piramide(c, 0, 300, 420, t, k, cara=d > .95, boca=.65 * (f > 0) + .1, triste=1., my=-.1, mx=.5 * sen(t * 5), sx=1 + .05 * rebote(f, 15, 4) * (f > 0), sy=1 - .07 * rebote(f, 15, 4) * (f > 0)); obreros(c, -260 + 130 * d, 405, t, 6, 66)
    pieza(c, caja(338, 330, 362, 440), hx("#A86B3C"), 8); pieza(c, caja(215, 235, 485, 350, 14), BLA, 9)
    f > .05 and corazon(c, 330, -330 + 20 * sen(t * 7), 80 * pop(f - .05), .1 * sen(t * 9), roto=1.)
    cerrar(t, vel=.8 * math.exp(-d * 9), fl=destello(d, .04)); q = c([(350, 292)])[0]; letra("GUIZA", 74 , q[0], q[1], c.z, c.g, **DORA); letra("EN OBRA", 165, 540, 330, pop(d - .15), -.05, sale(f, -.08, 0), **DORA); letra("¿Y YO?", 240, 480, 330, pop(f) * (1 + .03 * sen(t * 20)), -.07, **AZUL)


def plano_duda(t):
    d = t - DUDA; e = t - CALCU; c = Cam(0, 0, 1 + .06 * d + .06 * (e > 0), .02 * sen(d * 5)); fondo(lz, c1=hx("#5B3FA8"), c2=hx("#E0527A"), c3=BLA, t=t, modo=1., giro=t * .8, ce=(0, 0)); q = rebote(e - .10, 17, 4) * (e > .10); hu = 45 * (e > .10)
    persona(c, 0, 30 + hu, 340, 3, t, boca=-.4 if e < .1 else .5, mx=.3 * sen(t * 9) * (e < 0), my=-.9 * (e > .1), enojo=.8 * (e < .1), ab=.62 if e < .1 else 1.3, giro=-.09 * (e < 0) + .02 * sen(t * 6), sx=1 + .13 * q, sy=1 - .16 * q)
    if e > -.12:
        y = -330 + hu * 1.4 - 1500 * max(0, .10 - e) / .22 * 1.; g = -.10 + .08 * q; f = marco(0, y, 220, g); pieza(c, f(caja(-1.15, -.9, 1.15, .9, .14)), hx("#46507A"), 12); pieza(c, f(caja(-1.0, -.76, 1.0, -.22, .08)), VERDE2, 9)
        for i in range(8): pieza(c, f(caja(-1.0 + .52 * (i % 4), -.06 + .44 * (i // 4), -.56 + .52 * (i % 4), .30 + .44 * (i // 4), .08)), (BLA, BLA, BLA, NAR)[i % 4], 8)
    cerrar(t, sac=.024 * math.exp(-max(0, e - .1) * 8) * (e > .1), fl=destello(d, .04))
    if e > .1: s = c([f(V((0, -.49)))[0]])[0]; letra("2+2", 92, s[0], s[1], 1, g + c.g, dentro="#FFFFFF", fuera="#46507A"); letra("¡TOC!", 170, 830, 800, pop(e - .1), .15, sale(e, .5, .6))
    letra("MMM...", 180, 540, 330, pop(d - .08), -.05, sale(e, -.1, -.02), **AZUL)


# La línea de tiempo, a escala: 2,2 píxeles por año. Sin año cero: el 1 a. C. y el 1 d. C. van pegados.
KX = 2.2; ANO = lambda a: KX * (a + 1 if a < 0 else a); X_P, X_C, X_I = ANO(-2560), ANO(-69), ANO(2007)
def pista(c, t, x):
    """Piso con una marca por siglo; devuelve los carteles visibles."""
    X = x + np.linspace(-900, 900, 60) / c.z; pieza(c, np.vstack([np.stack([X, 300 + 0 * X], 1), [(X[-1], 1500), (X[0], 1500)]]), ARENA, 10); pieza(c, V((X[0], 300), (X[-1], 300), (X[-1], 362), (X[0], 362)), hx("#5B3FA8"), 9); out = []
    for s in range(-26, 22):
        q = ANO(s * 100 if s else 1)
        if abs(q - x) < 800 / c.z: linea(c, V((q, 305), (q, 357)), 16 if s % 5 == 0 else 7, BLA)
    for i in range(-3, 4): q = (math.floor(x * .55 / 420) + i) * 420 + x * .45; h = 60 + 40 * (abs(int(q * 7)) % 3); pieza(c, V((q - 170, 300), (q, 300 - h), (q + 170, 300)), ARENA2, 7)
def ano(c, x, s, y=425, px=88, esc=1., **k): q = c([(x, y)])[0]; -300 < q[0] < 1380 and letra(s, px, q[0], q[1], esc, c.g, **(k or ROJA))


def plano_linea(t):
    d = t - LINEA; LLEGA = 9.72; u = ss(SALE, LLEGA, t); u = u * u * (3 - 2 * u) * .4 + u * .6; x = X_P + (X_C - X_P) * u; v = min(1, 4 * u * (1 - u)); c = Cam(x, 90, 1 + .04 * sen(d), .025 * sen(t * 5) * v); e = t - LLEGA
    fondo(lz, c1=hx("#2FB7D6"), c2=hx("#FFC47A"), c3=BLA, t=t, modo=0.); pista(c, t, x); piramide(c, X_P, 300, 390, t, min(1, .12 + ss(0, 1, (d + .05) / .95)), cara=d > .9, boca=.3, mx=1., my=.1)
    # Tutankamón, a mitad de camino, preguntando
    q = ANO(-1332); f = marco(q, 60, 150); pieza(c, f(curva(V((-.9, -.5), (-1.35, .9), (-1.1, 1.65), (1.1, 1.65), (1.35, .9), (.9, -.5), (0, -1.2), (-.9, -.5)), 8)), ORO, 9); [linea(c, f(V((s * (.95 + .04 * i), -.3 + .3 * i), (s * (1.12 + .03 * i), -.25 + .3 * i))), 16, hx("#2D5FD0")) for s in (-1, 1) for i in range(6)]; pieza(c, f(circ(0, .1, .75, 40, ry=.85)), PIEL, 8); par_ojos(c, f, 150, 8, .28, 0, .2, .8 if x > q else -.8); boca_(c, f, 8, .48, .5); pieza(c, f(caja(-.1, .92, .1, 1.5, .05)), hx("#2D5FD0"), 7)
    if t > LLEGA - 1.2: s = rebote(e, 15, 4) * (e > 0); cleo(c, X_C + 130, 20, 165, t, mx=-.9, boca=.15 if e < 0 else .7, ab=1.2, sx=1 - .06 * s, sy=1 + .08 * s, giro=.06 * s)
    a = ss(SALE - .32, SALE, t)
    if a > 0: mx_ = x - 190 * min(1, u * 5) + (-120 - 520 * (1 - a)) * (u < .2) * (1 - min(1, u * 5)); mx_ -= 45 * ss(.9, 1, u); momia(c, mx_, 60 - 26 * abs(sen(t * 14)) * v, 105, t, -.12 * v, boca=.9)
    for i in range(6): v > .3 and linea(Cam(0, 0, 1.), V((-540 + (i * 397 - t * 5200) % 1500 - 200, -420 + 120 * i), (-540 + (i * 397 - t * 5200) % 1500 + 120, -420 + 120 * i)), 9 * v, BLA)
    n = round(2500 * u, -1 if u < 1 else 0); cerrar(t, vel=.55 * v, sac=.012 * math.exp(-max(0, e) * 8) * (e > 0) + .01 * math.exp(-(d % .12) * 30) * (d < .95), fl=destello(d, .04)); ano(c, X_P, "2560 a. C."); ano(c, ANO(-1332), "TUTANKAMÓN", 420, 70); ano(c, ANO(-1332), "¿FALTA MUCHO?", -200, 78, **AZUL); ano(c, X_C + 100, "CLEOPATRA", 425, 88)
    if t < SALE: letra("GRAN PIRÁMIDE", 112, 540, 330, pop(d - .75), -.03, sale(t, SALE - .1, SALE), **DORA)
    else: letra(f"{n:,.0f}".replace(",", "."), 230, 540, 290, 1 + .16 * rebote(e, 18, 5) * (e > 0), -.03); letra("AÑOS", 130, 540, 480, 1, -.03, dentro="#FFFFFF")


def plano_iphone(t):
    d = t - IPH; SAL, LL = 10.98, 12.15; u = ss(SAL, LL, t); x = X_C + (X_I - X_C) * u; v = min(1, 4 * u * (1 - u)); e = t - LL; c = Cam(x, 90, 1.12 - .12 * ss(0, .2, u), .03 * sen(t * 5) * v); fondo(lz, c1=mez(hx("#2FB7D6"), hx("#3A2A9A"), u), c2=mez(hx("#FFC47A"), hx("#FF6FA0"), u), c3=BLA, t=t, modo=0.); pista(c, t, x)
    if u < .3: enc = .5 + .5 * sen(d * 9); cleo(c, X_C, 20, 185, t, mx=sen(d * 9), my=-.4, boca=.3, giro=.06 * sen(d * 9), brazos=[((s * .85, 1.4), (s * 1.45, 1.35), (s * 1.6, .75 - .1 * enc)) for s in (-1, 1)])
    q = ANO(1000); f = marco(q, 110, 130); [pieza(c, f(curva(V((s * .5, -.75), (s * 1.0, -.95), (s * 1.15, -1.6), (s * 1.35, -.85), (s * .75, -.4), (s * .5, -.75)), 6)), BLA, 8) for s in (-1, 1)]; pieza(c, f(circ(0, .2, .85, 40, ry=.9)), P_.TIPO[0][0], 8); pieza(c, f(np.vstack([circ(0, -.15, .9, 24, pi, 2 * pi, ry=.85)])), hx("#8C9AD6"), 8); pieza(c, f(curva(V((-.8, .3), (-.7, 1.2), (0, 1.7), (.7, 1.2), (.8, .3), (0, .55), (-.8, .3)), 7)), NAR, 8); par_ojos(c, f, 130, 8, .28, .1, .2, 1.)   # un vikingo, hacia el año 1000
    s = rebote(e, 14, 4) * (e > 0); u > .5 and celu(c, X_I + 110, 25, 430, t, .05 * sen(t * 6), boca=.7 if e > -.1 else .1, mx=-.8, brazos=.9 if e > -.1 else .1, sx=1 - .08 * s, sy=1 + .10 * s)
    u > .01 and momia(c, x - 190 - 20 * ss(.9, 1, u), 60 - 26 * abs(sen(t * 14)) * v, 105, t, -.12 * v, boca=.9)
    for i in range(6): v > .3 and linea(Cam(0, 0, 1.), V((-540 + (i * 397 - t * 5200) % 1500 - 200, -420 + 120 * i), (-540 + (i * 397 - t * 5200) % 1500 + 120, -420 + 120 * i)), 9 * v, BLA)
    n = round(2000 * u, -1); cerrar(t, vel=.7 * v, sac=.012 * math.exp(-max(0, e) * 8) * (e > 0), fl=destello(d, .04)); ano(c, X_C, "CLEOPATRA"); ano(c, ANO(1000), "VIKINGOS"); ano(c, X_I + 60, "2007", px=110)
    letra("¿Y EL IPHONE?", 118, 540, 330, pop(d - .05), .03, sale(t, SAL - .08, SAL), **AZUL)
    if u > 0: letra(f"{n:,.0f}".replace(",", "."), 230, 540, 290, 1 + .16 * s, -.03, **AZUL); letra("AÑOS", 130, 540, 480, 1, -.03, dentro="#FFFFFF")


def plano_carrera(t):
    """Las dos distancias medidas desde Cleopatra, en la misma escala."""
    d = t - CARRERA; g = t - 13.42; f = t - SIGLOS; c = Cam(0, 0, 1 + .02 * d, .012 * sen(d * 3)); fondo(lz, c1=hx("#3A2A9A"), c2=hx("#C2508F"), c3=AMA, t=t, modo=1., giro=t * .7, ce=(0, -200)); esc = 700 / 2491.; x0 = -400; n = 2491 * ss(.0, .68, d) ** .85
    for y, tope, col in ((-190, 2075, TUR), (190, 2491, ORO)):
        x1 = x0 + esc * min(n, tope); pieza(c, caja(-500, y + 88, 500, y + 128, 16), hx("#2A1C5A"), 8); x1 > x0 + 20 and pieza(c, caja(x0, y + 82, x1, y + 134, 16), col, 9); [linea(c, V((x0 + esc * 500 * i, y + 90), (x0 + esc * 500 * i, y + 126)), 6) for i in range(1, 5) if x0 + esc * 500 * i < x1 - 8]
    xp, xi = x0 + esc * min(n, 2491), x0 + esc * min(n, 2075); sa = abs(sen(max(0, g) * 9)); la = g > 0
    if f > 0: [linea(c, V((x0 + esc * s, -60), (x0 + esc * s, 330)), 9, BLA) for s in (2075, 2491)]
    celu(c, xi, -240 - 55 * sa * la, 270, t, .05 * sen(t * 9), boca=.8 if la else .3, mx=.6 if not la else 0, brazos=1. if la else .3, medalla=la); piramide(c, xp - 5, 270, 135, t, 1, boca=.2, triste=1. * la, mx=.6 if not la else -.8, my=0 if not la else -.6)
    for y in (-190, 190): cleo(c, x0 - 25, y - 15, 62, t, mx=1., boca=.5 * la)
    if f > 0: q = pop(f); A, B_ = x0 + esc * 2075, x0 + esc * 2491; m = (A + B_) / 2; pieza(c, caja(m - (m - A) * q, -112, m + (m - A) * q, -52, 6), ROJO, 9)
    if la:
        for i in range(26): r = np.random.default_rng(i); u = g * .9 + r.uniform(0, .2); p = V((r.uniform(-520, 520), -780 + 900 * u * r.uniform(.6, 1.2)))[0]; pieza(c, p + rot(caja(-14, -8, 14, 8), g * 9 * r.uniform(-1, 1) + i), (AMA, TUR, ROJO, BLA)[i % 4], 5)
    cerrar(t, sac=.02 * math.exp(-max(0, f) * 8) * (f > 0) + .015 * math.exp(-max(0, g) * 8) * (la and f < 0), fl=destello(d, .04)); letra("¡GANA!", 220, 540, 330, pop(g), -.06, sale(f, -.08, 0), **AZUL); letra("¡400 AÑOS!", 145, 540, 330, pop(f) * (1 + .02 * sen(t * 18)), -.05); q = c([(x0 + 300, -82)])[0]; letra("CELULAR", 58, q[0], q[1], pop(d - .2), 0, dentro="#FFFFFF", fuera="#1FA9A2"); q = c([(x0 + 300, 298)])[0]; letra("PIRÁMIDE", 58, q[0], q[1], pop(d - .2), 0, **DORA)


def plano_vieja(t):
    d = t - VIEJA; e = t - ACHIS; pr = ss(-.55, -.05, e) * (e < 0); c = Cam(0, -20, 1 + .04 * d + .08 * pr, .02 * sen(d * 3)); desierto(t, c, 330); q = rebote(e, 13, 3) * (e > 0)
    piramide(c, 135, 350, 335, t, 1, vieja=1., boca=.25 * pr if e < 0 else .9 * math.exp(-e * 3), mx=-.8, ab=.75 - .5 * pr if e < 0 else (.12 if e < .25 else 1.), sx=1 + .10 * q - .05 * pr, sy=1 - .14 * q + .10 * pr, giro=.03 * sen(t * 3) + .05 * pr)
    for i in range(3): p = V((170 + 260 * cos(t * 3 + i * 2.1), 60 + 190 * sen(t * 4.1 + i * 1.7)))[0]; pieza(c, circ(*p, 8, 10), TINTA, 0); [pieza(c, circ(p[0] + s * 8, p[1] - 8, 7, 8), BLA, 2) for s in (-1, 1)]
    ec = ss(0, .3, e); cleo(c, -300 - 40 * ec, 130 + 10 * sen(t * 7) * (e < 0), 190, t, mx=.9, my=-.2, boca=.3 if e < 0 else .9, ab=1. if e < 0 else 1.35, sombrero=True, giro=-.16 * ec, brazos=[((.85, 1.4), (1.25, 1.3), (1.12, .72))]); celu(c, -300 + 215 - 40 * ec, 130 + 100, 150, t, .1, dorso=True)
    if e > 0:                              # el estornudo: polvo y ladrillos
        for i in range(16): r = np.random.default_rng(i + 3); u = 1 - math.exp(-e * 5); p = V((110 - 520 * u * r.uniform(.4, 1.2), 180 + r.uniform(-190, 170) * u + 260 * e * e))[0]; (pieza(c, circ(*p, 62 * u * (1 - .8 * ss(.3, .95, e)) + 4, 20), hx("#FFE3A8"), 6) if i % 3 else pieza(c, p + rot(caja(-28, -18, 28, 18), e * 9 + i), PIE1, 7))
    cerrar(t, sac=.026 * math.exp(-max(0, e) * 6) * (e > 0), vel=.5 * math.exp(-max(0, e) * 6) * (e > 0), fl=destello(d, .04)); letra("AY, NENA...", 130, 540, 310, pop(d - .35), -.04, sale(e, -.6, -.5), **AZUL); letra("¡AAA...", 150, 540, 310, pop(e + .5) * (1 + .15 * pr), .03 * sen(t * 30), sale(e, -.04, 0), **AZUL); letra("¡CHÍS!", 260, 540, 320, pop(e), -.08 + .03 * sen(t * 26) * math.exp(-max(0, e) * 3))


def plano_mamut(t):
    d = t - OBRA; e = t - MAMUT
    if e < 0: c = Cam(0, 90, 1.12 - .06 * d, .015 * sen(d * 4)); desierto(t, c, 200); piramide(c, 160, 210, 380, t, .30 + .5 * ss(0, 1.2, d), cara=False); obreros(c, -330 + 170 * d, 330, t, 7, 88, paso=88); obreros(c, -160 + 200 * d, 560, t + 1, 6, 104, paso=104); cerrar(t, vel=.8 * ss(-.18, 0, e), fl=destello(d, .04)); letra("¡FUERZA!", 185, 540, 310, pop(d - .1) * (1 + .05 * abs(sen(t * 9))), -.05, **DORA); return
    c = Cam(0, 10, 1.25 - .25 * (1 - math.exp(-e * 8)) + .03 * e, .02 * sen(e * 3)); fondo(lz, c1=hx("#2A3A9A"), c2=hx("#7FD0F0"), c3=hx("#9BF5C8"), t=t, modo=0.); X = np.linspace(-800, 800, 60); f = e - .75
    for i, (x, h) in enumerate(((-420, 210), (-130, 150), (330, 240))): pieza(c, V((x - 220, 230), (x - 40, 230 - h), (x + 40, 230 - h * .8), (x + 230, 230)), BLA, 8)
    pieza(c, np.vstack([np.stack([X, 250 + 12 * np.sin(X * .02 + t * 5)], 1), [(800, 1400), (-800, 1400)]]), hx("#2D7FE0"), 10); bo = 14 * sen(t * 3.2)
    pieza(c, V((-430, 330 + bo), (430, 330 + bo), (340, 470 + bo), (-300, 500 + bo)), hx("#BFE9FA"), 10); pieza(c, V((-440, 310 + bo), (440, 310 + bo), (415, 362 + bo), (-420, 362 + bo)), BLA, 9); s = rebote(f, 14, 4) * (f > 0)
    mamut(c, 0, -45 + bo - 260 * math.exp(-e * 9), 205, t, boca=.4 if f < 0 else .9, largavista=f < 0, mx=.8 * sen(t * 4), my=.1, ab=1.25, sx=1 - .05 * s, sy=1 + .07 * s, giro=.03 * sen(t * 5))
    for i in range(34): r = np.random.default_rng(i); p = V(((r.uniform(-600, 600) + 60 * sen(t * 2 + i)), (r.uniform(-900, 900) + t * 260) % 1800 - 900))[0]; pieza(c, circ(*p, r.uniform(6, 13), 12), BLA, 0)
    cerrar(t, vel=.8 * math.exp(-e * 10), fl=destello(e, .04)); letra("ISLA WRANGEL", 104, 540, 300, pop(e - .10), -.03, sale(f, -.08, 0), **AZUL); letra("(ÁRTICO)", 84, 540, 430, pop(e - .2), -.03, sale(f, -.08, 0), **AZUL); letra("¿QUÉ HACEN", 142, 540, 280, pop(f), -.05); letra("ALLÁ?", 170, 540, 440, pop(f - .08), -.05)


def plano_para(t):
    d = t - PARA; q = pop(d + .02, 16); c = Cam(0, 0, 1 + .10 * d, .02 * sen(d * 20)); fondo(lz, c1=hx("#C22F4F"), c2=hx("#FF9A3C"), c3=AMA, t=t, modo=1., giro=t * 2, ce=(0, 60)); cleo(c, -70, 60, 370, t, boca=.85, ab=1.3, pup=.40, giro=.03 * sen(d * 30))
    f = marco(250, 210 + 700 * math.exp(-d * 16), 230 * q, .08 + .04 * sen(t * 18)); tubo(c, f(V((.1, 3.2), (.05, 1.8), (0, .7))), 175, PIEL, 12); [tubo(c, f(V((-.48 + .32 * i, .1), (-.55 + .36 * i, -.5), (-.60 + .40 * i, (-.95, -1.15, -1.12, -.88)[i]))), 62, PIEL, 11) for i in range(4)]; tubo(c, f(V((-.4, .5), (-.85, .25), (-1.05, -.1))), 62, PIEL, 11); pieza(c, f(caja(-.66, -.25, .66, .85, .3)), PIEL, 0); linea(c, f(curva(V((-.62, -.05), (-.60, .55), (-.35, .90)))), 11); linea(c, f(curva(V((.66, -.15), (.64, .5), (.40, .88)))), 11); linea(c, f(V((-.42, 1.05), (.50, 1.05))), 60); linea(c, f(V((-.42, 1.05), (.50, 1.05))), 38, ORO)
    cerrar(t, sac=.02 * math.exp(-d * 7), fl=destello(d, .04)); letra("¡PARÁ!", 230, 540, 310, pop(d) * (1 + .03 * sen(t * 24)), -.06, **ROJA)


def selva(t, c, y=330):
    fondo(lz, c1=hx("#FFB347"), c2=hx("#FF6F7A"), c3=hx("#FFF1C9"), t=t, modo=1., giro=t * .5, ce=(-200, -300)); pieza(c, V((130, y + 20), (330, y - 380), (420, y - 380), (640, y + 20)), hx("#8A4A6E"), 10); pieza(c, V((330, y - 380), (420, y - 380), (455, y - 300), (400, y - 330), (365, y - 270), (308, y - 335)), ROJO, 7)
    for i in range(4): u = (t * .5 + i / 4) % 1; pieza(c, circ(375 + 60 * sen(i * 2 + t), y - 400 - 330 * u, 30 + 60 * u, 24), mez(hx("#8A6A8E"), hx("#FFB347"), u), 0)
    loma(c, y, 24, .005, 1., hx("#3F9A5E")); loma(c, y + 90, 18, .006, 3., hx("#5FBF6A"))


def plano_rex(t):
    d = t - REX; e = t - VOS; s = rebote(e, 14, 4) * (e > 0); k = ss(-.05, .12, e); c = Cam(0, -20, 1.0 + .05 * d + .12 * k, .02 * sen(d * 4)); selva(t, c); es = ss(.45, .7, d) * (e < 0)
    if e > -.12: persona(c, 255 + 700 * (1 - ss(-.12, .06, e)), 130, 190, 5, t, boca=-1. if e > .25 else .7, ab=1.35, pup=.32, mx=-.9, my=-.2, giro=-.12, sx=1 - .07 * s, sy=1 + .07 * s, infla=.6)
    rex(c, -20 - 130 * k, 20 + 700 * math.exp(-d * 13), 270, t, mx=.75 if e < 0 else .5, my=.55 if e < 0 else 0, boca=.35 + .15 * es * sen(t * 25) if e < 0 else .85, ab=1. if e < 0 else .6, estira=es, giro=(-.12 * es + .04 * sen(t * 5) + .10 * k), celular=e < 0, sx=1 - .03 * s, sy=1 + .05 * s)
    if es > .3:
        for i in range(4): u = (t * 2.4 + i / 4) % 1; pieza(c, circ(-300 - 60 * u, -230 + 50 * i - 40 * u, 15 * (1 - u) + 3, 12, ry=20 * (1 - u) + 3), hx("#5FD0FF"), 6)
    if k > .5: [corazon(c, 170 + 190 * sen(i * 2.2), 40 - 480 * ((e * .9 + i / 5) % 1), 34 * sen(pi * ((e * .9 + i / 5) % 1)) ** .5, .2 * sen(t * 5 + i)) for i in range(5)]
    cerrar(t, sac=.02 * math.exp(-max(0, e) * 8) * (e > 0) + .012 * math.exp(-d * 6), fl=destello(d, .04)); letra("SELFIE", 200, 540, 310, pop(d - .08), -.05, sale(d, .72, .82), **AZUL); letra("¡NO LLEGO!", 158, 540, 310, pop(d - .85) * (1 + .03 * sen(t * 30)), .04 * sen(t * 14), sale(e, -.1, -.02), **ROJA); letra("¡AMIGOS!", 185, 540, 310, pop(e), -.05)


def plano_estego(t):
    d = t - ESTEGO; e = t - CONSUELO; c = Cam(0, 0, 1.7 - .7 * (1 - math.exp(-d * 8)) + .02 * d, .015 * sen(d * 4)); selva(t, c); k = ss(-.05, .22, e); s = rebote(e - .15, 13, 4) * (e > .15)
    estego(c, 45 + 185 * k, 150, 212, t, triste=1., boca=.45 if e < .1 else .1, mx=-.4 * (1 - k) - .8 * k, my=-.2)
    if e > -.05: piramide(c, -350 - 500 * (1 - k), 420, 200, t, 1, triste=1., boca=.25, mx=.9, my=-.2, sx=1 + .05 * s, sy=1 - .06 * s); brz = V((-300, 320), (-262, 165), (-150 + 14 * sen(t * 16), 108)); k > .9 and tubo(c, brz, 30, PIE1, 8)
    cerrar(t, vel=.9 * math.exp(-d * 9), sac=.008 * math.exp(-max(0, e) * 8) * (e > 0), fl=destello(d, .04)); letra("¿Y YO?", 240, 540, 310, pop(d - .12) * (1 + .03 * sen(t * 20)), -.06, sale(e, -.1, 0), **AZUL); letra("YA FUE,", 160, 540, 270, pop(e), -.04); letra("HERMANO", 160, 540, 430, pop(e - .10), -.04)


def plano_creen(t):
    if t >= OTRAVEZ - .15: plano_gancho(t - FIN); return
    d = t - CREEN; c = Cam(0, 0, 1.02 + .05 * d, .02 * sen(d * 5)); fondo(lz, c1=hx("#2FB7D6"), c2=hx("#5B3FA8"), c3=BLA, t=t, modo=1., giro=t * .7, ce=(0, 0))
    for i, (x, y, r, k) in enumerate(((-330, -110, 150, 1), (20, -180, 155, 4), (350, -100, 150, 2), (-185, 170, 165, 0), (175, 190, 160, 5))): m = sen(t * 11 + i * 1.3); persona(c, x + 14 * m, y + 6 * abs(m), r, k, t, boca=.3 + .55 * abs(sen(t * 13 + i * 2)), enojo=.9, mx=m, giro=.10 * m, ab=.8)
    q = c([(-440, 470)])[0]; neo("J", 47.9 * 24 + (t * 18) % 40, q[0] + 20, q[1], 250, .05 * sen(t * 7))
    cerrar(t, fl=destello(d, .04), vel=.5 * math.exp(-d * 9)); letra("¡MENTIRA!", 165, 540, 320, pop(d - .05) * (1 + .05 * sen(t * 28)), .04 * sen(t * 18), **ROJA)


PL = [(0, plano_gancho), (YOYO, plano_yoyo), (DUDA, plano_duda), (LINEA, plano_linea), (IPH, plano_iphone), (CARRERA, plano_carrera), (VIEJA, plano_vieja), (OBRA, plano_mamut), (PARA, plano_para), (REX, plano_rex), (ESTEGO, plano_estego), (CREEN, plano_creen)]


def cuadro(t):
    [p for a, p in PL if t >= a - 1e-6][-1](t); E.subtitulo(t); return np.frombuffer(E.sal.read(components=3), "u1").reshape(H, W, 3)[::-1]


if __name__ == "__main__" and sys.argv[1] == "prueba":
    for x in sys.argv[3:]: Image.fromarray(cuadro(float(x))).resize((540, 960)).save(f"{sys.argv[2]}/{float(x):05.2f}.jpg", quality=88)
elif __name__ == "__main__" and sys.argv[1] == "tramo":
    import subprocess; q0, q1 = (round(float(x) * FPS) for x in sys.argv[3:5]); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "16M", "-bufsize", "32M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(cuadro(q / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
