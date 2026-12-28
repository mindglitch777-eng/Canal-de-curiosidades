"""Música y efectos de "La humanidad en un terrón", por código. Lee build/terron_voz.wav y deja build/terron_mezcla.wav."""
import sys, os, math, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ritmo; ritmo.FIN = FIN = 45.6
import sonido as S
B, N, T, SR = S.B, S.N, S.T, S.SR; pon, bum, soplo, tt, tic, campana, chispa = S.pon, S.bum, S.soplo, S.tt, S.tic, S.campana, S.chispa; sen = lambda f, t: np.sin(2 * np.pi * f * t); nota = lambda m: 440 * 2 ** ((m - 69) / 12)
CHUPA, PLOP, ZVOS, CUERPO, CEL, ATO, UNO, EST, ZOOM, BAL, CAEP, LLEGAN, CRECE, LEVE = 2.45, 2.92, 4.35, 5.75, 6.85, 8.85, 10.15, 11.35, 12.45, 15.45, 16.15, 18.75, 20.85, 22.65
SACA, POP, JUNTA, TODOS, PLOP2, QUIEBRA, GRUA, ROMPE, PESA, KEO, FINAL, PESO, NO, METE = 24.3, 25.72, 26.3, 28.35, 30.6, 32.85, 33.1, 34.95, 35.6, 38.6, 41.2, 43.0, 44.0, 44.35


def desliza(f0, f1, d, forma=1.): t = tt(d); f = f0 * (f1 / f0) ** ((t / d) ** forma); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .02)
def plop(f=420, d=.13): t = tt(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.6 * t / d)) / SR) * np.exp(-t * 22) * np.minimum(1, t / .002)
def boing(f=170, d=.6): t = tt(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(2 * np.pi * 13 * t) * np.exp(-t * 4))) / SR) * np.exp(-t * 5) + .3 * sen(f * 2.7, t) * np.exp(-t * 9)
def vocecita(f, d, r, sube=1.12):
    """Una personita: tono con vibrato y dos resonancias de vocal 'a'."""
    t = tt(d); g = f * (1 + (sube - 1) * np.minimum(1, t / .12)) * (1 + .03 * np.sin(2 * np.pi * r.uniform(6, 9) * t + r.uniform(0, 6))); x = 2 * ((np.cumsum(g) / SR) % 1) - 1; k = f / 420
    return (S.fil(x, [850 * k ** .3, 1250 * k ** .3], "band") * 1.2 + S.fil(x, [1500 * k ** .3, 2300 * k ** .3], "band") * .6) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .1)
def cristal(d=.5): t = tt(d); return S.fil(S.ruido(d), 3500, "high") * np.exp(-t * 14) * .5 + sum(sen(f, t) * np.exp(-t * 16) for f in (2900, 4100, 5300)) * .12
def gran_plop(p, t, g=1.): pon(p, plop(230, .28), t, 1.1 * g); pon(p, plop(460, .16), t + .03, .5 * g); pon(p, bum(.7, 150, 45), t, .9 * g); pon(p, boing(190), t + .05, .30 * g); pon(p, cristal(), t + .02, .35 * g)
def golpe(p, t, g=1.): pon(p, bum(1.5, 120, 27), t, 1.25 * g); pon(p, S.trueno(1.1, .8, int(t * 10)), t, .75 * g)


