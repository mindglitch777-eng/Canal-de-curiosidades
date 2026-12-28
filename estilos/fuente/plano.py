"""Estilos B (papel iluminado) y C (historieta viva): la misma escena en 2D con Skia. python plano.py papel|cromo prueba|tramo ..."""
import sys, os, math, numpy as np, skia
EST = sys.argv.pop(1)
from coreo import *
from plasti import subt, correr, FU, W, H
FPS = 12
def hx(s): return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
def C(c, a=255): return skia.Color(*[int(max(0, min(255, v))) for v in c], int(a))
def mx(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
NOCHE, AMB, TUR, MAR = map(hx, ("#101B2B", "#F4A940", "#42D6D0", "#F3F0E8")); NEG = (24, 14, 38)
_r = np.random.default_rng(3)
def _tex(n, k, a):
    from scipy.ndimage import gaussian_filter as g
    x = sum(g(_r.standard_normal((n, n)), s, mode="wrap") * s * p for s, p in k); x = x / x.std(); fib = g(_r.standard_normal((n, n)), (.7, 5), mode="wrap") + g(_r.standard_normal((n, n)), (5, .7), mode="wrap"); x += .8 * fib / fib.std()
    v = np.clip(247 + x * a, 0, 255).astype("u1"); return skia.Image.fromarray(np.dstack([v, v, v, np.full_like(v, 255)]).copy(), skia.kRGBA_8888_ColorType)
TEX = _tex(512, ((.8, 1), (3, .5), (30, .5)), 7); TS = TEX.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear))
def pt(fill, **k): return skia.Paint(Color=fill, AntiAlias=True, **k)
def pol(P, r=0.):                        # polígono, con esquinas redondas si r
    p = skia.Path(); p.addPoly([skia.Point(*q) for q in P], True)
    return red(p, r) if r else p
def red(p, r): o = skia.Path(); pt(0xFF000000, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=r * 2, StrokeJoin=skia.Paint.kRound_Join).getFillPath(p, o); return skia.Simplify(o) or o
def cur(P, cierra=False):                # curva suave por los puntos
    P = [np.array(q, float) for q in P]; n = len(P); p = skia.Path(); p.moveTo(*P[0]); g = (lambda i: P[i % n]) if cierra else (lambda i: P[max(0, min(n - 1, i))])
    for i in range(n if cierra else n - 1): a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); p.cubicTo(*(b + (c - a) / 6), *(c - (d - b) / 6), *c)
    if cierra: p.close()
    return p
def tra(P, w, suave=True):               # trazo convertido en pieza
    p = cur(P) if suave else skia.Path().addPoly([skia.Point(*q) for q in P], False); o = skia.Path(); pt(0xFF000000, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join).getFillPath(p, o); return skia.Simplify(o) or o
def ov(x, y, a, b=None): return skia.Path().addOval(skia.Rect(x - a, y - (b or a), x + a, y + (b or a)))
def mt(p, m): q = skia.Path(p); q.transform(m); return q
def rec(a, b, c, d, r=0): return skia.Path().addRoundRect(skia.Rect(a, b, c, d), r, r)
def op(a, b, o): r = skia.Op(a, b, o); return r if r is not None else a
RES, INT, UNI = skia.PathOp.kDifference_PathOp, skia.PathOp.kIntersect_PathOp, skia.PathOp.kUnion_PathOp

