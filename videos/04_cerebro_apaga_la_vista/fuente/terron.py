"""Corto "La humanidad en un terrón" en dibujo animado. Usa los personajes, carteles y cámara de corto.py.
python terron.py voz <narracion.wav> | prueba <carpeta> t... | tramo <mp4> desde hasta"""
import sys, os, math, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FPS, FIN, VEL = 30, 45.6, 1.07
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")
# momentos de la historia (segundos)
CHUPA, PLOP, ZVOS, CUERPO, CEL, ATO, UNO, EST, ZOOM, BAL, CAEP, LLEGAN, CRECE, LEVE = 2.45, 2.92, 4.35, 5.75, 6.85, 8.85, 10.15, 11.35, 12.45, 15.45, 16.15, 18.75, 20.85, 22.65
SACA, POP, JUNTA, TODOS, PLOP2, QUIEBRA, GRUA, ROMPE, PESA, KEO, FINAL, PESO, NO, METE = 24.3, 25.72, 26.3, 28.35, 30.6, 32.85, 33.1, 34.95, 35.6, 38.6, 41.2, 43.0, 44.0, 44.35
# (texto, desde y hasta en la grabación, momento en el corto)
VOZ = [("Más de 8.000 millones de personas...", .32, 2.97, .12), ("entran acá.", 3.59, 4.22, 2.98), ("Sí,", 4.98, 5.20, 4.10), ("vos también.", 5.75, 6.28, 4.50), ("Tu cuerpo está hecho de células.", 7.14, 9.03, 5.85), ("Y las células,", 9.65, 10.46, 8.02), ("de átomos.", 10.87, 11.51, 9.05),
       ("Si un átomo fuera un estadio...", 12.14, 14.0, 10.30), ("su núcleo sería una arvejita,", 14.54, 16.56, 12.45), ("en el medio.", 16.96, 17.55, 14.55), ("Pero esa arvejita tiene casi todo el peso.", 18.28, 20.86, 15.70), ("El resto es una nube de electrones:", 21.43, 23.58, 18.55), ("ocupa un montón de lugar,", 23.90, 25.57, 20.80), ("y no pesa casi nada.", 26.11, 27.41, 22.65),
       ("Ahora,", 28.57, 28.89, 24.40), ("sacá la nube.", 29.37, 30.28, 24.98), ("Y juntá solo los núcleos...", 30.95, 32.87, 26.35), ("de toda la humanidad.", 33.26, 34.51, 28.50), ("Te queda un terrón de azúcar.", 35.53, 37.19, 30.95), ("Eso sí:", 38.24, 38.63, 33.05), ("ni intentes levantarlo.", 39.12, 40.68, 33.65),
       ("Pesa 500 millones de toneladas.", 41.33, 44.08, 35.70), ("Como 80 pirámides de Keops.", 44.72, 46.79, 38.75), ("Porque se fue el espacio...", 47.86, 49.17, 41.35), ("pero el peso,", 49.99, 50.76, 43.00), ("no.", 51.56, 51.76, 43.98)]

