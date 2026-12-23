"""Música y efectos de "Cleopatra y el iPhone", por código. Lee build/cleo_voz.wav y deja build/cleo_mezcla.wav."""
import sys, os, math, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guion_cleo import *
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
def splat(f=300): d = .32; t = tt(d); return S.fil(S.ruido(d), [200, 1700], "band") * np.exp(-t * 17) * (1 + .8 * np.sin(2 * np.pi * 34 * t)) + plop(f, .32) * .8
def snif(d=.4): t = tt(d); return S.fil(S.ruido(d), [900, 5200], "band") * np.sin(np.pi * np.minimum(1, t / d) ** .8) * (.7 + .3 * np.sin(2 * np.pi * 27 * t))
def golpe(p, t, g=1.): pon(p, bum(1.1, 125, 30), t, 1.1 * g); pon(p, S.trueno(.9, .8, int(t * 10)), t, .5 * g)
def tada(p, t, ms=(72, 76, 79), g=.2):
    for i, m in enumerate(ms): pon(p, campana(nota(m), .8), t + .05 * i, g)


def barrito(d=.8): t = tt(d); f = np.interp(t / d, [0, .2, .6, 1], [260, 620, 540, 380]) * (1 + .03 * np.sin(2 * np.pi * 26 * t)); x = 2 * ((np.cumsum(f) / SR) % 1) - 1; return S.fil(np.tanh(2 * x), [500, 3200], "band") * np.minimum(1, t / .04) * np.minimum(1, (d - t) / .2)
def rugido(d=.8): t = tt(d); f = np.interp(t / d, [0, .25, 1], [70, 130, 60]) * (1 + .05 * np.sin(2 * np.pi * 21 * t)); x = 2 * ((np.cumsum(f) / SR) % 1) - 1 + .6 * S.ruido(d); return np.tanh(2 * S.fil(x, [90, 1500], "band")) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .3)
def clic(): return np.concatenate([tic(True)[:int(.05 * SR)], tic(False)])
def trombon(p, t, g=.2):
    """Fua, fua, fuaaa."""
    for i, (m, d) in enumerate(((58, .2), (57, .2), (55, .5))): x = tt(d); f = nota(m) * (1 + .02 * np.sin(2 * np.pi * 7 * x)); pon(p, S.fil(np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR)), 1500) * np.minimum(1, x / .03) * np.minimum(1, (d - x) / .06), t + .22 * i, g)


