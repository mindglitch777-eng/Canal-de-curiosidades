"""Corto completo "¿Por qué truena?" en dibujo animado. El gancho sale de dibujo.py; acá están los demás planos.
python corto.py voz <narracion.wav> | prueba <carpeta> t... | tramo <mp4> desde hasta"""
import sys, os, math, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FPS, FIN = 30, 47.4
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")
# tiempos de la historia
A, CAL, SOLT, INF, PUM, CIU, OREJA, DUDA, LARGO, CONT, LUZ, LLEGA, NO, GRITA = 7.4, 9.2, 12.6, 15.2, 18.98, 20.4, 23.35, 25.6, 27.0, 33.0, 35.6, 38.6, 41.85, 45.45
# (texto, desde y hasta en la grabación, momento en el corto)
VOZ = [("Fue el aire.", 0, 1.02, 7.75), ("El rayo lo calienta a 28.000 grados.", 1.585, 4.61, 9.40), ("Cinco veces la superficie del Sol.", 5.01, 7.27, 12.72), ("Y el aire, de golpe, se infla...", 7.83, 10.22, 15.45), ("¡y explota!", 10.67, 11.44, 18.45),
       ("Ese empujón cruza la ciudad", 12.15, 14.05, 20.62), ("hasta tu oreja.", 14.375, 15.14, 22.78), ("Eso es el trueno.", 15.93, 16.96, 24.25), ("¿Y por qué retumba?", 17.80, 18.80, 25.78), ("Porque el rayo mide kilómetros, y el ruido de cada parte te llega en distinto momento.", 19.31, 24.85, 27.15),
       ("¿Querés saber a cuánto cayó?", 25.80, 26.96, 33.15), ("Contá desde la luz.", 27.71, 28.82, 34.62), ("Uno...", 29.73, 30.17, 36.52), ("dos...", 31.02, 31.56, 37.50), ("¡tres!", 32.42, 32.89, 38.50),
       ("Tres segundos:", 33.39, 34.64, 39.30), ("un kilómetro.", 35.08, 35.90, 40.72), ("Así que no,", 36.82, 37.41, 42.00), ("no truena el rayo.", 37.97, 38.98, 42.78), ("Es el aire,", 39.67, 40.58, 44.25), ("¡gritando!", 41.10, 41.85, 45.40)]

