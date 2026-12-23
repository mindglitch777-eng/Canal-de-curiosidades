"""Música y efectos de "Este camarón tiene una pistola", por código. Lee build/camaron_voz.wav y deja build/camaron_mezcla.wav."""
import sys, os, math, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guion import *
import ritmo; ritmo.FIN = FIN
import sonido as S
B, N, T, SR = S.B, S.N, S.T, S.SR; pon, bum, soplo, tt, tic, campana, chispa = S.pon, S.bum, S.soplo, S.tt, S.tic, S.campana, S.chispa; sen = lambda f, t: np.sin(2 * np.pi * f * t); nota = lambda m: 440 * 2 ** ((m - 69) / 12)


def desliza(f0, f1, d, forma=1.): t = tt(d); f = f0 * (f1 / f0) ** ((t / d) ** forma); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .02)
def plop(f=420, d=.13): t = tt(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.6 * t / d)) / SR) * np.exp(-t * 22) * np.minimum(1, t / .002)
def boing(f=170, d=.6): t = tt(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(2 * np.pi * 13 * t) * np.exp(-t * 4))) / SR) * np.exp(-t * 5) + .3 * sen(f * 2.7, t) * np.exp(-t * 9)
def vocecita(f, d, r, sube=1.12):
    """Un personajito: tono con vibrato y dos resonancias de vocal."""
    t = tt(d); g = f * (1 + (sube - 1) * np.minimum(1, t / .12)) * (1 + .03 * np.sin(2 * np.pi * r.uniform(6, 9) * t + r.uniform(0, 6))); x = 2 * ((np.cumsum(g) / SR) % 1) - 1; k = f / 420
    return (S.fil(x, [850 * k ** .3, 1250 * k ** .3], "band") * 1.2 + S.fil(x, [1500 * k ** .3, 2300 * k ** .3], "band") * .6) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .1)
def prrt(d=.6, f0=95, f1=150, semilla=1):
    """Pedo de trompetita: pulsos graves irregulares con aire."""
    r = np.random.default_rng(semilla); t = tt(d); u = t / d; f = f0 * (f1 / f0) ** (u ** 2) * (1 + .16 * np.sin(2 * np.pi * 9 * t + 2 * u)) * np.interp(t, np.linspace(0, d, 24), 1 + .10 * r.normal(size=24)); p = (np.cumsum(f) / SR) % 1; x = np.where(p < .38, np.sin(np.pi * p / .38), -.18) + .12 * r.normal(size=len(t)) * (p < .4)
    x = S.fil(x, [90, 2600], "band") + 1.3 * S.fil(x, [380, 760], "band"); return np.tanh(2.2 * x) * np.minimum(1, t / .012) * np.minimum(1, (d - t) / .05)
def splat(f=300): d = .32; t = tt(d); return S.fil(S.ruido(d), [200, 1700], "band") * np.exp(-t * 17) * (1 + .8 * np.sin(2 * np.pi * 34 * t)) + plop(f, .32) * .8
def snif(d=.4): t = tt(d); return S.fil(S.ruido(d), [900, 5200], "band") * np.sin(np.pi * np.minimum(1, t / d) ** .8) * (.7 + .3 * np.sin(2 * np.pi * 27 * t))
def sirena(d): t = tt(d); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(780 + 260 * np.sign(np.sin(2 * np.pi * 4 * t))) / SR)) * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .05)
def golpe(p, t, g=1.): pon(p, bum(1.1, 125, 30), t, 1.1 * g); pon(p, S.trueno(.9, .8, int(t * 10)), t, .5 * g)
def tada(p, t, ms=(72, 76, 79), g=.2):
    for i, m in enumerate(ms): pon(p, campana(nota(m), .8), t + .05 * i, g)


