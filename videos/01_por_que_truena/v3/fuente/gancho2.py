"""Gancho nuevo: rayo sobre la ciudad, tiempo congelado, cámara que se mete en el rayo.
python gancho2.py voz | sonido | prueba <carpeta> t... | tramo <mp4> desde hasta"""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moderngl
FPS, FIN = 30, 7.5
CAE, CONGELA, GOTA, ENTRA, BUM = .07, .42, 4.62, 5.0, 6.30
V1, V2 = .62, 3.25
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build"); SUF = os.environ.get("SUF", "")


def ss(a, b, x): t = max(0., min(1., (x - a) / (b - a))); return t * t * (3 - 2 * t)


def camara(t):
    """Posición y punto de mira. El rayo es el eje x=z=0."""
    if t >= BUM: d = t - BUM; r = 5.0 + 5.5 * (1 - math.exp(-d * 1.6)); a = 3.3 + .12 * d; return np.array([r * math.sin(a), 4.6 + 1.6 * (1 - math.exp(-d * 1.6)), r * math.cos(a)]), np.array([0, 2.2 - .4 * d, 0]), .95
    k = ss(CONGELA - .25, GOTA + .5, t); a = .15 + 2.75 * k + .10 * t; r = 9.6 - 1.9 * ss(0, .5, t) - 4.0 * k; y = 2.35 + .35 * math.sin(k * 3.1) + 1.35 * k; f = 1.0 + .10 * k
    e = max(0., (t - GOTA) / (BUM - GOTA)); r *= 1 - .985 * (e ** 2.3); y += .5 * e ** 2
    m = np.array([.05 * (1 - e), 3.55 - .3 * (1 - k) + (y - 3.8) * e, 0]); return np.array([r * math.sin(a), y, r * math.cos(a)]), m, f


def base(C, L):
    b = C - L; b /= np.linalg.norm(b); r = np.cross((0, 1, 0), b); r /= np.linalg.norm(r); return np.array([r, np.cross(b, r), b])