if __name__ == "__main__" and sys.argv[1] == "voz":
    import wave
    lee = lambda p: (lambda w: (np.frombuffer(w.readframes(-1), "<i2") / 32768., w.getframerate()))(wave.open(p))
    g, sr = lee(sys.argv[2]); h, sh = lee(f"{B}/gancho_Algenib_voz.wav"); assert sr == sh; x = np.zeros(int(FIN * sr)); x[:len(h)] += h; W_ = json.load(open(f"{B}/gancho_Algenib_tiempos.json")); r0 = np.sqrt(np.mean(h[abs(h) > .02] ** 2))
    k = r0 / np.sqrt(np.mean(g[abs(g) > .02] ** 2))
    for s, a, b, t in VOZ:
        q = g[max(0, int((a - .05) * sr)):int((b + .12) * sr)] * k; n = len(q); q = q * np.minimum(1, np.arange(n) / 200) * np.minimum(1, np.arange(n)[::-1] / 1200); i = int((t - min(.05, a)) * sr); x[i:i + n] += q[:len(x) - i]
        p = s.split(); l = np.cumsum([0] + [len(w) + 1 + 7 * w.startswith("28") for w in p]); l = l / l[-1] * (b - a); W_.append([(w, t + l[j], t + l[j + 1]) for j, w in enumerate(p)])
    out = []                                   # frases largas: renglones cortos
    for f in W_:
        c = []
        for w in f:
            if c and len(" ".join(v[0] for v in c + [w])) > 27: out.append(c); c = []
            c.append(w)
        out.append(c)
    x /= max(1, abs(x).max() / .95); json.dump(out, open(f"{B}/gancho_corto_tiempos.json", "w"))
    with wave.open(f"{B}/corto_voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32000).astype("<i2").tobytes())
    print(out); sys.exit()

os.environ["SUF"] = "_corto"
import moderngl, gl, escenas as E, dibujo as D, ritmo as R
from gl import W, H
from PIL import Image, ImageDraw
ss, hx, rebote, trazo, forma, estrella, TINTA = D.ss, D.hx, D.rebote, D.trazo, D.forma, D.estrella, D.TINTA
lz = E.mundo2; ORO, AMA, ROJO, NAR, TUR, VIO, BLA = map(hx, ("#FFC933", "#FFE14D", "#FF4F6D", "#FF9A3C", "#3FD9D2", "#5B3FA8", "#FFFDF4"))
mez = lambda a, b, k: tuple(x + (y - x) * k for x, y in zip(a, b))
pop = lambda d, c=24: 0. if d <= 0 else (1 - math.exp(-d * 16)) * (1 + .25 * rebote(d, c, 6))
sale = lambda t, a, b: 1 - ss(a, b, t)

# ------------------------------------------------------------ el aire: bichitos redondos con cara
_bic = gl.ctx.program(vertex_shader="""#version 330
in vec4 a,b,c; out vec2 q; flat out vec4 B,K; flat out float R; void main(){ int i=gl_VertexID; q=vec2((i&1)*2-1,1-(i&2))*1.55; R=a.z; B=b; K=c; vec2 p=vec2(q.x*b.x,-q.y*b.y); float s=sin(a.w),k=cos(a.w); p=a.xy+vec2(p.x*k-p.y*s,p.x*s+p.y*k)*a.z; gl_Position=vec4(p.x/540.-1.,1.-p.y/960.,0,1);}""", fragment_shader="""#version 330
in vec2 q; flat in vec4 B,K; flat in float R; out vec4 o; uniform vec3 niebla; const vec3 T=vec3(.10,.063,.22);
vec3 cal(float h){ vec3 a=vec3(.52,.90,.98),b=vec3(1.,.86,.36),c=vec3(1.,.50,.24),d=vec3(1.,.27,.36); return h<.35?mix(a,b,h/.35):h<.7?mix(b,c,(h-.35)/.35):mix(c,d,(h-.7)/.3); }
void main(){ float px=1.4/R, g=min(.10,max(5./R,.035)); float an=atan(q.y,q.x); float w=.03*sin(K.w*40.); float d=length(q*vec2(1.,1.06))-.95; float ric=min(min(length(q-vec2(-.50,.56+w))-.44,length(q-vec2(.10,.84-w))-.46),length(q-vec2(.66,.50+w))-.38);   // copete de nubecita
 d=min(d,length(vec2(abs(q.x),q.y)-vec2(.72,-.34))-.40); float f=min(d,ric); float al=smoothstep(g+px,g-px,f); if(al<=.002) discard; vec3 b=cal(B.z); vec3 c=b;
 { c=mix(c,b*vec3(.70,.66,.90),smoothstep(-px,px,length(q-vec2(-.20,.22))-.98)); c=mix(c,vec3(1.),.75*smoothstep(px,-px,length((q-vec2(-.50,.58))/vec2(1.5,.8))-.13)); }
 c=mix(c,vec3(1.,.45,.55),.65*smoothstep(px,-px,length((vec2(abs(q.x),q.y)-vec2(.66,-.14))/vec2(1.25,.8))-.13));
 for(int s=-1;s<=1;s+=2){ vec2 e=q-vec2(float(s)*.33+K.x*.10,.16+K.y*.08); float ab=max(.08,1.-K.z); float r=.235+.05*B.w; float l=length(e/vec2(1.,ab))-r; c=mix(c,T,smoothstep(px,-px,l-.05)); c=mix(c,vec3(1.),smoothstep(px,-px,l)); if(l<0.){ vec2 m=e-vec2(K.x,K.y)*.10; c=mix(c,T,smoothstep(px,-px,length(m)-r*(.62-.22*B.w))); c=mix(c,vec3(1.),smoothstep(px,-px,length(m-vec2(-.05,.06))-.05)); } }
 vec2 m=q-vec2(K.x*.10,-.36+K.y*.05); if(B.w<.08){ float bo=abs(length(m-vec2(0.,.16))-.24)-.035; if(m.y<.03) c=mix(c,T,smoothstep(px,-px,bo)); }
 else { vec2 z=vec2(.16+.26*B.w,.05+.40*B.w); vec2 y=m+vec2(0.,.12*B.w); float l=(length(y/z)-1.)*min(z.x,z.y); c=mix(c,T,smoothstep(px,-px,l)); float le=length((y+vec2(0.,z.y*.75))/vec2(z.x*.8,z.y*.55))-1.; if(l<-.03) c=mix(c,vec3(1.,.40,.48),smoothstep(px,-px,le*.2)); }
 c=mix(c,niebla,clamp(1.-abs(K.z>1.5?0.:1.),0.,0.)); c=mix(c,T,smoothstep(-px,px,f)); o=vec4(c,1)*al; }""")


def bichos(dst, x, y, r, rot=0., sx=1., sy=1., cal=0., boca=0., mx=0., my=0., par=0., fase=None, niebla=None):
    n = len(x); v = np.zeros((n, 12), "f4"); fase = np.arange(n) * .37 % 1 if fase is None else fase
    for i, k in enumerate((x, y, r, rot, sx, sy, cal, boca, mx, my, par, fase)): v[:, i] = k
    m = (v[:, 2] > 1.5) & (v[:, 0] > -1.6 * v[:, 2]) & (v[:, 0] < W + 1.6 * v[:, 2]) & (v[:, 1] > -1.6 * v[:, 2]) & (v[:, 1] < H + 1.6 * v[:, 2]); v = v[m]
    if not len(v): return
    b = gl.ctx.buffer(v.tobytes()); va = gl.ctx.vertex_array(_bic, [(b, "4f 4f 4f/i", "a", "b", "c")]); dst.use(); D._alfa(); va.render(moderngl.TRIANGLE_STRIP, 4, instances=len(v)); gl.ctx.disable(moderngl.BLEND); va.release(); b.release()


fondo = gl.Pase("""uniform vec3 c1,c2,c3; uniform float t,giro,modo; uniform vec2 ce; float h(float n){return fract(sin(n*91.7)*43758.5);}
void main(){ vec2 p=vec2((uv.x-.5)*1080.,(.5-uv.y)*1920.); vec3 c=mix(c1,c2,smoothstep(.95,.35,uv.y)); 
 if(modo<.5){ for(int k=0;k<3;k++){ float fk=float(k); float y=p.y-(-520.+520.*fk)+90.*sin(p.x*.0042+t*.5+fk*2.)+36.*sin(p.x*.011-t*.7+fk); c=mix(c,c3,.20*step(abs(y),70.-10.*fk)+.13*step(abs(y-150.),18.)); } }
 else if(modo<1.5){ vec2 q=p-ce; float a=atan(q.y,q.x)/6.2832*18.+giro; c=mix(c,c3,.35*step(.5,fract(a))); }
 else { vec2 s=vec2(floor(p.x/90.),floor((p.y+960.)/90.)); float r=h(s.x*3.1+s.y*17.); vec2 q=mod(p+vec2(0.,960.),90.)-45.-28.*vec2(h(r*7.)-.5,h(r*13.)-.5); if(r>.80&&uv.y>.35) c=mix(c,vec3(1.,.95,.8),step(abs(q.x)*abs(q.y),3.+3.*sin(t*3.+r*40.))*step(length(q),12.)); }
 o=vec4(c,1);}""")
pal_noche = (hx("#2E1F6E"), hx("#C2508F"), BLA)


def cerrar(t, sac=0., vel=0., fl=(1, .97, .84, 0), zoom=1.):
    gl.brillo(E.q1, dict(a=lz.color_attachments[0]), u=.96); gl.gauss(E.q2, dict(a=E.q1.color_attachments[0]), d=(1 / 270, 0)); gl.gauss(E.q1, dict(a=E.q2.color_attachments[0]), d=(0, 1 / 480)); gl.copia(E.o1, dict(a=E.q1.color_attachments[0]))
    D.fin(E.sal, dict(a=lz.color_attachments[0], b1=E.q1.color_attachments[0], b2=E.o1.color_attachments[0]), sac=(sac * math.sin(t * 97), sac * .6 * math.cos(t * 83)), vel=vel, t=t, zoom=zoom + 2.2 * sac, fl=fl)


def destello(d, c=.05, col=(1, .97, .84)): return (*col, .9 * math.exp(-d / c) if d >= 0 else 0.)


class Cam:
    def __init__(s, cx, cy, z=1., g=0.): s.c, s.z, s.g = np.array([cx, cy], float), z, g; k, n = math.cos(g), math.sin(g); s.m = np.array([[k, -n], [n, k]]) * z
    def __call__(s, P): return (np.asarray(P, float) - s.c) @ s.m.T + (540, 960)


def pieza(c, P, col, w=7., borde=TINTA, centro=None):
    """Polígono relleno con contorno de tinta (P en coordenadas del dibujo)."""
    Q = c(P); forma(lz, Q.mean(0) if centro is None else c([centro])[0], Q, col); Q = np.vstack([Q, Q[:1]])
    if w: trazo(lz, Q, np.full(len(Q), w * c.z), borde)


def linea(c, P, w, col=TINTA, al=1.): Q = c(P); trazo(lz, Q, np.broadcast_to(np.asarray(w, float) * c.z, (len(Q),)).copy(), col, al)
def circ(x, y, r, n=48, a0=0., a1=2 * math.pi, ry=None): a = np.linspace(a0, a1, n, endpoint=abs(a1 - a0) < 6.28); return np.stack([x + r * np.cos(a), y + (r if ry is None else ry) * np.sin(a)], 1)


def zig(a, b, n, amp, seed, t=0., hierve=.12):
    """Eje en zigzag de a hasta b; cambia un poquito once veces por segundo."""
    a, b = np.array(a, float), np.array(b, float); r = np.random.default_rng(seed); q = np.random.default_rng(seed * 10 + int(t * 11) % 3); d = b - a; m = np.array([-d[1], d[0]]) / np.linalg.norm(d); k = np.linspace(0, 1, n); s = np.where(np.arange(n) % 2, 1, -1) * amp * r.uniform(.65, 1.2, n); s[[0, -1]] = 0
    return a + d * (k + r.uniform(-.25, .25, n) / n * (k > 0) * (k < 1))[:, None] + m * (s + q.normal(size=n) * amp * hierve * (k > 0) * (k < 1))[:, None]


def rayo2(c, L, al=1.):
    """L: lista de (puntos, ancho)."""
    L = [(np.stack([np.interp(np.linspace(0, len(P) - 1, 8 * len(P)), np.arange(len(P)), P[:, i]) for i in (0, 1)], 1), np.asarray(w, float) * al * np.linspace(1.1, .55 if j == 0 else .08, 8 * len(P))) for j, (P, w) in enumerate(L)]
    for P, w in L: linea(c, P, w * 1.12 + 6, TINTA)
    for P, w in L: linea(c, P, w, ORO)
    for P, w in L: linea(c, P, w * .72, hx("#FFEE8A"))
    linea(c, L[0][0], L[0][1] * .42, (1, 1, 1))


def ramas(P, seed, esc, w, k=(1, 2, 3, 4, 6, 7)):
    r = np.random.default_rng(seed); out = [(P, w)]
    for i in k:
        if i >= len(P) - 1: continue
        s = 1 if i % 2 else -1; p = [P[i]]
        for j in range(4): p.append(p[-1] + esc * np.array([s * r.uniform(.5, .9), (.75 if j % 2 else .1)]))
        out.append((np.array(p), w * .5))
    return out


def ojos(c, x, y, r, mx, my, ab=1., pup=.5, sep=1.15):
    for s in (-1, 1):
        P = circ(x + s * r * sep, y, r, 36, ry=r * ab); pieza(c, P, (1, 1, 1), 7)
        if ab > .3: pieza(c, circ(x + s * r * sep + mx * r * .42, y + my * r * .42, r * pup, 28), TINTA, 0); pieza(c, circ(x + s * r * sep + mx * r * .42 - r * .15, y + my * r * .42 - r * .18, r * .15, 16), (1, 1, 1), 0)


_car = {}
def cartel(s, px, dentro="#FFE14D", fuera="#FF4F6D"):
    k = (s, px, dentro, fuera)
    if k not in _car:
        f = E.FT(px); l = f.getlength(s); p = px / 235; im = Image.new("RGBA", (int(l + 110 * p + 60), int(px * 1.9))); d = ImageDraw.Draw(im); x, y = im.width / 2 - l / 2, px * .30; g = lambda v: max(2, int(v * p))
        d.text((x + 10 * p, y + 16 * p), s, TINT8, f, stroke_width=g(26), stroke_fill=TINT8); d.text((x, y), s, fuera, f, stroke_width=g(20), stroke_fill=TINT8); d.text((x, y), s, dentro, f, stroke_width=g(7), stroke_fill="#FFFFFF"); _car[k] = gl.textura(im)
    return _car[k]
TINT8 = (26, 16, 56, 255)


def letra(s, px, x, y, esc=1., giro=0., al=1., **k):
    if esc > .01 and al > .01: T = cartel(s, px, **k); gl.sprite(E.sal, T, x, y, T.width * esc, T.height * esc, al, giro=giro)


# NEO aprobado, pasado a tintas planas con contorno; los cuadros son los del modelo 3D
_neo = gl.ctx.program(vertex_shader="""#version 330
uniform vec4 r; uniform float g; out vec2 uv; void main(){int i=gl_VertexID; vec2 q=vec2((i&1),(i>>1)); uv=(q-.5)*1.08+.5; vec2 p=(q-.5)*1.08*r.zw; float c=cos(g),s=sin(g); p=vec2(p.x*c-p.y*s,p.x*s+p.y*c)+r.xy; gl_Position=vec4(p.x/540.-1.,1.-p.y/960.,0,1);}""", fragment_shader="""#version 330
in vec2 uv; out vec4 o; uniform sampler2D a; uniform vec2 px; uniform float corte; vec4 T(vec2 u){ return (u.x<0.||u.y<0.||u.x>1.||u.y>1.)?vec4(0):texture(a,u); }
void main(){ vec4 c=T(uv); float m=0.; for(int i=0;i<16;i++){ float q=float(i)*.3927; m=max(m,T(uv+vec2(cos(q),sin(q))*px).a); } if(m<.02) discard; vec3 x=vec3(0.); float s=0.; for(int i=-2;i<=2;i++) for(int j=-2;j<=2;j++){ vec4 k=T(uv+vec2(i,j)*px*.18); x+=k.rgb; s+=k.a; } x/=max(s,.01);
 float l=max(x.r,max(x.g,x.b)); vec3 h=x/max(l,1e-3); float sa=1.-min(h.r,min(h.g,h.b)); vec3 f; if(l<.23) f=vec3(.13,.09,.30); else if(sa<.48) f=l>.55?vec3(1.,.99,.97):l>.36?vec3(.86,.84,.97):vec3(.66,.62,.88); else { float n=l>.62?1.:l>.40?.82:.55; f=mix(vec3(dot(h,vec3(.33))),h,1.12)*n; }
 if(l>.88&&sa<.3) f=vec3(1.); o=vec4(mix(vec3(.10,.063,.22),f,smoothstep(.35,.75,c.a)),1.)*smoothstep(.15,.6,m); }""")
_sv = gl.ctx.vertex_array(_neo, []); _nt = {}


def neo(toma, q, x, y, w, giro=0., sx=1., sy=1., pie=1.):
    """y = altura de los pies."""
    fs = _nt.setdefault(toma, sorted(f for f in os.listdir(E.CAP) if f.startswith(toma + "_"))); f0 = int(fs[0][2:6]); f = fs[max(0, min(len(fs) - 1, int(q) - f0))]
    if f not in _nt: _nt[f] = gl.textura(Image.open(f"{E.CAP}/{f}"))
    T = _nt[f]; h = w * T.height / T.width; lz.use(); T.use(0); _neo["a"].value = 0; _neo["r"].value = (x, y - h * sy * .5 * pie, w * sx, h * sy); _neo["g"].value = giro; _neo["px"].value = (6.5 / w, 6.5 / h); D._alfa(); _sv.render(moderngl.TRIANGLE_STRIP, 4); gl.ctx.disable(moderngl.BLEND)


# ------------------------------------------------------------ planos
_r = np.random.default_rng(5)
_mA = np.stack([_r.uniform(-7, 7, 420), _r.uniform(-11, 11, 420), _r.uniform(.6, 21, 420)], 1); _mA = _mA[np.hypot(_mA[:, 0], _mA[:, 1]) > 1.15]


def plano_aire(t):
    d = t - A; fondo(lz, c1=hx("#2FB7D6"), c2=hx("#7A4FD0"), c3=(1, 1, 1), t=t, modo=0.); av = 9.5 * (1 - math.exp(-d * 1.9)) + .5 * d; g = .5 * math.exp(-d * 2.4); P = _mA.copy(); P[:, 2] -= av; P[:, 1] += .10 * np.sin(t * 2.5 + np.arange(len(P))); P = P[P[:, 2] > .35]; o = np.argsort(-P[:, 2]); P = P[o]; k = np.arange(len(_mA))[(_mA[:, 2] - av) > .35][o]
    c, s = math.cos(g), math.sin(g); X, Y = P[:, 0] * c - P[:, 1] * s, P[:, 0] * s + P[:, 1] * c; f = 900 / P[:, 2]; b = .05 * np.sin(t * 5 + k)
    bichos(lz, 540 + X * f, 880 + Y * f, .42 * f, .15 * np.sin(t * 2 + k), 1 + b, 1 - b, 0, np.where(k % 5 == 0, .35, 0), -np.sign(X) * .8, np.clip(Y * .3, -1, 1), (np.sin(t * 2.2 + k * 1.7) > .97) * 1., k * .37 % 1)
    q = pop(d - .25, 18); sal = max(0, math.sin((d - .55) * 9)) * math.exp(-max(0, d - .55) * 1.6) if d > .55 else 0
    if q > 0: bichos(lz, [540], [900 - 90 * sal], [265 * q], .07 * math.sin(t * 6), [1 + .10 * rebote(d - .25, 14, 4) - .05 * sal], [1 - .10 * rebote(d - .25, 14, 4) + .08 * sal], 0, [.55 * math.exp(-abs(d - .75) * 2.5) if d > .4 else 0], 0, .1, 1. * (1.35 < d < 1.45), [0])
    cerrar(t, vel=max(0, .8 - d * 1.6), fl=(1, .97, .84, max(0, 1 - d / .22)), zoom=1 + .04 * d); w = t - 8.22; letra("¡AIRE!", 200, 540, 440, pop(w) * (1 + .05 * max(0, w)), -.08 + .03 * math.sin(t * 9), sale(t, 9.05, 9.2), dentro="#FFFFFF", fuera="#2D7FE0")


_g = 158; _ix = np.array([(i * _g + (j % 2) * _g / 2, j * _g * .87) for j in range(-9, 10) for i in range(-6, 7)], float) + np.random.default_rng(2).normal(size=(19 * 13, 2)) * 13


def plano_calor(t):
    d = t - CAL; cae = d - .38; on = cae > 0; T = ss(9.6, 12.0, t); fondo(lz, c1=mez(hx("#7A4FD0"), hx("#FF7A4A"), T), c2=mez(hx("#2FB7D6"), hx("#C22F6B"), T), c3=mez((1, 1, 1), AMA, T), t=t, modo=1. if on else 0., giro=t * .8, ce=(0, 0))
    c = Cam(0, -60 + 60 * T, .92 + .42 * T + .04 * rebote(cae, 20, 5), .16 - .30 * ss(0, 3.4, d)); P = _ix.copy(); a = np.abs(P[:, 0]); k = np.arange(len(P)); em = 95 * (1 - math.exp(-max(0, cae) * 14)) * (1 + .25 * rebote(cae, 18, 4)); P[:, 0] += np.sign(P[:, 0] + .1) * em * np.exp(-a / 260); h = np.clip((T * 1.25 + .15 * on) * np.exp(-np.maximum(a - 60, 0) / (170 + 330 * T)) * 1.15, 0, 1); te = 7 * h * on
    P += np.stack([np.sin(t * 61 + k * 2.1), np.cos(t * 53 + k * 1.3)], 1) * te[:, None]; Q = c(P); r = _g * .47 * (1 + .12 * h) * c.z; b = .04 * np.sin(t * 5 + k); mir = -np.sign(P[:, 0]) * (1. if on else .5 * np.sin(t + k))
    bichos(lz, Q[:, 0], Q[:, 1], r, c.g + .10 * np.sin(t * 3 + k), 1 + b, 1 - b, h, np.where(on, .15 + .55 * h * (k % 3 > 0), 0.), mir, .1, (np.sin(t * 2.5 + k * 1.7) > .97) * 1., k * .37 % 1)
    if on:
        n = 12; Z = zig((0, -1250), (0, 1250), n, 58, 7, t); av = min(1, cae / .07); Z = Z[:max(2, int(n * av))]; w = 44 * (1 + .8 * math.exp(-cae * 8) + .10 * math.sin(t * 31)); rayo2(c, ramas(Z, 3, 70, w, (2, 3, 5, 6, 8, 9)) if av == 1 else [(Z, w)])
    cerrar(t, sac=.022 * math.exp(-max(0, cae) * 6) * on + .004 * T, fl=destello(cae, .06) if on else destello(d, .03))
    if on:
        v = 28000 * ss(9.75, 11.75, t); s = f"{int(v // 1000)}.{int(v % 1000 // 10 * 10):03d}°" if v >= 1000 else f"{int(v)}°"; fijo = t - 11.75; letra(s, 190, 540, 420, (.70 + .30 * T) * pop(cae - .1) * (1 + .16 * (rebote(fijo, 20, 5) if fijo > 0 else 0)), .012 * math.sin(t * 40) * T, sale(t, 12.5, 12.6))


def sol(c, x, y, r, t, mx, my, boca, sudor):
    for q, col in ((1.42, TINTA), (1.36, NAR), (1.20, ORO)): P = estrella((x, y), r * q, 14, 4, t * .5, .80); forma(lz, c([(x, y)])[0], c(P), col)
    pieza(c, circ(x, y, r), AMA, 8); linea(c, circ(x, y, r * .86, 30, .15, 1.4), 9, NAR); ojos(c, x, y - r * .18, r * .25, mx, my, 1., .48); pieza(c, circ(x, y + r * .42, r * (.12 + .16 * boca), 30, ry=r * (.05 + .30 * boca)), hx("#7A1F3D"), 7)
    if sudor > 0:
        for i, s in enumerate((-1, 1)): u = (t * 1.3 + i * .5) % 1; gx, gy = x + s * r * (.75 + .25 * u), y - r * .55 + r * .9 * u * u; pieza(c, np.vstack([circ(gx, gy, 17, 20, -.3, math.pi + .3), [(gx, gy - 42)]]), hx("#6FD3FF"), 5)


def plano_sol(t):
    d = t - SOLT; U = 330.; n = 5 * ss(.30, 1.75, d) ** .8; al = n * U; at = ss(.70, 1.75, d); y0 = 500.; tope = y0 - al
    fy = y0 - 190 + (min(0, tope + 420) - 0) * ss(.3, .7, d); cy = fy * (1 - at) + (y0 - 2.5 * U + 140) * at; z = .98 * (1 - at) + .655 * at + .02 * rebote(d - 2.05, 16, 5); c = Cam(0, cy, z, -.05 * math.sin(d * 1.6)); fondo(lz, c1=hx("#2A1C72"), c2=hx("#8A3FA6"), c3=BLA, t=t, modo=2.)
    for i in range(0, 7): linea(c, [(-900, y0 - i * U), (900, y0 - i * U)], 4 if i else 9, hx("#B79BFF") if i else TINTA, .55 if i else 1)
    pieza(c, [(-1200, y0), (1200, y0), (1200, y0 + 1400), (-1200, y0 + 1400)], hx("#4C2F96"), 9)
    pieza(c, [(-430, y0), (-430, y0 - U), (-130, y0 - U), (-130, y0)], NAR, 9); pieza(c, [(-400, y0 - 12), (-400, y0 - U + 30), (-350, y0 - U + 30), (-350, y0 - 12)], AMA, 0)
    if al > 5:                       # la columna del rayo: cinco soles de alto
        te = 5 * math.sin(t * 50) * (d < 1.8); pieza(c, [(90 + te, y0), (90 - te, tope), (390 - te, tope), (390 + te, y0)], ROJO, 9); Z = zig((240, tope + 10), (240, y0 - 5), max(3, int(3 + n * 2)), 70, 5, t); rayo2(c, [(Z, 30)])
        for i in range(1, int(n) + 1): linea(c, [(90, y0 - i * U), (390, y0 - i * U)], 6)
    sol(c, -280, y0 - U - 205 + 12 * math.sin(t * 5), 165, t, .55, -.95 * ss(.2, .5, d), ss(.5, 1.4, d), d > .8)
    q = c([(240, tope - 118)])[0]; bichos(lz, [q[0]], [q[1]], [125 * c.z], .10 * math.sin(t * 14), [1 - .10 * math.sin(min(1, d / 1.7) * 3.1)], [1 + .10 * math.sin(min(1, d / 1.7) * 3.1) - .2 * max(0, rebote(d - 1.75, 16, 5))], 1., .75, -.6, -.8 * ss(.8, 1.4, d), 0, [0])
    cerrar(t, sac=.012 * math.exp(-abs(d - 1.78) * 9), fl=destello(d, .04))
    for i in range(1, 6):
        ti = np.interp(i - .02, [5 * ss(.30, 1.75, x) ** .8 for x in np.linspace(.3, 1.75, 40)], np.linspace(.3, 1.75, 40)); p = c([(545 if at < .01 else 520, y0 - i * U + 60)])[0]; e = pop(d - ti)
        if i == 5 or at < 1: letra(f"×{i}", 150, np.clip(p[0], 0, 930 if i < 5 else 900), p[1], e * c.z * (1.0 if i < 5 else 1 + .75 * at), -.06, (1 - at) if i < 5 else 1.)
    p = c([(-280, y0 - U * .5)])[0]; letra("SOL", 96, p[0], p[1], c.z, dentro="#FFFFFF", fuera="#E0622D")


_a = np.random.default_rng(8)
def _anillos():
    P, k = [], 0
    for j in range(1, 26):
        n = 6 * j; a = np.arange(n) * 2 * math.pi / n + j * .5; P += [(j, x) for x in a]
    P = np.array(P); return P[:, 0], P[:, 1] + _a.normal(size=len(P)) * .06 / P[:, 0]
_an, _aa = _anillos()


def plano_infla(t):
    d = t - INF; e = t - PUM; k = np.arange(len(_an)); s0 = 176.
    if e < 0:
        i = ss(.9, 3.0, d) * .8 + .2 * ss(3.0, PUM - INF, d); i += .05 * math.sin(d * 7) * i; asp = .10 * ss(3.3, PUM - INF - .05, d); R0 = 150 + 330 * i * (1 - asp); fondo(lz, c1=mez(hx("#7A4FD0"), hx("#FF6A4A"), i), c2=mez(hx("#2FB7D6"), hx("#D02F62"), i), c3=AMA, t=t, modo=1., giro=t * (.5 + 1.5 * i), ce=(0, 0))
        rr = np.sqrt((_an * s0) ** 2 + (R0 ** 2 - 88 ** 2) * 1.15); c = Cam(0, 0, 1.12 - .16 * i, .22 * math.sin(d * .8)); ap = np.clip(1 - .55 * i * np.exp(-(_an - 1) * .55), .4, 1); te = (3 + 6 * i) * np.exp(-_an * .3); P = np.stack([np.cos(_aa), np.sin(_aa)], 1) * rr[:, None] + np.stack([np.sin(t * 60 + k), np.cos(t * 57 + k * 1.7)], 1) * te[:, None]; Q = c(P)
        bichos(lz, Q[:, 0], Q[:, 1], s0 * .47 * c.z, _aa + c.g, ap, 1 + (1 - ap) * .35, .55 * i * np.exp(-(_an - 1) * .6), 0, 0, 0, 0, k * .37 % 1) if False else bichos(lz, Q[:, 0], Q[:, 1], s0 * .47 * c.z * (.55 + .45 * ap), c.g + .1 * np.sin(t * 4 + k), 1, 1, .55 * i * np.exp(-(_an - 1) * .6), np.clip(i * 1.1 - .2, 0, .7) * (k % 4 > 0), -np.cos(_aa) * .9, np.sin(_aa) * .9, (np.sin(t * 2.5 + k * 1.7) > .97) * 1., k * .37 % 1)
        q = c([(8 * i * math.sin(t * 70), 8 * i * math.cos(t * 63))])[0]; lat = .05 * i * math.sin(d * (10 + 6 * d)); bichos(lz, [q[0]], [q[1]], [R0 * c.z], .05 * math.sin(t * 9), [1 + lat], [1 - lat], .25 + .75 * i, [.9 * ss(3.2, 3.7, d) if d > 3.2 else .10 + .10 * i], 0, 0, 0, [0]); cerrar(t, sac=.006 * i ** 2, fl=destello(d, .04)); return
    fondo(lz, c1=hx("#FF8A4A"), c2=hx("#7A3FC0"), c3=AMA, t=t, modo=1., giro=t * 2, ce=(0, 0)); z = .30 + .70 * math.exp(-e * 2.6); c = Cam(0, 0, z, .3 * ss(0, 1.4, e)); fr = 430 + 2350 * e ** .85; r0 = np.sqrt((_an * s0) ** 2 + 430 ** 2 * .8 * math.exp(-e * 3)); u = (r0 - fr) / 230; em = 210 * np.exp(-u * u) + 120 * np.exp(-np.maximum(-u, 0) * .8) * (u < 0); r1 = r0 + em; P = np.stack([np.cos(_aa), np.sin(_aa)], 1) * r1[:, None]; Q = c(P); g = np.exp(-u * u); at = (u < 0) * np.exp(np.minimum(u, 0) * .5)
    bichos(lz, Q[:, 0], Q[:, 1], s0 * .47 * z * (1 + .35 * g), c.g + .5 * at * np.sin(t * 17 + k), 1, 1, np.clip(.85 * g + .5 * at, 0, 1), np.clip(g + .8 * at, 0, 1), np.cos(_aa) * .9 * (u < .5) - np.cos(_aa) * .9 * (u >= .5), -np.sin(_aa) * .9 * (u < .5) + np.sin(_aa) * .9 * (u >= .5), 0, k * .37 % 1)
    for q, col in ((58, TINTA), (46, BLA), (26, TUR)): C_ = circ(0, 0, fr + 110, 90); linea(c, np.vstack([C_, C_[:1]]), q, col, .95)
    x = 540, 960; g = (1 - math.exp(-e * 13)) * (1 + .1 * rebote(e, 22, 5)); Rb = 640 * g * sale(e, .62, 1.0); s = 5 + int(e * 11) % 3
    if Rb > 5:
        for q, col, n in ((1.05, TINTA, 15), (1., ROJO, 15), (.78, NAR, 13), (.56, AMA, 11), (.32, (1, 1, .96), 9)): forma(lz, x, estrella(x, Rb * q + 12 * (q > 1.01), n, 40 + n + s, e * .5, .70), col)
    cerrar(t, sac=.034 * math.exp(-e * 4), vel=max(0, .9 - e * 1.7), fl=destello(e, .06)); letra("¡PUM!", 270, 540, 930, pop(e - .05) * (1 + .1 * e) * sale(e, .85, 1.05), .10 + .03 * math.sin(e * 40) * math.exp(-e * 3))


def oreja(x, y, s, gi, t):
    c = Cam(0, 0, 1.); g, n = math.cos(gi), math.sin(gi); tr = lambda P: (np.asarray(P, float) * s) @ np.array([[g, n], [-n, g]]) + (x - 540, y - 960); suave = lambda P: np.stack([np.interp(np.linspace(0, len(P) - 1, 90), np.arange(len(P)), np.asarray(P, float)[:, i]) for i in (0, 1)], 1)
    from scipy.ndimage import gaussian_filter1d as g1; cu = lambda P, m="nearest": g1(suave(P), 3.2, axis=0, mode=m)
    ext = np.array([(120, 250), (40, 300), (-40, 270), (-60, 180), (-110, 60), (-160, -60), (-150, -210), (-60, -310), (70, -320), (170, -250), (210, -120), (330, -100), (330, 260), (200, 260)]); pieza(c, tr(cu(ext, "wrap")), hx("#FFB98A"), 9, centro=None)
    linea(c, tr(cu([(150, -190), (60, -255), (-50, -235), (-100, -130), (-80, -10), (-30, 90)])), 9, hx("#C9603F")); pieza(c, tr(cu([(20, -90), (100, -60), (110, 40), (50, 110), (-10, 60), (-20, -40)], "wrap")), hx("#8E3B4B"), 8); linea(c, tr(cu([(-10, 160), (20, 205), (70, 200)])), 7, hx("#C9603F"))


def plano_ciudad(t):
    d = t - CIU; Tl = OREJA - CIU; u = min(1, d / Tl); e = t - OREJA; Rf = 13.5; ch = .3 + (Rf - .3) * min(1.25, d / Tl) ** 1.1; rc = 5.0 + (Rf - 5.0) * ss(-.15, 1.0, u) ** 1.0; a = -.55 + .75 * u + .05 * max(0, e); y = 4.4 - 2.0 * ss(0, .8, u) + .10 * math.sin(d * 3)
    C = np.array([rc * math.sin(a), y, rc * math.cos(a)]); L = np.array([0, 2.7 - .8 * u, 0]); f = .92; M = D.base(C, L, .07 * math.sin(d * 2.2) + .06 * rebote(e, 16, 4)); N = D.NUB.copy(); N[:, 3] *= 1 + .05 * np.sin(t * 3 + np.arange(16))
    D.mundo_d(E.mundo, C=tuple(C), M=tuple(M.T.ravel()), foc=f, luz=.62 + .38 * math.exp(-d * 4), ta=t, ch=ch, golpe=.5 + .5 * math.exp(-d) + (.8 * math.exp(-e * 2) if e > 0 else 0), onda=1. if e < 0 else math.exp(-e * 2.5), parp=1. * (abs((d % 1.3) - .9) < .06), nub=[tuple(x) for x in N]); D.tinta(lz, dict(a=E.mundo.color_attachments[0]), g=2.6)
    al = sale(d, .25, .5)
    if al > 0:
        L_ = []
        for i, (P, g) in enumerate(D.RY[int(t * 11) % 3]):
            n = 60 if not i else 24; X = np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(P)), P[:, j]) for j in range(3)], 1); Q, z = D.proy(X, C, M, f); w = (.05 if not i else .03) * f * H / z * np.linspace(1.1, .4, n) * al; L_.append((Q, w))
        for g, o_, col in ((1.1, 5.5, TINTA), (1, 0, ORO), (.72, 0, hx("#FFEE8A")), (.40, 0, (1, 1, 1))):
            for Q, w in L_: trazo(lz, Q, w * g + o_ * al, col)
    P = D.gp.copy(); P[:, 1] = (P[:, 1] - t * 7) % 6 + .5; P[:, [0, 2]] += C[[0, 2]]; Q, z = D.proy(P, C, M, f); Ra = D.gr * f * H / np.maximum(z, .02); m = (z > .5) & (Ra > 3) & (Q[:, 0] > 0) & (Q[:, 0] < W); G = np.stack([Q[:, 0], Q[:, 1], Ra * .8, np.full(len(Q), 2.6), np.full(len(Q), .9)], 1)[m].astype("f4")
    if len(G): b = gl.ctx.buffer(G.tobytes()); va = gl.ctx.vertex_array(D._got, [(b, "4f 1f/i", "a", "k")]); lz.use(); D._alfa(); va.render(moderngl.TRIANGLE_STRIP, 4, instances=len(G)); gl.ctx.disable(moderngl.BLEND); va.release(); b.release()
    q = ss(22.55, 22.95, t) * (1 + .12 * rebote(t - 22.95, 18, 6)); s = 1.35 * (1 + (.22 * rebote(e, 30, 3.2) if e > 0 else .012 * math.sin(t * 6)))
    if q > .01: oreja(1290 - 430 * q, 1030, s, (.20 * rebote(e, 34, 3.5) if e > 0 else -.05 * q), t)
    if e > 0:                       # la onda entra en la oreja
        for i in range(4): r = 820 * (1 - (e - i * .13) / .45); w = 24; 20 < r < 820 and (trazo(lz, circ(850, 1010, r, 60, 1.7, 4.6), np.full(60, w + 6), TINTA), trazo(lz, circ(850, 1010, r, 60, 1.7, 4.6), np.full(60, w), (.8, 1, .97)))
    cerrar(t, sac=.030 * math.exp(-e * 2.6) if e > 0 else .004 * u, vel=.55 * ss(.2, .6, u) if e < 0 else max(0, .9 - e * 2), fl=destello(d, .05) if e < 0 else destello(e, .05)); letra("¡BRRRUM!", 158, 540, 440, pop(e - .02) * (1 + .06 * max(0, e)), -.09 + .05 * math.sin(e * 44) * math.exp(-max(0, e) * 1.6), sale(t, 25.4, 25.6))


