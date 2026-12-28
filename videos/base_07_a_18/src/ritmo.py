"""Guía de tiempos: la comparten NEO, las escenas, el sonido y los subtítulos. Todo en segundos."""
import math
FPS, W, H, FIN = 24, 1080, 1920, 49.8
VEL = 1.045                      # la voz se acelera apenas para entrar en 50 s
# corte de cada plano
A, B, C, D, E, F, G, H_, I, J = 0., 3.35, 6.85, 8.70, 14.95, 17.40, 23.20, 27.10, 29.80, 40.70
ESTALLA = 21.75
CHOQUE = 27.35                   # la onda le llega a NEO
RAYO_I = 30.35                   # destello del plano de los kilómetros
LLEGA_I = (32.6, 38.2)           # primer y último sonido que recibe NEO
RAYO_J, TRUENO_J = 41.60, 47.60  # 6 s reales entre luz y trueno = 2 km


def golpe(t, t0, cae=.35, parpadeo=True):
    """Intensidad de un destello: sube de golpe, titila y se apaga."""
    d = t - t0
    if d < 0: return 0.
    v = math.exp(-d / cae)
    if parpadeo: v *= .72 + .28 * math.cos(d * 62) * math.exp(-d * 5) + .55 * math.exp(-((d - .16) / .035) ** 2)
    return max(0., v)


def destello(t):
    """Luz del rayo sobre el mundo y sobre NEO, en todo el video."""
    v = 0.
    if t < C + 2: v += .75 * min(1, max(0, (t - .08) / .05)) * (1 if (t < B or t > C) else 0) * (.9 + .1 * math.sin(t * 41) * math.sin(t * 27)) + golpe(t, .08, .3)
    if B <= t < C: v += 1.1 * golpe(t, B + .10, .28) + 1.2 * golpe(t, B + 1.75, .3)
    if G <= t < I: v += .55 + .9 * golpe(t, G, .3)
    if I <= t < J: v += 1.3 * golpe(t, RAYO_I, .45)
    if t >= J: v += 1.4 * golpe(t, RAYO_J, .4)
    return v


def ss(a, b, x):
    t = max(0., min(1., (x - a) / (b - a))); return t * t * (3 - 2 * t)
