"""La misma escena para todos los estilos: la mosca, el mate y el manotazo (primeros 7 s del video 09)."""
import math
sin, cos, pi = math.sin, math.cos, math.pi
FIN, PAF, LENTA = 7.0, 2.63, 3.46
def ss(a, b, x): x = min(1., max(0., (x - a) / (b - a))); return x * x * (3 - 2 * x)
def mez(a, b, k): return a + (b - a) * k
def pop(t, v=16.):                       # entrada con rebote
    return 0. if t <= 0 else 1 - math.exp(-t * v * .55) * cos(t * v)
def exp(t, k): return math.exp(-t * k) if t > 0 else 0.
SUBS = [(.12, 1.70, "Vas a matar a|esta mosca."), (1.75, 2.50, "Vos lo ves así:"), (2.53, 3.45, "¡Paf!"), (3.59, 4.42, "La mosca lo ve así:"), (4.46, 7.0, "Paaaaaaaaaf...")]

def pose(t):
    p = dict(toma=1 if t < LENTA else 2, t=t, vuela=0., mate=1., codo=0., boca=0., risa=.5, x=0., y=0., giro=0., inc=0., ceja=0., paso=0., aplasta=0.)
    if t < LENTA:
        e = t - PAF; ten = ss(.1, 1.3, t) * (e < 0)
        # mano: alta y tensa; baja en 3 cuadros
        baja = ss(-.13, 0, e); p["mano_y"] = mez(4.0 + .55 * ten + .05 * sin(t * 44) * ten, 0., baja) + .16 * exp(e, 9) * abs(sin(e * 26)); p["cabeceo"] = mez(.55 + .20 * ten, 0, baja); p["abre"] = mez(.10, .30, baja)
        sorbe = ss(.1, .4, t) * (1 - ss(.75, .95, t)); p["codo"] = sorbe; p["mira"] = (mez(.35, 0, ss(.8, .95, t)) , mez(-.1, .85, ss(.85, 1.02, t))); p["parp"] = mez(.52, 1.0, ss(.85, 1.0, t)) * (1 - .95 * (abs(t - .62) < .06)); p["ceja"] = ss(.9, 1.05, t); p["risa"] = .5
        p["aplasta"] = 1. if e > -.02 else 0.; p["esc"] = .55 if -.1 < e <= -.02 else 1.
        if e > .30:                       # aparece al costado, intacta
            q = pop(e - .30, 13); p.update(aplasta=0., x=2.75, y=mez(-.0, 0., q) , esc=max(.02, q), mira=(-.75, .1), parp=.55, ceja=.9, codo=ss(.55, .7, e)); 
    else:
        d = t - LENTA; k = min(1., max(0., d / 3.3)); p["mano_y"] = mez(4.7, .0, k ** 1.6); p["cabeceo"] = mez(.42, 0., ss(.3, 1, k)); p["abre"] = .16 + .10 * k
        p["codo"] = ss(.15, .4, d) * (1 - ss(.9, 1.1, d)) + ss(2.75, 2.95, d); mira = ss(1.1, 1.25, d) * (1 - ss(1.75, 1.88, d)); cam = ss(1.75, 1.88, d)
        p["mira"] = (.30 * (1 - mira - cam) if d < 1.9 else mez(0, .55, ss(1.95, 2.1, d)) if d < 2.7 else 0., .9 * mira); p["parp"] = (.5 + .5 * mira + .10 * cam) * (1 - .95 * (abs(d - 1.0) < .06)) ; p["ceja"] = mira + .7 * cam * (1 - ss(2.0, 2.2, d)); c = ss(1.9, 2.7, d); p["x"] = 2.9 * c; p["paso"] = (d - 1.9) * 17 if 0 < c < 1 else 0.; p["inc"] = -.10 * sin(pi * c); p["y"] = .10 * abs(sin(p["paso"])) if 0 < c < 1 else 0
        if d > 2.7: p["parp"] = .45
    p.setdefault("esc", 1.); return p
