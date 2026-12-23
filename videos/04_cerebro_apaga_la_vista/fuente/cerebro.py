"""Corto "Tu cerebro te tapa los ojos", en dibujo animado y a ritmo de gag.
python cerebro.py voz <narracion.wav> | prueba <carpeta> t... | tramo <mp4> desde hasta"""
import sys, os, math, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guion import *
FPS = 30; B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")

if __name__ == "__main__" and sys.argv[1] == "voz":
    import wave, subprocess
    sr = 24000; g = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-af", f"atempo={VEL}", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); x = np.zeros(int(FIN * sr)); out = []
    for s, a, b, t in VOZ:
        a, b = a / VEL, b / VEL; q = g[max(0, int((a - .05) * sr)):int((b + .10) * sr)].copy(); n = len(q); q *= np.clip(10 ** (-17 / 20) / np.sqrt((q ** 2).mean()), .5, 2.8) * np.minimum(1, np.arange(n) / 300) * np.minimum(1, np.arange(n)[::-1] / 1500); j = int((t - .05) * sr); x[j:j + n] += q[:len(x) - j]
        p = s.split(); l = np.cumsum([0] + [len(w) + 1 + 5 * w.startswith("100") for w in p]); l = l / l[-1] * (b - a); c = []
        for k, w in enumerate(p):
            if c and (len(" ".join(v[0] for v in c) + " " + w) > 32 or c[-1][0] == "ojos,"): out.append(c); c = []
            c.append((w, t + l[k], t + l[k + 1]))
        out.append(c)
    json.dump(out, open(f"{B}/cerebro_tiempos.json", "w"), ensure_ascii=False); x /= abs(x).max() / .95
    with wave.open(f"{B}/cerebro_voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32000).astype("<i2").tobytes())
    print([(round(c[0][1], 2), " ".join(w[0] for w in c)) for c in out]); sys.exit()

import moderngl
from personajes import *
from corto import loma
E.SUB[:] = [[tuple(w) for w in g] for g in json.load(open(f"{B}/cerebro_tiempos.json"))]; E._sub.clear()
SESO, SESO2, SESO3, GUA = hx("#FF9DB8"), hx("#FFC4D3"), hx("#E0638F"), hx("#FFFDF4")
AZ = dict(dentro="#FFFFFF", fuera="#2D7FE0"); RO = dict(dentro="#FFFFFF", fuera="#C22F4F"); VE = dict(dentro="#EAFFB0", fuera="#2F9A5E")
BORR = gl.Pase("uniform sampler2D a; uniform float v; void main(){ vec3 c=vec3(0.); for(int i=0;i<28;i++){ float k=float(i)/27.-.5; vec2 u=vec2(abs(uv.x+k*v),uv.y); u.x=1.-abs(1.-u.x); c+=texture(a,u).rgb; } o=vec4(c/28.,1); }")
_tm = gl.lienzo()
def borronea(v):
    """Corrimiento horizontal de verdad: promedia la imagen a lo largo del movimiento."""
    if v > .004: gl.copia(_tm, dict(a=lz.color_attachments[0])); BORR(lz, dict(a=_tm.color_attachments[0]), v=v)


# ------------------------------------------------------------ personajes
def mano(c, x, y, r, giro=0., s=1, abre=1., col=GUA, dedos=4):
    """Guante de dibujito; giro 0: dedos hacia arriba. s: de qué lado va el pulgar. dedos=1: señala."""
    f = lambda P: rot(np.asarray(P, float) * r, giro) + (x, y); w = max(5, r * .09); L = []
    for i in range(4):
        a = (i - 1.5) * .30 * abre; h = (.95, 1.12, 1.10, .90)[i] if (dedos == 4 or i == 1) else .42; L.append((f(V(((i - 1.5) * .24, -.25), ((i - 1.5) * .24 + h * sen(a), -.25 - h * cos(a)))), .27 * r))
    L.append((f(V((s * .30, .15), (s * (.62 + .25 * abre), -.28))), .27 * r)); q = circ(0, .02, .54, 26, ry=.50)
    for P, g in L: linea(c, P, g + 2 * w)
    pieza(c, f(q), col, 2 * w)
    for P, g in L: linea(c, P, g, col)
    pieza(c, f(q * .96), col, 0)
    for i in (-1, 0, 1): linea(c, f(V((i * .17, .06), (i * .17, .26))), w * .6, hx("#B9B3D9"))


def cerebro(c, x, y, r, t, boca=.3, mx=0., my=0., ab=1., enojo=0., manos=None, visor=True, sx=1., sy=1., giro=0., patas=True, codo=.5, risa=0.):
    """El editor. boca: -1 silba, 0 a 1 abierta. manos: [(x, y, tamaño, giro, dedos)] izquierda y derecha."""
    f = lambda P: rot(np.asarray(P, float) * (r * sx, r * sy), giro) + (x, y); w = max(5, r * .05); g = lambda px, py: tuple(f(V((px, py)))[0])
    if patas:
        for s in (-1, 1): tubo(c, f(V((s * .35, .75), (s * .42, 1.05), (s * .40, 1.30))), r * .15, SESO, w); pieza(c, f(circ(s * .52, 1.36, .27, 20, ry=.14)), hx("#5B6BE0"), w)
    a = np.linspace(0, 2 * pi, 132, endpoint=False); q = 1 + .085 * np.abs(np.sin(a * 6.5 + .25)); P = np.stack([1.12 * q * np.cos(a), .90 * q * np.sin(a)], 1); pieza(c, f(P), SESO3, w, centro=(x, y)); pieza(c, f(P * .93 + (-.02, -.035)), SESO, 0, centro=(x, y)); 
    for s in (-1, 1):                      # pliegues
        for C in (((.10, -.80), (.38, -.66), (.30, -.46), (.56, -.40)), ((.55, -.72), (.74, -.52), (.92, -.40)), ((1.02, -.18), (.78, -.14), (.84, .10), (1.04, .14)), ((.86, .42), (.66, .52), (.62, .70)), ((.30, .84), (.34, .66), (.12, .64))): linea(c, f(curva(V(*[(s * p, v) for p, v in C]), 7)), w * 1.1, SESO3)
    linea(c, f(curva(V((0, -.90), (.04, -.70), (-.03, -.52), (.02, -.40)), 7)), w * 1.3, SESO3); pieza(c, f(circ(-.62, -.62, .13, 16, ry=.07)), SESO2, 0)
    for s in (-1, 1):
        pieza(c, f(circ(s * .60, .24, .15, 18, ry=.09)), hx("#FF5F8A"), 0); ry = .27 * max(.08, ab); pieza(c, f(circ(s * .29, -.06, .24, 28, ry=ry)), BLA, w * .85)
        if ab > .25: q = (s * .29 + mx * .11, -.06 + my * .12 * ab); pieza(c, f(circ(*q, .115, 18)), TINTA, 0); pieza(c, f(circ(q[0] - .035, q[1] - .045, .04, 10)), BLA, 0)
        if not visor or enojo or ab > 1.15: ceja(c, *g(s * .31, -.41 - .10 * (ab > 1.15)), .19 * r, giro + s * (-.40 * enojo if enojo else .25), w * 1.6)
    if visor: pieza(c, f(np.vstack([circ(0, -.36, .74, 26, pi, 2 * pi, ry=.20), circ(0, -.36, .74, 26, 0, pi, ry=.05)])), hx("#2FB88A"), w, centro=g(0, -.40)); linea(c, f(V((-.55, -.46), (.2, -.51))), w * .8, hx("#9BF0CC"))
    if boca < 0: pieza(c, f(circ(.05, .36, .085, 16, ry=.10 + .02 * sen(t * 20))), OSC, w * .9)
    elif risa: pieza(c, f(np.vstack([circ(0, .24, .34, 20, 0, pi, ry=.34 * risa)])), OSC, w * .9, centro=g(0, .3)); linea(c, f(V((-.29, .28), (.29, .28))), w * 1.6, BLA)
    elif boca < .06: linea(c, f(curva(V((-.18, .34), (0, .37), (.18, .31)), 6)), w)
    else: pieza(c, f(circ(0, .36, .13 + .13 * boca, 24, ry=.03 + .22 * boca)), OSC, w * .9); boca > .4 and pieza(c, f(circ(0, .36 + .13 * boca, .14 * boca, 16, ry=.07 * boca)), hx("#FF6F86"), 0)
    for s, m in zip((-1, 1), manos or ()):
        if m is None: continue
        p0 = f(V((s * 1.04, .12)))[0]; p2 = np.array(m[:2]); n = V((s * codo * r * .7, codo * r * .25))[0]; tubo(c, V(p0, (p0 + p2) / 2 + n, p2), r * .13, SESO, w); mano(c, *p2, m[2], m[3] if len(m) > 3 else 0., -s, dedos=m[4] if len(m) > 4 else 4)


def ojazo(c, x, y, r, mx, my=0., ab=1., iris_=hx("#3FB98A"), rojo=0.):
    pieza(c, circ(x, y, r, 60, ry=r * .82 * ab), BLA, 13)
    if rojo:
        for a in (2.6, 3.1, 3.6, .5, 0., -.5): linea(c, curva(V((x + r * .95 * cos(a), y + r * .75 * sen(a)), (x + r * .8 * cos(a + .08), y + r * .62 * sen(a + .08)), (x + r * .66 * cos(a - .05), y + r * .5 * sen(a - .05)))), 6, hx("#FF7A8A"))
    p = V((x + mx * r * .42, y + my * r * .3))[0]; pieza(c, circ(*p, r * .47, 40), iris_, 10)
    for i in range(12): a = i * pi / 6; linea(c, V(p + .28 * r * V((cos(a), sen(a)))[0], p + .40 * r * V((cos(a), sen(a)))[0]), 7, mez(iris_, TINTA, .35))
    pieza(c, circ(*p, r * .23, 30), TINTA, 0); pieza(c, circ(p[0] - r * .17, p[1] - r * .18, r * .12, 18), BLA, 0); pieza(c, circ(p[0] + r * .14, p[1] + r * .15, r * .06, 14), BLA, 0)


def tijera(c, x, y, s, ab, giro=0.):
    """Tijera con el eje en (x, y); corta hacia arriba."""
    for k in (-1, 1):
        f = lambda P: rot(rot(np.asarray(P, float) * s, k * ab * .45), giro) + (x, y); pieza(c, f(V((-.10 * k, .12), (.10 * k, .10), (.06 * k, -.9), (-.05 * k, -1.35), (-.12 * k, -.9))), hx("#DDE5FF"), 9); an = f(circ(-k * .32, .62, .27, 28, ry=.32)); linea(c, f(V((-.02 * k, .05), (-k * .22, .38))), s * .16 + 16); linea(c, np.vstack([an, an[:1]]), s * .13 + 16); linea(c, f(V((-.02 * k, .05), (-k * .22, .38))), s * .16, ROJO); linea(c, np.vstack([an, an[:1]]), s * .13, ROJO)
    pieza(c, circ(x, y, s * .08, 16), ORO, 6)


# ------------------------------------------------------------ lo que ven los ojos: una placita
def placita(cx, t, boca=0.):
    fondo(lz, c1=hx("#4FC3F7"), c2=hx("#C8F3FF"), c3=BLA, t=0, modo=0.); u = Cam(cx * .35, 0); s = circ(250, -560, 120, 40); pieza(u, s, AMA, 12)
    for x in (-900, -250, 420, 1000):
        for i, (dx, dy, r) in enumerate(((-90, 10, 70), (0, -35, 95), (95, 10, 75), (0, 30, 80))): pieza(u, circ(x + dx, -300 + 90 * sen(x) + dy, r, 26), BLA, 0)
    loma(Cam(cx * .6, 0), 130, 60, .004, 1., hx("#8EDB4A"), 11, -2600, 2600); c = Cam(cx, 0)
    for x, h, k in ((-1250, 520, "#FF8A5C"), (-60, 470, "#7D9BFF"), (1230, 560, "#FF7FA8")):
        pieza(c, caja(x - 190, 260 - h, x + 190, 330), hx(k), 13); pieza(c, V((x - 240, 262 - h), (x, 90 - h), (x + 240, 262 - h)), hx("#C2405F"), 13); pieza(c, caja(x - 55, 120, x + 55, 330, 10), hx("#6B3E2E"), 10)
        for s in (-1, 1): pieza(c, caja(x + s * 105 - 48, 330 - h, x + s * 105 + 48, 430 - h, 8), hx("#FFF3B8"), 10)
    pieza(c, caja(-3000, 325, 3000, 1400), hx("#43B66B"), 13); pieza(c, caja(-3000, 560, 3000, 700), hx("#FFE3B0"), 11)
    for x in (-420, 330, 1650): pieza(c, caja(x - 28, 60, x + 28, 380), hx("#8A5A3A"), 11); [pieza(c, circ(x + dx, dy, r, 30), hx(k), 11) for dx, dy, r, k in ((-80, -20, 105, "#38A562"), (85, -10, 100, "#38A562"), (0, -110, 130, "#5FCB7E"))]
    persona(c, -760, 210, 175, 4, t, boca=.6 + boca, brazo=(-560, -40), my=0)
    persona(c, 760, 230, 175, 3, t, boca=.4 + boca, mx=.6, my=.3); pieza(c, V((905, 330), (1075, 330), (990, 640)), hx("#E9A35A"), 12)
    for dx, dy, r, k in ((-45, 275, 78, "#FF9DB8"), (48, 270, 78, "#9BF0CC"), (0, 165, 82, "#FFE98A")): pieza(c, circ(990 + dx, dy, r, 30), hx(k), 12)


_ft = {}
def foto(n):
    """Cuadros de la película: A, corridos 1 y 2, y B."""
    if n not in _ft:
        placita({"A": -760, "1": -260, "2": 330, "B": 800}[n], .3); n in "12" and borronea(.62); T = gl.ctx.texture((W, H), 4, dtype="f2"); F = gl.ctx.framebuffer([T]); gl.copia(F, dict(a=lz.color_attachments[0])); T.build_mipmaps(); T.filter = moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR; T.repeat_x = T.repeat_y = False; _ft[n] = T
    return _ft[n]
def pega_foto(c, n, x, y, w, h, giro=0., mul=(1, 1, 1)): p = c([(x, y)])[0]; gl.sprite(lz, foto(n), *p, w * c.z, -h * c.z, 1., mul, giro + c.g)
def cuadrito(c, n, x, y, w, h, giro=0., mul=(1, 1, 1)):
    """Cuadro de película con agujeritos."""
    f = lambda P: rot(np.asarray(P, float), giro) + (x, y); pieza(c, f(caja(-w / 2 - 16, -h / 2 - 62, w / 2 + 16, h / 2 + 62)), hx("#33265E"), 10); pega_foto(c, n, x, y, w, h, giro, mul)
    for s in (-1, 1):
        for i in range(max(3, round(w / 64))): k = max(3, round(w / 64)); pieza(c, f(caja(-w / 2 + (i + .5) * w / k - 15, s * (h / 2 + 31) - 14, -w / 2 + (i + .5) * w / k + 15, s * (h / 2 + 31) + 14, 5)), hx("#FFF3D8"), 0)


# ------------------------------------------------------------ planos
MIRA = [(-.9, .1), (.9, -.2), (0, .9), (-.8, -.7), (.9, .6), (0, -.9), (.9, .1), (-.9, .5), (.5, -.9), (-.9, -.2), (.8, .8)]
def plano_tapa(t):
    d = t - ZAS; q = t - FLAP; e = t - AVISA; per = .19; i = int(max(0, q) / per); fr = (max(0, q) % per) / per
    if e > 0: cu = 0.; m = (0, -.2) if e < .25 else (.0, -1.)
    elif q > 0: cu = 1 - ss(.0, .22, fr) + ss(.72, .98, fr); m = MIRA[i % 11]
    else: cu = ss(-.09, 0, d); m = (.9 * np.sign(sen(t * 7.5 + .3)), 0) if t < ZAS - .4 else (0, -1.)
    su = d > 0; z = 1.0 + .02 * t + .10 * math.exp(-max(0, d) * 6) * su + .10 * ss(0, .25, e); c = Cam(0, -30 - 120 * ss(0, .25, e), z, .02 * sen(t * 3) + .05 * rebote(d, 18, 6) * su); fondo(lz, c1=hx("#5B3FD0"), c2=hx("#2FB7D6"), c3=BLA, t=t, modo=1., giro=t * (.7 + 2.0 * (0 < q and e < 0)), ce=(0, 100))
    gol = rebote(d, 20, 7) * su + .35 * math.exp(-fr * 8) * (q > 0 and e < 0); persona(c, 0, 170, 370, 1, t, boca=.75 if (0 < d and q < 0) else .35 + .3 * (q > 0) * (e < 0), mx=m[0], my=m[1], ab=1.22, sy=1 - .05 * gol, sx=1 + .04 * gol, pup=.42, giro=.03 * sen(t * 23) * (q > 0 and e < 0))
    al = V((112, 100))[0]; ant = ss(.45, .80, t); L = []
    for s in (-1, 1): arr = V((s * (330 + 60 * ant), -300 - 150 * ant + 12 * sen(t * 14)))[0]; ab_ = V((s * 118, 118))[0]; ii = V((s * 300, -10))[0]; o = ii if q > 0 else arr; p = o * (1 - cu) + ab_ * cu; L.append((p[0], p[1], 112, s * (.35 * (1 - cu) - .15 * cu)))
    if e > 0: k = pop(e + .02, 16); L = [(-300 + 0 * k, -250, 95, -.5), (14 + 5 * sen(t * 30), -178 + 90 * (1 - min(1, k)), 84, .10, 1)]
    cerebro(c, 0, -345 + 22 * gol, 205, t, boca=.05 if e > 0 else .3, risa=0. if e > 0 or d < -.4 else 1., mx=.8 * sen(t * 6) if e > 0 else 0., my=0 if e > 0 else .8, ab=1.05 if e > 0 else 1., enojo=0. if e > 0 or d < -.4 else .7, manos=L, patas=False, codo=1. if e < 0 else .6, sx=1 + .05 * gol, sy=1 - .07 * gol)
    if su and d < .3:
        for j in range(12): a = j * pi / 6 + .2; r0 = 330 + 900 * d; linea(c, V((r0 * cos(a), 100 + r0 * sen(a)), ((r0 + 150) * cos(a), 100 + (r0 + 150) * sen(a))), 22 * (1 - d / .3), BLA)
    cerrar(t, sac=.030 * math.exp(-max(0, d) * 9) * su + .004 * (q > 0) * (e < 0), vel=.7 * math.exp(-max(0, d) * 9) * su, fl=destello(d, .04) if su and q < 0 else destello(e, .03))
    letra("¡ZAS!", 250, 540, 300, pop(d), -.08 + .04 * sen(t * 40) * math.exp(-max(0, d) * 4), sale(q, -.1, 0), **RO)
    if q > 0: n = min(1., q / 1.45); letra("+100.000" if n >= 1 else f"{int(100 * n ** 2.2) or 1}.{(i * 137 + int(q * 30) * 83) % 1000:03d}", 190 if n < 1 else 205, 540, 300, 1 + (.3 * rebote(q - 1.45, 16, 5)) * (n >= 1), -.03, sale(e, -.03, 0))
    letra("SHHH...", 200, 540, 300, pop(e - .05), .05 * sen(t * 9), **AZ)


def plano_mueve(t):
    """Desde adentro de los ojos: cada salto de la mirada corre toda la imagen."""
    d = t - MOVES; s = [(.50, -760, 760), (1.02, 760, -760), (1.36, -760, 760)]; x, v = -760., 0.
    for a, x0, x1 in s:
        u = (d - a) / .24
        if u >= 1: x = x1
        elif u > 0: x = x0 + (x1 - x0) * ss(0, 1, u); v = 6 * u * (1 - u)
    placita(x, t); borronea(.62 * v); u = Cam(0, 0)
    if v < .05:                            # mira: dónde está apuntando el ojo
        L = 60 + 10 * sen(t * 14)
        for a in range(4): an = a * pi / 2; f = lambda P: rot(P, an) + (0, 130); linea(u, f(V((-L - 190, -190 - L + 90), (-L - 190, -190 - L), (-L - 100, -190 - L))), 24); linea(u, f(V((-L - 190, -190 - L + 90), (-L - 190, -190 - L), (-L - 100, -190 - L))), 11, BLA)
    for i in (-1, 1):                      # párpados
        y = i * (900 + 0 * d) ; a = np.linspace(-1, 1, 30); P = np.stack([a * 700, y - i * 235 * a ** 2], 1); pieza(u, np.vstack([P, V((800, i * 1300), (-800, i * 1300))]), hx("#E9A878"), 16, centro=(0, i * 1200))
    cerrar(t, sac=.010 * v, vel=.3 * v, fl=destello(d, .04)); letra("MIRÁS ACÁ", 135, 540, 330, pop(d - .08), -.03, sale(d, .46, .52), **AZ); letra("¡FIUUUM!", 190, 540, 330, pop(d - .52) * (1 + .04 * sen(t * 50)), -.05, sale(d, 1.6, 1.7), **RO)


def plano_foto(t):
    d = t - FOTO; k = pop(d + .03, 15); c = Cam(0, 0, 1 + .06 * d, .02 * sen(d * 4)); fondo(lz, c1=hx("#FF9A5A"), c2=hx("#C2508F"), c3=AMA, t=t, modo=1., giro=t * .8, ce=(-150, -100)); gi = -.10 + .03 * sen(t * 9); x, y = 150, -120 + 900 * (1 - min(1, k))
    cerebro(c, -190, 190, 225, t, boca=.5, mx=.9, my=-.7, ab=1.15, enojo=0, manos=[(-420, -20 + 14 * sen(t * 22), 88, -.5), None], giro=-.08, patas=False)
    f = lambda P: rot(P, gi) + (x, y); pieza(c, f(caja(-250, -370, 250, 400, 12)), BLA, 14); pega_foto(c, "1" if d < .62 else "2", x + 0, y - 32, 440, 600, gi); mano(c, *f(V((-215, 372)))[0], 92, .5, 1)
    cerrar(t, sac=.012 * math.exp(-d * 8), fl=destello(d, .06)); letra("¡UN ASCO!", 175, 540, 330, pop(d - .50), -.06 + .02 * sen(t * 30), **RO)


def plano_edita(t):
    d = t - EDIT; a, b = t - CHAC1, t - CHAC2; p = t - PEGA; k = t - CINTA; l = t - 11.78; y = -190; su = p > 0; c = Cam(0, -20, .88 + .06 * ss(.6, 1.0, d) + .04 * math.exp(-max(0, p) * 5) * su, .012 * sen(d * 3)); fondo(lz, c1=hx("#2A1C72"), c2=hx("#5A3FB0"), c3=BLA, t=t, modo=0.)
    X = 700 * math.exp(-d * 10)
    for i in (-2, -1): cuadrito(c, "A", -453 + (i + 1) * 302 + X, y, 270, 470)
    cuadrito(c, "B", 755 + X, y, 270, 470)
    for i, n in enumerate("12"):           # los cuadros corridos se caen
        u = max(0, b - .03 - .05 * i); al = -.0; g = (0 if a < 0 else -.03 - .02 * sen(t * 20)) * (b < 0) + (1.6 if i else -1.3) * u * 2; xx = -151 + 302 * i + X + (-120 + 240 * i) * u * 1.5; yy = y + (10 if a > 0 and b < 0 else 0) + 2900 * u * u - 420 * u * (u > 0)
        if yy < 1100: cuadrito(c, n, xx, yy, 270, 470, g, (1, .72 + .28 * sen(t * 16) * (b < 0), .78) if b < 0 else (1, .8, .8))
    q = 1 - math.exp(-max(0, p) * 13) * math.cos(max(0, p) * 15) if su else 0.; x0 = 318 - 604 * q + X; cuadrito(c, "B", (x0 + 588 + X) / 2, y, 588 - x0 + X, 470)
    if k > -.06:                           # la curita
        z = 1 + 2.2 * (1 - ss(-.06, .02, k)); f = lambda P: rot(np.asarray(P, float) * z, -.22) + (-302, y); pieza(c, f(caja(-165, -62, 165, 62, 58)), hx("#FFC98F"), 11); pieza(c, f(caja(-55, -48, 55, 48, 8)), hx("#FFE6C7"), 6); [pieza(c, f(circ(s * 105 + dx, dy, 8, 10)), hx("#D9905A"), 0) for s in (-1, 1) for dx in (-18, 18) for dy in (-18, 18)]
    cy = 250 + 8 * sen(t * 9); ti = b < .28
    if d < .70: M = [(-330, 200 + 14 * sen(t * 12), 80, -.7), (330, 200 + 14 * sen(t * 12 + 1), 80, .7)]
    elif p < 0: M = [(-250, 330, 80, -.5), None]
    elif k < .12: M = [(-330 + 0 * q, 30 - 60 * ss(-.2, 0, k), 80, -.3), (270 - 260 * min(1, q) * (k < -.3), 60, 80, .3)]
    else: M = [(-265, 130 + 26 * abs(sen(t * 16)), 80, .9), (265, 130 + 26 * abs(sen(t * 16)), 80, -.9)]
    cerebro(c, 0, cy, 178, t, boca=.35 if d < .7 else .2, risa=1. if (a > 0 and p < .0) or l > 0 else 0., mx=0. if d < .7 or l > 0 else .7 * (b > -.1) - .7 * (b <= -.1), my=-.1 if d < .7 or l > 0 else -.9, ab=1.2 if d < .7 else 1., enojo=.8 if (.7 < d and p < 0) else 0., manos=M, patas=False)
    if .60 < d and p < .02:                # tijera gigante: corta a la izquierda y a la derecha
        en = pop(d - .60, 14); w = ss(CHAC1 + .10, CHAC2 - .06, t); xx = -302 + 604 * w; ab_ = 1.1 * (1 - (ss(-.10, 0, a) if a < .08 else (1 - ss(.08, .20, a)) if b < -.12 else ss(-.12, 0, b))); tijera(c, xx, 190 + 500 * (1 - min(1, en)) + 700 * ss(-.18, 0, p), 330, ab_, .10 * (1 - 2 * w)); mano(c, xx + 30, 420 + 500 * (1 - min(1, en)) + 700 * ss(-.18, 0, p), 80, .2)
    ch = max([math.exp(-u * 10) for u in (a, b, k) if u > 0], default=0); cerrar(t, sac=.024 * ch, vel=.5 * math.exp(-max(0, p) * 9) * su, fl=destello(min([u for u in (a, b) if u >= 0], default=-1), .03))
    letra("¿¿ÉL??", 190, 540, 290, pop(d - .15), .04 * sen(t * 9), sale(d, .62, .70)); letra("¡CHAC!", 180, 400 if b < 0 else 680, 300 if b < 0 else 330, pop(a) if b < 0 else pop(b), -.10 if b < 0 else .08, sale(p, -.12, 0), **RO); letra("¡PEGA!", 200, 540, 290, pop(p - .05), -.05, sale(k, -.05, 0)); letra("¡PERFECTO!", 148, 540, 290, pop(k), .04 * sen(t * 14), **VE)


_rn = np.random.default_rng(3); PAP = np.stack([_rn.uniform(-560, 560, 60), _rn.uniform(0, 1, 60), _rn.uniform(-1, 1, 60)], 1); PAP = PAP[np.argsort(-PAP[:, 1])]
def llama(c, x, y, h, t, k):
    for e, col in ((1, "#FF6A3A"), (.66, "#FFB03A"), (.36, "#FFF0A0")): P = V((-.42, 0), (-.50, -.35), (-.26 + .06 * sen(t * 13 + k), -.62), (-.10, -.45), (.05 + .10 * sen(t * 11 + k), -1.05), (.20, -.55), (.36 + .05 * sen(t * 15 + k), -.72), (.50, -.30), (.42, 0)); pieza(c, curva(P, 6) * h * e + (x, y), hx(col), 10 if e == 1 else 0, centro=(x, y - .25 * h * e))


def plano_nada(t):
    d = t - NADA; c = Cam(0, 0, 1.18 - .20 * (1 - math.exp(-d * 5)) + .03 * d, .01 * sen(d * 5)); fondo(lz, c1=hx("#FF7A3A"), c2=hx("#7A1F5D"), c3=AMA, t=t, modo=0.)
    for i, (x, h) in enumerate(((-430, 520), (-190, 380), (210, 420), (450, 560))): llama(c, x, 330, h * ss(.05 * i, .3 + .05 * i, d) * (1 + .06 * sen(t * 17 + i * 2)), t, i * 1.7)
    cerebro(c, 0, 60, 225, t, boca=-1., mx=.95 if (t * 1.6) % 1 < .5 else -.95, my=-.6, manos=[(-200, 300, 78, -2.6), (200, 300, 78, 2.6)], patas=False, giro=.05 * sen(t * 10), codo=1.)
    for x, u, g in PAP: f = lambda P: rot(P, g * 1.4 + .03 * sen(t * 5 + x)) + (x, 610 - 330 * u * (1 - (x / 760) ** 2)); pieza(c, f(caja(-52, -78, 52, 78, 4)), hx("#33265E"), 7); pieza(c, f(caja(-38, -52, 38, 52)), mez(hx("#FF9DB8"), hx("#7FD3F5"), (g + 1) / 2), 0); [linea(c, f(V((-34, k), (34, k + 6))), 9, BLA, .7) for k in (-30, 0, 30)]
    for i in range(3): u = (t * .8 + i / 3) % 1; x, y = 60 + 260 * u + 30 * sen(u * 9), 120 - 420 * u; r = 24 * ss(0, .2, u); pieza(c, circ(x, y, r * 1.2, 16, ry=r), BLA, 6); linea(c, V((x + r, y), (x + r, y - 85 * r / 24), (x + r + 28, y - 66 * r / 24)), 13); linea(c, V((x + r, y), (x + r, y - 85 * r / 24), (x + r + 28, y - 66 * r / 24)), 6, BLA)
    cerrar(t, fl=destello(d, .04)); letra("TODO BIEN", 160, 540, 300, pop(d - .25), -.03 + .02 * sen(t * 6), **VE)


def plano_cine(t):
    d = t - CINE; e = t - 14.62; lu = .75 + .25 * sen(int(t * 9) * 2.4); su = e > 0; c = Cam(0, 0, 1.02 + .05 * d + .06 * math.exp(-max(0, e) * 7) * su, .008 * sen(d * 4)); fondo(lz, c1=hx("#1B1248"), c2=mez(hx("#3A2A8A"), hx("#5F8FE0"), lu), c3=BLA, t=t, modo=0.)
    p = V((330, -760))[0]; forma(lz, c([p])[0], c(V(p, (-1500, 1300), (900, 1300))), AMA, .10 + .08 * lu)
    def buta(x, y, w): pieza(c, caja(x - w, y - 30, x + w, y + 600, 50), hx("#C22F4F"), 12); pieza(c, caja(x - w + 28, y + 2, x + w - 28, y + 400, 34), hx("#E0486A"), 0)
    for i, x in enumerate((-420, -145, 145, 420)): buta(x, -210, 125); persona(c, x, -235 + 12 * abs(sen(t * 11 + i * 1.3)), 98, (4, 2, 5, 0)[i], t, boca=.5 + .5 * abs(sen(t * 13 + i)), my=.2, ab=.75, mx=.2)
    # el protagonista, con el cerebro atrás tapándole los ojos
    k = pop(e, 15) if su else 0.; hy = 120; buta(0, 60, 235)
    cerebro(c, 0, hy - 330 + 120 * (1 - min(1, k)), 165, t, risa=1., my=.8, enojo=.6, patas=False, visor=True) if su else None
    persona(c, 0, hy, 215, 1, t, boca=.35 + .45 * abs(sen(t * 12)) if su else .8, mx=0, my=.1, ab=1.2)
    if su:
        for s in (-1, 1): p2 = V((s * 68, hy - 34 + 90 * (1 - min(1, k)) - 6 * abs(sen(t * 9))))[0]; tubo(c, V((s * 170, hy - 300), (s * 285, hy - 170), p2), 26, SESO, 9); mano(c, *p2, 74, -s * .25, -s)
    buta(395, 150, 150); q = c([(395, 520)])[0]; neo("J", 47.6 * 24 + (t * 14) % 40, q[0], q[1], 270 * c.z, .05 * sen(t * 7))
    bx, by = -40, 400; f = lambda P: np.asarray(P, float) + (bx, by); pieza(c, f(V((-105, -60), (105, -60), (80, 220), (-80, 220))), BLA, 11); [pieza(c, f(V((-105 + 60 * i, -60), (-75 + 60 * i, -60), (-62 + 48 * i, 220), (-86 + 48 * i, 220))), ROJO, 0) for i in range(4)]
    for i in range(9): pieza(c, circ(bx - 90 + 22.5 * i, by - 70 - 22 * (i % 2), 27, 14), hx("#FFF3B8"), 7)
    for i in range(12):                    # el pochoclo vuela y no emboca
        u = (t * 1.5 + i * .083 * 5) % 1; s = 1 if i % 2 else -1; x = bx + s * (60 + 240 * u) * (.6 + .06 * i); y = by - 80 - 720 * u * (1 - u) * (1 + .05 * i) + 260 * u * u; su and pieza(c, circ(x, y, 19, 12), hx("#FFF3B8"), 6)
    cerrar(t, sac=.02 * math.exp(-max(0, e) * 8) * su, fl=destello(d, .04) if e < 0 else destello(e, .04)); letra("SUMALO", 170, 540, 300, pop(d - .04), -.04, sale(e, -.08, 0), **AZ); letra("1 PELÍCULA", 155, 540, 275, pop(t - 15.15), -.03); letra("POR DÍA", 130, 540, 415, pop(t - 15.75), -.03, dentro="#FFFFFF")


def cara_cerca(c, t, mx, esc=1., y0=0., asombro=0.):
    """Primerísimo plano: frente, dos ojos, nariz."""
    f = lambda x, y: (x * esc, y0 + y * esc); piel = hx("#E9A878")
    for s in (-1, 1): ojazo(c, *f(s * 225, 0), 178 * esc, mx, 0, 1 + .06 * asombro); linea(c, curva(V(f(s * 90, -215 - 25 * asombro), f(s * 220, -270 - 40 * asombro), f(s * 370, -205 - 25 * asombro))), 52 * esc, hx("#3A2440")); linea(c, curva(V(f(s * 80, 190), f(s * 220, 222), f(s * 350, 175))), 9, mez(piel, hx("#B0446A"), .5))
    nariz(c, *f(0, 270), 200 * esc, mez(piel, hx("#FF7F7F"), .25), 1., w=11)


def plano_espejo(t):
    d = t - ESPEJO; e = t - OJO; k = ss(-.30, .05, e)
    if e < 0:
        z = 1 + .04 * d + 2.6 * k ** 2; c = Cam(0, -150 * min(1, k * 1.5), z, .015 * sen(d * 5)); fondo(lz, c1=hx("#3FBFC9"), c2=hx("#3FBFC9"), c3=BLA, t=0, modo=0.)
        for i in range(-6, 7): linea(c, V((i * 150, -1200), (i * 150, 1200)), 8, hx("#2B9AA8")); linea(c, V((-900, i * 150), (900, i * 150)), 8, hx("#2B9AA8"))
        pieza(c, caja(-395, -545, 395, 335, 90), ORO, 14); pieza(c, caja(-345, -495, 345, 285, 60), hx("#C9F1FA"), 11); en = pop(d + .02, 14); persona(c, 0, -60 + 600 * (1 - min(1, en)), 235, 1, t, boca=.12, mx=0, my=0, ab=1.05)
        pieza(c, V((-560, 285), (560, 285), (560, 1300), (-560, 1300)), hx("#3FBFC9"), 0); [linea(c, V((-900, i * 150), (900, i * 150)), 8, hx("#2B9AA8")) for i in range(2, 7)]; pieza(c, np.vstack([circ(0, 0, 395, 40, 0, pi, ry=60) + (0, 275), circ(0, 0, 395, 40, pi, 2 * pi, ry=1) + (0, 275)])[:40], ORO, 14)
        for x in (-200, 130): linea(c, V((x, -470), (x - 130, -230)), 26, BLA, .55)
        pieza(c, V((-420, 420), (420, 420), (330, 640), (-330, 640)), BLA, 14); pieza(c, caja(-470, 385, 470, 440, 25), BLA, 14)
        q = pop(d - .35, 14); cerebro(c, 440 - 30 * q + 200 * (1 - min(1, q)), -430, 120, t, boca=.05, mx=-.9, my=.6, manos=[(330 + 200 * (1 - min(1, q)), -330, 48, -.5), None], patas=False, giro=-.25)
        cerrar(t, vel=.9 * k, fl=destello(d, .04)); letra("PROBALO", 185, 540, 280, pop(d - .55), -.04 + .02 * sen(t * 16), sale(e, -.12, 0)); return
    n = sum(t >= s for s in SALTOS); u = min([t - s for s in SALTOS if t >= s], default=9.); mx = .85 if n % 2 else -.85; o = 1 if n % 2 else -1; c = Cam(0, 0, 1 + .012 * e, 0.); fondo(lz, c1=hx("#E9A878"), c2=hx("#DD9468"), c3=hx("#E9A878"), t=0, modo=0.); cara_cerca(c, t, mx, 1., -110)
    v = Cam(0, 0); marco = caja(-540, -960, 540, 960, 120); linea(v, np.vstack([marco, marco[:1]]), 96); linea(v, np.vstack([marco, marco[:1]]), 72, ORO)
    for x in (-330, 250): linea(v, V((x, -880), (x - 160, -560)), 30, BLA, .35)
    if t < VISTE: r = 232 + 10 * sen(t * 12); P = circ(o * 225, -110, r * min(1.1, pop(min(e, u) + .03)), 50, ry=r * .9 * min(1.1, pop(min(e, u) + .03))); P = np.vstack([P, P[:1]]); linea(v, P, 40); linea(v, P, 22, AMA)
    # el cerebro, abajo, cortando justo cuando la mirada salta
    q = pop(e - .30, 13); no = t - NO; sn = math.exp(-u * 9) if n else 0.; bx = 300; by = 330 + 500 * (1 - min(1, q)); cerebro(v, bx, by, 135, t, boca=-1. if t > VISTE and no < 0 else .05, risa=1. if no > 0 else 0., mx=-.2 if t < VISTE else .9 * sen(t * 7), my=-.8, manos=[(bx - 190, by - 10, 58, -.2), None], patas=False, giro=.05 * sen(t * 6) - .08 * sn); tijera(v, bx - 195, by - 70, 135, .9 * min(1, u / .22) if n else .9 * (.6 + .4 * sen(t * 6)), -.35)
    cerrar(t, sac=.004 * sn, fl=destello(e, .04) if e < .3 else (1, 1, 1, 0)); letra("ESTE OJO", 150, 540, 330, pop(e - .10), -.03, sale(t, 19.05, 19.14), **AZ); letra("¡Y ESTE!", 160, 540, 330, pop(t - 19.18), .03, sale(t, VISTE - .06, VISTE), **AZ); letra("¿SE MOVIERON?", 102, 540, 330, pop(t - VISTE), .02 * sen(t * 9), sale(no, -.06, 0), dentro="#FFFFFF"); letra("¡NO!", 270, 540, 330, pop(no), -.06, sale(t, NUNCA - .06, NUNCA), **RO); letra("NUNCA", 215, 540, 330, pop(t - NUNCA - .25) * (1 + .03 * sen(t * 26)), -.04, **RO)


def plano_celu(t):
    d = t - CELU; e = t - MUEVEN; su = e > 0; c = Cam(0, 0, .98 + .03 * d + .10 * (1 - math.exp(-max(0, e) * 8)), .02 * sen(d * 3) + .02 * sen(t * 19) * su); fondo(lz, c1=mez(hx("#2FB7D6"), hx("#FF9A3C"), 1. * su), c2=mez(hx("#7A4FD0"), hx("#D02F62"), 1. * su), c3=AMA if su else BLA, t=t, modo=1., giro=t * (.6 + 1.6 * su), ce=(0, -80)); en = min(1, pop(d + .03, 14)); Y = 900 * (1 - en)
    ap = pop(d - .75, 13); q = min(1, ap); by = -60 - 50 * rebote(e, 13, 3) * su
    if ap > 0: cerebro(c, 330 + 130 * (1 - q) - 250 * 0, by - 250, 175, t, boca=.95 if su else .05, mx=-.9, my=.5, ab=1.35 if su else 1., manos=None, patas=False, giro=.18, visor=not su)
    pieza(c, caja(-318, -500 + Y, 318, 430 + Y, 66), hx("#2B2350"), 14); pieza(c, caja(-282, -462 + Y, 282, 392 + Y, 40), hx("#E9A878"), 8)
    m = -.85 * math.cos(e * 11) if su else 0.          # en la filmación, los ojos barren de lado a lado
    cara_cerca(c, t, m, .60, -110 + Y, asombro=1. * su)
    if su:
        for s in (-1, 1): [linea(c, V((s * 135 - 60 * m - 95 * np.sign(cos(e * 11 - pi / 2)), -110 + k * 40), (s * 135 - 60 * m - 150 * np.sign(cos(e * 11 - pi / 2)), -110 + k * 40)), 13 * abs(sen(e * 11)), BLA, .8) for k in (-1, 0, 1)]
    if not su: int(t * 3) % 2 == 0 and pieza(c, circ(-225, -410 + Y, 22, 20), ROJO, 7)
    pieza(c, circ(0, 325 + Y, 46, 30), BLA, 9); pieza(c, circ(0, 325 + Y, 31, 24) if not su else V((-16, 303), (-16, 347), (24, 325)), ROJO if not su else hx("#2B2350"), 0)
    for i in range(4): yy = -40 + 92 * i + Y; linea(c, V((-345, yy + 20), (-296, yy)), 78); linea(c, V((-345, yy + 20), (-296, yy)), 58, hx("#E9A878"))
    linea(c, V((345, 250 + Y), (288, 120 + Y)), 96); linea(c, V((345, 250 + Y), (288, 120 + Y)), 74, hx("#E9A878"))
    if su: [pieza(c, V((0, -34), (18, 8), (0, 24), (-18, 8)) + (480 - 330 * (i % 2) + 40 * i * .3, by - 380 - 120 * ((t * 2 + i * .3) % 1)), hx("#7FD3F5"), 6) for i in range(3)]
    cerrar(t, sac=.024 * math.exp(-max(0, e) * 7) * su, vel=.7 * math.exp(-max(0, e) * 7) * su, fl=destello(d, .04) if not su else destello(e, .04)); letra("FILMATE", 180, 540, 300, pop(d - .12), -.03, sale(e, -.06, 0), **AZ); letra("¡SE MUEVEN!", 140, 540, 290, pop(e) * (1 + .03 * sen(t * 30)), -.05, **RO)


def plano_final(t):
    """La sala de control, adentro de la cabeza. Termina con las manos en la lente."""
    d = t - FINAL; e = t - QUIEN; g = t - TAPA; k = ss(-.05, .55, e); c = Cam(0, -40 + 40 * k, 1. + .03 * d + .55 * k, .01 * sen(d * 5)); fondo(lz, c1=hx("#1B1248"), c2=hx("#7A2F8A"), c3=BLA, t=t, modo=0.)
    for s, n in ((-1, "A"), (1, "B")):
        gi = s * .03; f = lambda P: rot(P, gi) + (s * 265, -330); pieza(c, f(caja(-235, -225, 235, 225, 40)), hx("#46507A"), 13); pega_foto(c, n if k < .5 else ("B" if n == "A" else "A"), s * 265, -330, 420, 400, gi); q = f(caja(-212, -202, 212, 202, 26)); linea(c, np.vstack([q, q[:1]]), 24, hx("#46507A")); u = (t * 1.2) % 1; linea(c, f(V((-205, -200 + 400 * u), (205, -200 + 400 * u))), 10, BLA, .35)
    cerebro(c, 0, 90, 235, t, boca=.05, risa=.55 * (e > .1), mx=0 if e > -.1 else .9 * sen(d * 9), my=0 if e > -.1 else -.8, ab=1. - .35 * k, enojo=.45 * (e > 0), manos=None, patas=False, giro=.03 * sen(t * 6))
    pieza(c, V((-620, 330), (620, 330), (760, 1200), (-760, 1200)), hx("#5A66B8"), 14)
    for i in range(9): on = int(t * 7 + i * 1.7) % 3 == 0; pieza(c, circ(-440 + 110 * i, 385, 28, 20, ry=20), hx(("#FF4F6D", "#FFE14D", "#3FD9D2")[i % 3]) if on else hx("#33265E"), 8)
    r = 1 + 6.5 * ss(-.12, .30, g)
    for s in (-1, 1): h = V((s * 330, 300 + 14 * sen(t * 20 + s)))[0]; w = ss(-.05, .30, g); h = h * (1 - w) + V((s * 130, 60))[0] * w; tubo(c, V((s * 250, 130), (s * (400 - 100 * w), 250), h), 30 * r ** .5, SESO, 11); mano(c, *h, 88 * r, -s * .1, -s)
    cerrar(t, vel=.5 * ss(-.1, .2, g), fl=destello(d, .05)); letra("ENTONCES...", 135, 540, 290, pop(d - .08), -.03, sale(e, -.10, 0), dentro="#FFFFFF"); letra("¿VOS O ÉL?", 152, 540, 290, pop(e - .15), .03 * sen(t * 12), sale(g, .02, .1))


PL = [(0, plano_tapa), (MOVES, plano_mueve), (FOTO, plano_foto), (EDIT, plano_edita), (NADA, plano_nada), (CINE, plano_cine), (ESPEJO, plano_espejo), (CELU, plano_celu), (FINAL, plano_final)]
def cuadro(t):
    for n in "A12B": foto(n)
    [p for a, p in PL if t >= a - 1e-6][-1](t); E.subtitulo(t); return np.frombuffer(E.sal.read(components=3), "u1").reshape(H, W, 3)[::-1]


if __name__ == "__main__" and sys.argv[1] == "prueba":
    for x in sys.argv[3:]: Image.fromarray(cuadro(float(x))).resize((540, 960)).save(f"{sys.argv[2]}/{float(x):05.2f}.jpg", quality=88)
elif __name__ == "__main__" and sys.argv[1] == "tramo":
    import subprocess; q0, q1 = (round(float(x) * FPS) for x in sys.argv[3:5]); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "16M", "-bufsize", "32M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(cuadro(q / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