def loma(c, y, amp, k, f, col, w=8, x0=-1600, x1=1600): X = np.linspace(x0, x1, 90); Y = y + amp * np.sin(X * k + f) + amp * .4 * np.sin(X * k * 2.3 + f * 2); Q = np.stack([X, Y], 1); tri = np.vstack([Q, [(x1, y + 3000), (x0, y + 3000)]]); P = c(tri); forma(lz, c([(0, y + 1500)])[0], P, col); linea(c, Q, w)
def nube(c, x, y, s, t, col, som, sem=1):
    r = np.random.default_rng(sem); n = 8; X = np.linspace(-1, 1, n); Rr = (.30 + .16 * r.random(n)) * (1 - .35 * abs(X)); Y = -.10 * r.random(n); B_ = [(x + a * s, y + b * s, q * s * (1 + .03 * math.sin(t * 3 + i))) for i, (a, b, q) in enumerate(zip(X, Y, Rr))]
    for a, b, q in B_: pieza(c, circ(a, b, q + 7), TINTA, 0)
    for a, b, q in B_: pieza(c, circ(a, b, q), som, 0)
    for a, b, q in B_: pieza(c, circ(a - q * .06, b - q * .20, q * .80), col, 0)


def plano_duda(t):
    d = t - DUDA; fondo(lz, c1=hx("#231A66"), c2=hx("#C2508F"), c3=BLA, t=t, modo=2.); c = Cam(0, 0, 1 + .05 * d, -.03 + .03 * d); nube(c, -230, -720, 520, t, hx("#A99AF0"), hx("#7561C8"), 2); nube(c, 420, -590, 380, t, hx("#8E7CE0"), hx("#5F4BB4"), 5); loma(c, 330, 50, .004, 1., hx("#6B3E9E")); q = pop(d + .02, 14)
    neo("B", 122 + d * 24, 540, 1500 + 700 * (1 - min(1, q)), 860 * (1 + .03 * rebote(d, 14, 5)), .04 * math.sin(d * 5), pie=1.); loma(c, 455, 26, .005, 2., hx("#3E2A86")); cerrar(t, fl=destello(d, .04))
    for i, (x, y, p, g) in enumerate(((230, 560, 230, -.25), (850, 470, 300, .2), (560, 330, 190, .05))): letra("?", p, x, y + 12 * math.sin(t * 5 + i), pop(d - .25 - .16 * i), g + .08 * math.sin(t * 7 + i), dentro=("#FFE14D", "#FFFFFF", "#3FD9D2")[i])


