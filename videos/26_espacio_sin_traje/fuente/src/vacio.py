"""Video 26: en el espacio sin traje. Piezas en vacio_glsl.py; uso general en ../LEEME.md de la base."""
from plm import *
from vacio_glsl import *
VEL = 1.3; VOZ, T, F, FIN = motor.encadena("vacio", VEL, .12)
def g(i, r): return T[i] + (r - VOZ[i][1]) / VEL                 # segundo de la grabación -> segundo del video
# anclas (número de palabra, segundo de la grabación) donde la voz retoma tras una pausa: subtítulos clavados
ANC = {0: [(4, 1.80), (6, 2.76)], 1: [(1, 5.135), (2, 5.97), (3, 6.89)], 2: [(1, 8.84)], 4: [(2, 17.65)], 5: [(4, 22.61), (5, 23.60)], 6: [(4, 29.32)], 8: [(3, 35.64)], 9: [(3, 40.37)], 10: [(5, 44.84), (15, 47.71)], 11: [(2, 51.89)], 12: [(7, 55.78)], 14: [(2, 61.34), (10, 64.38), (13, 65.78)]}
PA = dict(ag=g(0, 2.76), n3=g(1, 5.135), n2=g(1, 5.97), n1=g(1, 6.89), error=g(2, 8.84), infla=g(2, 9.75), rompe=g(2, 12.45), no=g(3, 15.85), piel=g(4, 18.7), tamp=g(5, 22.61), sin=g(5, 23.6), ox=g(6, 29.32), hierve=g(8, 35.64), arriba=g(8, 37.4), uno=g(9, 40.37), tec=g(10, 44.84), suelta=g(10, 47.71), piso=g(11, 51.89), desp=g(12, 54.7), vivo=g(12, 55.78), suel=g(14, 61.34), resc=g(14, 62.75), minu=g(14, 64.38), dos=g(14, 65.78), estr=g(15, 70.0))
EXT = dict(up=(0, -50, 0), ue=0., ur=np.eye(3), uf=(0, 0, 0, 0), uh=(0, 0, 0, 0), uk=(0, 0, 0, 0), ua1=(1.3, -2.6, .4), ua2=(-1.3, -2.6, .4), ul=0., hp=(0, -50, 0), he=0., hr_=np.eye(3), hf=(0, 0, 0, 0), hm1=(1.3, -2.6, .4), hm2=(-1.3, -2.6, .4), hl=0., hw=0., hk=0., gv=0., kp=(0, 0, 0, 0), kf=(0, 0, 0, 1), kr=np.eye(3), **{k: (0, 0, 0, 0) for k in "a0 a1 a2 a3 b0 b1 b2 b3".split()})
VAC = dict(kl=norm((.6, .65, .7)), kc=(1.9, 1.6, 1.25), fc=(.22, .20, .42), rl=norm((-.8, .2, -.5)), rc=(.7, .9, 2.0))
INT = dict(kl=norm((.55, .75, .75)), kc=(1.65, 1.32, 1.0), fc=(.22, .26, .44), rl=norm((-.8, .45, -.4)), rc=(1.0, 1.2, 1.6))
CIEL = ((.10, .42, .52), (.16, .60, .62)); GRIS = ((.26, .32, .42), (.36, .43, .54)); MORA = ((.30, .20, .58), (.42, .30, .74))
def D(gl, t, cam, mir=(0, 2.1, 0), foc=2.5, **k): return dibuja(gl, t, cam, mir, foc, **{**dict(foco=math.dist(cam, mir) - .3, ab=.7), **EXT, **k})
def vo(x, y, z=0., e=.66, r=None, cara=(0, 0, 0, 0), h=(0, 0, 0, 0), m1=(1.3, -2.6, .4), m2=(-1.3, -2.6, .4), sent=0., k=(0, 0, 0, 0)): return dict(up=(x, y, z), ue=e, ur=np.eye(3) if r is None else r, uf=cara, uh=h, ua1=m1, ua2=m2, ul=sent, uk=k)
def te(x, y, z=0., e=.66, r=None, cara=(0, 0, 0, 0), m1=(1.3, -2.6, .4), m2=(-1.3, -2.6, .4), sent=0., lid=0., casco=1.): return dict(hp=(x, y, z), he=e, hr_=np.eye(3) if r is None else r, hf=cara, hm1=m1, hm2=m2, hl=sent, hw=lid, hk=casco)
def par(t): return 1. if t % 2.1 < .1 else 0.
def alet(t, a=.35, v=9): return (1.75, -1.1 + a * sin(t * v), .5), (-1.75, -1.1 - a * sin(t * v), .5)