class Lz:
    """Lienzo que sabe pintar una pieza según el estilo."""
    def __init__(s, t): s.su = skia.Surface(W, H); s.c = s.su.getCanvas(); s.ids = skia.Surface(W, H); s.id = s.ids.getCanvas(); s.id.clear(0xFF000000); s.t = t; s.n = 0; s.b = int(t * FPS + .5) // 2 % 3; s.luz = (-.55, -.83); s.nk = 0
    def z(s, path, col, alt=10., brillo=0., tinta=1., sombra=1., grad=None, luzp=1.):
        c = s.c; s.n += 1; m = c.getTotalMatrix(); p = skia.Path(path); p.transform(m); e = max(.35, min(1.6, math.sqrt(abs(m.getScaleX() * m.getScaleY() - m.getSkewX() * m.getSkewY())))); 
        c.save(); c.resetMatrix(); lx, ly = s.luz; b = p.getBounds(); g2 = [skia.Point(b.left(), b.top()), skia.Point(b.left() + b.width() * .35, b.bottom())]
        if EST == "papel":
            if alt: 
                k = .25; mg = alt * 2.2 + 8; X0, Y0, X1, Y1 = max(0, b.left() - mg), max(0, b.top() - mg), min(W, b.right() + mg), min(H, b.bottom() + mg)      # sombra a un cuarto de tamaño y sólo donde hace falta
                if X1 - X0 > 4 and Y1 - Y0 > 4:
                    qw, qh = math.ceil((X1 - X0) * k), math.ceil((Y1 - Y0) * k); ch = skia.Surface(qw, qh); cc = ch.getCanvas(); cc.scale(k, k); cc.translate(-X0, -Y0)
                    for q, a in ((1., 105), (.28, 120)): d = alt * q * sombra; cc.save(); cc.translate(-lx * d, -ly * d); cc.drawPath(p, pt(skia.Color(10, 6, 30, a))); cc.restore()
                    c2 = skia.Surface(qw, qh); si = max(.5, alt * .32 * k); c2.getCanvas().drawImage(ch.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(si, si))); c.drawImageRect(c2.makeImageSnapshot(), skia.Rect.MakeXYWH(X0, Y0, qw / k, qh / k), skia.SamplingOptions(skia.FilterMode.kLinear))
            v = 1 + .05 * math.sin(s.n * 7.3); q = pt(0xFFFFFFFF); q.setShader(skia.GradientShader.MakeLinear(g2, [C(mx(tuple(k * v for k in col), (255, 244, 220), .13)), C(mx(col, (40, 20, 70), .16))] if grad is None else [C(grad[0]), C(grad[1])])); c.drawPath(p, q)
            s.id.drawPath(p, skia.Paint(Color=skia.Color(40 * (s.n % 6), 0, 0)))        # qué pliego le toca; el grano se aplica al final, todo junto
            w = 2.6 if alt > 3 else 1.4; c.clipPath(p, True); c.drawPath(op(p, mt(p, skia.Matrix.Translate(-lx * w, -ly * w)), RES), pt(skia.Color(255, 250, 235, 150))); c.drawPath(op(p, mt(p, skia.Matrix.Translate(lx * w, ly * w)), RES), pt(skia.Color(20, 5, 40, 70)))
        else:
            r = 7 * e ** .5 * tinta
            if tinta:               # contorno de pincel: grueso del lado de la sombra
                j = (s.b * 1.7 + s.n) ; o = pt(C(NEG), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=r * 1.25, StrokeJoin=skia.Paint.kRound_Join); o.setPathEffect(skia.DiscretePathEffect.Make(26, 1.5, int(j * 10) + 1)); c.save(); c.translate(-lx * r * .55, -ly * r * .55); c.drawPath(p, o); c.restore()
            q = pt(0xFFFFFFFF); a1, a2 = grad or (mx(col, (255, 236, 150), .22), mx(col, (120, 20, 130), .20)); q.setShader(skia.GradientShader.MakeLinear(g2, [C(a1), C(a2)])); c.drawPath(p, q)
            c.clipPath(p, True); w = min(b.width(), b.height()); 
            if luzp and w > 26:
                k = min(70, w * .20) * luzp; so = op(p, mt(p, skia.Matrix.Translate(lx * k, ly * k)), RES); osc = mx(col, (58, 16, 120), .58)
                c.drawPath(so, pt(C(osc, 235))); k2 = k * 2.1; so2 = op(op(p, mt(p, skia.Matrix.Translate(lx * k2, ly * k2)), RES), so, RES); q = pt(0xFFFFFFFF); q.setShader(trama(C(osc, 235), 9.5, .33)); c.drawPath(so2, q)
                rb = min(10, w * .05); ri = op(p, mt(p, skia.Matrix.Translate(lx * rb, -ly * rb * .5)), RES); c.drawPath(ri, pt(C((90, 235, 255), 190)))                 # contraluz turquesa
                if brillo: li = op(p, mt(p, skia.Matrix.Translate(-lx * k * .45, -ly * k * .45)), RES); c.drawPath(li, pt(C((255, 250, 215), 210 * brillo)))
        c.restore()
