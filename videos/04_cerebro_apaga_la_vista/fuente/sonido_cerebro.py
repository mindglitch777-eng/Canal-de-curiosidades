"""Música y efectos de "Tu cerebro te tapa los ojos", por código. Lee build/cerebro_voz.wav y deja build/cerebro_mezcla.wav."""
from ruiditos import *


def tijeretazo(g=1.): a = S.fil(S.ruido(.07), [2500, 9000], "band") * np.exp(-tt(.07) * 40); t = tt(.35); x = (sen(3150, t) + .7 * sen(4720, t) + .4 * sen(6900, t)) * np.exp(-t * 26) * .35; y = np.zeros(int(.45 * SR)); y[:len(a)] += a * .6; i = int(.075 * SR); y[i:i + len(x)] += x; y[i:i + len(a)] += a * 1.4; return y * g
def cachetada(): t = tt(.16); return S.fil(S.ruido(.16), [500, 5200], "band") * np.exp(-t * 34) * np.minimum(1, t / .001) * 1.7
def silbido(notas, paso):
    f = np.concatenate([np.full(int(paso * SR), nota(m)) for m in notas]); f = S.fil(f - f[0], 18, o=1) + f[0]; t = np.arange(len(f)) / SR; e = np.minimum(1, (t % paso) / .02) * np.minimum(1, (paso - t % paso) / .04); return (np.sin(2 * np.pi * np.cumsum(f * (1 + .008 * np.sin(2 * np.pi * 6 * t))) / SR) + .06 * S.fil(S.ruido(len(f) / SR + .01), [1500, 4000], "band")[:len(f)]) * e
def cinta(d=.35): t = tt(d); return S.fil(S.ruido(d), [1500, 7000], "band") * (.4 + .6 * (np.sin(2 * np.pi * (60 + 160 * t / d) * t) > 0)) * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .02)