if sys.argv[1] == "voz":
    import json, wave
    if len(sys.argv) > 2:            # voz ya grabada: archivo y los dos tramos "ini-fin"
        w = wave.open(sys.argv[2]); g = np.frombuffer(w.readframes(-1), "<i2") / 32768.; TR = [[float(y) for y in x.split("-")] for x in sys.argv[3:5]]
        class m: sr = w.getframerate(); decir = staticmethod(lambda s, v: g[int((TR[s[0] == "E"][0] - .04) * w.getframerate()):int((TR[s[0] == "E"][1] + .10) * w.getframerate())])
    else: import kokoro_es; m = kokoro_es.Voz()
    x = np.zeros(int(FIN * m.sr)); W = []
    for t, s, v in ((V1, "Nunca escuchaste un rayo.", .82), (V2, "Escuchaste otra cosa.", .80)):
        a = m.decir(s, v); a = a / abs(a).max() * .9; a = a * np.minimum(1, np.arange(len(a)) / 200) * np.minimum(1, np.arange(len(a))[::-1] / 600); i = int(t * m.sr); x[i:i + len(a)] += a; p = s.split(); l = np.cumsum([0] + [len(w) + 1 for w in p]) / sum(len(w) + 1 for w in p) * (len(a) / m.sr - .06)
        W.append([(w, t + l[j], t + l[j + 1]) for j, w in enumerate(p)])
    with wave.open(f"{B}/gancho{SUF}_voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(m.sr); w.writeframes((x * 32000).astype("<i2").tobytes())
    json.dump(W, open(f"{B}/gancho{SUF}_tiempos.json", "w")); print(W); sys.exit()

if sys.argv[1] == "sonido":
    import wave, ritmo; ritmo.FIN = FIN
    import sonido as S, subprocess
    N, T = S.N, S.T; p = np.zeros((N, 2)); pon, bum, soplo = S.pon, S.bum, S.soplo
    real = np.interp(T, [0, CONGELA - .04, CONGELA + .05, BUM - .01, BUM, FIN], [1, 1, 0, 0, 1, .8]); p += np.stack([S.fil(S.fil(S.ruido(FIN + .1)[:N], 7000), 600, "high") for _ in (0, 1)], 1) * real[:, None] * .05
    pon(p, S.chispa(.5), CAE, .8); pon(p, bum(.5, 90, 45), CAE, .5); pon(p, soplo(.5, 3000, 120, .1), CONGELA - .12, .55)             # el mundo se frena
    t = S.tt(BUM - CONGELA); q = sum(np.sin(2 * np.pi * f * t + i) * (1 + .4 * np.sin(t * (.7 + i * .3))) for i, f in enumerate((55, 82.4, 110.3, 164.8))) * .10 + np.sin(2 * np.pi * 2217 * t) * .006 * (1 + np.sin(t * 5)); pon(p, q * np.minimum(1, t / .6) * np.interp(t, [0, 4, BUM - CONGELA - .03, BUM - CONGELA], [.7, 1, 1.5, 0]), CONGELA, .55)
    for k in range(5): pon(p, bum(.35, 60, 42), .95 + k * .95, .30); pon(p, bum(.3, 55, 40), 1.18 + k * .95, .18)                      # latido
    for k, (tt_, pa) in enumerate(((1.5, -.6), (2.3, .5), (2.95, -.3), (3.9, .7))): pon(p, S.campana(1200 + 260 * k, .5) * .5, tt_, .07, pa)   # gotas que pasan cerca
    pon(p, soplo(.7, 300, 2200, .55), GOTA - .35, .30); pon(p, soplo(BUM - ENTRA + .25, 120, 7000, .97), ENTRA - .25, .75); s = S.tt(BUM - ENTRA); pon(p, np.sin(2 * np.pi * np.cumsum(60 + 500 * (s / s[-1]) ** 3) / S.SR) * (s / s[-1]) ** 2, ENTRA, .20)
    pon(p, bum(1.6, 140, 25), BUM, 1.5); pon(p, S.trueno(1.35, 1., 3), BUM, 1.1); pon(p, S.trueno(1.35, 1., 8), BUM + .02, .6, .5); p = S.eco(p, .14)
    v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/gancho{SUF}_voz.wav", "-af", f"highpass=f=70,equalizer=f=130:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,aresample={S.SR}", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, "f4").astype(float); v = np.pad(v, (0, N))[:N]; v = v / abs(v).max() * .85; voz = S.eco(np.stack([v, v], 1), .06)
    e = np.minimum(1, np.sqrt(np.maximum(S.fil(v ** 2, 5, o=1), 0)) / .1); x = np.tanh(p * .85) * (1 - .55 * e)[:, None] * .85; m = np.tanh((voz + x) * .9)
    f = np.minimum(1, (FIN - T) / .12)[:, None]; S.guardar(f"gancho{SUF}_crudo", m * f); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/gancho{SUF}_crudo.wav", "-af", "volume=1.5dB,alimiter=limit=0.84:level=0:attack=2:release=60", f"{B}/gancho{SUF}_mezcla.wav"], check=True); sys.exit()

import gl, json, escenas as E
from gl import W, H, lineas
E.SUB[:] = [[tuple(w) for w in g] for g in json.load(open(f"{B}/gancho{SUF}_tiempos.json"))]; E._sub.clear()
ciudad = gl.Pase(gl.RUIDO + """uniform vec3 C; uniform mat3 M; uniform float foc,luz,t,ch,kch,dia; 
float h1(vec2 p){p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y);}
float alt(vec2 c){ if(c==vec2(0.)) return 2.6; float a=h1(c+3.1),r=length(c); return .22+1.25*a*a*smoothstep(26.,3.,r)+.12*h1(c+9.); }
vec2 lado(vec2 c){ return c==vec2(0.)?vec2(.27):vec2(.30+.11*h1(c+1.7),.30+.11*h1(c+5.3)); }
bool tr(vec3 o,vec3 d,int N,out float tt,out vec3 n,out vec2 id){ vec2 c=floor(o.xz+.5); vec2 s=sign(d.xz); vec2 iv=1./max(abs(d.xz),vec2(1e-5)); vec2 sd=(s*(c-o.xz)+.5)*iv; 
 for(int i=0;i<N;i++){ float h=alt(c); vec2 l=lado(c); vec3 b=vec3(l.x,h*.5,l.y); vec3 q=o-vec3(c.x,h*.5,c.y); vec3 m=1./d; vec3 a=m*q; vec3 k=abs(m)*b; vec3 t1=-a-k,t2=-a+k; float tn=max(max(t1.x,t1.y),t1.z),tf=min(min(t2.x,t2.y),t2.z);
  if(tn<tf&&tn>1e-3){ tt=tn; n=-sign(d)*step(t1.yzx,t1.xyz)*step(t1.zxy,t1.xyz); id=c; return true; }
  if(sd.x<sd.y){sd.x+=iv.x;c.x+=s.x;}else{sd.y+=iv.y;c.y+=s.y;} if(d.y>0.&&o.y+d.y*(min(sd.x,sd.y)-min(iv.x,iv.y))>2.7) break; } return false; }
const vec3 TI=vec3(.62,.92,1.15);
vec3 cielo(vec3 o,vec3 d){ if(d.y<.015) return vec3(.017,.034,.064)+TI*luz*.026; float k=(7.2-o.y)/d.y; vec2 p=o.xz+d.xz*k; vec2 q=p*.16+t*.004; float a=f2(q*2.+1.6*f2(q*1.3)); float b=f2(q*2.+1.6*f2(q*1.3)+vec2(.05)); float r2=dot(p,p);
 vec3 c=mix(vec3(.012,.022,.042),vec3(.075,.12,.19),smoothstep(.32,.72,a)); c+=TI*luz*(2.6/(1.+r2*.22)+.55/(1.+r2*.02))*smoothstep(.22,.80,a)*(.6+3.2*max(a-b,0.)); return mix(vec3(.017,.034,.064)+TI*luz*.026,c,exp(-k*.022)); }
vec3 pint(vec3 p,vec3 n,vec2 id,float dist,bool som){ vec3 L=vec3(0,4.3,0)-p; float d2=dot(L,L); L/=sqrt(d2); float s=1.; if(som&&id!=vec2(0.)){ float a; vec3 m; vec2 j; if(tr(p+n*.004,L,12,a,m,j)&&a*a<d2) s=.06; }
 float df=max(dot(n,L),0.)*s; vec3 al=mix(vec3(.10,.13,.18),vec3(.20,.20,.22),h1(id+7.)); vec3 c=al*(.10+.09*n.y); vec2 u=abs(n.x)>.5?p.zy:p.xy; 
 if(n.y>.5){ al*=.8+.4*n2(p.xz*18.); float z=max(abs(p.x-id.x)/lado(id).x,abs(p.z-id.y)/lado(id).y); al*=z>.88?1.5:1.; }
 else { vec2 g=u/vec2(.075,.095); vec2 w=fract(g); vec2 wi=floor(g)+id*17.; float fd=exp(-dist*.05); float v=step(.18,w.x)*step(w.x,.82)*step(.22,w.y)*step(w.y,.80); float e=step(.70,h1(wi+n.xz*3.)); float ap=smoothstep(kch*1.,kch*1.-.6,length(p.xz)); float vivo=ch>0.?1.+2.5*exp(-abs(length(p.xz)-ch)*1.6)*dia:1.;
  vec3 wc=mix(vec3(1.5,.72,.20),vec3(.35,1.1,1.05),step(.88,h1(wi+4.)))*(.5+.8*h1(wi+2.)); al=mix(al,al*.35,v*.8); c+=wc*v*e*vivo*mix(.5,1.,fd)*.9; c+=TI*luz*v*(1.-e)*df*.7/(1.+d2*.05); }
 c+=al*TI*luz*df*9./(1.+d2*.22); float rg=length(p.xz)-ch; if(ch>0.) c+=vec3(.0545,.672,.631)*exp(-rg*rg*7.)*3.6*(.4+.6*max(dot(n,L),0.))*dia+vec3(1.1,.45,.10)*exp(-max(-rg,0.)*.9)*step(rg,0.)*.25*dia; return c; }
void main(){ vec3 d=normalize(transpose(M)*vec3((uv.x-.5)*2.*1080./1920.,(uv.y-.5)*2.,-2.*foc)); float a; vec3 n; vec2 id; vec3 c; float D=60.; vec3 fo=vec3(.017,.034,.064)+TI*luz*.026; bool g=tr(C,d,54,a,n,id); float pl=d.y<0.?-C.y/d.y:1e9;
 if(g&&a<pl){ c=pint(C+d*a,n,id,a,true); D=a; }
 else if(pl<60.){ vec3 p=C+d*pl; D=pl; vec2 f=abs(fract(p.xz+.5)-.5); float ca=step(.44,max(f.x,f.y)); vec2 rz=(vec2(n2(p.xz*21.),n2(p.xz*21.+30.))-.5)*.05; vec3 r=reflect(d,normalize(vec3(rz.x,1.,rz.y))); vec3 rc; float b; vec3 m; vec2 j; if(tr(p+vec3(0,.002,0),r,14,b,m,j)) rc=pint(p+r*b,m,j,pl+b,false); else rc=cielo(p,r);
  vec3 L=vec3(0,4.3,0)-p; float d2=dot(L,L); L/=sqrt(d2); float s=1.; vec3 mm; vec2 jj; float aa; if(tr(p+vec3(0,.004,0),L,12,aa,mm,jj)&&aa*aa<d2) s=.05; c=vec3(.020,.028,.040)+rc*(.16+.6*pow(1.-max(-d.y,0.),3.)); c+=vec3(.10,.13,.16)*TI*luz*L.y*s*7./(1.+d2*.22); 
  float cy=step(f.x,.47)*0.; float rg=length(p.xz)-ch; if(ch>0.) c+=vec3(.0545,.672,.631)*exp(-rg*rg*10.)*4.2*dia; }
 else { c=cielo(C,d); D=1e3; }
 if(D<1e2) c=mix(fo,c,exp(-D*.050)); 
 if(ch>0.){ vec2 dh=normalize(d.xz); float al=-dot(C.xz,dh); float b=abs(C.x*dh.y-C.z*dh.x); float yy=C.y+d.y/length(d.xz)*al; float k=(length(vec2(b,max(yy-5.,0.)*.0))-ch)/(.10+.05*ch); if(al>0.&&al/length(d.xz)<1e3) c+=vec3(.0545,.672,.631)*exp(-k*k)*.8*dia*smoothstep(-.2,.8,yy); }
 o=vec4(c,1); }""")
mez = gl.Pase("uniform sampler2D a; uniform float k; void main(){o=vec4(texture(a,uv).rgb,k);}")
_got = gl.ctx.program(vertex_shader="""#version 330
in vec4 a; in vec2 b; out vec2 q; flat out vec2 c; flat out float k,gr; void main(){gr=1.-smoothstep(120.,420.,a.z); int i=gl_VertexID; q=vec2((i&1)*2-1,(i&2)-1)*1.05; c=vec2(a.x/1080.,1.-a.y/1920.); k=b.y; vec2 p=a.xy+q*vec2(a.z,a.z*b.x); gl_Position=vec4(p.x/540.-1.,1.-p.y/960.,0,1);}""", fragment_shader="""#version 330
in vec2 q; flat in vec2 c; flat in float k,gr; out vec4 o; uniform sampler2D m; uniform float luz; uniform vec2 br; void main(){ float r=length(q); if(r>1.) discard; float z=sqrt(1.-r*r); vec2 u=c+vec2(-q.x,q.y)*(.10+.34*r*r)*vec2(1.,.7); u=1.-abs(1.-abs(u)); vec3 x=texture(m,u).rgb; float f=pow(1.-z,2.5);
 vec3 l=x*(1.05-.55*r*r)+vec3(.35,.62,.80)*f*(.12+.5*luz); vec2 e=normalize(br-c+1e-4); float s=pow(max(dot(normalize(vec3(q.x,-q.y,z)),normalize(vec3(e.x,e.y,.75))),0.),60.); l+=vec3(.8,1.,1.1)*s*(.3+2.2*luz)*gr; float A=smoothstep(1.,.90,r)*k; o=vec4(l*A,A); }""")


def gotas(dst, src, G, luz, br):
    if not len(G): return
    b = gl.ctx.buffer(np.asarray(G, "f4").tobytes()); va = gl.ctx.vertex_array(_got, [(b, "4f 2f/i", "a", "b")]); dst.use(); src.use(0); _got["m"].value = 0; _got["luz"].value = luz; _got["br"].value = br
    gl.ctx.enable(moderngl.BLEND); gl.ctx.blend_func = moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA; va.render(moderngl.TRIANGLE_STRIP, 4, instances=len(G)); gl.ctx.disable(moderngl.BLEND); va.release(); b.release()


# rayo en 3D
r = np.random.default_rng(12); T0, Y0 = 2.6, 7.6; RY = []
for (P, g, k, ini), (P2, *_) in zip(gl.rayo(17, (0, 1), (0, 0), .17, 13), gl.rayo(17, (0, 1), (0, 0), .17, 13)):
    if not RY: zz = gl.rayo(5, (0, 1), (0, 0), .15, 0)[0][0][:, 0]; Z = zz
    else: Z = np.linspace(0, r.normal() * .10, len(P)) + np.interp(ini, np.linspace(0, 1, len(zz)), zz)
    Q = E._fino(np.stack([P[:, 0], P[:, 1]], 1), 1); Zf = np.interp(np.linspace(0, 1, len(Q)), np.linspace(0, 1, len(Z)), Z); al = Y0 - T0; RY.append((np.stack([Q[:, 0] * al, T0 + Q[:, 1] * al, Zf * al], 1), g, k, ini))
_y = RY[0][0]; o_ = _y[:, 1].argsort()
def eje(y): return np.array([np.interp(y, _y[o_, 1], _y[o_, 0]), 0, np.interp(y, _y[o_, 1], _y[o_, 2])])
NG = 9000; gp = np.stack([r.uniform(-9, 9, NG), r.uniform(.6, 7, NG), r.uniform(-9, 9, NG)], 1); gr = r.uniform(.010, .024, NG); cam_h = camara(GOTA + .22)[0]
gp[0] = (0, -5, 0)
for i, tg in enumerate((1.45, 2.25, 2.9, 3.85)):             # gotas que rozan la cámara
    c, l, f = camara(tg); M = base(c, l); gp[1 + i] = c - M[2] * .42 + M[0] * (.16 * (-1) ** i) + M[1] * (.10 * (1 - i % 3)); gr[1 + i] = .055


def proy(P, C, M, foc):
    e = (P - C) @ M.T; z = -e[:, 2]; zz = np.maximum(z, 1e-3); return np.stack([W * .5 + e[:, 0] / zz * foc * H, H * .5 - e[:, 1] / zz * foc * H], 1), z


acum = gl.lienzo(); mu, mu2 = E.mundo, E.mundo2


def escena(t, dst):
    C, L, foc = camara(t); d = t - BUM; boom = d >= 0
    if t > GOTA and not boom: e = ss(GOTA, BUM - .25, t); q = eje(C[1]); C = C + q * e; L = L + eje(L[1]) * e
    M = base(C, L); k = min(1, max(0, (t - CAE) / .06)); fl = E.golpe(t, CAE, .20) if t < 1.5 else 0; luz = (.62 * k + fl) if not boom else .55 * math.exp(-d * 1.3) + 2.0 * math.exp(-d * 7); ch = .3 + 5.2 * d ** .8 if boom else 0
    ciudad(mu, C=tuple(C), M=tuple(M.T.ravel()), foc=foc, luz=luz, t=min(t, CONGELA) + max(0, d), ch=ch, kch=0., dia=math.exp(-max(d, 0) * .9))
    S = []; cr = ss(ENTRA, BUM, t) if not boom else 0
    for i, (P, g, b, ini) in enumerate(RY):
        n = int(len(P) * max(0, min(1, (min(1, t / CAE + .02) - ini) / max(1e-3, 1 - ini)))) if t < CAE else len(P)
        if n < 2: continue
        Q, z = proy(P[:n], C, M, foc); a = (z[:-1] > .05) & (z[1:] > .05) & (abs(Q[:-1, 0] - 540) < 3000) & (abs(Q[1:, 1] - 960) < 4000)
        if not a.any(): continue
        zm = (z[:-1] + z[1:]) / 2; s = E.segs(Q, 0, 0, 1); w = np.clip((.0060 + .010 * cr) * g * foc * H / np.maximum(zm, .05), 1.3 if i else 2.4, 300); s[:, 4] = w; s[:, 5] = np.minimum(60 + w * 16, 900); s[:, 6] = (b if i == 0 else b * .9) * min(1.7, .35 * k + .75 * k + fl) * (math.exp(-d * 2.2) if boom else 1); S.append(s[a])
    if S: lineas(mu, np.concatenate(S), (.28, .64, 1.0))
    # gotas: caen, se congelan, y al estallar salen despedidas
    P = gp.copy(); est = 1.12
    if t < CONGELA: P[:, 1] += (CONGELA - t) ** 1.5 * 9; est = 1.1 + 9 * (CONGELA - t) / CONGELA
    if boom: rr = np.hypot(P[:, 0], P[:, 2]); q = rr < ch; P[q, 0] *= ((ch * .9 + rr * .1) / np.maximum(rr, .1))[q]; P[q, 2] *= ((ch * .9 + rr * .1) / np.maximum(rr, .1))[q]
    Q, z = proy(P, C, M, foc); R = gr * foc * H / np.maximum(z, .02); a = (z > .03) & (Q[:, 0] > -R) & (Q[:, 0] < W + R) & (Q[:, 1] > -R * est) & (Q[:, 1] < H + R * est) & (R > .9) & ((R < 330) | (np.arange(NG) == 0)); o = np.argsort(-z[a]); G = np.stack([Q[:, 0], Q[:, 1], np.minimum(R, 4000), np.full(NG, est), np.clip((R - .9) / 1.6, 0, 1) * np.where((R > 60) & (np.arange(NG) > 4), np.clip((330 - R) / 200, 0, 1), 1) * (.5 if est > 2 else 1)], 1)[a][o]
    br, _ = proy(np.array([[0, 4.2, 0.]]), C, M, foc); gl.copia(mu2, dict(a=mu.color_attachments[0])); G = np.stack([G[:, 0], G[:, 1], G[:, 2], G[:, 2] * 0, G[:, 3], G[:, 4]], 1); gotas(mu2, mu.color_attachments[0], G, luz, (br[0, 0] / W, 1 - br[0, 1] / H))
    return mu2


def cuadro(t):
    v = 6 if ENTRA < t < BUM else (3 if t < CONGELA + .1 or BUM <= t < BUM + .5 else 1); acum.clear()
    for i in range(v):
        x = t + i / v * .55 / FPS
        if t < BUM <= x: x = t
        f = escena(x, None); acum.use(); gl.ctx.enable(moderngl.BLEND); gl.ctx.blend_func = moderngl.ONE, moderngl.ONE; gl.suma(acum, dict(a=f.color_attachments[0], b=f.color_attachments[0]), ka=1 / v, kb=0.); gl.ctx.disable(moderngl.BLEND)
    d = t - BUM; b = ss(BUM - .22, BUM - .02, t) if d < 0 else math.exp(-d / .07); fl = .5 * math.exp(-max(0, t - CAE) / .05) if t >= CAE else 0
    E.revelar(acum, 1.25, .75, tuple(x * (3.4 * b + fl) for x in ((.75, .95, 1.05) if d < 0 else (1., .86, .62)))); E.cerrar(t, 0, 0, sac=26 * math.exp(-d * 4) if d >= 0 else (7 * math.exp(-(t - CAE) * 9) if t > CAE else 0) + 5 * ss(ENTRA + .3, BUM, t)); E.subtitulo(t)
    return np.frombuffer(E.sal.read(components=3), "u1").reshape(H, W, 3)[::-1]


if sys.argv[1] == "prueba":
    import time; from PIL import Image
    for x in sys.argv[3:]: a = time.time(); Image.fromarray(cuadro(float(x))).save(f"{sys.argv[2]}/{float(x):05.2f}.jpg", quality=90); print(x, round(time.time() - a, 2), flush=True)
elif sys.argv[1] == "tramo":
    import subprocess; q0, q1 = (round(float(x) * FPS) for x in sys.argv[3:5]); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "20M", "-bufsize", "40M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(cuadro(q / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