_tr = {}
def trama(col, paso, r):
    k = (col, paso, r)
    if k not in _tr:
        su = skia.Surface(64, 64); c = su.getCanvas(); [c.drawCircle(x, y, 64 * r, pt(col)) for x, y in ((32, 32),)]; _tr[k] = su.makeImageSnapshot().makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Matrix.RotateDeg(38).preScale(paso / 64 * 1.3, paso / 64 * 1.3))
    return _tr[k]
ROJO, CUERPO, ALA, PIEL, MANGA, MATE = map(hx, ("#F0324B", "#3B3F92", "#A9E6F5", "#FFA27E", "#12A37A", "#A0522D"))

def mosca(z, x, y, r, p, giro=0.):
    """Mosca en unidades: pies en y=0, alto 2.4."""
    c = z.c; s = p["esc"]; c.save(); c.translate(x, y); c.scale(r * s, r * s); c.rotate(math.degrees(giro)); t = p["t"]; re = .03 * sin(t * 3); ju = p["mira"][0]; A = lambda *a: z.z(*a[:2], **a[2]) 
    for q in (-1, 1):
        c.save(); c.translate(q * .30, -1.20 + re); c.rotate(q * (-34 - 4 * sin(t * 5))); a = cur([(0, 0), (q * .5, -.42), (q * 1.45, -.44), (q * 1.85, 0), (q * 1.4, .38), (q * .5, .30)], True); z.z(a, ALA, 12, .8); z.z(tra([(q * .3, 0), (q * 1.0, -.05), (q * 1.55, -.16)], .05), mx(ALA, (60, 120, 190), .5), 0, tinta=0, luzp=0); z.z(tra([(q * .6, .02), (q * 1.05, .10), (q * 1.35, .18)], .045), mx(ALA, (60, 120, 190), .5), 0, tinta=0, luzp=0); c.restore()
    pas = p["paso"]
    for i in (2, 1, 0):
        for q in (-1, 1):
            if i == 0 and q == 1: continue
            l = max(0, sin(pas + i * 2.1 + q * 1.57)) * .22 if pas else 0; a, b, d = (.35, -.66 + .10 * i), (.92 + .14 * i, -.78 - l + .05 * i), (1.12 + .22 * i, -.10 - l); z.z(tra([(q * v, w) for v, w in (a, b, d)], .15, False), mx(CUERPO, (20, 10, 50), .12 * i), 7); z.z(cur([(q * (d[0] - .17), d[1] + .09), (q * (d[0] - .10), d[1] - .13), (q * (d[0] + .10), d[1] - .12), (q * (d[0] + .27), d[1] + .02), (q * (d[0] + .25), d[1] + .10)], True), AMB, 6, .8)
    cu = ov(0, -.72 + re, .66, .60); z.z(cu, CUERPO, 14, .5)
    for i in range(3): z.z(op(tra([(-.8, -.62 + .20 * i), (0, -.44 + .20 * i), (.8, -.62 + .20 * i)], .085), cu, INT), TUR, 3, tinta=0, luzp=0)
    for q in (-1, 1): z.z(tra([(q * .10, -1.80), (q * .16, -2.22), (q * .38, -2.42)], .085), CUERPO, 5); z.z(ov(q * .40, -2.45, .105), AMB, 5, .8)
    z.z(ov(0, -1.20 + re, .50, .44), CUERPO, 10, .5); z.z(cur([(-.20, -1.02), (0, -.98), (.20, -1.05), (.12, -.88), (-.10, -.87)], True), (60, 8, 40), 0, tinta=.5, luzp=0); z.z(cur([(-.08, -.92), (.08, -.93), (.07, -.885), (-.06, -.88)], True), (255, 110, 120), 0, tinta=0, luzp=0)
    mxx, my = p["mira"]
    for q in (-1, 1):
        ex, ey = q * .45, -1.55 + re; oj = ov(ex, ey, .52, .55); z.z(oj, ROJO, 13, 1.)
        for k in range(16): an = k * .393 + .2; z.z(ov(ex + .435 * cos(an), ey + .46 * sin(an), .032), (255, 120, 130), 0, tinta=0, luzp=0)
        bl = ov(ex, ey + .02, .345, .375); z.z(bl, (255, 252, 240), 6, luzp=.55, tinta=.7); c.save(); c.clipPath(bl, True); px, py = ex + .15 * mxx, ey + .02 - .16 * my; z.z(ov(px, py, .19, .21), (122, 60, 20) if EST == "cromo" else (30, 16, 46), 3, tinta=.6, luzp=0); z.z(ov(px, py, .125, .14), (22, 10, 34), 0, tinta=0, luzp=0); z.z(ov(px - .07, py - .08, .055), (255, 255, 255), 0, tinta=0, luzp=0); z.z(ov(px + .07, py + .08, .025), (255, 255, 255), 0, tinta=0, luzp=0); c.restore()
        ly = ey - .42 + .80 * (1 - p["parp"]); pa = op(ov(ex, ey, .50, .53), pol([(ex - 1, ey - 1), (ex + 1, ey - 1), (ex + 1, ly - .05 * q * (1 - p["ceja"])), (ex - 1, ly + .05 * q * (1 - p["ceja"]))]), INT); p["parp"] < .97 and z.z(pa, mx(ROJO, (110, 0, 60), .45), 5, tinta=.7, luzp=.4)
        cy = ey - .66 - .14 * p["ceja"]; z.z(cur([(ex - .30, cy + .05 + .06 * q), (ex, cy - .08), (ex + .30, cy + .05 - .06 * q), (ex + .27, cy + .11 - .06 * q), (ex, cy + .06), (ex - .27, cy + .13 + .06 * q)], True), (40, 26, 80), 6, tinta=.5, luzp=0)
    co = p["codo"]; mxm, mym = mez(1.10, .60, co), mez(-.80, -.78, co); z.z(tra([(.36, -.86), (1.08, -.52), (mxm + .12, mym + .10)], .15, True), CUERPO, 9); c.save(); c.translate(mxm, mym); c.rotate(mez(6, -8, co)); z.z(tra([(.03, -.25), mez(-.20, -.20, co) and (-.12, -.50), (-.46, -.33) if co > .5 else (-.34, -.72)], .06), (225, 232, 245), 5, tinta=.6, luzp=0); z.z(cur([(-.20, -.26), (-.33, .05), (-.18, .30), (.18, .30), (.33, .05), (.20, -.26)], True), MATE, 10, 1.); z.z(ov(0, -.26, .22, .075), (220, 228, 240), 4, tinta=.7, luzp=0); z.z(ov(0, -.265, .165, .048), (110, 170, 50), 0, tinta=0, luzp=0); c.restore(); c.restore()