# rayo kilométrico: cada tramo manda su ruido a la vez y llega según la distancia (misma velocidad para todos)
_RZ = np.array([(-120, 300), (-190, 170), (-60, 40), (-210, -110), (-110, -250), (-300, -390), (-190, -540), (-400, -640), (-330, -800)], float); OY = np.array([250., 130.]); FU = _RZ[[0, 2, 4, 6, 8]]
SALEN, _di = 28.35, np.linalg.norm(FU - OY, axis=1); VS = (_di[-1] - _di[0]) / 2.95; LLEGAN = SALEN + _di / VS
COL = [ROJO, NAR, AMA, TUR, hx("#7FA8FF")]


def plano_largo(t):
    d = t - LARGO; v = ss(.05, .85, d); w = ss(.95, 1.6, d); cy = 190 - 690 * v * (1 - w) - 130 * w; c = Cam(60 * (1 - v) - 150 * v * (1 - w) + 0 * w, cy, 1.5 - .1 * v - .42 * w + .015 * max(0, d - 1.6), .05 * math.sin(d * .9)); fondo(lz, c1=hx("#1E1660"), c2=hx("#A84A92"), c3=BLA, t=t, modo=2.)
    loma(c, 290, 60, .003, .4, hx("#7A439F")); nube(c, -330, -840, 560, t, hx("#A99AF0"), hx("#7561C8"), 2); nube(c, 330, -900, 460, t, hx("#8E7CE0"), hx("#5F4BB4"), 5)
    for i, (F, col) in enumerate(zip(FU, COL)):       # frentes de sonido
        r = VS * (t - SALEN)
        if r > 4 and t < LLEGAN[i] + .9: a = np.linspace(0, 2 * math.pi, 100); Q = np.stack([F[0] + r * np.cos(a), F[1] + r * np.sin(a)], 1); al = .95 * min(1, r / 60) * sale(t, LLEGAN[i] + .1, LLEGAN[i] + .9); linea(c, Q, 13, TINTA, al * .8); linea(c, Q, 8, col, al)
    loma(c, 385, 26, .004, 2., hx("#4A2F92")); P = _RZ[::-1] + np.random.default_rng(int(t * 11) % 3).normal(size=_RZ.shape) * 5; rayo2(c, ramas(P, 6, 50, 25, (2, 3, 5, 6)))
    for i, (F, col) in enumerate(zip(FU, COL)):
        q = pop(t - SALEN + .55 - .09 * i)
        if q > 0: pieza(c, circ(*F, 26 * q * (1 + .25 * math.exp(-max(0, t - SALEN) * 5) * (t > SALEN))), col, 7)
    q = ss(1.5, 1.0, 2.2 - d) if d < 2.2 else 1.; q = ss(.95, 1.25, d) * sale(t, SALEN + .1, SALEN + .5)
    k = max([math.exp(-(t - l) * 5) if t > l else 0 for l in LLEGAN]); kk = sum(rebote(t - l, 26, 6) * (1 - .13 * i) if t > l else 0 for i, l in enumerate(LLEGAN)); p = c([(OY[0], 400)])[0]; f = R.LLEGA_I[0] * 24 + (t - LLEGAN[0]) * 24; f = f if t < LLEGAN[0] else R.LLEGA_I[0] * 24 + (t - LLEGAN[0]) / (LLEGAN[-1] - LLEGAN[0]) * (R.LLEGA_I[1] - R.LLEGA_I[0]) * 24
    neo("I", f, p[0], p[1], 300 * c.z, .10 * kk, 1 + .10 * kk, 1 - .10 * kk); cerrar(t, sac=.010 * k, fl=destello(d, .04))
    if .1 < d < 1.35:
        x = c([(120, -300)])[0]; letra("KILÓMETROS", 150, x[0] + 20, x[1], pop(t - 27.75) * .95, -1.35, sale(d, 1.15, 1.35), dentro="#FFFFFF", fuera="#5B3FA8")
    for i, l in enumerate(LLEGAN):
        e = t - l; x = 620 + (-1) ** i * 170 - 60; letra("BRUM", int(170 - 18 * i), x + 60, 1000 - 190 * e - 40 * (i % 2), pop(e) * .9, (-1) ** i * .14 + .05 * math.sin(e * 40) * math.exp(-e * 3), sale(e, .55, .85), dentro=("#FFFFFF", "#FFFFFF", "#1A1038", "#FFFFFF", "#FFFFFF")[i] if i != 2 else "#FFFFFF", fuera=("#FF4F6D", "#F07A20", "#D9A400", "#1FA9A2", "#4F78E0")[i])


