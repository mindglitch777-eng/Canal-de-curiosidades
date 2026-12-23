"""Música y efectos de "Si lo oliste, ya lo tenés adentro", por código. Lee build/pedo_voz.wav y deja build/pedo_mezcla.wav."""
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


def efectos():
    p = np.zeros((N, 2)); r = np.random.default_rng(6)
    pon(p, prrt(.62), 0, .85); pon(p, prrt(.16, 150, 210, 3), .66, .35); t = tt(1.4); pon(p, sen(110, t) * .5 + S.fil(S.ruido(1.4), 220), 0, .05)
    for i in range(5): pon(p, vocecita(260 + 60 * i, .16, r, .8), .10 + .06 * i, .06, -.6 + .3 * i)
    # adentro
    pon(p, plop(500, .16), NARIZ, .4); pon(p, snif(.62), ENTRA - .62, .50); pon(p, desliza(280, 1700, .45, 1.6), ENTRA - .45, .12); pon(p, plop(240, .26), ENTRA, 1.); pon(p, bum(.6, 150, 45), ENTRA, .8); pon(p, boing(190), ENTRA + .04, .35); pon(p, soplo(1.0, 200, 3600, .92), HUECO, .55); pon(p, bum(.5, 90, 40), SALTO - .02, .5)
    for i in range(7): t = SALTO + max(0, -.25 + .20 * i); pon(p, boing(240 + 30 * (i % 3), .4), t, .32, (-1) ** i * -.5); pon(p, vocecita(620 + 90 * (i % 4), .34, r, 1.5), t + .06, .16, (-1) ** i * -.5); pon(p, plop(700, .09), t + .60, .28)
    pon(p, soplo(MOCO - TUNEL + .1, 260, 4800, .85), TUNEL, .55)
    for i in range(9): pon(p, vocecita(480 + 80 * (i % 5), 1.45 - .08 * i, r, 1.9), TUNEL + .08 + .07 * i, .062, -.8 + .2 * i)
    for i, t0 in enumerate((.08, .30, .55, .75, .95, 1.1)): pon(p, splat(260 + 40 * i), MOCO + t0, .62, (-.5, .4, 0, .7, -.7, .1)[i]); pon(p, vocecita(560 + 50 * i, .18, r, .7), MOCO + t0 + .04, .10)
    # rueda de reconocimiento
    for i in range(4): pon(p, plop(420 + 90 * i, .15), INOC + .02 + .13 * i, .5, -.6 + .4 * i)
    for a in (.95, 1.55): pon(p, chispa(.22), INOC + a, .55); pon(p, desliza(2200, 6500, .5), INOC + a + .05, .015)
    pon(p, tic(True), INOC + .78, .35)
    for i, m in enumerate((72, 76, 79, 84, 88)): pon(p, campana(nota(m), 1.), SELLO - .12 + .04 * i, .10, -.6 + .3 * i)
    pon(p, bum(.5, 170, 60), SELLO + .02, .7)
    # el culpable
    pon(p, desliza(1500, 300, .25), CULP, .10); pon(p, bum(.5, 130, 50), CULP + .2, .55); pon(p, tic(True), CULP + .60, .7); golpe(p, CULP + .62, .7); pon(p, prrt(.22, 110, 90, 5), CULP + .92, .40); pon(p, soplo(1.0, 5500, 260, .3), ZUMO, .55)
    for i in range(46): pon(p, plop(r.uniform(600, 1900), .07), ZUMO + .9 * (i / 46) ** 1.4, .14, r.uniform(-.9, .9))
    pon(p, campana(1568, .7), ZUMO + .95, .22)
    gran = np.stack([S.fil(S.ruido(1.5), [400, 2200], "band") for _ in (0, 1)], 1); q = tt(1.5); gran *= (np.minimum(1, q / .12) * np.minimum(1, (1.5 - q) / .35))[:, None]; pon(p, gran, ESTAD - .05, .42)
    for i in range(20): pon(p, vocecita(r.uniform(240, 640), r.uniform(.4, .8), r, 1.3), ESTAD + r.uniform(0, .5), .05, r.uniform(-.9, .9))
    pon(p, soplo(.4, 300, 4200, .8), UNO - .2, .5); golpe(p, UNO + .16, .8)
    for i in range(12): pon(p, vocecita(r.uniform(260, 620), .5, r, .62), UNO + .10 + r.uniform(0, .15), .08, r.uniform(-.9, .9))
    t = tt(1.2); pon(p, np.tanh(2 * np.sin(2 * np.pi * np.cumsum(210 + 25 * np.sin(2 * np.pi * 3 * t)) / SR)) * np.minimum(1, t / .2) * np.minimum(1, (1.2 - t) / .2), UNO + .3, .035, .5)
    # la nariz buchona
    pon(p, plop(300, .2), BUCH, .5); pon(p, campana(1200, .4), BUCH + .1, .12); [pon(p, snif(.16), CORRE + .02 + .19 * i, .32) for i in (0, 1)]
    for i in range(6): pon(p, tic(i % 2 == 0), CORRE + .07 * i, .12)
    pon(p, S.fil(sirena(.95), 3000), CORRE + .42, .10); golpe(p, CORRE + .42, .7); pon(p, vocecita(760, .4, r, 1.4), CORRE + .46, .18, .5)
    # cucharadita en la pileta
    pon(p, desliza(400, 1300, .22), CUCH, .10); pon(p, campana(2100, .6), CUCH + .22, .20); pon(p, plop(520, .15), CUCH + .42, .4); pon(p, soplo(.6, 260, 5200, .5), PILE - .28, .6); pon(p, bum(.6, 95, 40), PILE, .6); pon(p, desliza(1900, 700, .42), PILE + .33, .06); pon(p, plop(1100, .10), PILE + .76, .6); pon(p, boing(420, .3), PILE + .85, .18); viento = np.stack([S.fil(S.ruido(1.9), [250, 900], "band")] * 2, 1) * np.minimum(1, np.minimum(tt(1.9) / .4, (1.9 - tt(1.9)) / .3))[:, None]; pon(p, viento, PILE, .16)
    # el tiburón: dos notas cada vez más rápidas
    a = TIBU + .02; paso = .25; j = 0
    while a < SNIF - .08: x = tt(.22); pon(p, np.tanh(2.5 * (sen(nota(40 + j % 2), x) + .5 * sen(2 * nota(40 + j % 2), x))) * np.exp(-x * 7) * np.minimum(1, x / .01), a, .42); a += paso; paso *= .84; j += 1
    pon(p, vocecita(700, .3, r, 1.7), TIBU + .32, .16); golpe(p, SNIF, .8); pon(p, snif(.62), SNIF - .02, 1.15); pon(p, desliza(1500, 260, .5), SNIF, .10); pon(p, plop(260, .26), SNIF + .50, .9)
    # ¿quién fue?
    for i in range(7): t = QUIEN + .26 * i; pon(p, soplo(.14, 900, 2600, .5), t, .30, (-1) ** i * .5); [pon(p, vocecita(r.uniform(220, 560), .2, r, r.uniform(.8, 1.3)), t + .03 * k, .055, r.uniform(-.8, .8)) for k in range(4)]
    pon(p, bum(.7, 130, 40), TODOS, .8)
    for i in range(5): pon(p, plop(340 + 80 * i, .16), TODOS + .05 + .10 * i, .55, -.6 + .3 * i); pon(p, vocecita(800 + 60 * i, .14, r, 1.3), TODOS + .10 + .10 * i, .07)
    pon(p, soplo(.35, 500, 4000, .7), NEOS - .05, .35); tada(p, NEOS + .16, (79, 84, 88), .16); pon(p, campana(1318, .9), OTRAVEZ, .30); pon(p, campana(1046, .9), OTRAVEZ + .16, .25)
    return S.eco(p, .10)