def mano(z, x, y, r, abre=.1, giro=0., rot=0., largo=9):
    """Mano que baja, dedos hacia abajo. (x, y): punta de los dedos."""
    c = z.c; c.save(); c.translate(x, y); c.scale(-r, r); c.rotate(math.degrees(giro)); O = mx(PIEL, (170, 40, 60), .45); CL = mx(PIEL, (255, 235, 210), .6)
    z.z(pol([(-1.15, -4.2), (-1.55, -4.2 - largo), (1.6, -4.2 - largo), (1.15, -4.2)], .05), MANGA, 34, .5)
    for i in range(3): z.z(cur([(-1.1, -4.9 - 1.1 * i), (-.2, -4.75 - 1.1 * i), (.7, -5.05 - 1.1 * i), (-.2, -4.9 - 1.1 * i)], True), mx(MANGA, NOCHE, .4), 0, tinta=0, luzp=0)
    z.z(rec(-.78, -4.3, .78, -2.6, .2), PIEL, 14); z.z(rec(-1.28, -4.75, 1.28, -4.05, .16), MAR, 18, .4); z.z(ov(.86, -4.4, .15), AMB, 6, .9)
    pu = cur([(.7, -2.7), (1.35, -2.35), (1.95, -1.65), (2.15, -1.10), (1.80, -.92), (1.45, -1.30), (.9, -1.45)], True); z.z(pu, PIEL, 16, .5); z.z(cur([(1.88, -1.42), (2.08, -1.12), (1.90, -1.02), (1.72, -1.24)], True), CL, 3, tinta=.4, luzp=0)
    for i, (a, l) in enumerate(((-1.5, 1.35), (-.5, 1.62), (.5, 1.68), (1.5, 1.45))):
        c.save(); c.translate(a * .50, -1.65); c.rotate(-math.degrees(a * (.05 + abre * .42))); z.z(cur([(-.27, -.35), (-.29, .5), (-.25, l - .22), (0, l), (.25, l - .22), (.29, .5), (.27, -.35)], True), PIEL, 13, .5); z.z(cur([(-.15, l - .36), (0, l - .46), (.15, l - .36), (.13, l - .13), (0, l - .06), (-.13, l - .13)], True), CL, 3, tinta=.4, luzp=0); [z.z(tra([(-.12, l * k), (0, l * k + .04), (.12, l * k)], .035), O, 0, tinta=0, luzp=0) for k in (.45, .52)]; c.restore()
    z.z(cur([(-1.05, -2.6), (-1.18, -1.9), (-1.02, -1.32), (0, -1.18), (1.02, -1.32), (1.12, -1.9), (.95, -2.75), (0, -2.95)], True), PIEL, 13, .5)
    for i in range(4): z.z(tra([(-.88 + .5 * i, -1.52), (-.74 + .5 * i, -1.44), (-.60 + .5 * i, -1.52)], .05), O, 0, tinta=0, luzp=0)
    c.restore()