def cae(p, f, d, t, g, pan=0.): pon(p, desliza(f, f * .3, d), t, g, pan)
def clac(g=1.):
    """El chasquido: un golpe seco y agudo con cuerpo grave."""
    t = tt(.35); x = S.fil(S.ruido(.35), 1500, "high") * np.exp(-t * 70) * 1.6 + S.fil(S.ruido(.35), [250, 1400], "band") * np.exp(-t * 26) + .9 * np.sin(2 * np.pi * np.cumsum(420 * np.exp(-t * 14) + 60) / SR) * np.exp(-t * 14); return np.tanh(2 * x) * g
def disparo(p, t, g=1.): pon(p, clac(), t, .95 * g); pon(p, bum(1., 140, 34), t, 1. * g); pon(p, S.trueno(.8, .9, int(t * 10)), t, .45 * g)
def glu(p, t, n, r, g=.2): [pon(p, plop(r.uniform(300, 900), .10), t + .07 * i, g, r.uniform(-.6, .6)) for i in range(n)]


def efectos():
    p = np.zeros((N, 2)); r = np.random.default_rng(6); x = tt(FIN); mar_ = S.fil(S.ruido(FIN), [90, 420], "band")[:N]; p += np.stack([mar_, mar_], 1) * .02
    # duelo
    for i in range(4): pon(p, S.fil(S.ruido(.08), [500, 2200], "band") * np.exp(-tt(.08) * 40), .05 + .29 * i, .22, -.6 + .4 * i)
    pon(p, boing(150, .3), .06, .25); pon(p, boing(190, .3), .28, .22); pon(p, tic(True), PUM - .22, .5); disparo(p, PUM - .06); pon(p, soplo(1.6, 300, 4200, .92), PUM + .1, .45); pon(p, vocecita(300, .7, r, 1.5), PUM + .85, .16)
    pon(p, plop(300, .2), SOLC, .5); pon(p, soplo(.5, 900, 3000, .5), SOLC + .1, .25, .5); pon(p, vocecita(330, .45, r, 1.6), SOLC + .80, .32); pon(p, bum(.5, 130, 50), SOLC + .78, .6)
    # dedo y gimnasio
    pon(p, plop(420, .16), DEDO + .05, .5); pon(p, desliza(500, 1500, .2), DEDO + .30, .09); pon(p, clac(), DEDO + .95, .7); pon(p, vocecita(520, .42, r, .7), DEDO + 1.0, .32)
    for i, a in enumerate((.42, .86, 1.30)): pon(p, desliza(220 + 50 * i, 520 + 120 * i, .2), GYM + a - .18, .12); pon(p, campana(620, .5), GYM + a, .22); pon(p, bum(.4, 120, 50), GYM + a, .65); pon(p, plop(200 + 60 * i, .2), GYM + a + .03, .45)
    tada(p, GYM + 1.62, (72, 76, 79, 84), .16)
    # la cierra
    for i in range(8): pon(p, tic(i % 2 == 0), RAP + .12 + .11 * i - .003 * i * i, .16 + .02 * i)
    pon(p, desliza(180, 900, .95, 1.6), RAP + .15, .07); disparo(p, CLAC); pon(p, soplo(.8, 500, 6500, .45), CLAC + .22, .9); cae(p, 1500, .5, CLAC + .50, .12)
    for i in range(3): pon(p, desliza(700, 1500, .14), CLAC + .62 + .15 * i, .08)
    pon(p, S.fil(sirena(.55), 3000), MULTA - .32, .06); pon(p, bum(.4, 150, 60), MULTA, .6); pon(p, campana(1760, .6), MULTA + .02, .25)
    # burbuja, puños y calor
    pon(p, desliza(160, 760, .28), BURB, .22); pon(p, plop(240, .26), BURB + .2, .9); pon(p, boing(260, .45), BURB + .24, .30); pon(p, vocecita(720, .3, r, 1.3), BURB + .36, .24); glu(p, BURB + .6, 7, r)
    for i in range(8): pon(p, splat(180 + 22 * i), APLA + .06 + .12 * i, .30, (-1) ** i * .5); pon(p, vocecita(760 + 70 * i, .1, r, .8), APLA + .1 + .12 * i, .12)
    pon(p, clac(), CALOR, .7); pon(p, bum(1.2, 110, 30), CALOR, .9); pon(p, soplo(1.4, 300, 5200, .93), CALOR + .05, .5); pon(p, desliza(300, 2400, 1.3, 1.5), CALOR + .05, .07); pon(p, chispa(.5), TERMO, .7); golpe(p, TERMO, .8)
    for i in range(12): pon(p, campana(r.uniform(2400, 5200), .35), TERMO + .05 + .05 * i, .05, r.uniform(-.8, .8))
    # el Sol de vacaciones
    for i, m in enumerate((67, 72, 76, 79)): pon(p, campana(nota(m), .8), SOL + .04 + .11 * i, .12)
    pon(p, tic(True), SOL + .75, .4); pon(p, boing(230, .4), SOL + 1.35, .35); pon(p, vocecita(340, .4, r, 1.5), SOL + 1.38, .28)
    glu(p, ENTERA + .05, 6, r, .12); pon(p, plop(1500, .05), ENTERA + .85, .30); pon(p, tic(), ENTERA + .85, .25); t = tt(.5); pon(p, S.fil(S.ruido(.5), [300, 1100], "band") * (1 + np.sin(2 * np.pi * 24 * t)) * np.sin(np.pi * t / .5), ENTERA + 1.45, .30)
    # el golpe
    pon(p, tic(True), ZAS - .2, .5); disparo(p, ZAS); pon(p, boing(150, .9), ZAS + .05, .55)
    for i in range(9): pon(p, campana(nota(84 + (i * 5) % 12), .4), ZAS + .30 + .12 * i, .07, sen(.5, i * .25))
    pon(p, bum(.4, 100, 45), ZAS + 1.12, .6); tada(p, GOLPE + 1.75, (79, 84), .15)
    # guerra
    t = tt(1.0); pon(p, np.sin(2 * np.pi * 980 * t) * np.exp(-t * 4.5), GUERRA + .12, .22); pon(p, np.sin(2 * np.pi * 980 * t) * np.exp(-t * 4.5), SONAR + .05, .16)
    a = GUERRA + .85; i = 0
    while a < SONAR + 1.02: pon(p, clac(), a, .20 + .22 * min(1, i / 22), r.uniform(-.9, .9)); a += r.uniform(.045, .13) * (1 if a < SONAR else .62); i += 1
    pon(p, vocecita(300, .55, r, 1.4), SONAR + 1.06, .42); pon(p, bum(.5, 130, 45), SONAR + 1.05, .6)
    # sin pistola, con pistolón
    for i in range(5): pon(p, desliza(300 + 30 * i, 380 + 40 * i, .09), ROBO + .05 + .1 * i, .12)
    pon(p, plop(170, .3), ROBO + .55, 1.); pon(p, clac(), ROBO + .55, .3); cae(p, 1300, .5, ROBO + .62, .10, .5)
    for i, a in enumerate((.12, .38, .64)): pon(p, desliza(200 + 90 * i, 620 + 240 * i, .14), OTRA + a, .20); pon(p, plop(260 + 90 * i, .18), OTRA + a + .02, .7); pon(p, bum(.35, 120, 50), OTRA + a, .5)
    pon(p, plop(1300, .09), OTRA + .84, .45); tada(p, OTRA + .66, (76, 81, 85), .13)
    for i in range(3): pon(p, clac(), FINAL + .17 + .35 * i, .16)
    for i in range(3): pon(p, vocecita(700 + 130 * i, .25, r, 1.4), FINAL + .50 + .05 * i, .10); pon(p, soplo(.4, 500, 4200, .5), FINAL + .60, .35, .5)
    return S.eco(p, .10)


