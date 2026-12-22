"""Los planos de "¿Por qué truena?". cuadro(t) devuelve la imagen final. python escenas.py <carpeta> t1 t2 ...  (prueba)"""
import sys, os, json, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import moderngl, gl, ritmo as R
from gl import W, H, AMBAR, TURQ, MARFIL, NOCHE, lineas
from ritmo import ss, golpe, destello
AQ = os.path.dirname(os.path.abspath(__file__)); B_ = os.path.join(AQ, "..", "build"); CAP = os.path.join(AQ, "..", "neo_cap")
ASP = W / H; TINTE = (.62, .92, 1.15)
mundo, mundo2 = gl.lienzo(depth=True), gl.lienzo(); nb = gl.lienzo(360, 640); nb2 = gl.lienzo(360, 640); q1, q2 = gl.lienzo(270, 480), gl.lienzo(270, 480); o1, o2 = gl.lienzo(90, 160), gl.lienzo(90, 160)
sdr = ctx_fb = gl.ctx.framebuffer([gl.ctx.texture((W, H), 4)]); sal = gl.ctx.framebuffer([gl.ctx.texture((W, H), 4)])
FT = lambda s: ImageFont.truetype(os.path.join(B_, "m.ttf"), s)
VOZ = [dict(l, ini=l["ini"] / R.VEL, fin=l["fin"] / R.VEL, palabras=[(w, a / R.VEL, b / R.VEL) for w, a, b in l["palabras"]]) for l in json.load(open(os.path.join(B_, "tiempos.json")))]


def dice(linea, palabra):
    return next(a for w, a, b in VOZ[linea]["palabras"] if w.lower().startswith(palabra))


# ---------------------------------------------------------------- texto
_txt = {}