def efectos():
    p = np.zeros((N, 2)); r = np.random.default_rng(6)
    # gancho: murmullo de multitud que se aspira hasta el terrón
    for i in range(70): a = r.uniform(0, 2.2); pon(p, vocecita(r.uniform(180, 520), r.uniform(.15, .4), r, r.uniform(.85, 1.2)), max(0, a - .1), .030, r.uniform(-.9, .9))
    pon(p, soplo(1.2, 3500, 250, .1), 0, .40)
    for i in range(14): pon(p, tic(i % 4 == 0), .05 + 1.4 * (i / 14), .16)
    pon(p, campana(1568, .8), 1.45, .22); pon(p, soplo(PLOP - CHUPA + .1, 250, 6500, .95), CHUPA - .08, .75); pon(p, desliza(300, 1900, PLOP - CHUPA, 1.6), CHUPA, .16)
    for i in range(16): pon(p, vocecita(r.uniform(350, 900), .5, r, 1.6), CHUPA + r.uniform(-.05, .05), .06, r.uniform(-.8, .8))
    gran_plop(p, PLOP); pon(p, soplo(1.3, 200, 3200, .85), ZVOS, .35); pon(p, plop(500, .18), 4.64, .55); pon(p, campana(1318, .7), 4.66, .18)
    # hacia adentro
    pon(p, boing(210), CUERPO, .30); pon(p, vocecita(420, .3, r, 1.25), 5.95, .12)
    for a in (CEL, ATO): pon(p, soplo(.8, 180, 4200, .6), a - .35, .55); pon(p, bum(.5, 90, 40), a, .4)
    for i in range(12): pon(p, plop(r.uniform(160, 380), .2), CEL + .15 + .13 * i, .20, r.uniform(-.8, .8))
    for i in range(13): pon(p, plop(r.uniform(700, 1700), .08), ATO + .1 + .09 * i, .15, r.uniform(-.8, .8))
    for a in (7.32, 9.24): pon(p, plop(420, .16), a, .4)
    pon(p, soplo(.6, 400, 3000, .6), UNO - .3, .4); t = tt(1.2); pon(p, sen(220, t) * (1 + .6 * sen(9, t)) * np.minimum(1, t / .2) * np.minimum(1, (1.2 - t) / .3), UNO, .06)
    # estadio y zoom a escala real
    gran = np.stack([S.fil(S.ruido(1.9), [400, 2200], "band") for _ in (0, 1)], 1); q = tt(1.9); gran *= (np.minimum(1, q / .25) * np.minimum(1, (1.9 - q) / .7) * (1 + .3 * sen(2.1, q)))[:, None]; pon(p, gran, EST - .05, .38); pon(p, bum(.7, 120, 45), EST, .7)
    for i in range(22): pon(p, vocecita(r.uniform(240, 640), r.uniform(.4, .8), r, 1.3), EST + r.uniform(0, .4), .05, r.uniform(-.9, .9))
    pon(p, soplo(2.0, 150, 5500, .8), ZOOM, .60); pon(p, desliza(1200, 160, 1.85), ZOOM + .05, .09); pon(p, plop(620, .16), 14.36, .6); pon(p, boing(330, .4), 14.4, .28)
    # sube y baja
    pon(p, desliza(1400, 260, CAEP - BAL - .02), BAL, .10, -.4); golpe(p, CAEP, .8); pon(p, boing(120, .9), CAEP + .03, .45)
    for i, m in enumerate((72, 76, 79)): pon(p, campana(nota(m), .8), 16.97 + .07 * i, .18)
    pon(p, soplo(.6, 2500, 700, .4), LLEGAN - .4, .16, .5); pon(p, plop(900, .07), LLEGAN, .18, .5); pon(p, soplo(.9, 150, 1300, .8), CRECE, .40); pon(p, boing(85, 1.0), CRECE + .1, .32, .3); t = tt(.9); pon(p, sen(1, np.cumsum(180 + 260 * t / .9) / SR) * (1 + .5 * sen(28, t)) * np.minimum(1, (0.9 - t) / .1), CRECE, .08)
    pon(p, desliza(500, 180, .55), LEVE, .10, .4); pon(p, desliza(600, 1300, 1.1), LEVE + .55, .05, .5); pon(p, campana(2093, .8), 22.97, .12)
    # sacar la nube y juntar núcleos
    pon(p, desliza(200, 900, .8, 1.5), 24.92, .10); pon(p, plop(300, .3), POP, 1.1); pon(p, cristal(.35), POP, .45); pon(p, bum(.5, 180, 60), POP, .7); pon(p, soplo(.5, 1500, 5000, .2), POP, .25)
    for i in range(34): pon(p, plop(r.uniform(420, 1300), .12), JUNTA + .10 + .75 * i / 34, .24, r.uniform(-.8, .8))
    pon(p, soplo(1.0, 300, 2600, .8), JUNTA + .85, .30)
    for i in range(16): pon(p, tic(False), 27.35 + .05 * i, .12 + .006 * i, r.uniform(-.4, .4))
    for i in range(34): pon(p, vocecita(r.uniform(260, 700), r.uniform(.4, .9), r, 1.25), TODOS + r.uniform(0, .45), .045, r.uniform(-.9, .9))
    for i in range(30): pon(p, plop(r.uniform(600, 1700), .08), TODOS + .75 + .8 * i / 30, .15, r.uniform(-.8, .8))
    pon(p, soplo(1.25, 200, 7000, .97), PLOP2 - 1.21, .65); pon(p, desliza(140, 1500, 1.15, 2.), PLOP2 - 1.16, .13); gran_plop(p, PLOP2, 1.1); pon(p, campana(1760, 1.), PLOP2 + .03, .15)
    pon(p, tic(True), 31.4, .3); pon(p, tic(True), 31.5, .3); t = tt(.6); pon(p, sen(1, np.cumsum(90 + 60 * t) / SR) * np.sign(sen(23, t)) * t, 32.25, .22); pon(p, desliza(1100, 180, .4), QUIEBRA, .16)
    # la grúa
    golpe(p, 33.32, 1.); pon(p, boing(260, .3), 33.75, .22); t = tt(1.15); pon(p, np.tanh(3 * sen(1, np.cumsum(52 + 45 * t) / SR)) * np.minimum(1, t / .1) * (.5 + t), 33.8, .10, .3); pon(p, S.fil(np.sign(sen(1, np.cumsum(240 + 90 * t + 60 * sen(6, t)) / SR)), [500, 1900], "band") * (t / 1.15) ** 1.5, 33.8, .14, .3)
    pon(p, cristal(.6), ROMPE, .8); pon(p, bum(.6, 200, 60), ROMPE, .8); pon(p, chispa(.4), ROMPE, .6); pon(p, boing(140, .7), ROMPE + .04, .4)
    for i in range(6): pon(p, campana(900 + 260 * i, .3), ROMPE + .10 + .07 * i, .08, r.uniform(-.6, .6))
    # el peso
    for i in range(18): pon(p, tic(i % 3 == 0), 35.75 + 1.22 * i / 18, .20)
    t = tt(1.3); pon(p, S.fil(S.ruido(1.3), 160) * 5 * (t / 1.3) ** 1.3, 35.7, .55); golpe(p, 37.0, 1.05); golpe(p, 37.47, .55)
    for i in range(27): k = i / 27; pon(p, plop(260 + 18 * i, .12), KEO + .2 + 1.6 * k, .30, .4); i % 3 == 0 and pon(p, bum(.2, 130, 70), KEO + .2 + 1.6 * k, .25)
    for i, m in enumerate((72, 76, 79, 84)): pon(p, campana(nota(m), 1.), 40.4 + .06 * i, .20)
    # final: se va la nube, el peso se queda
    pon(p, desliza(420, 1500, 1.5), FINAL + .25, .06, .4); pon(p, soplo(1.5, 500, 3000, .5), FINAL + .2, .15, .4); golpe(p, PESO, .55); golpe(p, NO, 1.15); pon(p, soplo(1.2, 200, 5500, .95), 44.4, .55)
    for i in range(40): a = r.uniform(0, 1.); pon(p, vocecita(r.uniform(180, 520), .3, r, r.uniform(.85, 1.2)), 44.5 + a * .8, .034 * a, r.uniform(-.9, .9))
    return S.eco(p, .12)