def plano_contar(t):
    d = t - CONT; f = t - LUZ; on = f > 0; e = t - LLEGA; X0, X1 = -400., 235.; u = max(0, min(1.35, f / (LLEGA - LUZ))); z = 1.0 + .06 * ss(0, 3, d) - .02 * ss(LLEGA, LLEGA + .5, t); c = Cam(0, 125, z, .025 * math.sin(d * .8)); lu = math.exp(-max(0, f) * 3) if on else 0
    fondo(lz, c1=mez(hx("#1E1660"), hx("#8F7CF0"), lu), c2=mez(hx("#A84A92"), hx("#FFB0A0"), lu), c3=BLA, t=t, modo=2.); nube(c, -420, -700, 470, t, mez(hx("#8E7CE0"), (1, 1, 1), lu), hx("#5F4BB4"), 2); nube(c, 380, -800, 420, t, mez(hx("#7F6CD6"), (1, 1, 1), lu * .6), hx("#5443A6"), 5); loma(c, 250, 55, .0035, .7, hx("#7A439F"))
    yg = 380
    if on and (f < .45): rayo2(c, ramas(zig((-420, -600), (X0, yg - 10), 9, 60, 9, t), 6, 48, 34 * (1 + .6 * math.exp(-f * 9)), (2, 3, 5, 6)), sale(f, .25, .45))
    loma(c, yg + 26, 0.01, .004, 2., hx("#4A2F92"))
    # regla en el piso
    q = ss(.15, .9, d); linea(c, [(X0, yg + 66), (X0 + (X1 - X0) * q, yg + 66)], 17); linea(c, [(X0, yg + 66), (X0 + (X1 - X0) * q, yg + 66)], 9, BLA)
    for i in range(4):
        x = X0 + (X1 - X0) * i / 3
        if q * 3 >= i - .01: ac = on and f >= i - .02; pieza(c, circ(x, yg + 66, 23 * (1 + .5 * math.exp(-(f - i) * 5) if ac else 1)), AMA if ac else hx("#8E7CE0"), 8)
    # fila de aire que se pasa el empujón
    n = 9; x = np.linspace(X0 + 55, X1 - 110, n); fr = X0 + (X1 - X0) * u; v = (x - fr) / 46; g = np.exp(-v * v) if on else np.zeros(n); Q = c(np.stack([x + 34 * g, yg - 26 - 46 * g - 5 * np.abs(np.sin(t * 5 + np.arange(n)))], 1)); bichos(lz, Q[:, 0], Q[:, 1], 33 * c.z * (1 + .35 * g), .35 * g, 1 - .1 * g, 1 + .1 * g, .7 * g, g, .8 * (1 if not on else np.sign(fr - x + .1) * 1.), 0, (np.sin(t * 2.5 + np.arange(n) * 1.7) > .97) * 1.)
    if on and e < .9:
        for w, col in ((30, TINTA), (18, (.82, 1, .97))): r = 1.0; a = np.linspace(-1.05, .10, 40); rr = (X1 - X0) * u; linea(c, np.stack([X0 + rr * np.cos(a), yg - 10 + rr * np.sin(a) * 1.], 1), w * min(1, rr / 120), col, sale(e, .1, .8))
    jf = R.RAYO_J * 24 + f * 24 if f < 3.25 else (R.TRUENO_J + .30) * 24 + (f - 3.25) * 24; kk = rebote(e, 24, 4.5); sal = abs(math.sin((e - .3) * 6.5)) * math.exp(-(e - .3) * 1.1) if e > .3 else 0; p = c([(X1 + 25, yg + 44)])[0]
    neo("J", jf, p[0], p[1] - 70 * sal, 500 * c.z, .10 * kk, 1 + .12 * kk - .04 * sal, 1 - .12 * kk + .05 * sal); cerrar(t, sac=.018 * math.exp(-max(0, f) * 8) * on + (.024 * math.exp(-e * 4) if e > 0 else 0), fl=destello(d, .04) if not on else destello(f, .10) if e < 0 else destello(e, .04))
    if t < LUZ: letra("¿A CUÁNTO?", 130, 540, 400, pop(d - .35), -.06 + .02 * math.sin(t * 5), sale(t, 34.6, 34.8), dentro="#FFFFFF", fuera="#5B3FA8")
    for i in range(1, 4): g = f - i; letra(str(i), 430, 540, 470, pop(g) * (1 + .1 * max(0, g)), (-1) ** i * .10, sale(g, .62 if i < 3 else .55, .82 if i < 3 else .7), dentro=("#FFE14D", "#FFE14D", "#FFFFFF")[i - 1])
    letra("3 SEGUNDOS", 142, 540, 360, pop(t - 39.3), -.05, dentro="#FFFFFF", fuera="#2D7FE0"); letra("= 1 KM", 220, 540, 590, pop(t - 40.75) * (1 + .04 * math.sin(t * 12)), -.05)


