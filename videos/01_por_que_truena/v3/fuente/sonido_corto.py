"""Música y efectos del corto en dibujo, por código. Lee build/corto_voz.wav y deja build/corto_mezcla.wav."""
import sys, os, math, subprocess, wave, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ritmo; ritmo.FIN = FIN = 47.4
import sonido as S
from concurrent.futures import ThreadPoolExecutor
B, N, T, SR = S.B, S.N, S.T, S.SR; pon, bum, soplo, tt = S.pon, S.bum, S.soplo, S.tt; sen = lambda f, t: np.sin(2 * np.pi * f * t); nota = lambda m: 440 * 2 ** ((m - 69) / 12)
CAE, CONGELA, GOTA, ENTRA, BUM = .07, .42, 4.62, 5.0, 6.30; A, CAL, SOLT, INF, PUM, CIU, OREJA, DUDA, LARGO, CONT, LUZ, LLEGA, NO, GRITA = 7.4, 9.2, 12.6, 15.2, 18.98, 20.4, 23.35, 25.6, 27.0, 33.0, 35.6, 38.6, 41.85, 45.45
RZ = np.array([(-120, 300), (-60, 40), (-110, -250), (-190, -540), (-330, -800)], float); di = np.linalg.norm(RZ - (250, 130), axis=1); LLEGAN = 28.35 + (di - 0) / ((di[-1] - di[0]) / 2.95)


def desliza(f0, f1, d, forma=1.): t = tt(d); f = f0 * (f1 / f0) ** ((t / d) ** forma); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .02)
def plop(f=420, d=.13): t = tt(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.6 * t / d)) / SR) * np.exp(-t * 22) * np.minimum(1, t / .002)
def boing(f=170, d=.6): t = tt(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(2 * np.pi * 13 * t) * np.exp(-t * 4))) / SR) * np.exp(-t * 5) + .3 * sen(f * 2.7, t) * np.exp(-t * 9)
def vocecita(f, d, r, sube=1.12):
    """Un bichito gritando: tono con vibrato y dos resonancias de vocal 'a'."""
    t = tt(d); g = f * (1 + (sube - 1) * np.minimum(1, t / .12)) * (1 + .03 * np.sin(2 * np.pi * r.uniform(6, 9) * t + r.uniform(0, 6))); x = 2 * ((np.cumsum(g) / SR) % 1) - 1; k = f / 420
    return (S.fil(x, [850 * k ** .3, 1250 * k ** .3], "band") * 1.2 + S.fil(x, [1500 * k ** .3, 2300 * k ** .3], "band") * .6) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .15)