def cuadro(t):
    E = lambda i: T[i] - .06
    if t < E(1) or t >= FIN - .55:                                 # caés al espacio; el final llega justo a este primer cuadro
        d = t if t < E(1) else t - FIN; q = PA["ag"]
        if d < 0: k = min(1, 1 + (d + .1) / .45); k = k * k; x, y, z, a = mez(.9, .05, k), mez(3.9, 2.75, k), mez(-6., 3.2, max(k, 0)), (1 - k) * 4; al = alet(0); return D(S_ESP, t, (0, 2.4, 10.2), (0, 2.45, 0), 2.5, luz=VAC, foco=9.6 - z, b0=(-1.35, 4.9, -4.5, .25), b1=(0, .55, 0, 0), **vo(x, y, z, .74, rz(.12 + a), (1., 0, 0, .2), m1=al[0], m2=al[1]))
        k = ss(0, 1.0, d); ch = ss(q - .05, q + .35, t); no = pop(t - q); m1, m2 = alet(t * (1 - ch), .35); s = lambda a, b: tuple(mez(u, v, ch) for u, v in zip(a, b))
        return D(S_ESP, t, (0, 2.4, 10.2), (0, 2.45, 0), 2.5, luz=VAC, foco=9.6 - (mez(3.2, 1.0, k) + ch), tex=[("¿AGUANTÁS?", 0, 5.45, .4, .57 * no), ("SIN TRAJE", 0, 5.45, .4, .62 * pop(t - g(0, 1.80)) * (no < .02), 4)], b0=(-1.35 - .15 * d, 4.9 + .08 * d - 1.5 * no * 0, -4.5 - d, .25), b1=(0, .55, 0, 0),
            **vo(.05 + .25 * sin(d * 2.6) * (1 - ch), 2.75 + .55 * k * (1 - .45 * ch), mez(3.2, 1.0, k) + 1.0 * ch, .74, rz(.12 * cos(d * 3.)) @ ry(.35 * sin(d * 3.2) * (1 - ch)), (1. - ch, 0, .9 * sin(d * 6), .2), (0, ch, 0, par(d + .7)), s(m1, (.42, -.95, 1.25)), s(m2, (-.42, -.95, 1.25)), k=(0, .5 * ch, 0, 0)))
    if t < E(2):                                                   # elegí: 3, 2, 1
        d = t - T[1]; n = [PA["n3"], PA["n2"], PA["n1"]]; i = sum(t >= x - .04 for x in n) - 1; e = t - n[i] if i >= 0 else 0; c = .75 + .12 * i; lad = sin(t * 7)
        return D(S_ESP, t, (0, 2.4, 9.9 - .35 * d), (0, 2.45, 0), 2.5, luz=VAC, tex=[(("3", "2", "1")[max(i, 0)], 0, 5.0, .6, 1.15 * pop(e, 14) if i >= 0 else 0), ("AGUANTAR", -1.22, 1.35, .7, .215 * pop(d) * (1.12 if lad > 0 else 1), 3), ("SOLTAR", 1.22, 1.35, .7, .215 * pop(d - .12) * (1.12 if lad < 0 else 1), 33)],
            **vo(.04 * sin(t * 31) * (i + 1) / 3, 2.95 + .06 * sin(t * 4), 0, .76, rz(.07 * sin(t * 3)), (0, 0, -.9 * lad, -.5), (0, c + .06 * sin(t * 20), 0, 0), (.42, -.95, 1.25), (-.42, -.95, 1.25), k=(0, .55 + .15 * i, 0, 0)))
    if t < PA["infla"] - .05:                                      # ¡error!
        d = t - T[2]; e = t - PA["error"]; sx, sy = sac(t, e, 6, .14) if e > 0 else (0, 0); er = pop(e, 14)
        return D(S_ERR, t, (sx, 2.5 + sy, 8.8 - .9 * max(0, e)), (0, 2.75, 0), 2.45, luz=TARDE, a3=(0, 2.8, t * .5, 0), tex=[("¡ERROR!", 0, 5.05, .6, .55 * er, 4)], **vo(0, 2.75, 0, .95, rz(.05 * sin(t * 25)), (0, 0, 0 if e < 0 else .6 * sin(t * 30), .3), (0, 1. + .12 * sin(t * 24), 0, 0), (.45, -1.1, 1.3), (-.45, -1.1, 1.3), k=(0, .85, 0, 0)))
    if t < E(3):                                                   # pulmones
        d = t - PA["infla"]; e = t - PA["rompe"]; I = ss(0, PA["rompe"] - PA["infla"], d) ** .8; b = e > 0; sx, sy = sac(t, e, 6, .16) if b else (.03 * I * sin(t * 60), 0)
        return D(S_PULM, t, (sx, 2.4 + sy, 10.6 - .5 * d), (0, 2.6, 0), 2.5, luz=DIA, a3=(0, 2.4, t * .3, 0), tex=[("TUS PULMONES", 0, 5.1, .7, .64 * pop(d) * (not b), 4), ("¡PUM!", 0, 4.75, .9, .78 * pop(e, 14), 3)], b0=(I + .05 * sin(t * 18) * I, float(b), min(1., max(0, e) / .9), .8 * sin(t * 8)))
    if t < E(4):                                                   # ¿explotás? no
        d = t - T[3]; x0 = .42; no = PA["no"] - .06; e = d - x0; a = 0 if e < 0 else (1 - exp(e, 6)); chi = ss(no - .15, no + .15, t); sx, sy = sac(t, e, 6, .16) if e > 0 else (0, 0); n = t > no
        return D(S_CINE, t, (sx, 2.4 + sy, 9.8), (0, 2.55, 0), 2.5, luz=TARDE, a3=(0, 2.4, t * .2, 0), tex=[("¡BUUUM!", 0, 5.2, .9, .55 * pop(e) * (not n), 3), ("NO", 0, 5.1, .5, 1.05 * pop(t - no, 14), 4)], b0=(.85, 1.35, 2.2, .75 * (e < .12)), b1=(-.65 * (1 - ss(.1, .3, d)), 0, 0, 0), b2=(a * (1 + .9 * chi), 1.5 * a * (1 - chi) * (1 if e > 0 else 0), 0, 0), b3=(0, 2.5, .6, 0),
            **vo(0, 3.0, 0, .74, ry(.35 * sin(t * 16) * n), (.8, 0, 0, .5) if not n else (-.6, .7, 0, 0), (0, 0, 0, .35 * n), *(((1.55, -.6, .7), (-1.55, -.6, .7)) if not n else ((-.35, -1.95, .95), (.35, -2.2, .85)))))
    if t < E(5):                                                   # globo
        d = t - T[4]; H = ss(.05, .75, d) * (1 + .12 * sin(d * 14) * exp(d - .7, 4) * (d > .7)); pi_ = t - PA["piel"]; H += .16 * sin(pi_ * 26) * exp(pi_, 5) * (pi_ > 0); y = 3.70 + .12 * sin(t * 2.5)
        return D(S_GLOBO, t, (0, 2.4, 11.0), (0, 2.65, 0), 2.5, luz=VAC, tex=[("¡GLOBO!", 0, 5.75, .3, .62 * pop(d - .45) * (pi_ < 0)), ("AGUANTA", 0, 5.75, .3, .62 * pop(pi_), 33)], b0=(.15, y - 2.35, .75, 0), b1=(1. if d > .3 else 0., 0, 0, 0),
            **vo(.35, y, 0, .74, rz(.12 * sin(t * 2.2)), (.7, 0, sin(t * 4), -.6), (H, 0, 0, par(t)), (2.05, -1.2 + .2 * sin(t * 8), .4), (-2.05, -1.2 - .2 * sin(t * 8), .4)), **te(-1.40, 1.35 + .05 * sin(t * 3), .8, .46, None, (.9, 0, .8, 1.), (1.55, -.45 + .15 * sin(t * 5), .7), (-1.3, -2.3, .5)))
    if t < E(6):                                                   # ¿congelado? tampoco
        d = t - T[5]; ta = PA["tamp"] - .05; si = PA["sin"] - .05; q = t - ta; r = min(1., max(0, q) / .7); f = ss(.1, .5, d) * (1 - ss(ta, ta + .3, t)); ca = pop(t - si - .1)
        sx, sy = sac(t, q, 7, .1) if q > 0 else (0, 0); fr = t < ta; z = 10.4 - .5 * d if fr else 11.2
        return D(S_FRIO, t, (sx, 2.45 + sy, z), (0, 2.6, 0), 2.5, luz=VAC if not fr else NOCHE, tex=[("¿HIELO?", 0, 5.35, .4, .58 * pop(d) * fr, 74), ("TAMPOCO", 0, 5.55, .4, .60 * pop(q) * (t < si), 4), ("¿POR DÓNDE SALGO?", 0, 5.85, .3, .70 * ca * (t > si + .9), 22)], b0=(float(d > .18 and r < 1), r if not fr else 0, 0, 0), b1=(max(0, ca) if t > si + .1 else 0., 0, 0, 0),
            **vo(.025 * sin(t * 45) * fr, 3.75, 0, .74, rz(.04 * sin(t * 3)), (-1., 0, 0, 0) if fr else (.5 if t < si else -.3, .0, .9 * sin(t * 3.5), .1), (0, 0, 0, 0 if fr else par(t)), *(((.55, -1.9, .85), (-.55, -1.9, .85)) if fr else ((1.35, -2.2, .5), (-1.35, -2.2, .5))), k=(f, .25 * (t > si), 0, 0)))
    if t < E(7):                                                   # sin oxígeno
        d = t - T[6]; ox = PA["ox"]; k = ss(ox - .1, E(7) - .2, t); n = 5 * (1 - k) + .35 * (k >= .9); w = .75 * ss(.4, 1., k)
        return D(S_OXI, t, (.2 - .1 * d, 2.35, 9.8 - .25 * d), (0, 2.5, 0), 2.5, luz=NOCHE, a3=(0, 2.4, t * .15, 0), tex=[("¿QUÉ TE APAGA?", 0, 5.3, .3, .66 * pop(d) * (t < ox - .05), 4), ("OXÍGENO", 0, 5.3, .3, .62 * pop(t - ox))], b0=(1.25 + .03 * sin(t * 40) * (k > .6), 2.7, .2, n), **vo(-.95, 3.15 - .1 * k, 0, .74, rz(.22 * k * sin(t * 2.4)) @ ry(.25), (.1 + .4 * k, 0, .9, -.2), (0, 0, 0, w), (1.45, -1.4, .7) if k < .05 else (1.2, -2.5, .4), (-1.3, -2.6, .3)))
    if t < E(8):                                                   # diez segundos
        d = t - T[7]; k = d / (E(8) - T[7]); w = .35 + .6 * ss(.2, .95, k); n = max(1, 10 - int(k * 10))
        return D(S_REL, t, (.2 - .2 * d, 2.35, 10.0 - .5 * d), (0, 2.6, 0), 2.5, luz=DIA, a3=(0, 3.0, -t * .2, 0), tex=[(str(n), 0, 4.0, .1, .62, 1)], b0=(k * 2 * pi, 0, 0, 0), **vo(.12 * sin(t * 3), 1.95 - .12 * k, 1.2, .46, rz(.25 * sin(t * 3.4) * k), (.5, 0, 0, -.4), (0, 0, .9 * k, w), (1.2, -2.6, .4), (-1.2, -2.6, .4)))
    if t < E(9):                                                   # hierve la saliva
        d = t - T[8]; h = PA["hierve"] - .05; a = PA["arriba"]; e = t - h; b = .25 * (e < 0) + (e >= 0) * min(1.15, .5 + e)
        return D(S_BOCA, t, (.3 - .15 * d, 2.7 + .25 * ss(h, a, t), 11.4 - .75 * d), (0, 2.75, 0), 2.5, luz=DIA, tex=[("¡HIERVE!", 0, 4.45, 2.0, .50 * pop(e, 12) * (t < a)), ("NO QUEMA", 0, 4.45, 2.0, .44 * pop(t - a), 4)], b0=(b, 0, 0, 0))
    if t < E(10):                                                  # a uno le pasó
        d = t - T[9]; u_ = PA["uno"] - .05; e = t - u_
        if e < 0: return D(S_UNO, t, (.15, 2.4, 9.6 - .5 * d), (0, 2.6, 0), 2.45, luz=TARDE, a3=(0, 2.6, t * .2, 0), tex=[("¿QUIÉN PROBÓ?", 0, 5.2, .3, .66 * pop(d))], **vo(0, 3.1, 0, .76, rz(.08 * sin(t * 5)), (.2, .4, sin(t * 7), .6), (0, 0, 0, 0), (1.05, .35 + .1 * sin(t * 18), .6), (-1.25, -2.4, .4)))
        return D(S_UNO, t, (0, 2.4, 9.8 - .9 * e), (0, 2.6, 0), 2.45, luz=DIA, a3=(0, 2.6, t * .3, 0), tex=[("A ÉL", 0, 5.25, .3, .85 * pop(e, 12), 3)], b0=(1., 0, 0, 0), **te(0, 3.05 + .2 * exp(e, 6), 0, .74, rz(.05 * sin(t * 4)), (.1, .3, .7 * sin(t * 6), 0), (1.45, -.5 + .15 * sin(t * 16), .7), (-1.25, -2.4, .4), casco=0.))
    if t < E(11):                                                  # la cámara sin aire
        d = t - T[10]; c = PA["tec"] - .05; s = PA["suelta"] - .02; e = t - s; con = (.55, 2.0, .62)
        if e < 0:
            z_ = g(10, 46.05); e_ = t - z_      # de cerca: la aguja del aire se desploma
            if e_ > 0: return D(S_CAM, t, (1.35, 3.0, 6.6 - .8 * e_), (1.15 - .1 * e_, 3.35, 0), 2.35, luz=INT, pared=GRIS, tex=[("SIN AIRE", 1.0, 4.85, .2, .40 * pop(e_), 4)], b0=(1.2 - 3.5 * ss(.1, .9, e_) + .12 * sin(t * 40), 0, 0, 0), b1=(*con, .7 + .04 * sin(t * 40)), **te(0, 3.2, 0, .74, ry(.5), (-.4, 0, .9, .3), (1.3, -2.2, .7), (-1.3, -2.2, .5)))
            f = ss(c, c + .5, t); u2 = max(0, t - c); return D(S_CAM, t, (.7 - .25 * d, 2.35, 10.6 - .35 * d - 1.5 * f), (.1, 2.55, 0), 2.45, luz=INT, pared=GRIS, tex=[("AÑO 1965", 0, 5.65, .2, .60 * pop(d) * (t < c)), ("LA PRUEBA", 0, 5.25, .2, .56 * pop(u2) * (t > c), 4)], b0=(-2.2 + 1.2 * (1 - f) + .1 * sin(t * 9), 0, 0, 0), b1=(*con, .7), **te(0, 3.2 + .03 * sin(t * 4), 0, .74, ry(.12 * sin(t * 1.7)), (.1 if t < c else .7, 0, .8 * sin(t * 2.4), 0), (1.3, -2.2 if t < c else -.5 + .3 * sin(t * 11), .7), (-1.3, -2.2, .5)))
        sx, sy = sac(t, e, 4, .1); x, y = 1.25 + .75 * sin(t * 13), 2.2 + 1.2 * sin(t * 9.3 + 1); dr = (-1.5 + .8 * sin(t * 13), .9 * cos(t * 9.3), 1.2)
        return D(S_CAM, t, (.2 + sx, 2.35 + sy, 9.7 - .4 * e), (.1, 2.6, 0), 2.45, luz=TARDE, pared=GRIS, tex=[("¡FSSSSS!", 0, 5.55, .2, .60 * pop(e, 12), 3)], b0=(-2.4, 1., 0, 0), b1=(x, y, .9, .4), b2=(x, y, .9, .5), b3=(*dr, 0), **te(-.35, 3.2, -.2, .74, rz(.1 * sin(t * 11)), (1., 0, .9, -.3), (1.3, -.6 + .5 * sin(t * 15), .9), (-1.4, -.6 - .5 * sin(t * 15), .8)))
    if t < E(12):                                                  # 14 segundos, y al piso
        d = t - T[11]; p_ = PA["piso"] - .05; k = d / (p_ - T[11]); n = min(14, 1 + int(max(0, k) * 14)); e = t - p_
        c = ss(0, .28, e) ** 1.6; b = .22 * abs(sin((e - .28) * 14)) * exp(e - .28, 7) if e > .28 else 0; sx, sy = sac(t, e - .28, 7, .16) if e > .28 else (0, 0); w = .9 * ss(.25, .95, k)
        return D(S_CAM, t, (.2 + sx, 2.3 + sy - .2 * c, 10.0), (.05, 2.55 - .35 * c, 0), 2.45 - .28 * c, luz=INT, pared=GRIS, tex=[(str(n), 0, 5.3, .3, .95 + .1 * sin(d * 30)), ], b0=(-2.4, .5 * (e < .3), 0, 0), b1=(1.75, 1.2 + .2 * sin(t * 6), .3, .5), b2=(1.75, 1.2, .5, .3), b3=(.4, .3, .9, 0), **te(mez(-.2, -1.25, c), mez(3.15, 1.05, c) + b, .3 * c, .74, rz(.18 * sin(t * 5) * k * (1 - c) + c * pi / 2), (.4, 0, 0, -.7), (1.3, -2.5, .4), (-1.3, -2.5 + 1.0 * c, .4), lid=max(w, c)))
    if t < E(13):                                                  # vivo
        d = t - T[12]; de = PA["desp"]; vi = PA["vivo"] - .05; e = t - vi; k = ss(de, vi, t); y = mez(1.05, 3.15, k); w = 1 - ss(de - .2, de + .1, t)
        j = .55 * abs(sin(e * 9)) * exp(e, 2) if e > 0 else 0; return D(S_CAM, t, (.2, 2.2 + .15 * k, 10.0 - .8 * max(0, e)), (.05, 2.2 + .4 * k, 0), 2.17 + .28 * k, luz=DIA, pared=CIEL, tex=[("AIRE", 0, 5.3, .3, .85 * pop(d) * (e < 0), 4), ("¡VIVO!", 0, 5.45, .3, .68 * pop(e, 12), 33)], b0=(-2.2 + 3.2 * ss(0, .9, d), 1. * (e < 0), 0, 0), b1=(1.95, 3.0, -.3, .4), b2=(1.9, 2.8, -.1, .7), b3=(-2.6, -1.4 + 1.5 * k, .9, 0),
            **te(mez(-1.25, 0, k), y + j, .3 * (1 - k), .74, rz((1 - k) * pi / 2), (1. if e > 0 else .3, 0, 0 if e > 0 else .5 * sin(t * 8), .1), (1.3, -2.5 + 3.2 * (e > 0), .5), (-1.3, -1.5 + 2.2 * (e > 0), .5), lid=w))
    if t < E(14):                                                  # sin gusto cuatro días
        d = t - T[13]; L_ = E(14) - T[13]; i = min(3, int(d / L_ * 4)); e = d - i * L_ / 4; m = .5 + .5 * sin(t * 13); s = ss(0, .3, d)
        return D(S_COM, t, (.25 - .2 * d, 2.6, 9.7 - .3 * d), (0, 2.65, 0), 2.45, luz=TARDE, a3=(0, 2.9, t * .12, 0), tex=[(f"DÍA {i + 1}", 0, 5.35, .3, .78 * pop(e, 14), 4), ("SABOR 0", 1.0, 1.15, 2.7, .0)], **te(0, 3.05, -.3, .80, rz(.07 * sin(t * 3)), (.35 * m if i < 1 else -.9, .2, -.3 if i < 1 else .8 * sin(t * 2.5), -.5), (1.25, -2.0, 1.3), (-.75, -1.45 + .35 * m, 1.5), lid=.35 + .1 * i, casco=0.))
    if t < E(15):                                                  # soltá el aire, y rescate
        d = t - T[14]; so = PA["suel"] - .05; re = PA["resc"]; mi = PA["minu"] - .05; do = PA["dos"] - .05; e = t - so; sop = float(e > 0 and t < re + .15); k = ss(re, re + .75, t); H = ss(.1, .7, d - .2) * .0
        x = mez(0, -.86, ss(so, re, t)) + .55 * ss(mi, mi + .5, t) * 0; ch = 1 - ss(so, so + .5, t); ju = t > re + .7; w = .06 * sin(t * 4)
        tx = [("¿Y VOS?", 0, 5.45, .3, .66 * pop(d) * (e < 0)), ("¡SOLTALO!", 0, 5.45, .3, .60 * pop(e) * (t < re), 33), ("¡RÁPIDO!", 0, 5.45, .3, .62 * pop(t - re) * (t < mi), 3)] if t < mi else [("1 MINUTO", 0, 5.45, .3, .60 * pop(t - mi) * (t < do)), ("¿2?", 0, 5.4, .3, .95 * pop(t - do), 4)]
        return D(S_RES, t, (0, 2.4, 9.3 + 1.1 * k), (0, 2.6, 0), 2.45, luz=VAC, tex=tx, b0=(1.7 - .1 * d, 4.55, -5., -.15), b1=(0, .55, 0, 0), b2=(x + .15, 2.72 + w, .85, .55), b3=(1.9, -.35, 1.3, sop * .8),
            **vo(x, 3.1 + w, 0, .74, rz(-.08 + .05 * sin(t * 3)) @ ry(.35 * sop), (.55 if e > 0 else 0, 0, .8 if t > re else 0, .0) if not ju else (.6, 0, .9, 0), (0, ch, 0, par(t)), (1.3, -2.4, .5) if not ju else (1.45, -1.5, .6), (-1.3, -2.4, .5), k=(0, .5 * ch, 0, 0)), **te(mez(4.6, 1.02, k), mez(4.4, 3.15, k) + .07 * sin(t * 4 + 1), .1, .66, rz(.5 * (1 - k) + .05 * sin(t * 3)), (.8, .5, -.9, 0), (1.5, -.7 + .2 * sin(t * 7), .5), (-1.35, -1.4, .7)))
    d = t - T[15]; ab = g(15, 68.35); es = PA["estr"]; o_ = ss(ab, ab + .6, t); s = max(0, t - es) / (FIN - .55 - es); s = s * s; v = .05 * sin(t * 50) * o_      # se abre la puerta
    return D(S_PUER, t, (v, 2.4, 10.2 - .6 * d), (0, 2.6, 0), 2.45, luz=INT, pared=MORA, b0=(o_, 0, 0, 0), b1=(0 + .2 * sin(t), 4.2 - .3 * d, .3, ss(ab + .3, es + .5, t)), tex=[("¡CLIC!", 0, 5.5, -.6, .60 * pop(t - ab) * (t < es - .1), 3), ("¡CHAU!", 0, 5.5, -.6, .60 * pop(t - es))],
        **vo(.0 + .3 * sin(s * 6), mez(2.75, 3.0, s), mez(.8, -8.5, s), .64, rz(s * 7 + .08 * sin(t * 30) * o_) @ ry(.9 * (1 - ss(ab, ab + .4, t)) if t < es else 0), (.1 if t < ab else 1., 0, 0, .0), (0, 0, 0, .5 * (t < ab)), *(((1.3, -2.4, .4), (-1.3, -2.4, .4)) if t < ab else alet(t, .35, 16))))

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt, S = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt, R.S; A = PA
    cart = lambda t, a=.35: pon(p, plop(360, .16), t, a)
    pon(p, desliza(900, 260, .9), .02, .16); pon(p, vocecita(700, .5, r, .7), .05, .3); cart(g(0, 1.8)); pon(p, R.snif(.35), A["ag"] - .1, .5); pon(p, boing(240, .4), A["ag"], .35)
    for i, k in enumerate(("n3", "n2", "n1")): pon(p, campana(R.nota(72 + 2 * i), .5), A[k], .28); pon(p, bum(.3, 140, 60), A[k], .6)
    [pon(p, campana(R.nota(60 - 3 * i), .5), A["error"] + .13 * i, .3) for i in range(3)]; pon(p, bum(.6, 120, 40), A["error"], .9)
    pon(p, desliza(180, 900, A["rompe"] - A["infla"], 1.6), A["infla"], .16); [pon(p, boing(150 + 40 * i, .3), A["infla"] + .45 * i, .22) for i in range(4)]; R.golpe(p, A["rompe"], .8); pon(p, soplo(.6, 300, 4000, .3), A["rompe"], .5); pon(p, vocecita(300, .5, r, .7), A["rompe"] + .35, .25)
    pon(p, tic(True), T[3] + .28, .9); R.golpe(p, T[3] + .42, .9); pon(p, campana(R.nota(57), .6), A["no"], .3); pon(p, bum(.4, 120, 45), A["no"], .7)
    pon(p, desliza(160, 700, .7), T[4] + .05, .2); pon(p, boing(200, .6), T[4] + .7, .45); [pon(p, boing(260 + 60 * i, .4), A["piel"] + .16 * i, .35) for i in range(3)]
    [pon(p, campana(R.nota(m), .7), T[5] + .06 * i, .13, r.uniform(-.6, .6)) for i, m in enumerate((96, 92, 99, 95, 101))]; pon(p, R.crac(), T[5] + .2, .4); pon(p, R.crac(), A["tamp"], .8); [pon(p, campana(R.nota(90 + 3 * i), .4), A["tamp"] + .07 * i, .1) for i in range(5)]
    [pon(p, vocecita(r.uniform(600, 900), .18, r, 1.3), A["sin"] + .3 + .34 * i, .16, r.uniform(-.7, .7)) for i in range(7)]; cart(A["sin"] + 1.)
    cart(T[6]); [pon(p, desliza(620 - 90 * i, 420 - 70 * i, .16), A["ox"] + .24 * i, .22) for i in range(5)]
    [pon(p, tic(i % 2 == 0), T[7] + (T[8] - T[7]) * i / 10, .6) for i in range(10)]; pon(p, vocecita(260, .6, r, .8), F[7] - .5, .2)
    R.glu(p, T[8] + .1, 6, r, .16); R.glu(p, A["hierve"], int((F[8] - A["hierve"]) / .07), r, .26); cart(A["hierve"], .5); cart(A["arriba"])
    pon(p, vocecita(420, .3, r, 1.5), T[9] + .1, .22); cart(A["uno"], .5); pon(p, vocecita(260, .35, r, 1.4), A["uno"] + .4, .22)
    cart(T[10]); pon(p, soplo(2.0, 150, 700, .5), A["tec"], .25); cart(A["tec"]); pon(p, desliza(700, 180, .8), g(10, 46.05) + .1, .2); pon(p, R.crac(), A["suelta"], .7); pon(p, soplo(T[11] - A["suelta"] + .1, 1200, 6000, .4), A["suelta"], .8); pon(p, vocecita(560, .5, r, 1.4), A["suelta"] + .25, .28)
    n = A["piso"] - T[11]; [pon(p, tic(i % 2 == 0), T[11] + n * i / 14, .55) for i in range(14)]; pon(p, desliza(700, 160, .3), A["piso"] - .02, .2); R.golpe(p, A["piso"] + .24, .7)
    pon(p, soplo(1.3, 300, 3000, .5), T[12], .5); pon(p, desliza(260, 900, .6), A["desp"], .16); R.tada(p, A["vivo"], (72, 76, 79, 84), .18); pon(p, vocecita(480, .4, r, 1.5), A["vivo"] + .1, .25)
    [pon(p, S.fil(S.ruido(.09), [900, 3500], "band") * np.exp(-tt(.09) * 30), T[13] + .2 + .24 * i, .4) for i in range(9)]; [cart(T[13] + (T[14] - T[13]) * i / 4, .3) for i in range(4)]; pon(p, vocecita(220, .5, r, .7), F[13] - .4, .22)
    cart(T[14]); pon(p, soplo(1.2, 400, 2600, .5), A["suel"], .8); pon(p, desliza(300, 1200, .7), A["resc"], .14); R.tada(p, A["resc"] + .7, (67, 72, 76), .13); pon(p, campana(R.nota(79), .7), A["minu"], .25); pon(p, campana(R.nota(83), .7), A["dos"], .25)
    ab = g(15, 68.35); pon(p, tic(True), ab, .9); pon(p, bum(.6, 100, 40), ab, .7); pon(p, soplo(FIN - ab - .05, 200, 3500, .7), ab + .1, .6); pon(p, vocecita(760, .8, r, .6), A["estr"] + .1, .26); pon(p, desliza(1000, 240, FIN - A["estr"] - .1), A["estr"], .12)