def efectos():
    p = np.zeros((N, 2)); r = np.random.default_rng(6)
    # selfie
    pon(p, clic(), .62, 1.1, .4); pon(p, S.chispa(.2), .62, .3); pon(p, campana(2093, .8), .64, .14); pon(p, boing(230), 1.35, .4); tada(p, 1.40, (76, 79, 84, 88), .14)
    for i in range(4): pon(p, plop(700 + 120 * i, .1), 1.6 + .2 * i, .22, -.5 + .3 * i)
    pon(p, soplo(.4, 300, 4200, .6), YOYO - .22, .5)
    for i in range(4): pon(p, bum(.3, 150, 60), YOYO + .12 + .24 * i, .6); pon(p, tic(), YOYO + .12 + .24 * i, .4)
    pon(p, vocecita(420, .7, r, .6), YOYO + 1.17, .22); trombon(p, YOYO + 1.25, .16)
    # la cuenta
    pon(p, plop(300, .2), DUDA, .5); pon(p, vocecita(180, .5, r, .9), DUDA + .08, .14); pon(p, desliza(1500, 400, .16), CALCU - .10, .12); golpe(p, CALCU + .10, .7); pon(p, boing(210), CALCU + .12, .45); [pon(p, tic(True), CALCU + .3 + .09 * i, .3) for i in range(4)]
    # las dos carreras
    for i in range(8): pon(p, bum(.25, 160 + 12 * i, 70), LINEA + .02 + .118 * i, .55); pon(p, tic(), LINEA + .02 + .118 * i, .35)
    tada(p, LINEA + .98, (72, 76, 79), .12)
    for a, b in ((SALE, 9.72), (10.98, 12.15)):
        d = b - a; pon(p, vocecita(700, .3, r, 1.6), a - .05, .16); pon(p, soplo(d + .1, 260, 4600, .7), a, .5)
        for i in range(int(d / .055)): pon(p, tic(i % 5 == 0), a + .055 * i, .12)
        pon(p, desliza(1700, 700, .22), b - .16, .09); golpe(p, b, .5); pon(p, campana(1568, .8), b, .25)
    pon(p, vocecita(300, .3, r, 1.4), 8.62, .12); pon(p, vocecita(170, .3, r, 1.2), 11.62, .12); pon(p, vocecita(760, .35, r, 1.4), 12.2, .14)
    # el podio
    pon(p, desliza(300, 1300, .7), CARRERA, .10); tada(p, 13.42, (72, 76, 79, 84), .18); pon(p, bum(.5, 150, 50), 13.42, .6); golpe(p, SIGLOS, .7); trombon(p, 14.75, .16); gran = np.stack([S.fil(S.ruido(1.8), [500, 2400], "band") for _ in (0, 1)], 1); q = tt(1.8); gran *= (np.minimum(1, q / .15) * np.minimum(1, (1.8 - q) / .8))[:, None]; pon(p, gran, 13.45, .22)
    # la antigüedad
    pon(p, plop(360, .2), VIEJA, .4); pon(p, vocecita(150, .5, r, .85), VIEJA + .3, .14); pon(p, clic(), VIEJA + .95, .6, -.3); pon(p, vocecita(200, .5, r, 1.6), ACHIS - .52, .20); pon(p, S.fil(S.ruido(.5), [500, 4500], "band") * np.exp(-tt(.5) * 9), ACHIS, 1.1); golpe(p, ACHIS, .8); pon(p, vocecita(330, .22, r, .6), ACHIS, .25)
    for i in range(6): pon(p, tic(), ACHIS + .25 + .09 * i * r.uniform(.8, 1.2), .3, r.uniform(-.8, .2))
    # obreros y mamut
    for i in range(3): pon(p, vocecita(170, .22, r, .8), OBRA + .10 + .36 * i, .16, -.3); pon(p, vocecita(230, .22, r, .8), OBRA + .12 + .36 * i, .12, .3); pon(p, S.fil(S.ruido(.25), [200, 900], "band") * np.sin(np.pi * tt(.25) / .25), OBRA + .12 + .36 * i, .4)
    pon(p, soplo(.45, 400, 4600, .5), MAMUT - .2, .5); viento = np.stack([S.fil(S.ruido(1.85), [350, 1100], "band")] * 2, 1) * np.minimum(1, np.minimum(tt(1.85) / .3, (1.85 - tt(1.85)) / .3))[:, None]; pon(p, viento, MAMUT, .18); pon(p, bum(.5, 100, 40), MAMUT + .18, .7); pon(p, plop(260, .25), MAMUT + .2, .4); pon(p, barrito(.75), MAMUT + .75, .55)
    # hay una peor
    golpe(p, PARA, .8); pon(p, np.tanh(3 * desliza(2400, 500, .32)) * .6, PARA, .22); pon(p, vocecita(620, .4, r, .9), PARA + .02, .12)
    [pon(p, bum(.3, 90, 35), REX - .30 + .16 * i, .7) for i in range(2)]; pon(p, rugido(.6), REX, .55); [pon(p, vocecita(260, .18, r, 1.5), REX + .85 + .24 * i, .16) for i in range(4)]; pon(p, desliza(900, 300, .15), VOS - .12, .12); pon(p, splat(300), VOS, .6); pon(p, boing(240), VOS + .04, .3); tada(p, VOS + .08, (79, 84, 88), .12); pon(p, vocecita(700, .5, r, .7), VOS + .15, .12, .5)
    pon(p, soplo(.35, 300, 3600, .6), ESTEGO - .2, .45); pon(p, vocecita(240, .7, r, .6), ESTEGO + .12, .24); trombon(p, ESTEGO + .15, .15); pon(p, plop(380, .2), CONSUELO + .1, .5); [pon(p, plop(300, .12), CONSUELO + .35 + .2 * i, .3) for i in range(3)]
    for i in range(16): pon(p, vocecita(r.uniform(200, 560), .25, r, r.uniform(.8, 1.3)), CREEN + r.uniform(0, 1.0), .07, r.uniform(-.8, .8))
    pon(p, bum(.5, 140, 50), CREEN, .6); pon(p, soplo(.45, 400, 5000, .6), OTRAVEZ - .4, .4); pon(p, campana(1318, .8), OTRAVEZ + .1, .2)
    return S.eco(p, .10)