def texto(s, px, color="#F3F0E8", sombra=.75):
    k = (s, px, color)
    if k not in _txt:
        f = FT(px); x0, y0, x1, y1 = f.getbbox(s); p = px // 2; a, d = f.getmetrics(); im = Image.new("RGBA", (x1 + 2 * p, a + d + 2 * p))
        sh = Image.new("L", im.size); ImageDraw.Draw(sh).text((p, p + px // 18), s, 255, f, stroke_width=px // 14); sh = sh.filter(ImageFilter.GaussianBlur(px / 11))
        im = Image.composite(Image.new("RGBA", im.size, (5, 10, 20, int(255 * sombra))), im, sh); base = Image.new("RGBA", im.size); base.paste((5, 10, 20), (0, 0), sh.point(lambda v: int(v * sombra)))
        ImageDraw.Draw(base).text((p, p), s, color, f, stroke_width=max(1, px // 26), stroke_fill=(5, 10, 20, 255)); _txt[k] = gl.textura(base)
    return _txt[k]


def rotulo(s, x, y, px, color="#F3F0E8", al=1., esc=1.):
    if al > .004: t = texto(s, px, color); gl.sprite(sal, t, x, y, t.width * esc, t.height * esc, al)


def grupos():
    """Subtítulos: 1 a 2 renglones cortos, con la palabra dicha en ámbar."""
    out = []
    for l in VOZ:
        g = []
        for w in l["palabras"]:
            if g and (len(" ".join(x[0] for x in g + [w])) > 25 or g[-1][0][-1] in ".,:;?!"): out.append(g); g = []
            g.append(w)
        out.append(g)
    j = []
    for g in out:                    # una palabra suelta se une a la anterior si entra
        if j and len(g) == 1 and len(" ".join(x[0] for x in j[-1] + g)) <= 27 and g[0][1] - j[-1][-1][2] < .3 and j[-1][-1][0][-1] not in ".?!": j[-1] += g
        else: j.append(list(g))
    return j


SUB = grupos(); _sub = {}


def subtitulo(t):
    for i, g in enumerate(SUB):
        fin = min(g[-1][2] + .35, SUB[i + 1][0][1] - .02 if i + 1 < len(SUB) else 99)
        if g[0][1] - .04 <= t < fin:
            act = max([k for k, w in enumerate(g) if w[1] - .04 <= t], default=0); k = (i, act)
            if k not in _sub:
                f = FT(78); ws = [w[0] for w in g]; n = len(ws); tot = len(" ".join(ws)); cor = n
                if f.getlength(" ".join(ws)) > 860: cor = min(range(1, n), key=lambda c: abs(f.getlength(" ".join(ws[:c])) - f.getlength(" ".join(ws[c:]))))
                filas = [list(range(0, cor))] + ([list(range(cor, n))] if cor < n else []); im = Image.new("RGBA", (1000, 260)); sh = Image.new("L", im.size); d1, d2 = ImageDraw.Draw(sh), ImageDraw.Draw(im); pos = []
                for r, fi in enumerate(filas):
                    x = 500 - f.getlength(" ".join(ws[a] for a in fi)) / 2; y = 82 - 46 * (len(filas) - 1) + r * 92
                    for a in fi: pos.append((a, x, y)); x += f.getlength(ws[a] + " ")
                for a, x, y in pos: d1.text((x, y + 5), ws[a], 255, f, stroke_width=9)
                im.paste((5, 10, 20), (0, 0), sh.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * .85)))
                for a, x, y in pos: d2.text((x, y), ws[a], "#F4A940" if a == act else "#F3F0E8", f, stroke_width=3, stroke_fill=(5, 10, 20, 255))
                _sub[k] = gl.textura(im)
            p = ss(g[0][1] - .04, g[0][1] + .10, t); s = .90 + .10 * p; gl.sprite(sal, _sub[k], 528, 1450, 1000 * s, 260 * s, p); return


# ---------------------------------------------------------------- loma con pasto
def _loma(seed, alto=1345, esc=1.):
    """Dos texturas (luz ambiente, luz de rayo) de la loma del primer plano."""
    r = np.random.default_rng(seed); X = np.arange(W + 1); c = lambda k: np.interp(X, np.linspace(0, W, k), r.normal(size=k))
    from scipy.ndimage import gaussian_filter1d as g1, gaussian_filter
    y = alto + esc * (g1(c(9), 90) * 26 + g1(c(60), 8) * 5) + 60 * ((X - 540) / 620) ** 2; out = []
    pasto = []
    for i in range(5200):
        x = r.uniform(-10, W + 10); pr = r.random() ** 1.5; b = np.interp(x, X, y) + 6 + pr * 640; l = esc * r.uniform(16, 46) * (1 + .7 * pr); pasto.append((b, x, l, r.normal() * .35, r.uniform(1.6, 3.4) * esc, r.random()))
    pasto.sort(); gr = gaussian_filter(r.normal(size=(H - 1200, W)), (2, 5)); gr = gr / gr.std()
    for modo in (0, 1):
        im = np.zeros((H, W, 4), "u1"); yy = np.arange(1200, H)[:, None]; pf = np.clip((yy - y[None, :W]) / 420, 0, 1); base = np.array([(10, 22, 36), (58, 96, 116)][modo]); k = (1 - pf * [.62, .93][modo]) * (1 + .16 * gr)
        im[1200:, :, :3] = np.clip(base * k[..., None], 0, 255); im[1200:, :, 3] = (np.clip(yy - y[None, :W], 0, 1) * 255); p = Image.fromarray(im).resize((W, H)); d = ImageDraw.Draw(p)
        for b, x, l, a, w, z in pasto:
            pf = max(0, min(1, (b - alto) / 420)); k = (1 - pf * [.55, .90][modo]) * (.7 + .6 * z); co = tuple(int(v * k) for v in [(16, 36, 50), (120, 186, 190)][modo]) + (255,); m = x + a * l * .45; e = x + a * l * 1.3
            d.polygon([(x - w, b), (m - w * .6, b - l * .6), (e, b - l), (m + w * .6, b - l * .6), (x + w, b)], fill=co)
        out.append(gl.textura(p))
    return out


loma_p = gl.Pase("""uniform sampler2D a,b; uniform float t,luz,viento,dx,esc,base; void main(){ vec2 px=vec2(uv.x*1080.,(1.-uv.y)*1920.); px=(px-vec2(540.,base))/esc+vec2(540.+dx,base); float h=max(1420.-px.y,0.);
 px.x-=(sin(px.x*.021+t*2.3)*.045+sin(px.x*.007-t*1.3)*.05+viento)*h; if(px.y>1919.) px.y=1919.; vec2 u=vec2(clamp(px.x/1080.,.001,.999),1.-px.y/1920.); u.y=1.-u.y; vec4 A=texture(a,u),B=texture(b,u); o=vec4(A.rgb+B.rgb*luz,A.a); }""")
LOMA = {}


def loma(t, luz, plano, dx=0., esc=1., viento=0.):
    if plano not in LOMA: LOMA[plano] = _loma(*{"A": (3, 1345, 1.), "B": (5, 1352, 1.7), "J": (8, 1348, 1.35)}[plano])
    a, b = LOMA[plano]; gl.ctx.enable(moderngl.BLEND); gl.ctx.blend_func = moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA
    loma_p(sdr, dict(a=a, b=b), t=t, luz=min(luz, 1.3) * .55, dx=dx, esc=esc, base=1345., viento=viento); gl.ctx.disable(moderngl.BLEND)


def neo(toma, t, cx, cy, w, h, dy=0):
    q = int(round(t * R.FPS)); p = f"{CAP}/{toma}_{q:04d}.png"
    if not os.path.exists(p):
        fs = sorted(x for x in os.listdir(CAP) if x.startswith(toma + "_") and x[-4:] == ".png")
        if not fs: return
        p = f"{CAP}/" + min(fs, key=lambda x: abs(int(x[2:6]) - q)); PEND.add(toma)
    try: x = gl.textura(Image.open(p))
    except OSError: return
    gl.sprite(sdr, x, cx, cy + dy, w, h); x.release()


PEND = set()


# ---------------------------------------------------------------- exterior
class Cam:
    def __init__(s, x=0., y=.32, z=0., f=.9, hz=.36): s.c = (x, y, z); s.f = f; s.hz = hz

    def p(s, P, z):
        P = np.asarray(P, float); d = z - s.c[2]; return np.stack([W * (.5 + s.f * (P[..., 0] - s.c[0]) / d / ASP), H * (1 - s.hz - s.f * (P[..., 1] - s.c[1]) / d)], -1)


def segs(P, w, halo, k, z=.5):
    P = np.asarray(P, "f4"); n = len(P) - 1; o = np.empty((n, 9), "f4"); o[:, :2] = P[:-1]; o[:, 2:4] = P[1:]; o[:, 4] = w; o[:, 5] = halo; o[:, 6] = k; o[:, 7:] = z
    return o


RAYOS = {s: gl.rayo(s, (0, 1), (0, 0), ramas=11) for s in (4, 11, 21, 23, 31)}


def _fino(P, n=3, rug=.10, r=np.random.default_rng(1)):
    """Más detalle fractal, para que el zoom no muestre segmentos rectos."""
    for _ in range(n):
        a, b = P[:-1], P[1:]; d = b - a; m = (a + b) / 2 + np.stack([-d[:, 1], d[:, 0]], 1) * r.normal(size=(len(d), 1)) * rug; Q = np.empty((2 * len(P) - 1, 2)); Q[0::2] = P; Q[1::2] = m; P = Q
    for _ in range(2): P = np.concatenate([P[:1], np.stack([.75 * P[:-1] + .25 * P[1:], .25 * P[:-1] + .75 * P[1:]], 1).reshape(-1, 2), P[-1:]])
    return P


RAYOS[12] = [(_fino(P), g, b, i) for P, g, b, i in RAYOS[11]]


def exterior(t, cam, luz, rayo=None, choque=0., fuerza=1., cob=.47):
    """rayo: (semilla, x, z, alto, intensidad, ancho px, avance 0-1, intensidad de ramas)"""
    rx = (rayo[1], rayo[2]) if rayo else (.6, 3.); K = dict(t=t, f=cam.f, hz=cam.hz, asp=ASP, luz=luz, cam=cam.c, rx=rx, tinte=TINTE, cob=cob, choque=choque, rr=(fuerza, 0))
    gl.nubes(nb, **K); nv = nb.color_attachments[0]; gl.gauss(nb2, dict(a=nv), d=(.45 / 360, 0)); gl.gauss(nb, dict(a=nb2.color_attachments[0]), d=(0, .45 / 640)); gl.cielo(mundo, dict(nub=nb.color_attachments[0]), **K)
    if rayo and rayo[4] > .01:
        s, x, z, al, k, w, av, rk = rayo; L = []
        for i, (P, g, b, ini) in enumerate(RAYOS[s]):
            Q = cam.p(np.stack([x + P[:, 0] * al, P[:, 1] * al], -1), z); n = int(len(Q) * max(0, min(1, (av - ini) / max(1e-3, 1 - ini))))
            if n > 1:
                v = np.where((Q[:, 0] > -500) & (Q[:, 0] < W + 500) & (Q[:, 1] > -500) & (Q[:, 1] < H + 500))[0]
                if len(v) < 2: continue
                Q, P, n = Q[v[0]:v[-1] + 1], P[v[0]:v[-1] + 1], min(n - v[0], v[-1] + 1 - v[0])
                if n < 2: continue
                sg = segs(Q[:n], w * g, 60 + w * 14, k * (b if i == 0 else b * rk)); arr = (Q[:n - 1, 1] / H); sg[:, 6] *= np.clip((P[:n - 1, 1] * al - 2.25) / -.6, .12, 1); L.append(sg)
        if L: lineas(mundo, np.concatenate(L), (.25, .62, 1.0))
    gl.agua(mundo2, dict(m=mundo.color_attachments[0]), **K); return mundo2


def revelar(fb, ex=1., gan=1., fundido=(0, 0, 0), umbral=.55):
    a = fb.color_attachments[0]; gl.brillo(q1, dict(a=a), u=umbral)
    for d, e, fb1, fb2 in ((270, 480, q1, q2), (90, 160, o1, o2)):
        if fb1 is o1: gl.copia(o1, dict(a=q1.color_attachments[0]))
        gl.gauss(fb2, dict(a=fb1.color_attachments[0]), d=(1 / d, 0)); gl.gauss(fb1, dict(a=fb2.color_attachments[0]), d=(0, 1 / e))
    gl.revelar(sdr, dict(a=a, b1=q1.color_attachments[0], b2=o1.color_attachments[0]), ex=ex, gan=gan, fundido=fundido)


def cerrar(t, luz=0., lluvia=0., anillos=(), muro=(0, 0, 1), sac=0.):
    an = [(0, 0, 0, 0)] * 6; an[:len(anillos)] = anillos; n = t * 60
    gl.final(sal, dict(a=sdr.color_attachments[0]), an=an, na=len(anillos), mu=muro, t=t, lluvia=lluvia, luz=luz, sac=(sac * math.sin(n * 1.7), sac * math.cos(n * 2.3)))


# ---------------------------------------------------------------- planos
def plano_AC(t):
    l = destello(t); zt = 2.5; bx = .32
    if t < R.C: k = ss(0, R.B, t); f, cx, cy, hz = .92 + .10 * k, -.05 + .06 * k, .32, .36; z = 1.
    else:
        k = (t - R.C) / (R.D - R.C); e = ss(0, 1, k) * .35 + .65 * k ** 2.2; z = 26 ** e; f = 1.02 * z; cy = .32; yo = .95; P = RAYOS[11][0][0]; j = np.argmin(abs(P[:, 1] * 2.5 - yo)); xo = bx + P[j, 0] * 2.5
        m = ss(0, .55, k); u0 = .5 + 1.02 * (xo - .01) / zt / ASP; ux = u0 + (.5 - u0) * m; cx = xo - (ux - .5) * ASP * zt / f; v0 = .36 + 1.02 * (yo - cy) / zt; hz = v0 + (.52 - v0) * m - f * (yo - cy) / zt
    cam = Cam(cx, cy, 0, f, hz); av = min(1, max(0, (t - .02) / .085)); fl = golpe(t, .08, .3)
    fb = exterior(t, cam, l * (1.25 if t < R.C else 1.4), (11 if t < R.C else 12, bx, zt, 2.5, l * 1.5 + fl, (4.2 + 3 * fl) * (z ** .82), av if t < R.C else 1, .55 + .8 * fl))
    k = ss(R.D - .28, R.D, t); revelar(fb, .92, .8, tuple(v * 3.2 * k for v in (.55, .95, 1.1)))
    if z < 8:
        T = np.array([W * .5, H * .42]); s = z ** 1.25; p = lambda x, y: T + (np.array([x, y]) - T) * s
        x, y = p(300 - 18 * ss(0, R.B, t), 1172); neo("A", t, x, y, 330 * 1.1 * s, 420 * 1.1 * s)
        if s < 6: loma(t, l, "A", esc=s, dx=(0 if s == 1 else 0)) if s == 1 else _loma_zoom(t, l, s, T)
    cerrar(t, l, .8 * max(0, 1 - (z - 1) / 5), sac=5 * fl)


def _loma_zoom(t, l, s, T):
    y = T[1] + (1345 - T[1]) * s
    if y < H + 200:
        loma_p_base = y; a, b = LOMA["A"]; gl.ctx.enable(moderngl.BLEND); gl.ctx.blend_func = moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA
        loma_z(sdr, dict(a=a, b=b), luz=min(l, 1.3) * .55, zz=s, T=tuple(T)); gl.ctx.disable(moderngl.BLEND)


loma_z = gl.Pase("uniform sampler2D a,b; uniform float luz,zz; uniform vec2 T; void main(){vec2 px=vec2(uv.x*1080.,(1.-uv.y)*1920.); px=(px-T)/zz+T; vec2 u=vec2(px.x/1080.,min(px.y,1919.)/1920.); if(u.y<0.) discard; vec4 A=texture(a,u),B=texture(b,u); o=vec4(A.rgb+B.rgb*luz,A.a);}")


def plano_B(t):
    l = destello(t); k = (t - R.B) / (R.C - R.B); fb = exterior(t, Cam(1.5 + .10 * k, .32, 0, 1.5 + .06 * k, .30), l * 1.5, (21, 2.35, 3.2, 2.5, max(0, golpe(t, R.B + 1.75, .16)) * 1.3, 5, 1, .8))
    revelar(fb, 1.05, .8); s = 1.20 + .05 * k; neo("B", t, 530, 840, 810 * s, 900 * s); loma(t, l, "B"); cerrar(t, l, .8)


# moléculas del aire: pares de átomos (N2 y O2)
_r = np.random.default_rng(6); NM = 22000; _rad = np.sqrt(_r.uniform(.0018, 1, NM)) * 6.2; _ang = _r.uniform(0, 2 * np.pi, NM); _y = _r.uniform(-7.5, 7.5, NM); _dir = _r.normal(size=(NM, 3)); _dir /= np.linalg.norm(_dir, axis=1)[:, None]
_fas = _r.uniform(0, 6.28, (NM, 3)); _ox = _r.random(NM) < .21; RC = 1.05
_yy = np.linspace(-9, 9, 1300); _cap = lambda n, a: np.interp(_yy, np.linspace(-9, 9, n), _r.normal(size=n)) * a
_hx = _cap(26, .10) + _cap(80, .045) + _cap(230, .020) + _cap(640, .008); _hz = _cap(26, .10) + _cap(80, .045)
T_PULSO = None


gas = gl.Pase(gl.RUIDO + """uniform float t,R,k,kf,foco; void main(){ vec2 p=vec2((uv.x-.5)*1080./960.,(uv.y-.5)*2.)/foco; float x=abs(p.x)*foco; vec3 q=vec3(p.x*1.6,p.y*1.6,t*.7);
 float on=fbm(q*3.+2.*n3(q*2.+t)); float r=R*(1.+.16*(n2(vec2(p.y*3.,t*.4))-.5)+.05*(n2(vec2(p.y*14.,2.))-.5)); float u=x/max(r,1e-3); float g=smoothstep(1.02,.35,u)*smoothstep(.34,.72,on+.22*(1.-u));
 vec3 c=mix(vec3(1.,.20,.03),vec3(1.5,.95,.45),smoothstep(.45,.8,on)*(1.-u*.6))*g*k; float f=(x-r)/.022; float h=(x-r)/.09; c+=vec3(.10,.95,.9)*(exp(-f*f)*.9+exp(-h*h)*.28)*kf; o=vec4(c,1);}""")


def interior(t):
    """Aire alrededor del canal: calma, calentamiento, estallido."""
    pulso = dice(3, "instante"); cal = ss(pulso, pulso + 1.7, t); d = t - R.ESTALLA; ex = max(0., d); boom = d >= 0
    pre = ss(R.F, R.ESTALLA, t); a = .25 + .10 * (t - R.D); alto = .5 * math.sin(t * .35)
    if t < R.F: D = 6.6 - 3.0 * ss(R.D - .4, R.D + 2.6, t) - .45 * cal
    else: D = 3.7 - .75 * pre + (5.6 * (1 - math.exp(-ex * 2.4)) if boom else 0)
    C = np.array([D * math.sin(a), alto, D * math.cos(a)]); bk = C / D; rt = np.cross((0, 1, 0), bk); rt /= np.linalg.norm(rt); M = np.array([rt, np.cross(bk, rt), bk]); foc = 1.55; F = (foc / ASP, foc)
    r = _rad.copy(); hot = cal * np.clip((RC + .25 - r) / .3, 0, 1); Rf = 0.
    if boom:
        Rf = .35 + 3.3 * (1 - math.exp(-ex * 1.7)); dn = r < Rf; r = np.where(dn, Rf - (Rf - r) * (.10 + .30 * (_fas[:, 0] / 6.28) ** 2), r); r = np.where((hot > .4) & (_fas[:, 1] > 2.4), _rad + (Rf * .8 - _rad) * (_fas[:, 1] / 6.28) * .9, r)
    ag = (.018 + .02 * cal)[None] if False else .02 + hot * (.05 + .07 * pre); w = 1.6 + hot * 26
    p = np.stack([r * np.sin(_ang), _y, r * np.cos(_ang)], 1) + np.sin(_fas + t * np.stack([w, w * 1.13, w * .91], 1)) * ag[:, None]
    an = t * (.6 + 9 * hot); ds = _dir * np.cos(an)[:, None] + np.cross(_dir, (0.3, .9, .3)) * np.sin(an)[:, None]; ra = np.where(_ox, .066, .058); sep = .058 + hot * .02
    pos = np.concatenate([p + ds * sep[:, None], p - ds * sep[:, None]]); rr = np.concatenate([ra, ra])
    frio = np.where(_ox[:, None], np.array([.20, .52, .60]), np.array([.46, .60, .74])); amb = np.array([1.0, .42, .07]) * (1.2 + .5 * np.sin(_fas[:, 2:] + t * 30)); col = frio * (1 - hot[:, None]) + amb * hot[:, None]; em = hot * (1.1 + .9 * pre)
    if boom:
        fr = np.exp(-((r - Rf) / .35) ** 2) * (_rad < Rf + .4); fr *= math.exp(-ex * .35); col = col * (1 - fr[:, None]) + np.array([.10, .95, .90]) * fr[:, None]; em = np.maximum(em * math.exp(-ex * .8), fr * .9)
    cl = np.concatenate([np.hstack([col, em[:, None]])] * 2); pr = np.hstack([pos, rr[:, None]]); prof = np.concatenate([r * np.cos(_ang - a)] * 2); o = (np.linalg.norm(pos - C, axis=1) > 1.0) & (prof < (2.4 if t < R.E else .35)) & ((prof > -.75) | (t < R.E)) & (np.concatenate([_fas[:, 0], _fas[:, 0]]) < (1.6 if t < R.E else 7)); pr, cl = pr[o], cl[o]
    pul = golpe(t, pulso, .5, False); eje = .35 + .9 * cal + 2.2 * pul + (6 * math.exp(-ex * 2.6) if boom else 0) + .5 * pre * (not boom); nie = tuple(np.array([.006, .016, .032]) * (1 + .8 * cal) + np.array([.020, .010, .002]) * cal)
    mundo.use(); mundo.clear(*nie, 1., depth=1.); gl.esferas(mundo, pr, cl, M, C, F, (1.0, .92, .82) if cal > .5 else (.75, .95, 1.1), eje, nie)
    # canal luminoso
    wig = .012 * np.sin(_yy * 9 + t * 40); X = np.stack([_hx + wig, _yy, _hz], 1); e = (X - C) @ M.T; z = np.maximum(-e[:, 2], .3); S = np.stack([W * (.5 + .5 * F[0] * e[:, 0] / z), H * (.5 - .5 * F[1] * e[:, 1] / z)], 1)
    gr = (.007 + .006 * cal + .012 * pul + .010 * pre * (.85 + .15 * math.sin(t * 60))) * (1 + (1.2 * (1 - math.exp(-ex * 5)) if boom else 0)); q = segs(S, 0, 0, 1); q[:, 4] = np.maximum(gr * foc * H * .5 / ((z[1:] + z[:-1]) / 2), 1.6); q[:, 5] = 60 + q[:, 4] * 24 + (260 * math.exp(-ex * 1.5) if boom else 0)
    q[:, 6] = (.55 + .35 * cal + .8 * pul) * (math.exp(-ex * 3.6) if boom else 1); zn = (z - .1) / 29.9 * 2 - 1; q[:, 7], q[:, 8] = zn[:-1], zn[1:]
    mundo.depth_mask = False; gl.ctx.enable(moderngl.DEPTH_TEST); mez = cal; lineas(mundo, q, tuple(np.array([.25, .65, 1.0]) * (1 - mez) + np.array([1.0, .50, .16]) * mez), 1.); gl.ctx.disable(moderngl.DEPTH_TEST); mundo.depth_mask = True
    if boom:                          # gas caliente que llena la cavidad y frente de choque luminoso
        gl.ctx.enable(moderngl.BLEND); gl.ctx.blend_func = moderngl.ONE, moderngl.ONE
        gas(mundo, t=t, R=Rf * foc / max(.6, D), k=2.6 * math.exp(-ex * 1.5), kf=1.5 * math.exp(-ex * .9), foco=foc / max(.6, D)); gl.ctx.disable(moderngl.BLEND)
    k = 1 - ss(R.D, R.D + .45, t); fb = golpe(t, R.ESTALLA, .075, False); revelar(mundo, 1.25, 1., tuple(v * 3 * k for v in (.55, .95, 1.1)) if k > 0 else tuple(v * 3.2 * fb for v in (1., .8, .5)), .7)
    px = Rf * foc * H * .5 / max(.6, D); cerrar(t, muro=(px, 46 * math.exp(-ex * 1.0), 60 + 50 * ex) if boom else (0, 0, 1), sac=(2.5 * pre ** 3 if not boom else 22 * math.exp(-ex * 3)))
    if R.D < t < R.E:
        g = 20 + (28000 - 20) * cal ** 1.6; g = int(round(g, -2)) if g > 1000 else int(g); al = ss(pulso - .25, pulso, t); tx = f"{g:,}".replace(",", ".") + " °C"
        rotulo(tx, 540, 390, 132, "#F4A940" if cal > .35 else "#F3F0E8", al, 1 + .05 * pul)


def plano_E(t):
    t5 = dice(3, "¡cinco"); S = [(0., 0., 0., 0.)] * 5; rad = 98
    for i in range(5):
        k = t - (R.E + .04 + (.0 if i == 0 else (t5 - R.E) + .05 + .20 * i))
        if k > 0: S[i] = (335., 1135. - i * 190, rad * (1 - math.exp(-k * 13) * math.cos(k * 17)), 0.)
    gl.sol(mundo, t=t, s=S, fondo=(.0075, .0165, .036)); P = RAYOS[4][0][0]; d = t - R.E; av = min(1, d / .10); Q = np.stack([800 + P[:, 0] * 760, 1248 - P[:, 1] * 990], 1)[::-1]; Q = Q[:max(2, int(len(Q) * av))]
    fl = .9 + .1 * math.sin(t * 47) * math.sin(t * 31); lineas(mundo, np.concatenate([segs(Q, 9 + 2 * math.sin(t * 50), 260, fl)] + [segs(np.stack([800 + b[:, 0] * 760, 1248 - b[:, 1] * 990], 1), 3, 60, .45 * fl) for b, _g, _b, i0 in RAYOS[4][1:7] if av > .95]), (.35, .75, 1.1))
    revelar(mundo, 1.05, .7, tuple(v * 1.1 * golpe(t, R.E, .05, False) for v in (.7, .9, 1.)), .8); cerrar(t); n = sum(s[2] > 10 for s in S); a = ss(R.E, R.E + .15, t)
    rotulo("SOL", 335, 1272, 50, al=a); rotulo("5.500 °C", 335, 1332, 50, "#F4A940", al=a); rotulo("RAYO", 790, 1272, 50, al=a); rotulo("28.000 °C", 790, 1332, 50, "#F4A940", al=a)
    rotulo(f"×{n}", 548, 740, 130, "#F4A940", al=1. if n > 1 else 0, esc=1 + .25 * math.exp(-max(0, t - t5 - .05 - .2 * (n - 1)) * 9))


def plano_G(t):
    d = t - R.G; l = destello(t); k = d / (R.H_ - R.G); z = 3.6; Rc = .05 + 3.5 * k ** 1.5; cam = Cam(-.12 + .24 * k, .62 - .1 * k, 0, 1.0, .46)
    fb = exterior(t, cam, l, (23, .0, z, 2.6, l * 1.5, 5.5, 1, .8), choque=Rc, fuerza=1.5 * math.exp(-k * .9) + .35); revelar(fb, 1.15, .85)
    px = cam.f * Rc / z * H; cerrar(t, l, .7, sac=9 * math.exp(-d * 5) + 14 * ss(.86, 1, k)); P = cam.p([0, 0], z)


def plano_H(t):
    l = destello(t); d = t - R.CHOQUE; fb = exterior(t, Cam(-1.6, .32, 0, 1.35, .30), l * .9, (31, -1.0, 4., 2.5, l * .75, 4, 1, .6)); revelar(fb, 1.1, .8)
    k = (t - R.H_) / (R.I - R.H_); s = 1.12 + .05 * k; neo("H", t, 525, 905, 760 * s, 900 * s); v = (1.5 * math.exp(-d * 2.6) * math.cos(d * 10) if d > 0 else 0); loma(t, l, "J", viento=v)
    an = [(-500., 900., 500 + 2600 * (d + .15), 70 * math.exp(-max(d, 0) * 2))] if d > -.15 else []; cerrar(t, l, .7, an, sac=24 * math.exp(-d * 6) if d > 0 else 0)


NI = np.array([285., 1118.])                       # cabeza de NEO en el plano I
_p5 = [np.array(p, float) for p in ((594, 1000), (650, 790), (610, 560), (735, 330), (852, 25))]
V_I = np.linalg.norm(_p5[0] - NI) / (R.LLEGA_I[0] - R.RAYO_I); _u = (_p5[4] - NI); _p5[4] = NI + _u / np.linalg.norm(_u) * V_I * (R.LLEGA_I[1] - R.RAYO_I)
LLEGAN = [R.RAYO_I + float(np.linalg.norm(p - NI)) / V_I for p in _p5]
_ri = np.concatenate([(lambda P: P[:-1] if i < 3 else P)(gl.rayo(50 + i, _p5[i], _p5[i + 1], .13, 0, 5)[0][0]) for i in range(4)]); _cola = gl.rayo(77, _p5[0], (560, 1262), .12, 0, 4)[0][0]; _rm = [gl.rayo(90 + i, _p5[1 + i % 3], _p5[1 + i % 3] + np.array([(-1) ** i * (150 + 30 * i), 190]), .16, 0, 5)[0][0] for i in range(4)]
COL_I = [np.array(TURQ) * (1 - k) + np.array(AMBAR) * k for k in np.linspace(0, 1, 5)]


def plano_I(t):
    d = t - R.RAYO_I; l = destello(t); fb = exterior(t, Cam(3.0, .32, 0, .8, .345), l, (4, 3.5, 3., 2.5, 0, 1, 1, 0), cob=.50)
    if d > 0:
        k = min(1.6, .22 + 1.5 * golpe(t, R.RAYO_I, .45)); L = [segs(P[:max(2, int(len(P) * min(1, d / .06)))], 4.5 if i < 2 else 1.6, 70, k * (1 if i < 2 else .45)) for i, P in enumerate([_ri, _cola] + _rm)]; lineas(fb, np.concatenate(L), (.25, .62, 1.))
        for i, p in enumerate(_p5):
            r = V_I * d; D = np.linalg.norm(p - NI); u = (NI - p) / D; a0 = math.atan2(u[1], u[0]); v = 1 - ss(0, 40, r - D); ab = .62 * (1 - .55 * min(1, r / 1200))
            if v > 0 and r > 4:
                for e, br in ((0, 1.), (-26, .42), (-52, .18)):
                    if r + e < 4: continue
                    A = np.linspace(-ab, ab, 50); P = p + (r + e) * np.stack([np.cos(a0 + A), np.sin(a0 + A)], 1); s = segs(P, 3.2 if e == 0 else 1.6, 46, 1); s[:, 6] = br * v * np.cos(np.linspace(-1.5, 1.5, 49)) ** .8 * .85; lineas(fb, s, COL_I[i] * 1.5, 1.3, modo=moderngl.FUNC_ADD if False else moderngl.MAX)
            n = np.array([[p[0] - .5, p[1]], [p[0] + .5, p[1]]]); lineas(fb, segs(n, 7, 150, .9 * ss(0, .3, d)), COL_I[i] * 1.6)
    revelar(fb, 1.1, .9); b = R.LLEGA_I[1] + .1; neo("I", t, NI[0], 1186, 300 * 1.18, 380 * 1.18, 31 * ss(b, b + .3, t) * (1 - ss(b + 1.6, b + 2., t)) * (1 - abs(math.sin(math.pi * max(0, t - b) / .42)))); loma(t, l, "A")
    an = [(NI[0], NI[1], 700 * (t - x), 26 * math.exp(-(t - x) * 6)) for x in LLEGAN if 0 < t - x < .8]; cerrar(t, l, .55, an, sac=sum(9 * math.exp(-(t - x) * 9) for x in LLEGAN if t > x))
    a0, a1 = dice(7, "cercana"), dice(7, "lejana"); rotulo("0,75 km", _p5[0][0] + 175, _p5[0][1] + 8, 52, "#42D6D0", ss(a0 - .1, a0 + .15, t)); rotulo("2,6 km", _p5[4][0] - 215, _p5[4][1] + 150 if False else 215, 52, "#F4A940", ss(a1 - .1, a1 + .15, t))


def plano_J(t):
    l = destello(t); d = t - R.RAYO_J; k = (t - R.J) / (R.FIN - R.J); cam = Cam(-.05 + .05 * k, .32, 0, 1.0 + .06 * k, .36); g = golpe(t, R.RAYO_J, .22); x = t - R.TRUENO_J
    fb = exterior(t, cam, l * 1.2, (31, -.72, 3.4, 2.5, g * 1.7, 5, 1, .9), choque=0); revelar(fb, 1.1, .85)
    s = 1.10; hop = abs(math.sin(math.pi * x / .42)) * math.exp(-x * .9) if x > 0 else 0; neo("J", t, 660, 912, 720 * s, 860 * s, 71 * ss(42.45, 48.02, t) * (1 - hop))   # saltitos, sin quedar flotando
    loma(t, l, "J", viento=.9 * math.exp(-x * 3) * math.cos(x * 9) if x > 0 else 0)
    an = [(-100., 1200., 300 + 2400 * x, 55 * math.exp(-x * 2.5))] if 0 < x < 1 else []; cerrar(t, l, .55, an, sac=20 * math.exp(-x * 3.5) if x > 0 else 0)
    if d >= 1 and x < .12: n = min(6, int(d)); e = d - n; rotulo(str(n), 245, 430, 250, "#F4A940", 1, 1 + .22 * math.exp(-e * 9)); rotulo("s", 385, 500, 90, "#F3F0E8")
    if x >= .12: rotulo("6 s ÷ 3 = 2 km", 520, 350, 104, "#F4A940", ss(.12, .24, x), 1 + .12 * math.exp(-(x - .12) * 9))
    if x > 1.0: gl.sprite(sal, logo(), 528, 1450, 620, 620 * LG[1] / LG[0], ss(1.0, 1.25, x))


LG = [1, 1]; _lg = []


def logo():
    if not _lg: im = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../..", "logo/png/logo_horizontal.png")).convert("RGBA"); im = im.crop(im.getbbox()); LG[:] = im.size; _lg.append(gl.textura(im))
    return _lg[0]


def cuadro(t):
    logo()
    (plano_AC if t < R.B or R.C <= t < R.D else plano_B if t < R.C else plano_E if R.E <= t < R.F else interior if t < R.G else plano_G if t < R.H_ else plano_H if t < R.I else plano_I if t < R.J else plano_J)(t)
    subtitulo(t); return np.frombuffer(sal.read(components=3), "u1").reshape(H, W, 3)[::-1]


if __name__ == "__main__":
    import time
    for x in sys.argv[2:]: a = time.time(); Image.fromarray(cuadro(float(x))).save(f"{sys.argv[1]}/{float(x):05.2f}.jpg", quality=90); print(x, round(time.time() - a, 2), flush=True)