def musica():
    """Duelo del oeste bajo el agua: guitarra punteada, galope y silbido; se calla en los remates y engancha con el principio."""
    p = np.zeros((N, 2)); n = 160; paso = FIN / n; pr = [(45, 57, 60, 64, 69), (45, 57, 60, 64, 69), (41, 53, 57, 60, 65), (40, 52, 56, 59, 64)]; mel = [1, 3, 4, 3, 2, 3, 4, 3]; P = {}
    def cuerda(m): t = tt(.55); f = nota(m); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (7 + 3 * k)) / k ** 1.1 for k in range(1, 8)) * np.minimum(1, t / .002)
    def silbo(m, d): t = tt(d); return np.sin(2 * np.pi * np.cumsum(nota(m) * (1 + .012 * np.sin(2 * np.pi * 5.6 * t) * np.minimum(1, t / .2))) / SR) * np.minimum(1, t / .04) * np.minimum(1, (d - t) / .08)
    calla = [(PUM - .25, PUM + .5), (CLAC - .5, CLAC + .3), (BURB - .05, BURB + .3), (CALOR - .1, CALOR + .3), (TERMO - .1, TERMO + .3), (ENTERA + .7, GOLPE), (ZAS - .4, ZAS + .4), (GUERRA - .05, GUERRA + .6), (SONAR + .95, ROBO), (ROBO + .4, OTRA + .1)]; no = lambda t: any(a <= t < b for a, b in calla)
    for k in range(n):
        t = k * paso; c = pr[(k // 8) % 4]
        if no(t): continue
        m = c[mel[k % 8]]; P.setdefault(m, cuerda(m)); pon(p, P[m], t, .15, .35 * (-1) ** k)
        if k % 8 in (0, 4): pon(p, cuerda(c[0]), t, .26); pon(p, bum(.2, 115, 52), t, .32)
        if k % 4 != 1: x = tt(.05); pon(p, S.fil(S.ruido(.05), [900, 2600], "band") * np.exp(-x * 90), t, .16 if k % 4 == 0 else .09, .2)
        if k % 8 == 4: x = tt(.12); pon(p, S.fil(S.ruido(.12), [1100, 4200], "band") * np.exp(-x * 45), t, .20)
    for k0 in range(0, n, 32):                      # silbido
        for a, d, m in ((0, 1, 81), (1, 1, 86), (2, 1, 81), (3, 1, 86), (4, 6, 81), (16, 3, 77), (20, 3, 79), (24, 6, 76)):
            t = (k0 + a) * paso
            if not no(t): pon(p, silbo(m, d * paso * .95), t, .06, -.2)
    return S.eco(p, .16)


v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/camaron_voz.wav", "-af", f"highpass=f=70,equalizer=f=130:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,aresample={SR}", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); v = np.pad(v, (0, N))[:N]; v = v / abs(v).max() * .85; voz = S.eco(np.stack([v, v], 1), .04)
fx, mu = efectos(), musica(); e = np.minimum(1, np.sqrt(np.maximum(S.fil(v ** 2, 5, o=1), 0)) / .1); k = int(.09 * SR); e = np.maximum(e, np.pad(e[k:], (0, k)))          # los efectos bajan un instante antes de la palabra
x = np.tanh(fx * .85) * (1 - .82 * e)[:, None] * .82 + mu * (1 - .58 * e)[:, None] * .78; m = np.tanh((voz + x) * .9) * np.minimum(1, (FIN - T) / .02)[:, None]; S.guardar("camaron_crudo", m); S.guardar("camaron_musica", mu); S.guardar("camaron_efectos", np.tanh(fx * .85))
mide = lambda f: float(subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split("LUFS")[0])
gan = -14 - mide(f"{B}/camaron_crudo.wav")
for _ in range(3): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/camaron_crudo.wav", "-af", f"volume={gan:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample=48000", f"{B}/camaron_mezcla.wav"], check=True); q = mide(f"{B}/camaron_mezcla.wav"); gan += -14 - q
print("LUFS", q)