def taza(z, x, y, r):
    c = z.c; c.save(); c.translate(x, y); c.scale(r, r); z.z(op(ov(-.95, -.95, .48), ov(-.95, -.95, .28), RES), hx("#E8467C"), 10); z.z(cur([(-.85, -1.75), (-.85, -.4), (-.6, -.02), (.6, -.02), (.85, -.4), (.85, -1.75), (0, -1.72)], True), hx("#F0578B"), 16, .8); z.z(ov(0, -1.74, .85, .17), hx("#B22E62"), 3, tinta=.8, luzp=0); z.z(ov(0, -1.70, .72, .11), (92, 48, 30), 0, tinta=0, luzp=0); z.z(cur([(0, -.45), (-.42, -.9), (-.36, -1.2), (-.12, -1.22), (0, -1.05), (.12, -1.22), (.36, -1.2), (.42, -.9)], True), MAR, 5, tinta=.6, luzp=.5); c.restore()
def medialuna(z, x, y, r):
    c = z.c; c.save(); c.translate(x, y); c.scale(r, r); z.z(ov(0, -.12, 1.9, .30), hx("#2FB9B4"), 14); z.z(ov(0, -.18, 1.4, .18), hx("#7BE5DC"), 0, tinta=.5, luzp=0)
    for a, w, h in ((-1.15, .34, .36), (1.15, .34, .36), (-.70, .42, .58), (.70, .42, .58), (0, .52, .74)): z.z(cur([(a - w, -.22), (a - w * .85, -.22 - h * .8), (a, -.25 - h), (a + w * .85, -.22 - h * .8), (a + w, -.22), (a, -.12)], True), hx("#E8923A"), 7, 1.)
    c.restore()

def cartel(z, s, x, y, tam, k, giro=0.):
    if k < .02: return
    c = z.c; f = skia.Font(FU, tam); an = f.measureText(s); f.setSize(min(tam, tam * 960 / an)); tam = f.getSize(); an = f.measureText(s) ; c.save(); c.translate(x, y); c.scale(k, k); c.rotate(math.degrees(giro)); q = -an / 2; G = f.textToGlyphs(s); A = f.getWidths(G)
    for i, (g, a) in enumerate(zip(G, A)):
        h = f.getPath(g)
        if h: h = mt(h, skia.Matrix.Translate(q, tam * .36 + (8 if i % 2 else -8))); c.save(); c.rotate((-3, 3)[i % 2] * .7, q + a / 2, 0); EST == "papel" and z.z(red(h, 9), NOCHE, 26, luzp=0); EST == "cromo" and c.drawPath(h, pt(C(NEG), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=34, StrokeJoin=skia.Paint.kRound_Join)); z.z(h, (255, 214, 50), 7, .9, tinta=0, luzp=.3); c.restore()
        q += a
    c.restore()

