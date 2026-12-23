"""Ruiditos sintetizados del video 03 (plop, boing, vocecitas, golpes), listos para reutilizar."""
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


