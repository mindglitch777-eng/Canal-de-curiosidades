"""Efectos del video 41. Todos sintetizados con ruiditos.py."""
import numpy as np
def efectos(p, r, R):
    import __main__ as V
    pon, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt; S = R.S; T = V.T
    fsh = lambda t, g=.6: pon(p, soplo(.22, 400, 3000, .5), t - .1, g)
    def mojado(t, n=4, g=.4): [pon(p, plop(r.uniform(150, 420), .12), t + .08 * k, g, r.uniform(-.5, .5)) for k in range(n)]
    def carcajada(t, f=230, n=6, g=.3): [pon(p, vocecita(f * (1.1 - .04 * k), .11, r, 1.15), t + .13 * k, g) for k in range(n)]
    def ronca(t, d=.8, g=.35): x = tt(d); pon(p, S.fil(S.ruido(d), [90, 900], "band") * (.4 + .6 * (np.sin(2 * np.pi * 24 * x) > 0)) * np.sin(np.pi * x / d) ** 1.5, t, g)
    def crrr(t, d=.5, g=.4): x = tt(d); pon(p, S.fil(S.ruido(d), [600, 3500], "band") * (np.sin(2 * np.pi * 31 * x) > .3) * np.sin(np.pi * x / d), t, g)
    def trago(t, g=.9): pon(p, desliza(420, 90, .20), t, g * .6); pon(p, plop(130, .25), t + .16, g)
    # gancho
    R.golpe(p, .02, .5); ronca(.1); [pon(p, campana(900 + 250 * k, .3), V.LISTO * k / 3 + .02, .35) for k in range(3)]; pon(p, desliza(180, 900, V.LISTO - 1.7), 1.6, .16)
    a = V.LISTO; R.golpe(p, a, 1.1); pon(p, R.splat(240), a, 1.1); pon(p, boing(170, .6), a + .05, .6)
    a = V.AHORA; fsh(a); carcajada(a + .1, 330, 7, .3); mojado(a + .5)
    a = V.GORDA; pon(p, desliza(700, 120, .45), a, .4); pon(p, R.splat(180), a + .42, 1.); mojado(a + .7, 6); pon(p, R.splat(300), V.MOJA, .7); mojado(V.MOJA + .2, 12, .35)
    R.golpe(p, V.TUYA, .9); pon(p, soplo(.2, 500, 3500, .6), V.TUYA - .12, .7)
    a = T[2]; fsh(a); [pon(p, campana(R.nota(m), .35), a + .16 * k, .16) for k, m in enumerate((72, 76, 79, 76, 72))]; crrr(a + .45, .5, .3); a = V.DEMO; R.golpe(p, a, .6); carcajada(a + .3, 380, 5, .22); R.golpe(p, V.JUSTO, .9)
    a = V.SUBE; pon(p, desliza(200, 900, .2), a - .05, .4); pon(p, R.splat(330), a + .16, .9); [pon(p, boing(260 - 30 * k, .3), a + .5 + .22 * k, .25) for k in range(3)]
    a = V.BAJA; pon(p, desliza(900, 180, .4), a, .35); a = V.CHOCA; pon(p, campana(420, .7), a, .6); R.golpe(p, a, 1.); pon(p, boing(210, .5), a + .05, .4); [pon(p, campana(1500 + 200 * (k % 3), .2), a + .2 + .1 * k, .12) for k in range(4)]
    a = V.CABE; fsh(a); [(pon(p, boing(150 + 40 * k, .3), a + .05 + .37 * k, .4), pon(p, tic(True), a + .2 + .37 * k, .6)) for k in range(4)]
    a = T[4]; fsh(a); [pon(p, campana(R.nota(m), 1.2), a + .25 * k, .16) for k, m in enumerate((60, 67, 72))]; mojado(a + .6, 5, .45); carcajada(a + .95, 360, 4, .22)
    a = V.CUANTO; fsh(a); R.golpe(p, a + .2, .9); pon(p, desliza(400, 1300, .35), a + .2, .35); pon(p, desliza(1300, 300, .22), a + .8, .3); pon(p, R.splat(260), a + 1.0, .7)
    a = V.VUELVE; [pon(p, plop(260 + 70 * k, .14), a + .125 * k, .7, (-1) ** k * .5) for k in range(6)]; carcajada(a + .35, 420, 5, .25)
    a = T[5]; fsh(a); [pon(p, plop(r.uniform(180, 700), .11), a + .1 * k, .30, r.uniform(-.7, .7)) for k in range(17)]; pon(p, desliza(110, 420, 1.7), a + .1, .22); trago(V.TRAGA, 1.2); R.golpe(p, V.TRAGA, .6); pon(p, desliza(600, 80, .5), V.TRAGA + .05, .5)
    a = V.CIENTOS; fsh(a); [trago(a + k / 3.2, .5) for k in range(6)]; [pon(p, tic(k % 2), a + .06 * k, .35) for k in range(20)]; pon(p, campana(2000, .6), a + 1.25, .4)
    a = T[6]; fsh(a); [pon(p, vocecita(480 - 40 * k, .2, r, .85), a + .1 + .24 * k, .3) for k in range(4)]; a = V.ROMPI; R.golpe(p, a, .8); pon(p, R.sirena(.8), a, .20)
    a = T[7]; pon(p, desliza(1200, 180, .15), a - .08, .4); R.golpe(p, a + .1, 1.3); a = V.CEREB; fsh(a); [pon(p, campana(R.nota(64 + 2 * (k % 2)), .25), a + .16 * k, .15) for k in range(4)]; a = V.ESCON; pon(p, soplo(.4, 300, 3000, .6), a, .8); R.tada(p, a + .2, (67, 72, 76, 79), .3)
    a = T[8]; fsh(a); [(pon(p, tic(True), a + .05 + .35 * k, .6), pon(p, boing(200, .25), a + .15 + .35 * k, .3)) for k in range(3)]; a = V.MEDIAS; pon(p, desliza(900, 250, .15), a - .05, .4); R.golpe(p, a + .08, .9); carcajada(a + .25, 170, 4, .3)
    a = V.CULO; fsh(a); [crrr(a + .1 + .32 * k, .22, .5) for k in range(3)]; a = V.en(8, 42.30); pon(p, R.prrt(.4, 80, 60, 3), a, .7); R.golpe(p, a, .7)
    a = V.UY; pon(p, plop(500, .2), a, .8); a = V.TAMB; R.golpe(p, a, .9); [pon(p, plop(300 + 90 * k, .14), a + .06 * k, .6) for k in range(3)]; carcajada(a + .3, 300, 7, .28)
    a = T[9]; fsh(a); mojado(a + .1, 9, .45); pon(p, R.splat(220), a + .65, .9); a = V.NADIE; R.golpe(p, a, .8); [pon(p, desliza(f, f * .7, .3), a + .2 + .3 * k, .25) for k, f in enumerate((400, 320))]
    a = T[10]; fsh(a); [pon(p, tic(True), a + .08 + .33 * k, .9) for k in range(3)]; pon(p, desliza(300, 90, .3), a + .5, .3)
    a = V.SOLA; [pon(p, campana(R.nota(m), .8), a + .2 * k, .15) for k, m in enumerate((79, 76, 72, 67))]; ronca(a + .9, .8, .35); ronca(a + 1.9, .7, .3); pon(p, desliza(180, 330, 1.0), V.FIN - 1.05, .2)