def efectos():
    p = np.zeros((N, 2)); r = np.random.default_rng(6); llu = np.stack([S.fil(S.fil(S.ruido(FIN + .1)[:N], 7000), 600, "high") for _ in (0, 1)], 1); real = np.interp(T, [0, CONGELA - .04, CONGELA + .05, BUM - .01, BUM, A - .1, A, CIU, CIU + .05, DUDA - .05, DUDA, FIN], [1, 1, 0, 0, 1, .8, 0, 0, .8, .8, 0, 0]); p += llu * real[:, None] * .05
    # gancho
    pon(p, S.chispa(.5), CAE, .8); pon(p, bum(.5, 90, 45), CAE, .5); pon(p, soplo(.5, 3000, 120, .1), CONGELA - .12, .55); t = tt(BUM - CONGELA)
    q = sum(sen(f, t) * (1 + .4 * np.sin(t * (.7 + i * .3))) for i, f in enumerate((55, 82.4, 110.3, 164.8))) * .10; pon(p, q * np.minimum(1, t / .6) * np.interp(t, [0, 4, BUM - CONGELA - .03, BUM - CONGELA], [.7, 1, 1.5, 0]), CONGELA, .55)
    for k in range(5): pon(p, bum(.35, 60, 42), .95 + k * .95, .30); pon(p, bum(.3, 55, 40), 1.18 + k * .95, .18)
    for k, (a, pa) in enumerate(((1.5, -.6), (2.3, .5), (2.95, -.3), (3.9, .7))): pon(p, S.campana(1200 + 260 * k, .5) * .5, a, .07, pa)
    pon(p, soplo(BUM - ENTRA + .25, 120, 7000, .97), ENTRA - .25, .75); s = tt(BUM - ENTRA); pon(p, sen(1, np.cumsum(60 + 500 * (s / s[-1]) ** 3) / SR) * (s / s[-1]) ** 2, ENTRA, .20)
    pon(p, bum(1.6, 140, 25), BUM, 1.5); pon(p, S.trueno(2., 1., 3), BUM, 1.1); pon(p, S.trueno(2., 1., 8), BUM + .02, .6, .5)
    # el aire
    pon(p, soplo(.8, 5000, 500, .15), A, .45)
    for i in range(16): pon(p, plop(r.uniform(350, 1100)), A + .15 + .10 * i + r.uniform(0, .06), .14, r.uniform(-.8, .8))
    pon(p, boing(210), A + .25, .35); pon(p, plop(300, .2), 8.24, .5); pon(p, desliza(500, 900, .12), 8.0, .12)
    # calor
    c = CAL + .38; pon(p, S.chispa(.7), c, .8); pon(p, bum(.7, 110, 40), c, .7); t = tt(SOLT - c); z = np.sign(sen(100, t)) * .25 + sen(50, t) * .4 + S.fil(S.ruido(SOLT - c)[:len(t)], 2500, "high") * .12; pon(p, z * np.interp(t, [0, 2.4, SOLT - c], [.35, 1, .8]), c, .10); pon(p, desliza(180, 900, 2.1), 9.72, .10)
    for i in range(20): a = 9.8 + 2 * (i / 20) ** .8; pon(p, S.tic(i % 2), a, .10, .3)
    pon(p, S.campana(1318, .9), 11.75, .30); pon(p, S.campana(1760, .9), 11.82, .22)
    # el sol y la torre
    pon(p, plop(260, .2), SOLT + .02, .4, -.4); pon(p, desliza(220, 1300, 1.45), SOLT + .3, .13, .3)
    n = np.linspace(.3, 1.75, 60); x = (n - .3) / 1.45; al = 5 * (x * x * (3 - 2 * x)) ** .8
    for i in range(1, 6): pon(p, S.campana(nota(72 + [0, 0, 4, 7, 12, 16][i]), .8), SOLT + np.interp(i - .02, al, n), .30, .3); pon(p, bum(.25, 160, 80), SOLT + np.interp(i - .02, al, n), .3)
    pon(p, boing(150), SOLT + 1.78, .35, .3)
    # se infla
    for k in range(9): a = INF + .5 + 3.1 * (k / 9) ** .85; pon(p, desliza(150 + 40 * k, 230 + 70 * k, .24) * (1 + .5 * np.sin(2 * np.pi * 45 * tt(.24))), a, .20)
    t = tt(1.3); pon(p, np.sign(np.sin(2 * np.pi * np.cumsum(30 + 60 * t) / SR)) * (t / 1.3) ** 2, PUM - 1.32, .07); pon(p, soplo(1.4, 200, 6500, .97), PUM - 1.40, .45)
    pon(p, bum(1.8, 150, 26), PUM, 1.4); pon(p, S.trueno(1.4, 1., 12), PUM, 1.0); pon(p, S.trueno(1.4, 1., 13), PUM + .02, .5, -.5)
    for i in range(14): pon(p, plop(r.uniform(500, 1500)), PUM + .25 + .07 * i, .16 * (1 - i / 18), r.uniform(-.9, .9))
    # la onda por la ciudad
    pon(p, S.chispa(.4), CIU, .4); t = tt(OREJA - CIU); gr = S.fil(S.ruido(OREJA - CIU)[:len(t)], 220) * 5; pon(p, gr * (t / t[-1]) ** 1.6, CIU, .55); pon(p, soplo(OREJA - CIU, 120, 1600, .98), CIU, .55)
    for i in range(12): pon(p, boing(120 + 25 * i, .3), CIU + .3 + 2.5 * (i / 12), .10 + .012 * i, (-1) ** i * .6)
    pon(p, desliza(300, 700, .18), 22.6, .16, .6); pon(p, bum(1.8, 120, 26), OREJA, 1.2); pon(p, S.trueno(2.4, .8, 9), OREJA, 1.2); pon(p, S.trueno(2.4, .6, 10), OREJA + .03, .6, .6); pon(p, boing(95, 1.1), OREJA + .02, .5, .5)
    # la duda y el rayo largo
    pon(p, desliza(400, 260, .25), DUDA + .05, .15)
    for i in range(3): pon(p, plop(420 + 160 * i, .18), DUDA + .25 + .16 * i, .4, (-.5, .5, 0)[i])
    pon(p, S.chispa(.5), LARGO, .30, -.4); pon(p, soplo(.9, 400, 3500, .6), LARGO + .02, .35); pon(p, soplo(.7, 3000, 500, .4), LARGO + .95, .22)
    for i in range(5): pon(p, plop(900 - 110 * i), 27.8 + .09 * i, .22, -.3)
    pon(p, desliza(700, 250, .5), 28.35, .08, -.3)
    for i, l in enumerate(LLEGAN): k = i / 4; pon(p, S.trueno(1.4 + .3 * i, .6 * (1 - k) ** 1.4 + .04, 20 + i), l, .72 - .22 * k, .5 * (-1) ** i); pon(p, bum(.9, 88 - 22 * k, 30), l, .55 - .15 * k)
    # contar
    pon(p, desliza(300, 600, .7), CONT + .15, .07); pon(p, plop(400, .2), CONT + .35, .35); pon(p, S.chispa(.6), LUZ, .75, -.6)
    for i in range(1, 4): pon(p, S.tic(i == 3), LUZ + i, .45); pon(p, plop(380 + 120 * i, .16), LUZ + i, .4)
    for i in range(9): pon(p, plop(500 + 70 * i, .1), LUZ + .25 + 2.35 * i / 9, .16, -.7 + 1.2 * i / 9)
    pon(p, soplo(3., 150, 900, .97), LUZ, .22); pon(p, S.trueno(2.6, .6, 41), LLEGA, .95); pon(p, bum(1.5, 95, 28), LLEGA, .9)
    for i, m in enumerate((72, 76, 79)): pon(p, S.campana(nota(m), .8), 39.3 + .07 * i, .20)
    for i, m in enumerate((76, 79, 84)): pon(p, S.campana(nota(m), 1.1), 40.75 + .07 * i, .26)
    # final
    pon(p, boing(230), NO, .3); pon(p, boing(110, .8), 42.42, .5); pon(p, soplo(.7, 6000, 5000, .3), 43.0, .10, .5); pon(p, soplo(.45, 600, 4000, .8), 43.8, .4); pon(p, soplo(.85, 500, 2600, .92), 44.6, .35)
    for i in range(34): pon(p, vocecita(r.uniform(330, 950), r.uniform(1.0, 1.5), r), GRITA + r.uniform(0, .10), .085, r.uniform(-.9, .9))
    pon(p, bum(.8, 130, 40), GRITA, .7); pon(p, soplo(1.25, 200, 5000, .9), 46.0, .5); return S.eco(p, .12)