def plano_final(t):
    d = t - NO; if_aire = t >= 44.1; k = np.arange(len(_an)); s0 = 200.
    if not if_aire:
        fondo(lz, c1=hx("#3A2A9A"), c2=hx("#B34A96"), c3=hx("#FFD9F0"), t=t, modo=1., giro=t * .5, ce=(0, 0)); n = d - (42.78 - NO); ne = math.sin(n * 13) * math.exp(-n * 1.3) if n > 0 else 0; c = Cam(0, 60, 1 + .05 * d, .05 * math.sin(d * 2)); m = 60 * ne; sq = 1 + .06 * rebote(d, 14, 4)
        P = np.array([(-60, -560), (230, -560), (95, -190), (300, -190), (-130, 470), (0, 20), (-220, 20)], float) * (1.05 * sq, 1.05 / sq); P[:, 0] += m * (1 - (P[:, 1] + 560) / 1100); P[:, 1] += 14 * math.sin(t * 5); Q = c(P)
        for dx, col, w in (((18, 24), TINTA, 26), ((0, 0), ORO, 9)): tri = P + dx; T = ((0, 1, 2, 6), (2, 3, 5, 6), (3, 4, 5)); [forma(lz, c([tri[list(q)].mean(0)])[0], c(tri[list(q)]), col) for q in T]; R_ = np.vstack([tri, tri[:1]]); linea(c, R_, w, TINTA)
        linea(c, [P[0] + (28, 34), P[6] + (52, -34)], 13, (1, 1, .85)); g = P[2] * .5 + P[6] * .5; ojos(c, g[0] + 35 + m * .3, g[1] - 120, 66, .8 * (ne if n > 0 else math.sin(d * 5)), .1, 1 if not 1.55 < d < 1.65 else .1); Z = np.stack([np.linspace(-65, 65, 11) + g[0] + 35 + m * .2, g[1] + 15 + 11 * np.where(np.arange(11) % 2, 1, -1)], 1); linea(c, Z, 8)
        cerrar(t, fl=destello(d, .04)); letra("NO", 240, 270, 520, pop(t - 42.42) * (1 + .03 * math.sin(t * 20)), -.2, sale(t, 43.95, 44.1), dentro="#FFFFFF"); letra("shhh", 120, 830, 1190, pop(t - 43.0), .15 + .05 * math.sin(t * 8), dentro="#FFFFFF", fuera="#5B3FA8"); return
    e = t - 44.1; g = t - GRITA; gr = g > 0; ai = ss(.55, 1.3, e) * (not gr); fondo(lz, c1=mez(hx("#2FB7D6"), ROJO, gr * .9), c2=mez(hx("#7A4FD0"), hx("#7A1F6D"), gr * .9), c3=AMA if gr else BLA, t=t, modo=1. if gr else 0., giro=t * 2, ce=(0, 0)); zf = ss(46.35, 47.25, t); z = (.80 + .10 * ss(0, 1.2, e) + .10 * (1 - math.exp(-max(0, g) * 5))) * math.exp(3.6 * zf ** 1.5); mou = 118.; c = Cam(0, mou * zf ** .4 if zf > 0 else 0, z, .06 * math.sin(e * 2) * (1 - zf))
    r1 = np.sqrt((_an * s0) ** 2 + 230 ** 2) * (1 - .05 * ai) + (26 * np.sin(g * 26 - _an * 1.4) if gr else 0); te = 5 * gr; P = np.stack([np.cos(_aa) * r1 + np.sin(t * 61 + k * 2.1) * te, np.sin(_aa) * r1 + np.cos(t * 53 + k) * te], 1); Q = c(P); bo = np.clip(.75 + .25 * np.sin(t * 30 + k), 0, 1) if gr else .12 * ai; q = np.interp(_an, [1, 9], [0, .12]); bo = bo * np.clip((g - q) * 14, 0, 1) if gr else bo
    bichos(lz, Q[:, 0], Q[:, 1], s0 * .48 * z * (1 + .07 * ai), c.g + .10 * np.sin(t * 5 + k), 1, 1 + .1 * gr, .55 * gr, bo, 0 if gr or e > .5 else -np.cos(_aa), 0, 0, k * .37 % 1)
    h = c([(0, 0)])[0]; bichos(lz, [h[0] + 6 * gr * math.sin(t * 70) * (1 - zf)], [h[1]], [285 * z * (1 + .10 * ai + .06 * (rebote(g, 20, 4) if gr else 0))], .04 * math.sin(t * 5) * (1 - zf), [1 + .06 * ai], [1 - .03 * ai], .6 * gr, [.96 * min(1, g * 12) if gr else .1 * ai], 0, 0, 0, [0]); osc = ss(46.95, 47.3, t)
    cerrar(t, sac=.012 * gr * (1 - zf), vel=.6 * gr * (1 - zf), fl=(.10, .063, .22, osc) if osc > 0 else destello(e, .04) if not gr else destello(g, .05)); letra("¡AAAH!", 200, 540, 400, pop(g) * (1 + .1 * max(0, g)) * (1 + 1.6 * zf), -.07 + .02 * math.sin(t * 60), sale(t, 46.6, 46.9), dentro="#FFFFFF")


PL = [(A, plano_aire), (CAL, plano_calor), (SOLT, plano_sol), (INF, plano_infla), (CIU, plano_ciudad), (DUDA, plano_duda), (LARGO, plano_largo), (CONT, plano_contar), (NO, plano_final)]


def cuadro(t):
    if t < A:
        x = D.cuadro(t)
        if t > A - .14: k = ss(A - .14, A, t); x = (x * (1 - k) + np.array([255, 247, 214]) * k).astype("u1")
        return x
    [p for a, p in PL if t >= a - 1e-6][-1](t); E.subtitulo(t); return np.frombuffer(E.sal.read(components=3), "u1").reshape(H, W, 3)[::-1]


if __name__ == "__main__" and sys.argv[1] == "prueba":
    import time
    for x in sys.argv[3:]: a = time.time(); Image.fromarray(cuadro(float(x))).resize((540, 960)).save(f"{sys.argv[2]}/{float(x):05.2f}.jpg", quality=90); print(x, round(time.time() - a, 2), end=" ", flush=True)
elif __name__ == "__main__" and sys.argv[1] == "tramo":
    import subprocess; q0, q1 = (round(float(x) * FPS) for x in sys.argv[3:5]); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "16M", "-bufsize", "32M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(cuadro(q / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