def musica():
    """Pizzicato de travesura, rápido, con bajo y palmas; se calla en los remates y engancha con el principio."""
    p = np.zeros((N, 2)); n = 144; paso = FIN / n; pr = [(45, 57, 60, 64, 69), (45, 57, 60, 64, 69), (50, 57, 62, 65, 69), (52, 56, 59, 64, 68)]; mel = [4, 2, 3, 2, 4, 3, 1, 2]; P = {}; piz = lambda f: (sen(f, tt(.4)) + .5 * sen(2 * f, tt(.4)) + .22 * sen(3 * f, tt(.4))) * np.exp(-tt(.4) * 14) * np.minimum(1, tt(.4) / .002)
    calla = [(0, 1.38), (ENTRA - .1, ENTRA + .3), (SELLO - .15, SELLO + .1), (CULP + .3, CULP + 1.), (UNO, UNO + .5), (CORRE + .3, CORRE + .55), (PILE - .1, PILE + .2), (TIBU - .05, QUIEN), (TODOS - .1, TODOS + .5), (OTRAVEZ - .02, FIN)]
    for k in range(n):
        t = k * paso; c = pr[(k // 8) % 4]
        if any(a <= t < b for a, b in calla): continue
        for m, g, pa in ((c[mel[k % 8]] + 12, .13, .35), (c[mel[(k + 3) % 8]] + (0 if k % 2 else 12), .06, -.4)): P.setdefault(m, piz(nota(m))); pon(p, P[m], t, g, pa)
        if k % 4 == 0: pon(p, bum(.2, 115, 52), t, .34)
        if k % 8 in (0, 3, 4, 6): x = tt(.28); pon(p, np.tanh(2 * sen(nota(c[0] - 12 + 7 * (k % 8 == 6)), x)) * np.exp(-x * 8), t, .16)
        if k % 4 == 2: x = tt(.12); pon(p, S.fil(S.ruido(.12), [1100, 4200], "band") * np.exp(-x * 45), t, .20)
        pon(p, S.fil(S.ruido(.04), 7000, "high") * np.exp(-tt(.04) * 120), t, .035 + .025 * (k % 2), .2)
    return S.eco(p, .12)


v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/pedo_voz.wav", "-af", f"highpass=f=70,equalizer=f=130:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,aresample={SR}", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); v = np.pad(v, (0, N))[:N]; v = v / abs(v).max() * .85; voz = S.eco(np.stack([v, v], 1), .04)
fx, mu = efectos(), musica(); e = np.minimum(1, np.sqrt(np.maximum(S.fil(v ** 2, 5, o=1), 0)) / .1); k = int(.09 * SR); e = np.maximum(e, np.pad(e[k:], (0, k)))          # los efectos bajan un instante antes de la palabra
x = np.tanh(fx * .85) * (1 - .82 * e)[:, None] * .82 + mu * (1 - .58 * e)[:, None] * .78; m = np.tanh((voz + x) * .9) * np.minimum(1, (FIN - T) / .02)[:, None]; S.guardar("pedo_crudo", m); S.guardar("pedo_musica", mu); S.guardar("pedo_efectos", np.tanh(fx * .85))
mide = lambda f: float(subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split("LUFS")[0])
gan = -14 - mide(f"{B}/pedo_crudo.wav")
for _ in range(3): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/pedo_crudo.wav", "-af", f"volume={gan:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample=48000", f"{B}/pedo_mezcla.wav"], check=True); q = mide(f"{B}/pedo_mezcla.wav"); gan += -14 - q
print("LUFS", q)