def musica():
    """Pizzicato juguetón con bajo y palmas; se calla en los golpes."""
    p = np.zeros((N, 2)); r = np.random.default_rng(1); paso = 60 / 116 / 2; pr = [(50, 57, 62, 65, 69), (46, 58, 62, 65, 70), (53, 57, 60, 65, 69), (48, 55, 60, 64, 67)]; mel = [4, 2, 3, 1, 4, 3, 2, 3]; k = 0; t = A + .05; piz = lambda f: (sen(f, tt(.45)) + .5 * sen(2 * f, tt(.45)) + .22 * sen(3 * f, tt(.45))) * np.exp(-tt(.45) * 13) * np.minimum(1, tt(.45) / .002)
    P = {}; act = lambda x: 0 if PUM - .5 < x < CIU or OREJA - .1 < x < 24.6 or LUZ - .1 < x < LLEGA + .75 or 43.7 < x < 45.6 or x > 46.7 else 1
    while t < FIN - .3:
        c = pr[(k // 8) % 4]
        if act(t):
            for m, g, pa in ((c[mel[k % 8]] + 12, .13, .35), (c[mel[(k + 3) % 8]] + (0 if k % 2 else 12), .07, -.4)): P.setdefault(m, piz(nota(m))); pon(p, P[m], t, g, pa)
            if k % 4 == 0: pon(p, bum(.22, 110, 52), t, .30)
            if k % 8 in (0, 3, 6): x = tt(.32); pon(p, np.tanh(2 * sen(nota(c[0] - 12), x)) * np.exp(-x * 7), t, .14)
            if k % 4 == 2: x = tt(.12); pon(p, S.fil(S.ruido(.12), [1100, 4200], "band") * np.exp(-x * 45), t, .16)
            pon(p, S.fil(S.ruido(.04), 7000, "high") * np.exp(-tt(.04) * 120), t, .035 + .02 * (k % 2), .2)
        t += paso; k += 1
    return S.eco(p, .16)


v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/corto_voz.wav", "-af", f"highpass=f=70,equalizer=f=130:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,aresample={SR}", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, "f4").astype(float); v = np.pad(v, (0, N))[:N]; v = v / abs(v).max() * .85; voz = S.eco(np.stack([v, v], 1), .05)
fx, mu = efectos(), musica(); e = np.minimum(1, np.sqrt(np.maximum(S.fil(v ** 2, 5, o=1), 0)) / .1)
x = np.tanh(fx * .85) * (1 - .62 * e)[:, None] * .82 + mu * (1 - .45 * e)[:, None] * .80; m = np.tanh((voz + x) * .9) * np.minimum(1, (FIN - T) / .08)[:, None]; S.guardar("corto_crudo", m); S.guardar("corto_musica", mu); S.guardar("corto_efectos", np.tanh(fx * .85))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/corto_crudo.wav", "-af", f"volume={os.environ.get('GAN', '2.1')}dB,aresample=192000,alimiter=limit=0.78:level=0:attack=2:release=60,aresample=48000", f"{B}/corto_mezcla.wav"], check=True)