def efectos():
    p = np.zeros((N, 2)); r = np.random.default_rng(6)
    # se los tapa
    pon(p, soplo(.45, 3800, 400, .2), 0, .5); [pon(p, plop(520 + 160 * i, .08), .28 + .16 * i, .28, (-1) ** i * .4) for i in range(3)]; pon(p, desliza(500, 1500, .35), .82, .09); pon(p, cachetada(), ZAS, 1.2); golpe(p, ZAS, .8); pon(p, boing(210), ZAS + .05, .35)
    for i in range(8): t = FLAP + .19 * i; pon(p, cachetada(), t, .50, (-1) ** i * .4); pon(p, plop(380 + 70 * i, .08), t + .02, .30)
    tada(p, FLAP + 1.46, (72, 76, 79, 84), .13); pon(p, bum(.5, 150, 50), FLAP + 1.46, .6)
    pon(p, S.fil(S.ruido(.7), [2600, 7500], "band") * np.minimum(1, tt(.7) / .08) * np.minimum(1, (.7 - tt(.7)) / .3), AVISA + .04, .22); [pon(p, vocecita(700, .10, r, 1.2), AVISA + .85 + .13 * i, .08) for i in range(2)]
    # la imagen corrida
    pon(p, plop(900, .1), MOVES + .06, .35); [pon(p, soplo(.36, 350, 5200, .5), MOVES + a - .04, g, q) for a, g, q in ((.50, 1.0, .5), (1.02, .95, -.5), (1.36, .9, .5))]
    pon(p, S.chispa(.12), FOTO, .7); pon(p, plop(260, .2), FOTO + .06, .5); t = tt(.5); pon(p, np.tanh(3 * np.sin(2 * np.pi * np.cumsum(150 - 60 * t) / SR)) * np.minimum(1, t / .02) * np.minimum(1, (.5 - t) / .1), FOTO + .52, .13); pon(p, vocecita(420, .4, r, .7), FOTO + .52, .14)
    # la isla de edición
    pon(p, cinta(.40), EDIT, .16); pon(p, vocecita(520, .22, r, 1.5), EDIT + .15, .12); pon(p, soplo(.3, 300, 3000, .8), EDIT + .58, .35)
    for a, q in ((CHAC1, -.5), (CHAC2, .5)): pon(p, tijeretazo(), a - .07, 1.0, q); pon(p, bum(.4, 160, 55), a, .6)
    [pon(p, desliza(1100, 220, .45), CHAC2 + .06 + .06 * i, .07, -.4 + .8 * i) for i in (0, 1)]; pon(p, S.fil(S.ruido(.2), [400, 3000], "band") * np.exp(-tt(.2) * 20), CHAC2 + .52, .5)
    pon(p, soplo(.22, 400, 3600, .8), PEGA - .1, .5); pon(p, boing(260, .5), PEGA + .06, .5); pon(p, cinta(.24), CINTA - .32, .28); pon(p, cachetada(), CINTA, .8); tada(p, 11.80, (79, 84, 88), .13)
    # acá no pasó nada: fuego y silbido
    q = 1.55; f = tt(q); fu = np.stack([S.fil(S.ruido(q), [120, 900], "band") * .8 + S.fil(S.ruido(q) * (r.random(len(f)) < .004) * 9, 1500, "high") for _ in (0, 1)], 1) * (np.minimum(1, f / .1) * np.minimum(1, (q - f) / .12))[:, None]; pon(p, fu, NADA, .42); pon(p, silbido((79, 83, 86, 83, 79, 86, 88, 86), .18), NADA + .08, .10)
    # el cine
    q = CINE; pon(p, bum(.6, 100, 40), q, .5); a = q + .02
    while a < ESPEJO - .1: pon(p, S.fil(S.ruido(.02), 2500, "high") * np.exp(-tt(.02) * 180), a, .14, .6); a += .062
    for i in range(12): pon(p, vocecita(r.uniform(240, 600), .20, r, .75), q + .15 + .2 * i + r.uniform(0, .05), .06, r.uniform(-.8, .8))
    pon(p, cachetada(), 14.62, .9); pon(p, bum(.5, 140, 45), 14.62, .7); [pon(p, plop(r.uniform(900, 1700), .06), 14.7 + .13 * i, .20, r.uniform(-.6, .6)) for i in range(13)]; pon(p, campana(1318, .8), 15.17, .2); pon(p, campana(1760, .8), 15.77, .2)
    # el espejo
    pon(p, soplo(.35, 500, 3500, .7), ESPEJO - .08, .4); [pon(p, plop(1300 - 200 * i, .1), ESPEJO + .2 + .33 * i, .20) for i in range(3)]; pon(p, vocecita(640, .2, r, 1.4), ESPEJO + .4, .12, .6); pon(p, soplo(.4, 300, 4200, .8), OJO - .32, .55); pon(p, campana(1046, .7), OJO + .12, .25); pon(p, campana(1318, .7), 19.20, .25)
    for a in SALTOS: pon(p, tijeretazo(), a - .07, .75, .5)
    pon(p, silbido((86, 88, 86, 83), .14), VISTE + .1, .06, .5); pon(p, tic(True), VISTE + .75, .3); golpe(p, NO, .8); pon(p, boing(120, .5), NO + .02, .4); golpe(p, NUNCA + .25, .6); [pon(p, vocecita(600 + 90 * (i % 2), .09, r, 1.1), NUNCA + .75 + .11 * i, .10, .5) for i in range(4)]
    # el celular lo agarra
    pon(p, soplo(.35, 400, 3800, .7), CELU - .06, .4); pon(p, campana(1568, .3), CELU + .30, .22); pon(p, campana(2093, .3), CELU + .42, .22); [pon(p, tic(), CELU + .75 + .33 * i, .18) for i in range(4)]; pon(p, tic(True), MUEVEN - .10, .5); golpe(p, MUEVEN, .8); pon(p, vocecita(820, .5, r, 1.6), MUEVEN + .05, .20, .5)
    for i in range(5): u = i * np.pi / 11; pon(p, desliza(600, 1500, .22) if i % 2 == 0 else desliza(1500, 600, .22), MUEVEN + u, .10, (-1) ** i * .6)
    # la sala de control
    pon(p, soplo(.4, 3000, 300, .3), FINAL - .05, .4); t = tt(2.); pon(p, (sen(55, t) + .5 * sen(82.5, t)) * np.minimum(1, t / .3) * np.minimum(1, (2. - t) / .1), FINAL, .10); [pon(p, campana(r.choice([1046, 1318, 1568, 2093]), .15), FINAL + .12 * i, .035, r.uniform(-.8, .8)) for i in range(14)]; tada(p, QUIEN + .15, (57, 60, 63, 66), .16); pon(p, soplo(.42, 300, 5200, .85), TAPA - .10, .8)
    return S.eco(p, .10)