if __name__ == "__main__" and sys.argv[1] == "voz":
    import wave, subprocess
    sr = 24000; g = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-af", f"atempo={VEL}", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); x = np.zeros(int(FIN * sr)); out = []
    for s, a, b, t in VOZ:
        a, b = a / VEL, b / VEL; q = g[max(0, int((a - .06) * sr)):int((b + .16) * sr)]; n = len(q); q = q * np.minimum(1, np.arange(n) / 300) * np.minimum(1, np.arange(n)[::-1] / 1800); i = int((t - .06) * sr); x[i:i + n] += q[:len(x) - i]
        p = s.split(); l = np.cumsum([0] + [len(w) + 1 + 5 * w.startswith(("8.", "500", "80")) for w in p]); l = l / l[-1] * (b - a); c = []
        for j, w in enumerate(p):
            if c and len(" ".join(v[0] for v in c) + " " + w) > 27: out.append(c); c = []
            c.append((w, t + l[j], t + l[j + 1]))
        out.append(c)
    # las frases cortas seguidas se muestran juntas
    for i in range(len(out) - 1, 0, -1):
        if out[i - 1][-1][0] in ("Sí,", "Ahora,", "sí:") and len(out[i]) < 4: out[i - 1:i + 1] = [out[i - 1] + out[i]]
    json.dump(out, open(f"{B}/terron_tiempos.json", "w"), ensure_ascii=False); x /= abs(x).max() / .95
    with wave.open(f"{B}/terron_voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32000).astype("<i2").tobytes())
    print([(c[0][1], " ".join(w[0] for w in c)) for c in out]); sys.exit()

import moderngl, gl, corto as K, escenas as E, dibujo as D
from gl import W, H
from PIL import Image
from corto import ss, hx, mez, pop, sale, rebote, trazo, forma, estrella, TINTA, lz, ORO, AMA, ROJO, NAR, TUR, VIO, BLA, fondo, cerrar, destello, Cam, pieza, linea, circ, letra, neo, loma
E.SUB[:] = [[tuple(w) for w in g] for g in json.load(open(f"{B}/terron_tiempos.json"))]; E._sub.clear()
VERDE, PASTO, PASTO2 = hx("#8EDB4A"), hx("#43B66B"), hx("#38A562")

# ------------------------------------------------------------ gente: cabezones con pelo, remera y brazos
_VS = """#version 330
in vec4 a,b,c,e; out vec2 q; flat out vec4 B,K,C; flat out float R; void main(){ int i=gl_VertexID; q=vec2((i&1)*2-1,1-(i&2))*1.62; R=a.z; B=b; K=c; C=e; vec2 p=vec2(q.x*b.x,-q.y*b.y); float s=sin(a.w),k=cos(a.w); p=a.xy+vec2(p.x*k-p.y*s,p.x*s+p.y*k)*a.z; gl_Position=vec4(p.x/540.-1.,1.-p.y/960.,0,1);}"""
_CARA = """
in vec2 q; flat in vec4 B,K,C; flat in float R; out vec4 o; const vec3 T=vec3(.10,.063,.22); float px; float h1(float n){return fract(sin(n*91.7+3.1)*43758.5);}
void cara(inout vec3 c,vec2 p,float es,float boca){ float x=px/es; c=mix(c,vec3(1.,.45,.50),.55*smoothstep(x,-x,length((vec2(abs(p.x),p.y)-vec2(.66,-.14))/vec2(1.25,.8))-.13));
 for(int s=-1;s<=1;s+=2){ vec2 e=p-vec2(float(s)*.34+K.x*.10,.14+K.y*.08); float ab=max(.08,1.-K.z); float r=.245+.05*boca; float l=length(e/vec2(1.,ab))-r; c=mix(c,T,smoothstep(x,-x,l-.05)); if(K.z>.9) c=mix(c,T,smoothstep(x,-x,l)); else c=mix(c,vec3(1.),smoothstep(x,-x,l)); if(l<0.&&K.z<=.9){ vec2 m=e-vec2(K.x,K.y)*.10; c=mix(c,T,smoothstep(x,-x,length(m)-r*(.62-.18*boca))); c=mix(c,vec3(1.),smoothstep(x,-x,length(m-vec2(-.05,.06))-.05)); } }
 vec2 m=p-vec2(K.x*.10,-.38+K.y*.05); if(boca<.08){ float bo=abs(length(m-vec2(0.,.16))-.24)-.035; if(m.y<.03) c=mix(c,T,smoothstep(x,-x,bo)); }
 else { vec2 z=vec2(.16+.22*boca,.05+.34*boca); vec2 y=m+vec2(0.,.08*boca); float l=(length(y/z)-1.)*min(z.x,z.y); c=mix(c,T,smoothstep(x,-x,l)); float le=length((y+vec2(0.,z.y*.75))/vec2(z.x*.8,z.y*.55))-1.; if(l<-.03) c=mix(c,vec3(1.,.40,.48),smoothstep(x,-x,le*.2)); } }
"""
_gen = gl.ctx.program(vertex_shader=_VS, fragment_shader="#version 330\n" + _CARA + """
float g,al; vec3 c; float seg(vec2 p,vec2 a,vec2 b,float r){ vec2 d=b-a; return length(p-a-d*clamp(dot(p-a,d)/dot(d,d),0.,1.))-r; } float caja(vec2 p,vec2 b,float r){ vec2 k=abs(p)-b+r; return length(max(k,0.))+min(max(k.x,k.y),0.)-r; }
void capa(float d,vec3 k){ c=mix(c,T,smoothstep(px,-px,d-g*.5)); c=mix(c,k,smoothstep(px,-px,d+g*.5)); al=max(al,smoothstep(px,-px,d-g*.5)); }
vec3 piel(float x){ return x<.22?vec3(1.,.83,.69):x<.45?vec3(.96,.71,.52):x<.65?vec3(.80,.53,.36):x<.83?vec3(.58,.36,.26):vec3(.42,.26,.21); }
vec3 ropa(float x){ return x<.15?vec3(1.,.31,.43):x<.30?vec3(1.,.60,.24):x<.45?vec3(1.,.84,.28):x<.60?vec3(.25,.85,.82):x<.75?vec3(.32,.55,.98):x<.88?vec3(.62,.42,.95):vec3(.98,.50,.74); }
vec3 pelo(float x){ return x<.35?vec3(.20,.12,.24):x<.60?vec3(.44,.24,.18):x<.75?vec3(.90,.42,.18):x<.88?vec3(.98,.80,.38):vec3(.80,.78,.88); }
void main(){ px=1.4/R; g=min(.13,max(3.2/R,.05)); c=vec3(0.); al=0.; float s=K.w; vec3 P=piel(h1(s*7.3)),V=ropa(h1(s*13.1)),Q=pelo(h1(s*23.7)); int t=int(h1(s*41.9)*6.); vec2 h=q-vec2(0.,.42); vec2 u=vec2(abs(q.x),q.y);
 if(R<5.){ float d=min(length(h)-.62,caja(q-vec2(0.,-.55),vec2(.36,.5),.2)); al=smoothstep(px,-px,d); c=q.y>.75?Q:q.y>-.1?P:V; o=vec4(c,1.)*al; return; }
 if(t==1) capa(caja(q-vec2(0.,.28),vec2(.72,.78),.45),Q); if(t==3) capa(length(q-vec2(0.,.60))-.82-.03*sin(atan(h.y-.18,h.x)*11.),Q); if(t==2) capa(length(q-vec2(0.,1.16))-.25,Q);
 capa(seg(u,vec2(.18,-.85),vec2(.19,-1.18),.13),vec3(.24,.18,.48));
 float si=q.x>0.?1.:-1.; float a=mix(-1.15,1.15,clamp(B.w+.18*sin(C.w+si*1.3)*step(.25,B.w),0.,1.2)); vec2 A=vec2(.33,-.36),M=A+.50*vec2(cos(a),sin(a)); capa(seg(u,A,M,.115),length(u-M)<.17?P:V);
 capa(caja(q-vec2(0.,-.60),vec2(.38,.36),.20),V*(q.x>.16?.86:1.)); 
 float he=length(h/vec2(1.,.94))-.62; capa(he,P*(length(h-vec2(-.10,.10))>.62?vec3(.88,.84,.94):vec3(1.)));
 if(t!=4){ float li=t==5?.30:.26+.07*sin(h.x*9.+s*30.)+.16*h.x*(t==0?1.:-.4); vec3 k=t==5?ropa(h1(s*61.)):Q; float d=max(length(h/vec2(1.,.94))-.67,li-h.y); capa(d,k); if(t==5) capa(length(q-vec2(0.,1.12))-.15,vec3(1.,.99,.95)); }
 if(he<0.) cara(c,h/.62-vec2(0.,-.14),.62,B.z); o=vec4(c,1.)*al; }""")
_bol = gl.ctx.program(vertex_shader=_VS, fragment_shader="#version 330\nuniform float t;\n" + _CARA + """
void main(){ px=1.4/R; float g=min(.10,max(5./R,.035)); int k=int(B.w+.5); float a=atan(q.y,q.x),l=length(q),f=K.w*40.; float d=l-.95; vec3 b=C.rgb,c=b; float al=1.;
 if(k==1) d=l-(.93+.045*sin(3.*a+f+t*1.6)+.025*sin(5.*a-f-t*2.1)); if(k==3) d=l-(.92+.035*sin(8.*a+f+t*2.)+.02*sin(5.*a-t*1.4)); float e=smoothstep(g+px,g-px,d); if(e<=.002) discard;
 if(k==0||k==2){ c=mix(b,b*vec3(.70,.66,.88),smoothstep(-px,px,length(q-vec2(-.20,.22))-.98)); c=mix(c,vec3(1.),.75*smoothstep(px,-px,length((q-vec2(-.46,.58))/vec2(1.5,.8))-.13)); if(C.w>.5) cara(c,q,1.,B.z); }
 if(k==1){ c=mix(b,b*vec3(.80,.70,.90),smoothstep(-px,px,d+.13)); c=mix(c,vec3(1.),.35*smoothstep(px,-px,abs(l-.70)-.02)*step(1.6,a)); for(int i=0;i<7;i++){ float z=float(i)*.9+f; vec2 p=vec2(cos(z+.2*sin(t+z)),sin(z+.2*sin(t+z)))*(.68+.06*sin(z*3.)); float m=length((q-p)/vec2(1.5,.9))-.075; c=mix(c,b*vec3(.62,.50,.80),smoothstep(px,-px,m)); }
  vec2 n=(q-vec2(.04*sin(t+f),.03*cos(t*1.3+f)))/.50; float m=length(n)-1.; c=mix(c,T,smoothstep(px,-px,(m-.07)*.5)); c=mix(c,vec3(.56,.40,.95),smoothstep(px,-px,m*.5)); if(m<0.) cara(c,n,.5,B.z); }
 if(k==3){ al=.50+.14*step(l,.66)+.14*step(l,.36); c=mix(b,vec3(1.),.10*step(l,.66)+.10*step(l,.36)); vec2 p=q*8.5+f; vec2 id=floor(p); float tk=floor(t*9.); float h=fract(sin(dot(id,vec2(12.98,78.23))+tk*1.7)*43758.5); vec2 jj=vec2(fract(h*17.),fract(h*31.))-.5; if(h>.42+.50*l&&l<.88){ float m=length(fract(p)-.5-jj*.4)-.20; float w=smoothstep(px*9.,-px*9.,m); c=mix(c,vec3(1.,1.,.92),w); al=mix(al,1.,w); } if(C.w>.5&&C.w<1.5&&l<.95){ vec3 z=c; cara(z,q*1.55,.65,B.z); if(distance(z,c)>.02){ c=z; al=1.; } } }
 float bo=smoothstep(-px,px,d); c=mix(c,T,bo); al=mix(al,1.,bo); o=vec4(c,1.)*e*al*K_AL; }""".replace("K_AL", "clamp(C.w>1.5?C.w-2.:1.,0.,1.)"))


def _inst(prog, cols):
    n = max(np.size(k) for k in cols); v = np.zeros((n, 16), "f4")
    for i, k in enumerate(cols): v[:, i] = k
    r = np.maximum(v[:, 2], 1e-3) * 1.7 * np.maximum(v[:, 4], v[:, 5]); v = v[(v[:, 2] > .8) & (v[:, 0] > -r) & (v[:, 0] < W + r) & (v[:, 1] > -r) & (v[:, 1] < H + r)]
    if not len(v): return
    b = gl.ctx.buffer(v.tobytes()); va = gl.ctx.vertex_array(prog, [(b, "4f 4f 4f 4f/i", "a", "b", "c", "e")]); lz.use(); D._alfa(); va.render(moderngl.TRIANGLE_STRIP, 4, instances=len(v)); gl.ctx.disable(moderngl.BLEND); va.release(); b.release()


def gente(x, y, r, seed, t=0., rot=0., sx=1., sy=1., boca=0., brazos=0., mx=0., my=0., par=0.): _inst(_gen, (x, y, r, rot, sx, sy, boca, brazos, mx, my, par, seed, 0, 0, 0, t * 9 + np.asarray(seed) * 50))
def bolas(tipo, x, y, r, col, t=0., cara=1., rot=0., sx=1., sy=1., boca=0., mx=0., my=0., par=0., fase=0., al=None):
    """tipo: 0 átomo, 1 célula, 2 arveja, 3 nube de electrones. La nube con cara no admite `al`."""
    col = np.atleast_2d(np.asarray(col, float)); _bol["t"].value = t; _inst(_bol, (x, y, r, rot, sx, sy, boca, tipo, mx, my, par, fase, col[:, 0], col[:, 1], col[:, 2], cara if al is None else 2 + np.clip(al, 0, 1)))


pestan = lambda t, k: (np.sin(t * 2.3 + k * 1.7) > .97) * 1.
ONDA = gl.Pase("""uniform sampler2D a,b; uniform vec2 ce; uniform float r; void main(){ vec2 p=vec2(uv.x*1080.,(1.-uv.y)*1920.)-ce; float an=atan(p.y,p.x); float d=length(p)-r*(1.+.03*sin(an*9.+r*.01)); vec4 c=d<0.?texture(b,uv):texture(a,uv); c.rgb=mix(c.rgb,vec3(1.,.99,.95),smoothstep(17.,15.,abs(d))); c.rgb=mix(c.rgb,vec3(.10,.063,.22),smoothstep(9.,7.,abs(abs(d)-21.))); o=c; }""")
_ta, _tb = gl.lienzo(), gl.lienzo()


def iris(t, fa, fb, r, ce=(540, 960)):
    """Entra en el plano siguiente por un agujero redondo."""
    if r <= 0: return fa(t)
    if r > 1500: return fb(t)
    fa(t); gl.copia(_ta, dict(a=lz.color_attachments[0])); fb(t); gl.copia(_tb, dict(a=lz.color_attachments[0])); ONDA(lz, dict(a=_ta.color_attachments[0], b=_tb.color_attachments[0]), ce=ce, r=r)


# ------------------------------------------------------------ multitud: la misma red en el planeta y adentro del terrón
_L = np.array([(i + (j % 2) * .5, j * .84) for j in range(-30, 31) for i in range(-26, 27)], float); _rl = np.random.default_rng(4); _L += _rl.normal(size=_L.shape) * .07 * (np.hypot(_L[:, 0], _L[:, 1]) > .3)[:, None]
_sd = (np.arange(len(_L)) * .618034) % 1; _yo = int(np.argmin(np.hypot(_L[:, 0], _L[:, 1]))); _sd[_yo] = .3305; RG = 13.; _kk = np.arange(len(_L))
_az = _rl.random(len(_L)); MAR, TIERRA = hx("#3FA9F0"), hx("#56C98A")


def multitud(c, P, r, t, k, boca, brazos, esc=1., my=0.):
    o = np.argsort(P[:, 1], kind="stable"); P, k = P[o], k[o]; r = np.broadcast_to(r, (len(o),))[o]; Q = c(P); s = .05 * np.sin(t * 9 + k * 1.3); ab = pestan(t, k) * (k != _yo); bo = np.broadcast_to(boca, (len(o),))[o]; br = np.broadcast_to(brazos, (len(o),))[o]
    gente(Q[:, 0], Q[:, 1] - np.abs(np.sin(t * 7 + k * 2.1)) * .10 * r * c.z * (br > .3), r * c.z, _sd[k], t, c.g + .05 * np.sin(t * 5 + k), 1 + s, 1 - s, bo, br, .5 * np.sin(t * .9 + k) * (k != _yo), my, ab)


def globo(c, t, enc=1., giro=0., boca=None, brazos=None, polvo=0.):
    """El planeta lleno de gente. enc: cuánto se achicó; polvo: 0 a 1, parte de la gente que ya es sólo núcleos."""
    P = _L - (giro, 0); r = np.hypot(P[:, 0], P[:, 1]); th = r / RG; v = th < 1.42; P, th, r, k = P[v], th[v], r[v], _kk[v]; X = P * (RG * np.sin(th) / np.maximum(r, 1e-6))[:, None] * enc; e = .55 + .45 * np.cos(th)
    pieza(c, circ(0, 0, (RG + .25) * enc, 90), MAR, 9 / c.z); 
    for i, (x, y, q) in enumerate(((-6, -5, 4.4), (-3, 3.5, 3.6), (5, -6.5, 3.9), (6.5, 2, 4.6), (0, 9.5, 2.4))): pieza(c, np.array([(x + q * (1 + .18 * math.sin(3 * a + i) + .1 * math.sin(5 * a + 2 * i)) * math.cos(a), y + q * .9 * (1 + .18 * math.cos(4 * a + i)) * math.sin(a)) for a in np.linspace(0, 6.283, 40, endpoint=False)]) * enc, TIERRA, 0)
    bo = np.where(k % 3 == 0, .55, .12) if boca is None else boca; br = np.where(k % 4 == 0, 1., .1) if brazos is None else brazos
    es = _az[k] < polvo; m = ~es
    if m.any(): multitud(c, X[m], .50 * e[m] * enc ** .8, t, k[m], np.broadcast_to(bo, k.shape)[m], np.broadcast_to(br, k.shape)[m])
    if es.any(): Q = c(X[es]); bolas(2, Q[:, 0], Q[:, 1], np.maximum(.17 * c.z * enc ** .5, 3.4), VERDE, t, cara=0.)


_gr = np.random.default_rng(9); GRANO = _gr.uniform(-.47, .47, (70, 2)); GRANO_T = _gr.uniform(0, 1, (70, 3))
def cubo(c, x, y, s, t, sx=1., sy=1., boca=.12, brazos=.05, adentro=hx("#CFC4F5"), my=0.):
    """Terrón con toda la humanidad adentro. (x, y): centro del borde de abajo de la cara de adelante."""
    w, h = s * sx, s * sy; dx, dy = .27 * w, -.24 * h; F = np.array([(x - w / 2, y), (x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y)]); d = np.array([dx, dy])
    pieza(c, np.array([F[3], F[2], F[2] + d, F[3] + d]), hx("#B3A4EA"), 9); pieza(c, np.array([F[1], F[2], F[2] + d, F[1] + d]), hx("#FFFDF7"), 9); pieza(c, F, hx("#F1EBFF"), 9)
    for i, (a, b) in enumerate(GRANO):
        u, k, q = GRANO_T[i]; z = s * (.012 + .012 * u)
        if i % 2: p = F[1] + (F[2] - F[1]) * (a + .5) + d * (b + .5); col = hx("#DDD2FA") if q < .6 else (1, 1, 1)
        else: p = F[3] + d * (a + .5) + (F[2] - F[3]) * (b + .5); col = hx("#9785D6") if q < .6 else hx("#D9CFF8")
        pieza(c, p + z * np.array([(-1, -.6), (.8, -1), (1, .7), (-.7, 1)]), col, 0)
    m = .455; I = np.array([(x - w * m, y - h * (.5 - m)), (x - w * m, y - h * (.5 + m)), (x + w * m, y - h * (.5 + m)), (x + w * m, y - h * (.5 - m))]); pieza(c, I, adentro, 0)
    u = s / 11.6; v = (abs(_L[:, 0]) < 4.85) & (_L[:, 1] > -4.35) & (_L[:, 1] < 4.75); P = _L[v] * u * (sx, sy) + (x, y - h * .5); multitud(c, P, .50 * u, t, _kk[v], boca, brazos, my=my)
    for i, (a, b) in enumerate(GRANO[:44]):     # azúcar en el borde de la ventana
        L = i % 4; r = (i * .618) % 1 - .5; e = .455 * (-1) ** (L % 2); p = np.array([x + w * (e if L < 2 else r * .92), y - h * .5 + h * (r * .92 if L < 2 else e)]); z = s * (.012 + .013 * GRANO_T[i, 0]); pieza(c, p + z * np.array([(-1, -.7), (.8, -1), (1, .8), (-.8, 1)]), (1, 1, 1) if i % 3 else hx("#DDD2FA"), 0)


def dedo(c, x, y, a, t, dob=0.):
    """Mano con el índice para arriba; (x, y): punta del dedo; a: ancho."""
    P, S = hx("#FFB98A"), hx("#E58F68"); y = y + dob; f = lambda L: np.array(L, float) * a + (x, y)
    q = lambda x0, y0, x1, y1, r: np.vstack([circ(x1 - r, y1 - r, r, 10, 0, math.pi / 2), circ(x0 + r, y1 - r, r, 10, math.pi / 2, math.pi), circ(x0 + r, y0 + r, r, 10, math.pi, 1.5 * math.pi), circ(x1 - r, y0 + r, r, 10, 1.5 * math.pi, 2 * math.pi)])
    pieza(c, f(q(-1.0, 2.6, 2.2, 6.5, .7)), P, 10); pieza(c, f(q(-.5, 0, .5, 3.9, .5)), P, 10); pieza(c, f(q(-.44, 2.5, .43, 4.0, .3)), P, 0)
    for i in range(3): pieza(c, f(q(.50 + .62 * i, 2.15 + .13 * i, 1.16 + .62 * i, 3.75, .32)), P, 10)
    pieza(c, f(q(-.75, 3.2, 1.7, 4.05, .42)), P, 10); linea(c, f([(-.25, 1.52), (0, 1.58), (.27, 1.51)]), 8, S); linea(c, f([(-.2, 1.68), (0, 1.73), (.2, 1.68)]), 6, S); linea(c, f(circ(0, .5, .39, 14, 3.5, 4.4)), 13, hx("#FFD9BC"))


# ------------------------------------------------------------ planos
def plano_gancho(t):
    d = t; k = ss(CHUPA, PLOP, t) ** 1.6; lg = math.log(212) + (math.log(33) - math.log(212)) * (1 - math.exp(-d * 1.55)) * 1.02; z = math.exp(lg); fondo(lz, c1=hx("#1A1552"), c2=hx("#7A3FA6"), c3=BLA, t=t, modo=2.)
    yd = 760 + 900 * (1 - ss(CHUPA - .05, PLOP - .02, t)); e = t - PLOP
    if t < PLOP:
        c = Cam(0, 0, z, .05 * math.sin(t * 1.3) + 5 * k ** 2)
        if t > CHUPA - .05: u = Cam(0, 0, 1.); dedo(u, 0, yd - 960, 440, t)
        if k > 0: c.c = c.c - np.array([0, -200 * k]) @ c.m / c.z ** 2
        globo(c, t, max(.03, 1 - .97 * k), giro=1.1 * t * ss(.3, 1.5, t), boca=np.where(True, .9, .9) if k > .02 else None, brazos=1. if k > .02 else None); cerrar(t, vel=.8 * k + max(0, .7 - d * 2.2), fl=(1, .97, .84, max(ss(PLOP - .07, PLOP, t) * .8, 0)))
        n = 8e9 * min(1, ss(.05, 1.45, t) ** .6 + .02); s = f"{int(n / 1e6) * 1000000 if n < 7.99e9 else 8000000000:,}".replace(",", "."); f = t - 1.4
        letra(s, 128, 540, 330, pop(t + .3) * (1 + .12 * (rebote(f, 20, 5) if f > 0 else 0)), -.03, sale(t, CHUPA + .05, CHUPA + .2), dentro="#FFFFFF", fuera="#2D7FE0"); return
    zo = ss(ZVOS, CUERPO - .02, t); u = 330 / 11.6; lz_ = math.log(1.42 + .05 * e) * (1 - zo) + math.log(13.) * zo; z = math.exp(lz_); fy = ss(0, .55, zo); c = Cam(0, (-215) * (1 - fy) + (-200 - 165 + 1.5 * u * 0) * fy, z, (.05 * math.sin(e * 2.2)) * (1 - zo)); q = rebote(e, 17, 4.2)
    fondo(lz, c1=hx("#2FB7D6"), c2=hx("#7A4FD0"), c3=BLA, t=t, modo=1., giro=t * .6, ce=tuple(c([(0, -330)])[0] - (540, 960))); dedo(c, 0, -200, 440, t, 26 * q); cubo(c, 0, -200 + 22 + 26 * q, 330, t, 1 + .30 * q, 1 - .34 * q, boca=.15 + .6 * math.exp(-e * 1.4), brazos=.9 * (e > .35) * (_ix_v() % 3 == 0) if zo == 0 else np.where(_ix_v() == _yo, .95, .05), my=0.)
    for i in range(10):                 # chispas de azúcar
        a = -.3 - 2.5 * i / 9; r = 230 + 420 * (1 - math.exp(-e * 5)); g = 520 * e * e; p = np.array([r * math.cos(a), -340 + r * math.sin(a) + g]); s = 17 * sale(e, .3, .8)
        if s > .5: pieza(c, p + s * np.array([(-1, -1), (1, -1), (1, 1), (-1, 1)]) @ np.array([[math.cos(e * 9 + i), -math.sin(e * 9 + i)], [math.sin(e * 9 + i), math.cos(e * 9 + i)]]), (1, 1, 1), 5)
    cerrar(t, sac=.022 * math.exp(-e * 7), vel=.8 * zo * (1 - zo) * 2, fl=destello(e, .06)); letra("¡PLOP!", 210, 540, 290, pop(e - .02) * (1 + .04 * e), -.07 + .03 * math.sin(e * 30) * math.exp(-e * 3), sale(e, 1.05, 1.25))
    v = t - 4.62
    if v > 0: letra("¡VOS!", 230, 540, 480, pop(v) * (1 + .05 * math.sin(t * 14)), -.06, dentro="#FFE14D"); 


def _ix_v():
    v = (abs(_L[:, 0]) < 4.85) & (_L[:, 1] > -4.35) & (_L[:, 1] < 4.75); return _kk[v]


def d_cuerpo(t):
    d = t - CUERPO; k = ss(CEL - .35, CEL + .35, t); fondo(lz, c1=hx("#FF9A5A"), c2=hx("#C2508F"), c3=AMA, t=t, modo=1., giro=t * .7, ce=(0, -60)); s = .03 * math.sin(t * 7); q = 1 + .10 * rebote(d, 16, 5); z = math.exp(1.5 * k); y = 900 + (900 - 1165) * (z - 1)
    loma(Cam(0, 0, 1), 480 + 700 * (z - 1), 14, .004, 1., hx("#7A3FA6")); gente(540, y, 440 * q * z, _sd[_yo], t, .03 * math.sin(t * 4), 1 + s, 1 - s, .5 if 5.95 < t < 6.6 else .1, 1. - .8 * ss(6.3, 6.6, t), 0, -.9 * ss(6.4, 6.7, t), 1. * (abs(t - 6.25) < .05))


_hx = np.array([(i + (j % 2) * .5, j * .87) for j in range(-7, 8) for i in range(-5, 6)], float); _hr = np.random.default_rng(3).random((len(_hx), 4)); _hx += (_hr[:, :2] - .5) * .10
ROSAS = np.array([hx("#FF9FB8"), hx("#FFB59A"), hx("#FF8FA8"), hx("#FFC2C8")])
def d_celulas(t):
    d = t - CEL + .3; k = ss(ATO - .35, ATO + .4, t); z = 330 * (.45 + .55 * (1 - math.exp(-max(0, d) * 2.6)) + .05 * d) * math.exp(1.7 * k); c = Cam(0, 0, 1., .10 * math.sin(d * .9)); fondo(lz, c1=hx("#B0305E"), c2=hx("#7A1F6D"), c3=ROJO, t=t, modo=0.); n = np.arange(len(_hx)); P = _hx * z + np.stack([np.sin(t * 2 + n), np.cos(t * 1.7 + n * 1.3)], 1) * .02 * z; Q = c(P); la = .035 * np.sin(t * 6 + n * 1.1)
    ce = n == int(np.argmin(np.hypot(*_hx.T))); bolas(1, Q[:, 0], Q[:, 1], z * .515, ROSAS[n % 4], t, sx=1 + la, sy=1 - la, boca=np.where(n % 4 == 1, .5, .1), mx=np.where(ce, 0, -np.sign(P[:, 0]) * .7), my=np.where(ce, 0, np.sign(P[:, 1]) * .6), par=pestan(t, n), fase=_hr[:, 2])


_mr = np.random.default_rng(21); _mol = []
for i in range(46):
    c0 = np.array([_mr.uniform(-6, 6), _mr.uniform(-10, 10), _mr.uniform(2.6, 13)]); a = _mr.uniform(0, 6.28); _mol.append((c0, a, i % 3))
ELEM = [(hx("#6C5BC8"), .62), (hx("#FF4F6D"), .60), (hx("#FFF6EC"), .40), (hx("#4F8CFF"), .60)]   # carbono, oxígeno, hidrógeno, nitrógeno
FORMA = [[(1, 0, 0), (2, .82, -.55), (2, -.82, -.55)], [(0, -.55, 0), (0, .55, .2), (2, -1.1, .75), (2, -1.2, -.6), (1, 1.35, -.45)], [(3, 0, 0), (2, .85, .3), (2, -.75, .5), (0, -.1, -1.0)]]
def d_atomos(t):
    d = t - ATO + .3; av = 1.6 * (1 - math.exp(-d * 3)) + .55 * d; k = ss(UNO - .3, UNO + .25, t); fondo(lz, c1=hx("#1D2A7A"), c2=hx("#3F8FC8"), c3=BLA, t=t, modo=0.); L = []
    for c0, a, f in _mol:
        z = c0[2] - av
        if z < .9 or (math.hypot(c0[0], c0[1]) < 1.5): continue
        L.append((z, c0[0], c0[1], a + .5 * t * (1 if f else -1), f, 1.))
    L.append((2.7, 0, 0, .15 * math.sin(t * 2) + .5, 0, 1.))
    for z, x, y, a, f, _ in sorted(L, reverse=True):
        F = 900 / z * (1 + 1.5 * k * (z == 2.7)); g, s = math.cos(a), math.sin(a); M = [(e, 540 + F * (x + (u * g - v * s) * .8), 960 - 60 + F * (y + (u * s + v * g) * .8)) for e, u, v in FORMA[f]]
        for m in M[1:]: Q = np.array([M[0][1:], m[1:]]); trazo(lz, Q, np.full(2, F * .10 + 6), TINTA); trazo(lz, Q, np.full(2, F * .10), hx("#CFE9FF"))
        for j, (e, X, Y) in enumerate(M[1:] + M[:1]): bolas(0, X, Y, F * ELEM[e][1] * .8, ELEM[e][0], t, boca=.45 if j % 2 else .1, my=-.1, par=1. * (math.sin(t * 2.2 + x * 3 + j) > .97), rot=.1 * math.sin(t * 5 + j))


def plano_adentro(t):
    if t < CEL - .15: iris(t, d_cuerpo, d_celulas, 0)
    elif t < ATO - .15: iris(t, d_cuerpo, d_celulas, 1700 * ss(0, 1, (t - CEL + .15) / .55) ** 1.5 + 1, (540, 1010))
    else: iris(t, d_celulas, d_atomos, 1700 * ss(0, 1, (t - ATO + .15) / .5) ** 1.5 + 1, (540, 930))
    cerrar(t, vel=.55 * math.exp(-((t - CEL - .1) / .25) ** 2) + .55 * math.exp(-((t - ATO - .1) / .25) ** 2), fl=destello(t - CUERPO, .05)); letra("CÉLULAS", 170, 540, 380, pop(t - 7.3), -.05 + .02 * math.sin(t * 8), sale(t, 8.55, 8.75), dentro="#FFFFFF"); letra("ÁTOMOS", 190, 540, 380, pop(t - 9.22), .05 + .02 * math.sin(t * 8), dentro="#FFFFFF", fuera="#2D7FE0")


# el estadio está en metros y la arveja mide 7 mm: el zoom es a escala real
RO, AP, RPEA, ZF = 125., .66, .0035, 190 / .0035
pasto = gl.Pase(gl.RUIDO + """uniform float z,w; uniform vec2 ce; void main(){ vec2 p=(vec2(uv.x*1080.,(1.-uv.y)*1920.)-ce)/z; float L=log2(z/90.); float k=floor(L),f=L-k; vec3 c=vec3(.263,.714,.420); float s=0.; for(int i=0;i<3;i++){ float e=k-float(i)+1.; float a=i==0?f:i==1?1.:1.-f; float n=n2(p*exp2(e)*5.+e*7.); s+=a*(step(.56,n)-step(n,.44)); } c+=s*vec3(.055,.075,.035); o=vec4(c,1.);}""")
_ang = [np.arange(n) * 2 * math.pi / n + i * .3 for i, n in enumerate((88, 98, 108, 118, 128))]


def d_uno(t, al=1., z=4.):
    d = t - UNO; R = 125 * z * (.96 + .04 * math.sin(t * 3)); bolas(3, 540, 860, R * pop(d + .35, 12) if t < EST else R, TUR, t, cara=0., fase=.2, al=al); pea = 30 * (1 + .1 * math.sin(t * 8)); al > .5 and bolas(2, 540, 860, pea, VERDE, t, boca=.2)


def plano_estadio(t):
    k = ss(ZOOM, 14.4, t); z = math.exp(math.log(4.) * (1 - k) + math.log(ZF) * k) * (1 + .06 * ss(14.3, 15.5, t)); c = Cam(0, 100 / z, z, .06 * math.sin((t - EST) * 1.1) * (1 - k)); e = t - EST
    if t < EST:
        d = t - UNO; fondo(lz, c1=hx("#1D2A7A"), c2=hx("#7A3FA6"), c3=BLA, t=t, modo=2.); d_uno(t); 
        if d < .35: iris_u = 1700 * ss(0, 1, (d + .05) / .4) ** 1.5; iris(t, d_atomos, lambda t: (fondo(lz, c1=hx("#1D2A7A"), c2=hx("#7A3FA6"), c3=BLA, t=t, modo=2.), d_uno(t)), iris_u + 1, (540, 900))
        cerrar(t); letra("1 ÁTOMO", 150, 540, 270, pop(d - .35), -.04, dentro="#FFFFFF", fuera="#2D7FE0"); return
    if z < 48:
        q = pop(e + .03, 15); C = Cam(0, 100 / z, z * max(.01, q), c.g); el = lambda r, dy=0.: circ(0, dy, r, 90, ry=r * AP); fondo(lz, c1=hx("#2A2380"), c2=hx("#B34A96"), c3=hx("#FFD9F0"), t=t, modo=1., giro=t * .3, ce=(0, -100)); w = 8 / z
        pieza(C, el(RO + 5, 22), hx("#4A3AA8"), w); pieza(C, el(RO + 5), hx("#8E7CF0"), w); 
        for r, col in ((RO, "#5B3FA8"), (108, "#6C4FC0"), (88, "#5B3FA8"), (68, "#FFD25A"), (65.5, "#2F8F58")): pieza(C, el(r), hx(col), w * .8)
        x, y = 52, 34 * AP; pieza(C, [(-x, -y), (x, -y), (x, y), (-x, y)], PASTO, w * .5, BLA)
        for i in range(0, 8, 2): a = -x + i * 13; pieza(C, [(a, -y), (a + 13, -y), (a + 13, y), (a, y)], hx("#52C67C"), 0)
        l = .7; linea(C, [(-x, -y), (x, -y), (x, y), (-x, y), (-x, -y)], l, BLA); linea(C, [(0, -y), (0, y)], l, BLA); v = el(9.15); linea(C, np.vstack([v, v[:1]]), l, BLA)
        for s in (-1, 1): linea(C, [(s * x, -13), (s * (x - 16), -13), (s * (x - 16), 13), (s * x, 13)], l, BLA)
        T = [(r, a, i) for i, (r, A) in enumerate(zip((119, 111, 98, 90.5, 77), _ang)) for a in A]; r, a, i = np.array(T).T; P = np.stack([r * np.cos(a), r * np.sin(a) * AP - 1.5], 1); n = np.arange(len(P)); ola = np.exp(-(np.angle(np.exp(1j * (a - t * 3.6))) / .42) ** 2); o = np.argsort(P[:, 1]); Q = C(P)[o]; k_ = n[o]
        gente(Q[:, 0], Q[:, 1] - 3.2 * C.z * ola[o], 3.5 * C.z, (k_ * .618) % 1, t, C.g, 1, 1, .1 + .7 * ola[o], .05 + ola[o], -np.cos(a[o]) * .8, np.sin(a[o]) * .6 * (np.sin(a[o]) > 0), pestan(t, k_))
        if e < 1.15: d_uno(t, .75 * sale(e, .1, 1.1), z=4. * 1.0)
    else: 
        p = c([(0, 0)])[0]; pasto(lz, z=z, ce=tuple(p))
        if z > 6000:                    # briznas de pasto, 5 mm de ancho y 2 a 3 cm de alto
            r = np.random.default_rng(7); w = 8 * min(1, (z / ZF) ** .7) / z; X = np.linspace(-.3, .3, 260); so = .06 * (1 - ss(6000, 17000, z))
            for i in range(45): x = ((i + 22) % 45 - 22) * .0062 + r.normal() * .001; h = r.uniform(.018, .032); s = .003 * math.sin(t * 2.4 + i); b = .0026; y0 = .006 + so; pieza(c, [(x - b, y0), (x - b * .7 + s * .4, y0 - h * .55), (x + s, y0 - h), (x + b * .7 + s * .4, y0 - h * .55), (x + b, y0)], (hx("#2F9A5A"), hx("#5CCB7E"), hx("#48B86E"))[i % 3], w)
            Y = so + .0022 + .0007 * np.sin(X * 420) + .0004 * np.sin(X * 1100); pieza(c, np.vstack([np.stack([X, Y], 1), [(.3, .5), (-.3, .5)]]), hx("#2C8C52"), w, centro=(0, .2))
    p = c([(0, 0)])[0]; R = RPEA * z; f = t - 14.4
    if R > 1.2: R > 60 and bolas(0, p[0] + 10, p[1] + R * .95, R * .9, hx("#237A48"), t, cara=0., sy=.18); la = .07 * rebote(f + .1, 13, 3.5); bolas(2, p[0], p[1] - 30 * abs(math.sin(max(0, f) * 7)) * math.exp(-max(0, f) * 3), R, VERDE, t, boca=.45 * math.exp(-max(0, f - .1) * 2) if f > 0 else .2, sx=1 + la, sy=1 - la, mx=.7 * math.sin(f * 3) * (f > .4), my=.3, par=1. * (abs(f - .8) < .05))
    if z > 6000:
        r = np.random.default_rng(17); w = 8 * min(1, (z / ZF) ** .7) / z
        for i in range(44): x = ((i + 16) % 44 - 21.5) * .0064 + r.normal() * .001; h = r.uniform(.0125, .016) * (1.25 if abs(i - 5.5) > 1.6 else .75); s = .0015 * math.sin(t * 2.8 + i); b = .0028; y0 = .022 + so; pieza(c, [(x - b, y0), (x - b * .7 + s * .4, y0 - h * .6), (x + s, y0 - h), (x + b * .7 + s * .4, y0 - h * .6), (x + b, y0)], (hx("#69D98C"), hx("#48B86E"))[i % 2], w)
    if R < 40 and k > 0:                 # mira que marca dónde está
        for w, col in ((15, TINTA), (8, AMA)): v = circ(*p, 70 + 14 * math.sin(t * 16), 40); trazo(lz, np.vstack([v, v[:1]]), np.full(41, w * .6), col)
    cerrar(t, sac=.012 * math.exp(-e * 7), vel=1.1 * math.exp(-((t - 13.4) / .65) ** 2), fl=destello(e, .06)); letra("1 ESTADIO", 150, 540, 270, pop(e - .05), -.04, sale(t, 12.5, 12.7), dentro="#FFFFFF", fuera="#5B3FA8"); letra("NÚCLEO", 180, 540, 430, pop(t - 14.3), -.05 + .02 * math.sin(t * 8), fuera="#2F9A5A", dentro="#FFFFFF")


def plano_balanza(t):
    d = t - BAL; e = t - CAEP; n = t - LLEGAN; g = t - CRECE; lv = t - LEVE; th = -.24 * (1 - math.exp(-max(0, e) * 14)) * (1 + .35 * rebote(e, 16, 4)) if e > 0 else .20; th += .05 * rebote(n - .12, 18, 5) if n > .12 else 0; m = ss(20.8, 21.5, t) * sale(t, 22.5, 23.1); cz = 1 - .10 * m; c = Cam(0, 40, cz, .02 * math.sin(d))
    fondo(lz, c1=hx("#FFB347"), c2=hx("#E0527A"), c3=hx("#FFF1C9"), t=t, modo=1., giro=t * .4, ce=(0, -200)); loma(c, 420, 12, .004, 1., hx("#8E3A8A")); Lg = 400.; y0 = 250.; cs, sn = math.cos(th), math.sin(th); pt = lambda s, h: np.array([s * cs + h * sn, y0 + s * sn - h * cs])
    if t < 18.5: neo("B", 122 + d * 14, *c([(355 + 440 * ss(18.1, 18.45, t), 440)])[0], 310 * c.z, .03 * math.sin(d * 5))
    pieza(c, [(-95, 430), (0, y0 + 5), (95, 430)], VIO, 9); L = lambda a, b, h, k, col: pieza(c, [pt(a, h), pt(b, h), pt(b, k), pt(a, k)], col, 9)
    # la nube crece hasta ocupar todo
    if n > -.35:
        rn = 215 * (1 + .02 * math.sin(t * 5)); cr = ss(0, .75, g) if g > 0 else 0; re = ss(0, .6, lv) if lv > 0 else 0; rn = rn + (760 - rn) * cr * (1 + .06 * (rebote(g - .6, 12, 4) if g > .6 else 0)) * (1 - re) ; p = pt(300, 24) + (0, -205); ca = 1 - ss(-.35, 0, n); vue = max(0, lv - .5); q = np.array([p[0] - 140 * cr * (1 - re), p[1] - 620 * ca - 200 * cr * (1 - re) - 300 * vue ** 1.4 - 70 * re * abs(math.sin(lv * 5)) + 10 * math.sin(t * 3)]); Q = c([q])[0]; la = .06 * rebote(n, 14, 4) + .02 * math.sin(t * 6)
    L(-Lg, Lg, 0, 24, NAR); L(-Lg, -Lg + 210, 22, 36, BLA); L(Lg - 210, Lg, 22, 36, BLA); pieza(c, circ(0, y0 - 6, 24), AMA, 8)
    if n > -.35: bolas(3, Q[0], Q[1], rn * c.z, TUR, t, cara=1., sx=1 + la, sy=1 - la, boca=.6 if 0 < g < 1.2 else .1, mx=-.5, my=-.3 if g < 0 else 0, par=1. * (abs((t % 1.7) - 1) < .05), fase=.2)
    ya = 0 if e > 0 else -900 * (1 - (d / (CAEP - BAL)) ** 2); p = c([pt(-300, 36) + (0, -88 + ya)])[0]; q = rebote(e, 18, 5) if e > 0 else 0
    if d > .0: bolas(2, p[0], p[1], 98 * c.z, VERDE, t, sx=1 + .28 * q, sy=1 - .28 * q, boca=.8 if e < .15 else .1, mx=.8 * ss(18.5, 18.8, t), my=.4 * ss(18.5, 18.8, t), par=1. * (abs((t % 1.9) - .5) < .05), rot=.05 * math.sin(t * 4))
    if e > 0:
        for i in range(8): s = (-1) ** i; r = 60 + 330 * (1 - math.exp(-e * 6)) * (.5 + .07 * i); a = 26 * sale(e, .2, .6); a > 1 and pieza(c, circ(-330 + s * r, 400 - 60 * math.sin(min(1, e * 2) * 3) * (i % 3), a, 16), hx("#FFE3C2"), 6)
    cerrar(t, sac=.026 * math.exp(-max(0, e) * 6) * (e > 0), fl=destello(d, .05)); letra("99,9 %", 215, 540, 330, pop(t - 16.95) * (1 + .03 * math.sin(t * 9)), -.05, sale(t, 18.35, 18.55), fuera="#2F9A5A", dentro="#FFFFFF"); letra("DEL PESO", 120, 540, 510, pop(t - 17.5), -.05, sale(t, 18.35, 18.55), dentro="#FFFFFF", fuera="#2F9A5A")
    letra("ELECTRONES", 128, 540, 300, pop(t - 19.7), .03, sale(t, 20.75, 20.9), dentro="#FFFFFF", fuera="#1FA9A2"); letra("0,03 %", 190, 400, 330, pop(t - 22.95), .05 + .03 * math.sin(t * 5), dentro="#FFFFFF", fuera="#1FA9A2")


_gx = _hx * 205; _gi = np.argsort(np.hypot(*_gx.T)); _rk = np.empty(len(_gx), int); _rk[_gi] = np.arange(len(_gx))
def plano_saca(t):
    d = t - SACA; e = t - POP; fondo(lz, c1=hx("#1D2A7A"), c2=hx("#7A3FA6"), c3=BLA, t=t, modo=2. if t < JUNTA else 1., giro=t * .8, ce=(0, -60))
    if t < JUNTA:
        c = Cam(0, 100 - 0, 1 + .05 * d); p = c([(0, 0)])[0]; inf = .10 * ss(24.9, POP, t) * (1 + .3 * math.sin(t * 40))
        if e < 0: bolas(3, *p, 430 * pop(d + .1, 14) * (1 + inf), TUR, t, cara=0., fase=.2)
        q = rebote(e, 16, 4) if e > 0 else 0; bolas(2, *p, 58 * (1 + .5 * q + (.35 if e > 0 else 0)), VERDE, t, boca=.7 if 0 < e < .4 else .15, par=1. * (abs(d - .6) < .05), rot=.1 * math.sin(t * 6))
        if e > 0:
            r = 430 + 900 * e; al = sale(e, .1, .45)
            for i in range(16): a = i * math.pi / 8 + .1; u = np.array([math.cos(a), math.sin(a)]); s = np.array([p + u * r * .92, p + u * (r + 90)]); trazo(lz, s, np.array([13., 5]), TINTA, al); trazo(lz, s, np.array([8., 2]), TUR, al)
            for i in range(9): a = i * .7; s = 60 * sale(e, .1, .5); s > 2 and bolas(3, p[0] + (r * .75) * math.cos(a), p[1] + r * .75 * math.sin(a), s, TUR, t, cara=0., fase=i * .1)
        cerrar(t, sac=.018 * math.exp(-e * 8) if e > 0 else 0, fl=destello(d, .04) if e < 0 else destello(e, .05)); letra("¡POP!", 230, 540, 420, pop(e), -.08, dentro="#FFFFFF", fuera="#1FA9A2"); return
    j = t - JUNTA; c = Cam(0, 100, 1 + .04 * j, .08 * math.sin(j)); n = np.arange(len(_gx)); r = np.hypot(*_gx.T); tp = .10 + r * .00062; k = np.clip((j - .85 - r * .00022) / .55, 0, 1); k = k * k * (3 - 2 * k); a = _rk * 2.39996 + t * 1.2; F = np.stack([np.cos(a), np.sin(a)], 1) * (17 * np.sqrt(_rk))[:, None]; P = _gx * (1 - k)[:, None] + F * k[:, None]; Q = c(P); v = j < tp; ab = np.exp(-np.maximum(0, j - tp) * 10)
    m = (~v) & (ab > .05); m.any() and bolas(3, Q[m, 0], Q[m, 1], 100 * (1 + 1.2 * (1 - ab[m])), TUR, t, fase=n[m] * .1 % 1, al=ab[m] * .8)
    if v.any(): bolas(3, Q[v, 0], Q[v, 1], 100 * pop(j + .15), TUR, t, cara=0., fase=n[v] * .1 % 1)
    o = np.argsort(-_rk); bolas(2, Q[o, 0], Q[o, 1], 21, VERDE, t, boca=.3, my=.1); cerrar(t, fl=destello(j, .04), sac=.004 * ss(1.2, 2, j)); letra("SOLO NÚCLEOS", 108, 540, 300, pop(j - .75), -.03, dentro="#FFFFFF", fuera="#2F9A5A")


def plano_todos(t):
    d = t - TODOS; u = PLOP2 - TODOS; po = ss(.75, 1.55, d); k = ss(1.15, u, d) ** 1.5; te = 10 * k; fondo(lz, c1=hx("#1A1552"), c2=mez(hx("#7A3FA6"), hx("#E0527A"), k), c3=AMA if k > 0 else BLA, t=t, modo=1., giro=t * (.5 + 3 * k), ce=(0, -100)); c = Cam(0, 0, 34 * pop(d + .12, 14), .05 * math.sin(d * 2) + 2.5 * k ** 2); c.c = np.array([te * math.sin(t * 71) * k, 100 + te * math.cos(t * 63) * k]) / c.z; enc = 1 - .93 * k
    for i in range(26):                 # el espacio que se va
        s = d - .8 - i * .035
        if 0 < s < .8: a = i * 2.4; r = 380 + 900 * s; bolas(3, 540 + r * math.cos(a), 860 + r * math.sin(a), 70 * (1 - s * .6), TUR, t, fase=i * .13 % 1, al=.9 * sale(s, .3, .8))
    globo(c, t, enc, giro=6 + 1.3 * d, boca=.5 + .4 * (d > .7), brazos=1., polvo=po); cerrar(t, sac=.010 * k, vel=.7 * k, fl=destello(d, .04) if d < .5 else (1, .97, .84, .9 * ss(u - .10, u, d))); letra("¡TODOS!", 190, 540, 300, pop(t - 28.95), -.05, sale(t, 29.9, 30.1), dentro="#FFFFFF")


def cuchara(c, x, y, s, qu=0.):
    G, G2 = hx("#DCE6FF"), hx("#9FB0E8"); M = [(x + s * .62, y - .02 * s), (x + s * 1.1, y - .12 * s), (x + s * 2.6, y - .55 * s), (x + s * 2.6, y - .38 * s), (x + s * 1.1, y + .05 * s), (x + s * .62, y + .1 * s)]
    if qu <= 0: pieza(c, M, G, 9)
    pieza(c, circ(x, y, s * .78, 60, ry=s * .26), G, 9); pieza(c, circ(x, y + s * .02, s * .64, 60, ry=s * .17), G2, 6)


def plano_cuchara(t):
    e = t - PLOP2; b = t - QUIEBRA; q = rebote(e, 16, 4.2); ca = 1500 * max(0, b + .05) ** 1.8 * 4; hu = 30 * ss(1.4, QUIEBRA - PLOP2, e); vi = 6 * ss(1.5, 2.2, e) * math.sin(t * 60); c = Cam(0, 10, 1.02 + .05 * e, .03 * math.sin(e * 1.8)); fondo(lz, c1=hx("#2FB7D6"), c2=hx("#7A4FD0"), c3=BLA, t=t, modo=1., giro=t * .6, ce=(0, -100))
    y = 60 + 24 * q + hu + vi + ca * .8; cuchara(c, 0, y, 430, 0); cubo(c, -30, y + 40 * (1 - .3 * q), 380, t, 1 + .25 * q, 1 - .28 * q, boca=.15 + .6 * math.exp(-e * 1.5) + (.6 if b > -.25 else 0), brazos=np.where(_ix_v() % 3 == 0, .9, .05), my=0)
    f = ss(.75, 1.05, e) * (b < -.05)
    if f > 0:                           # regla: 1,3 cm de lado
        yy = y - 380 - 175; xa, xb = -30 - 190, -30 + 190; m = (xa + xb) / 2; w = 190 * f
        for g_, col in ((13, TINTA), (6, BLA)): linea(c, [(m - w, yy), (m + w, yy)], g_, col); linea(c, [(m - w, yy - 30), (m - w, yy + 30)], g_, col); linea(c, [(m + w, yy - 30), (m + w, yy + 30)], g_, col)
    cerrar(t, sac=.024 * math.exp(-e * 6) + .004 * ss(1.6, 2.2, e), fl=destello(e, .07)); letra("¡PLOP!", 220, 540, 300, pop(e - .02), -.09, sale(e, .55, .7)); letra("1,3 cm", 150, 520, 300, pop(e - .85), -.03, sale(b, -.1, 0), dentro="#FFFFFF", fuera="#5B3FA8")


_gt = np.random.default_rng(31); GRIETA = [(a, [_gt.uniform(-.25, .25) for _ in range(5)]) for a in np.linspace(.15, math.pi - .15, 9)]
def suelo(c, y, k, col=hx("#8A5AC8"), osc=hx("#6B3E9E"), cen=0.):
    """Piso con grietas que crecen con k."""
    pieza(c, [(-1500, y), (1500, y), (1500, y + 2200), (-1500, y + 2200)], osc, 10); pieza(c, [(-1500, y + 6), (1500, y + 6), (1500, y + 46), (-1500, y + 46)], col, 0)
    for a, z in GRIETA:
        P = [(cen + 60 * math.cos(a), y + 10)]; 
        for i, v in enumerate(z): b = a + v * 2.2; P.append((P[-1][0] + 120 * k * math.cos(b), P[-1][1] + 85 * k * abs(math.sin(b)) + 6))
        k > .02 and linea(c, P, np.linspace(15, 2, 6) * min(1, k * 2), TINTA)


def viga(c, a, b, an, n, col=ORO):
    a, b = np.array(a, float), np.array(b, float); d = (b - a); m = np.array([-d[1], d[0]]) / np.linalg.norm(d) * an / 2; z = np.array([a + d * i / n + m * (-1) ** i for i in range(n + 1)])
    for w, k in ((24, TINTA), (12, col)): linea(c, [a - m, b - m], w, k); linea(c, [a + m, b + m], w, k); linea(c, z, w * .7, k)


def plano_grua(t):
    d = t - GRUA; e = t - 33.32; r = t - ROMPE; ti = ss(33.85, 34.9, t); jal = ti * (1 + .12 * math.sin(t * 34)); fondo(lz, c1=hx("#3A2A9A"), c2=hx("#FF8A6A"), c3=hx("#FFD9B0"), t=t, modo=0.); c = Cam(0, 120, 1. + .02 * d, .02 * math.sin(d * 2)); Y = 390.; k = (1 - math.exp(-max(0, e) * 6)) * .8 * (e > 0) + .5 * ti; suelo(c, Y, k)
    yc = Y + 38 if e > 0 else Y - 1900 * (-e / .25); br = r > 0; cae = 1 - math.exp(-max(0, r) * 7)
    X, cab = 340, -400; top = np.array([X - 0, cab]); pu = np.array([-10. + 30 * jal, cab - 70 + 190 * jal + (900 * r * r * 2 if br else 0)]) + (0, 0); g = .5 * cae * 0
    viga(c, (X, Y), top, 74, 9); med = np.array([X - 170, cab - 60 + 40 * jal])
    if not br: viga(c, top + (40, 0), med, 54, 3); viga(c, med, pu, 48, 3)
    else: viga(c, top + (40, 0), med + (30, 120 * cae), 54, 3); a = 2.6 * r; v = np.array([math.cos(a), math.sin(a)]) * 100; ce = np.array([90 - 160 * r, cab + 20 - 700 * r + 1900 * r * r]); viga(c, ce - v, ce + v, 48, 3)
    pieza(c, [(X - 62, cab - 10), (X + 62, cab - 10), (X + 62, cab + 110), (X - 62, cab + 110)], hx("#FF4F6D"), 9); K.ojos(c, X, cab + 45, 25, -.8, .6, 1. - .5 * (ti > .4), .5)
    if t > 33.45:
        ba = ss(33.45, 33.75, t); ga = np.array([-10 + 0 * jal, cab - 70 + (Y + 38 - 300 - 20 - cab + 70) * ba]) if not br else np.array([-10 - 300 * r, Y - 280 - 900 * r + 2200 * r * r]); ini = pu if not br else ga - (30 + 100 * r, 260)
        cu = np.stack([np.linspace(ini[0], ga[0], 14) + 5 * jal * np.sin(np.linspace(0, 3.14, 14)) * math.sin(t * 80), np.linspace(ini[1], ga[1], 14)], 1); linea(c, cu, 13); linea(c, cu, 5, BLA)
    cubo(c, -10, yc, 300, t, 1 + .16 * rebote(e, 18, 5) - .02 * jal, 1 - .16 * rebote(e, 18, 5) + .03 * jal, boca=.1 + .5 * ti, brazos=.05 + .8 * (ti > .1), my=.8 * ti)
    if t > 33.7 and not br:
        for a, b in (((-160, Y - 262 + 38), (160, Y - 262 + 38)),): linea(c, [a, b], 30); linea(c, [a, b], 18, ROJO)
        linea(c, [(-150, Y - 235), (-10, Y - 330)], 14); linea(c, [(130, Y - 235), (-10, Y - 330)], 14)
    p = c([(-350, Y + 30)])[0]; h = 14 * abs(math.sin(t * 9)) * ti; neo("H" if t > 33.3 else "J", (27.1 + .25 + 1.25 * max(0, (t - 33.3) * .8)) * 24 if t < 34.95 else (27.35 + (t - 34.95)) * 24, p[0], p[1] - h - 60 * abs(math.sin(max(0, r) * 8)) * (r > 0), 330, .05 * math.sin(t * 8), 1, 1)
    if br:
        for i in range(12): a = i * .52; s = np.array([200 + 520 * r * math.cos(a), cab + 520 * r * math.sin(a) + 900 * r * r]); pieza(c, estrella(s, 26, 5, i, r * 8), (AMA, BLA, ROJO)[i % 3], 6)
    cerrar(t, sac=(.034 * math.exp(-max(0, e) * 5) * (e > 0) + .005 * ti * (not br) + (.02 * math.exp(-r * 7) if br else 0)), fl=destello(e, .05) if e < .6 else destello(r, .04)); letra("¡PUM!", 180, 350, 330, pop(e), -.1, sale(e, .35, .5)); letra("¡CRAC!", 210, 420, 420, pop(r), .08, fuera="#5B3FA8", dentro="#FFFFFF")


def plano_pesa(t):
    d = t - PESA; f = t - 37.0; a = ss(36.0, 37.0, t); fondo(lz, c1=hx("#7A1F6D"), c2=hx("#FF5A4A"), c3=AMA, t=t, modo=1., giro=t * .9, ce=(0, 200)); te = 8 * a * sale(t, 37.0, 37.3); c = Cam(te * math.sin(t * 70), 30 + te * math.cos(t * 61), 1.05 + .10 * a + .02 * rebote(f, 20, 5), .02 * math.sin(d * 2)); Y = 300; hu = 70 * a; suelo(c, Y, .8 + 1.1 * a + .15 * (rebote(f, 18, 4) if f > 0 else 0), hx("#B0466E"), hx("#7A2A6A"))
    for i in range(6):                  # cascotes que saltan
        u = (d * 1.2 + i * .17) % 1; s = (-1) ** i; x = s * (230 + 36 * i + 150 * u); y = Y - 300 * u * (1 - u) * 4 * (.4 + .1 * i) * a; z = 26 - 2 * i; a > .1 and pieza(c, np.array([(x - z, y), (x - z * .3, y - z), (x + z, y - z * .4), (x + z * .6, y + z * .7)]), hx("#C2588A"), 7)
    cubo(c, 0, Y + hu, 420, t, 1 + .03 * math.sin(t * 40) * a * (f < 0), 1 - .03 * math.sin(t * 40) * a * (f < 0), boca=.2 + .4 * a, brazos=.05, my=0)
    cerrar(t, sac=.004 * a * (f < 0) + (.028 * math.exp(-f * 6) if f > 0 else 0), fl=destello(d, .04) if f < 0 else destello(f, .06)); n = 5e8 * ss(35.75, 37.0, t); s = f"{int(n / 1e5) * 100000 if f < 0 else 500000000:,}".replace(",", "."); letra(s, 158, 540, 330, pop(d - .05) * (1 + .15 * (rebote(f, 18, 5) if f > 0 else 0)), -.02 + .01 * math.sin(t * 40) * (f < 0)); letra("TONELADAS", 130, 540, 500, pop(t - 37.45), -.02, dentro="#FFFFFF")


_py = [(f, i) for f in range(10) for i in range(8)]
def plano_keops(t):
    d = t - KEO; n = 80 * ss(.15, 1.75, d); fi = t - 40.4; car = n / 80; th = -.30 * (1 - car) ** .7 + .03 * (rebote(fi, 12, 3) if fi > 0 else 0); c = Cam(0, 100, 1., .015 * math.sin(d * 2)); fondo(lz, c1=hx("#2FB7D6"), c2=hx("#FFC47A"), c3=BLA, t=t, modo=1., giro=t * .3, ce=(0, 300)); loma(c, 430, 30, .003, .6, hx("#E8A04E")); loma(c, 520, 20, .004, 2., hx("#C97B3C")); y0, cs, sn = 330., math.cos(th), math.sin(th); pt = lambda s, h: np.array([s * cs + h * sn, y0 + s * sn - h * cs])
    pieza(c, [(-90, 500), (0, y0 + 5), (90, 500)], VIO, 9); pieza(c, [pt(-480, 0), pt(480, 0), pt(480, 26), pt(-480, 26)], NAR, 9)
    # pirámides apiladas en el brazo derecho: ocho por hilera, diez hileras
    for j, (f, i) in enumerate(_py):
        q = n - j
        if q <= 0: break
        b = 47.; s = min(1, q / 3); q0 = pt(130 + i * b + (f % 2) * 10, 28 + f * 58 + 500 * (1 - s) ** 2); u = np.array([cs, sn]); v = np.array([sn, -cs]); A, Bq, Cq, M = q0 - u * 33, q0 + u * 33, q0 + v * 58, q0 + u * 12; pieza(c, [A, Cq, M], hx("#FFD66B"), 0); pieza(c, [M, Cq, Bq], hx("#D9963A"), 0); linea(c, [A, Cq, Bq, A], 6)
    w = Cam(0, 0, c.z, c.g + th); w.c = -(c([pt(-330, 26)])[0] - (540, 960)) @ np.linalg.inv(w.m.T); cubo(w, 0, 0, 175, t, boca=.1 + .5 * (d < .4), brazos=.05 + .8 * (d < .5))
    cerrar(t, fl=destello(d, .05), sac=.004 * car * (car < 1)); letra(f"×{max(1, int(n + .01))}", 270, 540, 300, pop(d - .15) * (1 + .12 * (rebote(fi, 18, 5) if fi > 0 else 0)), -.05, fuera="#D9763A", dentro="#FFFFFF"); letra("KEOPS", 110, 270, 620, pop(d - .9), -.06, fuera="#D9763A")


def plano_final(t):
    d = t - FINAL; e = t - PESO; f = t - NO; zo = ss(METE, FIN - .02, t); zf = 212 * 11.6 / 330; z = math.exp((math.log(1.0) + .05 * d) * (1 - zo) + math.log(zf) * zo); fy = ss(0, .5, zo); Y = 260; q = rebote(e, 18, 5) + 1.2 * rebote(f, 18, 5) if f > 0 else rebote(e, 18, 5) if e > 0 else 0; hu = 24 + 16 * (1 - math.exp(-max(0, e) * 9)) + 20 * (1 - math.exp(-max(0, f) * 9)); cy = Y + hu - 165; c = Cam(0, 60 * (1 - fy) + cy * fy, z, .02 * math.sin(d * 2) * (1 - zo)); ci = hx("#1A1552")
    fondo(lz, c1=hx("#3A2A9A"), c2=hx("#FF8A6A"), c3=hx("#FFD9B0"), t=t, modo=0.); suelo(c, Y, .9 + .25 * (e > 0) + .4 * (f > 0))
    p = c([(-345, Y + 30)])[0]; zo < .5 and neo("J", 47.9 * 24 + d * 20, p[0], p[1] - 40 * abs(math.sin(max(0, f) * 7)) * math.exp(-max(0, f) * 3), 330 * z, .04 * math.sin(t * 5))
    # se va el espacio: la nube se despide
    s = ss(0, 1.7, d); n = c([(40 + 160 * math.sin(d * 1.6), -120 - 1100 * s ** 1.6)])[0]
    cubo(c, 0, Y + hu, 330, t, 1 + .14 * q, 1 - .16 * q, boca=np.where(_ix_v() % 3 == 0, .55, .12), brazos=np.where(_ix_v() % 4 == 0, 1., .1), adentro=mez(hx("#CFC4F5"), MAR, zo)); s < 1 and bolas(3, *n, 215 * pop(d + .15, 12), TUR, t, cara=1., boca=.3, my=-.5, fase=.2, par=1. * (abs(d - 1.) < .05), rot=.12 * math.sin(t * 7))
    cerrar(t, sac=.026 * math.exp(-e * 7) * (0 < e < .9) + (.036 * math.exp(-f * 7) if f > 0 else 0), vel=1.2 * zo * (1 - zo), fl=destello(d, .04) if e < 0 else destello(e, .03) if f < 0 else destello(f, .05)); letra("CHAU", 130, min(n[0], 780), n[1] - 285, pop(d - .35), .10 + .06 * math.sin(t * 10), sale(d, 1.3, 1.55), dentro="#FFFFFF", fuera="#1FA9A2"); letra("¡NO!", 300, 540, 480, pop(f) * (1 + .5 * zo), -.08, sale(t, 44.75, 45.05))


PL = [(0, plano_gancho), (CUERPO, plano_adentro), (UNO, plano_estadio), (BAL, plano_balanza), (SACA, plano_saca), (TODOS, plano_todos), (PLOP2, plano_cuchara), (GRUA, plano_grua), (PESA, plano_pesa), (KEO, plano_keops), (FINAL, plano_final)]


def cuadro(t):
    [p for a, p in PL if t >= a - 1e-6][-1](t); E.subtitulo(t); return np.frombuffer(E.sal.read(components=3), "u1").reshape(H, W, 3)[::-1]


if __name__ == "__main__" and sys.argv[1] == "prueba":
    import time
    for x in sys.argv[3:]: a = time.time(); Image.fromarray(cuadro(float(x))).resize((540, 960)).save(f"{sys.argv[2]}/{float(x):05.2f}.jpg", quality=90); print(x, round(time.time() - a, 2), end=" ", flush=True)
elif __name__ == "__main__" and sys.argv[1] == "tramo":
    import subprocess; q0, q1 = (round(float(x) * FPS) for x in sys.argv[3:5]); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-maxrate", "16M", "-bufsize", "32M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(cuadro(q / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