def musica():
    """Pizzicato juguetón con bajo y palmas; se calla en los golpes."""
    p = np.zeros((N, 2)); paso = 60 / 118 / 2; pr = [(48, 55, 60, 64, 67), (45, 57, 60, 64, 69), (53, 57, 60, 65, 69), (55, 59, 62, 67, 71)]; mel = [2, 4, 3, 1, 3, 4, 2, 3]; k = 0; t = .06; piz = lambda f: (sen(f, tt(.45)) + .5 * sen(2 * f, tt(.45)) + .22 * sen(3 * f, tt(.45))) * np.exp(-tt(.45) * 13) * np.minimum(1, tt(.45) / .002); P = {}
    act = lambda x: 0 if CHUPA - .05 < x < PLOP + .35 or ZOOM + .9 < x < 14.4 or CAEP - .4 < x < CAEP + .4 or 25.0 < x < JUNTA or 29.5 < x < PLOP2 + .35 or QUIEBRA - .1 < x < 33.7 or 34.7 < x < PESA or 36.8 < x < 37.9 or 42.9 < x < 44.5 else 1
    while t < FIN - .1:
        c = pr[(k // 8) % 4]
        if act(t):
            for m, g, pa in ((c[mel[k % 8]] + 12, .13, .35), (c[mel[(k + 3) % 8]] + (0 if k % 2 else 12), .07, -.4)): P.setdefault(m, piz(nota(m))); pon(p, P[m], t, g, pa)
            if k % 4 == 0: pon(p, bum(.22, 110, 52), t, .30)
            if k % 8 in (0, 3, 6): x = tt(.32); pon(p, np.tanh(2 * sen(nota(c[0] - 12), x)) * np.exp(-x * 7), t, .14)
            if k % 4 == 2: x = tt(.12); pon(p, S.fil(S.ruido(.12), [1100, 4200], "band") * np.exp(-x * 45), t, .16)
            pon(p, S.fil(S.ruido(.04), 7000, "high") * np.exp(-tt(.04) * 120), t, .035 + .02 * (k % 2), .2)
        t += paso; k += 1
    return S.eco(p, .16)


v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/terron_voz.wav", "-af", f"highpass=f=70,equalizer=f=130:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,aresample={SR}", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, "f4").astype(float); v = np.pad(v, (0, N))[:N]; v = v / abs(v).max() * .85; voz = S.eco(np.stack([v, v], 1), .05)
fx, mu = efectos(), musica(); e = np.minimum(1, np.sqrt(np.maximum(S.fil(v ** 2, 5, o=1), 0)) / .1)
x = np.tanh(fx * .85) * (1 - .62 * e)[:, None] * .82 + mu * (1 - .45 * e)[:, None] * .80; m = np.tanh((voz + x) * .9) * np.minimum(1, (FIN - T) / .03)[:, None]; S.guardar("terron_crudo", m); S.guardar("terron_musica", mu); S.guardar("terron_efectos", np.tanh(fx * .85))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/terron_crudo.wav", "-af", f"volume={os.environ.get('GAN', '2.1')}dB,aresample=192000,alimiter=limit=0.78:level=0:attack=2:release=60,aresample=48000", f"{B}/terron_mezcla.wav"], check=True)