def musica(fin, calla):
    import ruiditos as R; return R.musiquita(fin, calla, bpm=140, acordes=((45, 60, 64, 69), (43, 59, 62, 67), (41, 60, 65, 69), (40, 59, 64, 68)), mel=(0, 2, 1, 3, 2, 3, 1, 2), swing=.10)

def subtitulos():
    out = []
    for i, (s, a, b, t0) in enumerate(VOZ):
        w = s.split(); pts = [(0, a)] + ANC.get(i, []) + [(len(w), b)]; tm = []
        for (k0, r0), (k1, r1) in zip(pts, pts[1:]):
            l = [len(x) + 1 for x in w[k0:k1]]; c = 0
            for x in l: tm.append((g(i, r0 + (r1 - r0) * c / sum(l)), g(i, r0 + (r1 - r0) * (c + x) / sum(l)))); c += x
        q = []
        for x, (u, v) in zip(w, tm):
            if q and (len(" ".join(z[0] for z in q) + " " + x) > 24 or q[-1][0].endswith(("...", ".", "?", "!", ":")) or (q[-1][0][-1] == "," and len(q) > 2)): out.append(q); q = []
            q.append((x, u, v))
        out.append(q)
    json.dump(out, open(f"{B}/vacio_tiempos.json", "w"), ensure_ascii=False)

if __name__ == "__main__":
    if MODO == "voz": correr("vacio", cuadro, FIN, VEL, VOZ, efectos); subtitulos(); print(FIN, T, PA)
    else: correr("vacio", cuadro, FIN, VEL, VOZ, efectos, musica, calla=[(PA["n1"] + .2, T[2]), (PA["rompe"], PA["rompe"] + .5), (PA["piso"], T[12])])