def onda(cx, cy, rx, ry, n, a, f, pu=False):
    return [(cx + (rx + (a if (i % 2 or not pu) else -a) * (1 if pu else sin(f + i * 1.9))) * cos(2 * pi * i / n), cy + (ry + (a if (i % 2 or not pu) else -a) * (1 if pu else cos(f * 1.3 + i * 2.3))) * sin(2 * pi * i / n)) for i in range(n)]

def cuarto(z, t, px):
    """Cocina de día, por capas; px: corrimiento de cámara, cada capa se mueve distinto."""
    c = z.c; c.save(); c.translate(-px * .25, 0); z.z(rec(-200, -200, 1300, 1500), hx("#F6B04A"), 0, tinta=0, grad=(hx("#FFD36B"), hx("#EE8434")), luzp=0)
    for i in range(6):
        for j in range(8): z.z(ov(40 + 200 * i + 100 * (j % 2), 60 + 170 * j, 34), hx("#FFDC8A"), 4 if EST == "papel" else 0, tinta=0, luzp=0)
    # ventana
    z.z(rec(20, 250, 480, 900, 16), MAR, 20, luzp=.3); c.save(); v = rec(56, 286, 444, 864, 8); c.clipPath(v, True); z.z(v, hx("#6CC8F2"), 0, tinta=0, grad=(hx("#3FA9E8"), hx("#D9F6FF")), luzp=0); z.z(ov(340, 430, 74), hx("#FFE27A"), 8, tinta=0, luzp=0); z.z(cur([(80, 560), (130, 510), (190, 500), (240, 530), (300, 545), (290, 580), (90, 585)], True), (255, 255, 255), 8, tinta=.4, luzp=.4); z.z(cur([(0, 760), (120, 700), (260, 740), (400, 680), (500, 720), (500, 900), (0, 900)], True), hx("#4FBF77"), 9, tinta=.5, luzp=.3); z.z(cur([(0, 830), (150, 790), (320, 830), (500, 780), (500, 950), (0, 950)], True), hx("#2C9B69"), 9, tinta=.5, luzp=.3); c.restore(); z.z(op(rec(236, 270, 264, 880), rec(40, 562, 460, 590), UNI), MAR, 12, tinta=.7, luzp=0); z.z(rec(-10, 880, 510, 930, 10), MAR, 18, luzp=.4)
    # cortina
    for q in (-40, 60): z.z(cur([(q - 60, 200), (q + 90, 200), (q + 70, 420), (q + 100, 640), (q + 50, 830), (q - 60, 850)], True), hx("#E85D75"), 14, luzp=.6)
    c.restore(); c.save(); c.translate(-px * .5, 0); z.z(rec(-200, 1120, 1300, 1400), hx("#F7E3BE"), 16, tinta=.6, luzp=0); c.restore()

def mesa(z, t, px, y0, c1="#C4713A", c2="#8E4424", rayos=False):
    c = z.c; z.z(rec(-900, y0, 1900, 2100), hx(c1), 26, grad=(hx(c1), hx(c2)), luzp=0)
    for i in range(-6, 15): x = 540 + (i - 4) * 105 - px * .7; q = 540 + (x - 540) * 2.9; z.z(pol([(x - 2, y0 + 14), (x + 2, y0 + 14), (q + 6, 2100), (q - 6, 2100)]), hx("#6E2F1B"), 0, tinta=0, luzp=0)
    for i in range(9): x = 100 + 130 * i; y = y0 + 60 + (i * 97) % 520; k = 1 + (y - y0) / 500; z.z(cur([(x - 40 * k, y), (x, y - 4 * k), (x + 50 * k, y), (x, y + 4 * k)], True), hx("#A85529"), 0, tinta=0, luzp=0)