def musica():
    """Pizzicato de travesura con bajo y palmas, como en el 03 pero en otro tono; se calla en los remates y engancha con el principio."""
    p = np.zeros((N, 2)); n = 144; paso = FIN / n; pr = [(43, 55, 58, 62, 67), (43, 55, 58, 62, 67), (48, 55, 60, 63, 67), (50, 54, 57, 60, 66)]; mel = [2, 4, 3, 4, 1, 3, 2, 3]; P = {}; piz = lambda f: (sen(f, tt(.4)) + .5 * sen(2 * f, tt(.4)) + .22 * sen(3 * f, tt(.4))) * np.exp(-tt(.4) * 14) * np.minimum(1, tt(.4) / .002)
    calla = [(ZAS - .1, ZAS + .4), (AVISA - .05, AVISA + .9), (FOTO + .4, FOTO + .7), (EDIT, CHAC2 + .1), (NADA, CINE - .05), (14.55, 14.8), (VISTE, NO + .3), (NUNCA + .2, NUNCA + .5), (MUEVEN - .25, MUEVEN + .15), (FINAL, FIN)]
    for k in range(n):
        t = k * paso; c = pr[(k // 8) % 4]
        if any(a <= t < b for a, b in calla): continue
        for m, g, pa in ((c[mel[k % 8]] + 12, .13, .35), (c[mel[(k + 3) % 8]] + (0 if k % 2 else 12), .06, -.4)): P.setdefault(m, piz(nota(m))); pon(p, P[m], t, g, pa)
        if k % 4 == 0: pon(p, bum(.2, 115, 52), t, .34)
        if k % 8 in (0, 3, 4, 6): x = tt(.28); pon(p, np.tanh(2 * sen(nota(c[0] - 12 + 7 * (k % 8 == 6)), x)) * np.exp(-x * 8), t, .16)
        if k % 4 == 2: x = tt(.12); pon(p, S.fil(S.ruido(.12), [1100, 4200], "band") * np.exp(-x * 45), t, .20)
        pon(p, S.fil(S.ruido(.04), 7000, "high") * np.exp(-tt(.04) * 120), t, .035 + .025 * (k % 2), .2)
    return S.eco(p, .12)


v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/cerebro_voz.wav", "-af", f"highpass=f=70,equalizer=f=130:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,aresample={SR}", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); v = np.pad(v, (0, N))[:N]; v = v / abs(v).max() * .85; voz = S.eco(np.stack([v, v], 1), .04)
fx, mu = efectos(), musica(); e = np.minimum(1, np.sqrt(np.maximum(S.fil(v ** 2, 5, o=1), 0)) / .1); k = int(.09 * SR); e = np.maximum(e, np.pad(e[k:], (0, k)))          # los efectos bajan un instante antes de la palabra
x = np.tanh(fx * .85) * (1 - .82 * e)[:, None] * .82 + mu * (1 - .58 * e)[:, None] * .78; m = np.tanh((voz + x) * .9) * np.minimum(1, (FIN - T) / .02)[:, None]; S.guardar("cerebro_crudo", m); S.guardar("cerebro_musica", mu); S.guardar("cerebro_efectos", np.tanh(fx * .85))
mide = lambda f: float(subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split("LUFS")[0])
gan = -14 - mide(f"{B}/cerebro_crudo.wav")
for _ in range(3): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/cerebro_crudo.wav", "-af", f"volume={gan:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample=48000", f"{B}/cerebro_mezcla.wav"], check=True); q = mide(f"{B}/cerebro_mezcla.wav"); gan += -14 - q
print("LUFS", q)