def musica():
    """Pizzicato rápido en un modo de aire oriental, con bajo y palmas; se calla en los remates y engancha con el principio."""
    p = np.zeros((N, 2)); n = 144; paso = FIN / n; pr = [(45, 57, 61, 64, 69), (46, 58, 62, 65, 70), (45, 57, 61, 64, 69), (43, 55, 58, 62, 67)]; mel = [4, 2, 3, 2, 4, 3, 1, 2]; P = {}; piz = lambda f: (sen(f, tt(.4)) + .5 * sen(2 * f, tt(.4)) + .22 * sen(3 * f, tt(.4))) * np.exp(-tt(.4) * 14) * np.minimum(1, tt(.4) / .002)
    calla = [(0, .5), (YOYO + 1.10, YOYO + 1.6), (CALCU, CALCU + .5), (IPH - .05, IPH + .5), (SIGLOS - .1, SIGLOS + .35), (ACHIS - .5, ACHIS + .5), (MAMUT - .1, MAMUT + .3), (PARA - .08, PARA + .75), (VOS - .15, VOS + .2), (ESTEGO - .05, CONSUELO), (OTRAVEZ - .2, FIN)]
    for k in range(n):
        t = k * paso; c = pr[(k // 8) % 4]
        if any(a <= t < b for a, b in calla): continue
        for m, g, pa in ((c[mel[k % 8]] + 12, .13, .35), (c[mel[(k + 3) % 8]] + (0 if k % 2 else 12), .06, -.4)): P.setdefault(m, piz(nota(m))); pon(p, P[m], t, g, pa)
        if k % 4 == 0: pon(p, bum(.2, 115, 52), t, .34)
        if k % 8 in (0, 3, 4, 6): x = tt(.28); pon(p, np.tanh(2 * sen(nota(c[0] - 12 + 7 * (k % 8 == 6)), x)) * np.exp(-x * 8), t, .16)
        if k % 4 == 2: x = tt(.12); pon(p, S.fil(S.ruido(.12), [1100, 4200], "band") * np.exp(-x * 45), t, .20)
        pon(p, S.fil(S.ruido(.04), 7000, "high") * np.exp(-tt(.04) * 120), t, .035 + .025 * (k % 2), .2)
    return S.eco(p, .12)


v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/cleo_voz.wav", "-af", f"highpass=f=70,equalizer=f=130:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,aresample={SR}", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); v = np.pad(v, (0, N))[:N]; v = v / abs(v).max() * .85; voz = S.eco(np.stack([v, v], 1), .04)
fx, mu = efectos(), musica(); e = np.minimum(1, np.sqrt(np.maximum(S.fil(v ** 2, 5, o=1), 0)) / .1); k = int(.09 * SR); e = np.maximum(e, np.pad(e[k:], (0, k)))          # los efectos bajan un instante antes de la palabra
x = np.tanh(fx * .85) * (1 - .82 * e)[:, None] * .82 + mu * (1 - .58 * e)[:, None] * .78; m = np.tanh((voz + x) * .9) * np.minimum(1, (FIN - T) / .02)[:, None]; S.guardar("cleo_crudo", m); S.guardar("cleo_musica", mu); S.guardar("cleo_efectos", np.tanh(fx * .85))
mide = lambda f: float(subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split("LUFS")[0])
gan = -14 - mide(f"{B}/cleo_crudo.wav")
for _ in range(3): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/cleo_crudo.wav", "-af", f"volume={gan:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample=48000", f"{B}/cleo_mezcla.wav"], check=True); q = mide(f"{B}/cleo_mezcla.wav"); gan += -14 - q
print("LUFS", q)