def cuadro(t):
    p = pose(t); z = Lz(t); c = z.c; b = p["toma"] == 2; e = t - PAF; d = t - LENTA; c.clear(C(NOCHE)); bo = EST == "cromo"
    if not b:
        sac = 26 * exp(e, 8); zo = 1 + .06 * ss(0, 2.4, t) - .10 * pop(e - .26, 12) * (e > .26); px = 60 * ss(0, 2.6, t) - 30; c.save(); c.translate(540 + sac * sin(t * 71), 960 + sac * cos(t * 59)); c.scale(zo, zo); c.translate(-540, -960)
        cuarto(z, t, px); mesa(z, t, px, 1190); taza(z, 60 - px * .8, 1290, 150); medialuna(z, 960 - px * .8, 1290, 125)
        k = 1 - min(1, p["mano_y"] / 4.6); sh = .55 + .75 * k; c.drawPath(ov(540 - px, 1420, 420 * sh, 60 * sh), pt(skia.Color(40, 8, 40, int(70 + 90 * k)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)))
        if not p["aplasta"] and e < 0: mosca(z, 540 - px, 1420, 176, p)
        if e > 0: rayo_golpe(z, t, e)
        if -.1 < e < .02 and bo:
            for i in range(14): x = 180 + 55 * i; c.drawPath(pol([(x, 0), (x + 14, 0), (x + 7, 900 + 60 * (i % 3))]), pt(C(MAR, 200)))
        mano(z, 520 - px, 1470 - p["mano_y"] * 158, 205, p["abre"] * 1.6, .05 * sin(t * 3) * (e < 0))
        if e > .28: mosca(z, 860, 1440, 150, p)
        for i in range(9):
            if e > 0: a = -pi * (i + .5) / 9; v = 620 * (1 - math.exp(-e * 3)); z.z(mt(pol([(q * cos(k_ * 1.7 + i + e * 9) , q * sin(k_ * 1.7 + i + e * 9)) for k_, q in enumerate((22, 26, 18, 24))]), skia.Matrix.Translate(540 + v * cos(a), 1440 + v * .95 * sin(a) + 900 * e * e)), hx("#F0A548"), 10, tinta=.7, luzp=0)
        c.restore(); cartel(z, "¡PAF!", 540, 430, 300, pop(e, 15), -.10)
        if bo and 0 <= e < .16:       # cuadro de impacto
            c.drawRect(skia.Rect(W, H), pt(0xFFFFFFFF, BlendMode=skia.BlendMode.kDifference)) if e < .08 else None
    else:
        k = ss(0, 3.3, d); luz = (("#FFF1B8", "#FFC04D", "#F47C48", "#D94A6B", "#8E3A8C", "#4F2F8F", "#2C2368", "#1A1846"))
        z.luz = (.35, -.93) if bo else (-.35, -.93); z.z(rec(0, 0, W, H), hx(luz[0]), 0, tinta=0, luzp=0, grad=(hx("#FFFBE0"), hx("#FFE08A"))) 
        for i in range(1, 8): f = d * .35 + i * 1.3; r = 90 + 108 * i * (1 + .02 * i); an = 26; P = skia.Path().addRect(skia.Rect(-400, -400, 1500, 2300)); h = cur(onda(540, 800, r * .92, r * 1.12, an, 10 + 3.2 * i, f), True) if not bo else mt(pol(onda(540, 800, r * .98, r * 1.2, 34, 14 + 6 * i, f, True)), skia.Matrix.RotateDeg((d * 5 if i % 2 else -d * 5), skia.Point(540, 800))); z.z(op(P, h, RES), hx(luz[i]), 24, tinta=0, luzp=0); bo and c.drawPath(h, pt(C(NEG), Style=skia.Paint.kStroke_Style, StrokeWidth=7))
        if bo:
            for i in range(40): a = i * .1571 + .03 * sin(i * 5 + z.b * 2); r0 = 620 + 120 * sin(i * 3.3 + z.b); c.drawPath(pol([(540 + r0 * cos(a), 800 + r0 * sin(a)), (540 + 1500 * cos(a - .012), 800 + 1500 * sin(a - .012)), (540 + 1500 * cos(a + .012), 800 + 1500 * sin(a + .012))]), pt(C(NEG, 190)))
        q = ss(1.7, 2.8, d); cx = -270 * q; esc = 1 - .20 * q; c.save(); c.translate(cx, 0); mesa(z, t, 0, 1270, "#6B3F93", "#33205E"); c.restore()
        k3 = 1 - p["mano_y"] / 4.7; X = 500 + cx * .9; c.drawPath(ov(X, 1445, 200 + 330 * k3, 34 + 44 * k3), pt(skia.Color(14, 4, 40, int(60 + 130 * k3)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24)))
        mosca(z, 540 + cx + p["x"] * 200, 1440 - p["y"] * 120, 212 * esc, p, -p["inc"])
        mano(z, X, 1490 - p["mano_y"] * 215 , 250 - 10 * k3, p["abre"] * 1.6, .03 * sin(t * 2)); t > 4.46 and cartel(z, "P" + "A" * min(8, int(max(0, t - 4.46) * 4.3) + 1) + ("F" if t > 6.45 else ""), 540, 370, 250, pop(t - 4.46, 13), .03 * sin(t * 4))
    if not bo:     # marco de la caja de papel y luz general
        z.luz = (-.55, -.83)
        for i, (m, col) in enumerate(((30, "#24406B"), (10, "#101B2B"))): z.z(op(skia.Path().addRect(skia.Rect(-60, -60, W + 60, H + 60)), rec(m, m, W - m, H - m, 90), RES), hx(col), 30, luzp=0)
        g = pt(0xFFFFFFFF, BlendMode=skia.BlendMode.kSoftLight); g.setShader(skia.GradientShader.MakeRadial(skia.Point(300, 260) if not b else skia.Point(540, 800), 1700, [skia.Color(255, 240, 200, 150), skia.Color(128, 128, 128, 0), skia.Color(20, 0, 70, 170)], [0, .5, 1])); c.drawRect(skia.Rect(W, H), g)
    a = z.su.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
    if not bo: n = (z.ids.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0] + 20) // 40; a = (a.astype("u2") * np.choose(n, GRS)[..., None] // 250).clip(0, 255).astype("u1")
    if bo: a = imprenta(a, 3 + 16 * exp(e, 9) * (not b), z.b)
    su = skia.Surface(W, H); c = su.getCanvas(); c.drawImage(skia.Image.fromarray(np.dstack([a, np.full((H, W), 255, "u1")]).copy(), skia.kRGBA_8888_ColorType), 0, 0); subt(c, t); return su.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]

def rayo_golpe(z, t, e):
    k = pop(e, 14)
    for r, col in ((640, "#E8433F"), (500, "#FF9A2E"), (350, "#FFE36B")): z.z(pol(onda(540, 1330, r * k, r * .92 * k, 26, 60 * k, 0, True)), hx(col), 18, luzp=0)
_g = np.asarray(TEX.toarray())[..., 0]; GRS = [np.tile(np.roll(q, 91 * i, 1), (4, 3))[:H, :W].astype('u2') for i, q in enumerate((_g, _g.T, _g[::-1], _g[:, ::-1], _g.T[::-1], _g[::-1, ::-1]))]
GR = np.asarray(TEX.toarray())[..., 0]; GR = np.tile(GR, (4, 3))[:H, :W].astype("u2")
def imprenta(a, s, b):                   # tintas corridas y papel de revista
    s = int(s); o = a.copy(); o[:, s:, 0] = a[:, :-s, 0]; o[:, :-s, 2] = a[:, s:, 2]; m = o.mean(-1, keepdims=True); o = np.clip(m + (o - m) * 1.22 + 6, 0, 255).astype('u1'); return (o.astype("u2") * GR[..., None] // 240).clip(0, 255).astype("u1")
if __name__ == "__main__": correr(cuadro, FPS)
