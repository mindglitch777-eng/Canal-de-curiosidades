"""El gancho en dibujo animado: colores planos, contorno de tinta, edificios con ojos, estallido de historieta.
SUF=_Algenib python dibujo.py prueba <carpeta> t... | tramo <mp4> desde hasta"""
import sys, os, math, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moderngl, gl, escenas as E
from gl import W, H
from PIL import Image
FPS, FIN = 30, 7.5; CAE, CONGELA, ENTRA, BUM = .07, .42, 5.0, 6.30; B = E.B_
E.SUB[:] = [[tuple(w) for w in g] for g in json.load(open(f"{B}/gancho{os.environ.get('SUF', '')}_tiempos.json"))]; E._sub.clear()
ss = E.ss
hx = lambda s: tuple(int(s[i:i + 2], 16) / 255 for i in (1, 3, 5))
TINTA = hx("#1A1038")


def rebote(d, f=11., c=5.): return math.exp(-d * c) * math.cos(d * f) if d > 0 else 0.


def camara(t):
    if t >= BUM: d = t - BUM; k = 1 - math.exp(-d * 2.2); r = 4.2 + 6.4 * k + .5 * rebote(d); a = 3.3 + .16 * d; return np.array([r * math.sin(a), 3.9 + 2.3 * k, r * math.cos(a)]), np.array([0, 2.3 - .7 * k, 0]), .92
    k = ss(CONGELA - .25, ENTRA - .1, t); a = .15 + 2.75 * k + .10 * t; r = 9.6 - 2.1 * (1 - math.exp(-t * 6)) - 3.9 * k; y = 2.35 + .5 * math.sin(k * 3.1) + 1.35 * k; f = 1. + .10 * k
    e = max(0., (t - ENTRA + .3) / (BUM - ENTRA + .3)); e = e - .10 * math.sin(math.pi * min(1, e * 2.2)) * (e < .4545); r *= 1 - .97 * max(-.2, math.copysign(abs(e) ** 2.4, e)); y += .4 * max(0, e) ** 2
    m = np.array([0, 3.5 - .3 * (1 - k) + (y - 3.7) * max(0, e), 0]); return np.array([r * math.sin(a), y, r * math.cos(a)]), m, f


def base(C, L, giro=0.):
    b = C - L; b /= np.linalg.norm(b); r = np.cross((0, 1, 0), b); r /= np.linalg.norm(r); u = np.cross(b, r); c, s = math.cos(giro), math.sin(giro); return np.array([r * c + u * s, u * c - r * s, b])


mundo_d = gl.Pase(gl.RUIDO + """uniform vec3 C; uniform mat3 M; uniform float foc,luz,ta,ch,golpe,onda,parp; uniform vec4 nub[16]; float hor;
const vec3 VI=vec3(.170,.090,.430);
float h1(vec2 p){p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y);}
float alt(vec2 c){ float r=length(c); float h; if(r<.1) h=2.6; else { float a=h1(c+3.1); h=.30+1.25*a*a*smoothstep(26.,3.,r)+.14*h1(c+9.); h*=1.+.035*sin(ta*4.+h1(c)*6.28); } float q=(r-ch)/.75; h*=1.+golpe*.16*exp(-r*.35)+onda*exp(-q*q)*.55-onda*exp(-(q+1.7)*(q+1.7))*.22; return h; }
vec2 lado(vec2 c){ return length(c)<.1?vec2(.33):vec2(.32+.09*h1(c+1.7),.32+.09*h1(c+5.3)); }
vec3 pal(float x){ return x<.18?vec3(1.,.42,.42):x<.36?vec3(.96,.66,.25):x<.54?vec3(.26,.84,.82):x<.70?vec3(.55,.37,.95):x<.85?vec3(.29,.53,.98):vec3(.97,.45,.69); }
bool tr(vec3 o,vec3 d,int N,out float tt,out vec3 n,out vec2 id){ vec2 c=floor(o.xz+.5); vec2 s=sign(d.xz); vec2 iv=1./max(abs(d.xz),vec2(1e-5)); vec2 sd=(s*(c-o.xz)+.5)*iv; 
 for(int i=0;i<N;i++){ float h=alt(c); vec2 l=lado(c); vec3 b=vec3(l.x,h*.5,l.y); vec3 q=o-vec3(c.x,h*.5,c.y); vec3 m=1./d; vec3 a=m*q; vec3 k=abs(m)*b; vec3 t1=-a-k,t2=-a+k; float tn=max(max(t1.x,t1.y),t1.z),tf=min(min(t2.x,t2.y),t2.z);
  if(tn<tf&&tn>1e-3){ tt=tn; n=-sign(d)*step(t1.yzx,t1.xyz)*step(t1.zxy,t1.xyz); id=c; return true; }
  if(sd.x<sd.y){sd.x+=iv.x;c.x+=s.x;}else{sd.y+=iv.y;c.y+=s.y;} } return false; }
float cj(vec2 p,vec2 b,float r){ vec2 q=abs(p)-b+r; return length(max(q,0.))-r; }
void capa(inout vec3 c,vec3 d,float R,float y0,float am,vec3 col,vec3 som,float sd){ float a=dot(d.xz,d.xz),b=dot(C.xz,d.xz),k=dot(C.xz,C.xz)-R*R; float t=(-b+sqrt(max(b*b-a*k,0.)))/a; vec3 p=C+d*t; float u=atan(p.x,p.z)*R*.55+sd; float bo=1e3;
 for(int j=-1;j<=1;j++){ float i=floor(u)+float(j); vec2 q=vec2(u-(i+.5+.3*(h1(vec2(i,sd))-.5)),(p.y-y0-am*(h1(vec2(i,sd+3.))-.5))*.55); bo=min(bo,length(q)-(.62+.22*h1(vec2(i,sd+7.)))); } float f=min(bo,(y0+.9-p.y)*.55); 
 if(f<0.) c=mix(col,som,step(-.16,f)); else if(f<.0) c=TI_; }
void main(){ vec3 d=normalize(transpose(M)*vec3((uv.x-.5)*2.*1080./1920.,(uv.y-.5)*2.,-2.*foc)); float el=d.y/length(d.xz); float cod=0.; float D=1e3;
 vec3 c=mix(vec3(1.,.50,.50),vec3(.52,.22,.68),smoothstep(-.02,.22,el)); c=mix(c,vec3(.20,.13,.52),smoothstep(.18,.65,el)); c+=luz*vec3(.16,.14,.10); vec3 cn=mix(vec3(.36,.24,.66),vec3(.62,.50,.95),luz); 
 capa(c,d,34.,9.5,3.,mix(c,vec3(.62,.30,.74),.75),mix(c,vec3(.80,.40,.72),.75),3.); capa(c,d,24.,10.5,3.2,mix(vec3(.38,.21,.62),vec3(.56,.36,.85),luz),mix(vec3(.50,.27,.68),vec3(.74,.50,.92),luz),11.);
 float a=1e9; vec3 n; vec2 id; for(int i=0;i<16;i++){ vec3 q=C-nub[i].xyz; float b=dot(q,d),k=dot(q,q)-nub[i].w*nub[i].w,z=b*b-k; if(z<0.) continue; float t=-b-sqrt(z); if(t<.05||t>a) continue; a=t; vec3 m=(q+d*t)/nub[i].w; float l=dot(m,normalize(vec3(.35,.8,.4))); float lb=-m.y; vec3 x=l>.25?vec3(.93,.90,1.):l>-.35?vec3(.70,.64,.94):vec3(.47,.38,.78); x=mix(x,vec3(1.,.86,.93),step(.90,lb+.10*step(length(nub[i].xz),.1))*step(.25,luz)); c=x*mix(.78,1.,luz); D=t; cod=.90; }
 float g; bool hit=tr(C,d,46,g,n,id); float pl=d.y<0.?-C.y/d.y:1e9; 
 if(hit&&g<pl&&g<D){ D=g; vec3 p=C+d*g; float h=alt(id); vec2 l=lado(id); float x=h1(id+7.); vec3 b=length(id)<.1?vec3(1.,.78,.33):pal(x); vec3 L=normalize(vec3(0,4.4,0)-p); if(length(id)<.1) L=normalize(vec3(.5,.6,.7)); float df=dot(n,L); float lit=step(.12,df)*(.35+.65*luz); vec3 so=b*vec3(.46,.38,.72)+vec3(.02,.0,.05);
  c=mix(so,b,lit); cod=.1+.6*h1(id+2.)+.06*dot(n,vec3(1.,2.,3.));
  if(n.y>.5){ c=mix(so*1.25,min(b*1.12+.10,1.),.25+.75*luz); vec2 e=l-abs(p.xz-id); c=min(e.x,e.y)<.045?c*.80:c; }
  else { vec2 ax=abs(n.x)>.5?vec2(p.z-id.y,l.y):vec2(p.x-id.x,l.x); float vy=h-p.y; float nf=floor(ax.y*2./.17); vec2 w=vec2((ax.x+ax.y)/(ax.y*2.)*nf,vy/.20-.35); vec2 wi=floor(w); float v=cj(fract(w)-.5,vec2(.30,.34),.12); float on=step(.42,h1(wi+id*13.+n.xz*5.)); bool tor=length(id)<.1; bool ojo=tor||(h1(id+21.)>.45&&h>.75); float yo=tor?.42:.30; 
   if(v<0.&&vy>.05&&w.y>0.&&p.y>.06&&!(ojo&&vy<yo*2.1)) c=on>.5?vec3(1.,.90,.55):mix(so*.70,vec3(.20,.13,.42),.3);
   if(ojo){ float r=(tor?.125:.088)*(1.+.35*golpe); for(int s=-1;s<=1;s+=2){ vec2 q=vec2(ax.x-float(s)*r*1.12,yo-vy); float ab=1.-.92*parp*step(h1(id+31.),.5); float di=length(q/vec2(1.,ab))-r; if(di<.016) c=vec3(.10,.06,.22); if(di<0.){ c=vec3(1.); vec3 T=vec3(0,5.,0)-p; vec2 mi=vec2(abs(n.x)>.5?T.z:T.x,T.y); mi/=length(T)+1e-3; if(tor) mi=vec2(0.,.95); if(length(q-mi*r*.42)<r*(.50-.14*golpe)) c=vec3(.10,.06,.22); if(length(q-mi*r*.42-r*vec2(-.16,.18))<r*.15) c=vec3(1.); } }
    vec2 q=vec2(ax.x,yo-vy+r*1.75); if(length(q/vec2(1.,1.25))<r*(.34+.35*golpe)) c=vec3(.10,.06,.22); if(length((q+vec2(0.,r*.22))/vec2(1.3,.8))<r*.20*(1.+golpe)) c=vec3(1.,.42,.48); } }
  float rg=length(p.xz)-ch; if(onda>0.&&abs(rg)<.34) c=mix(c,abs(rg)<.18?vec3(.93,1.,.97):vec3(.26,.88,.85),min(1.,onda*1.4)); }
 else if(pl<D&&pl<70.){ D=pl; vec3 p=C+d*pl; vec2 f=abs(fract(p.xz+.5)-.5); float m=max(f.x,f.y); c=m>.47?vec3(.26,.16,.50):vec3(.36,.24,.62); vec2 l=fract(p.xz*4.); if(f.x>.494&&l.y>.5||f.y>.494&&l.x>.5) c=vec3(.98,.86,.62); c*=.75+.45*luz*step(length(p.xz),7.); cod=.05; float rg=length(p.xz)-ch; if(onda>0.&&abs(rg)<.42) c=mix(c,abs(rg)<.22?vec3(.93,1.,.97):vec3(.26,.88,.85),min(1.,onda*1.4)); }
 float fg=1.-exp(-max(D-5.,0.)*.055); if(D<900.&&cod!=.90){ c=mix(c,vec3(.80,.40,.66),fg*.92); cod*=step(D,30.); } o=vec4(c,cod+step(D,900.)*0.); }""".replace("TI_", "vec3(.1,.06,.22)"))
tinta = gl.Pase("""uniform sampler2D a; uniform float g; void main(){ vec2 p=1./vec2(1080.,1920.); vec4 c=texture(a,uv); float m=0.; for(int i=0;i<8;i++){ float q=float(i)*.7854; m=max(m,abs(texture(a,uv+vec2(cos(q),sin(q))*g*p).a-c.a)); } o=vec4(mix(c.rgb,vec3(.10,.063,.22),smoothstep(.012,.03,m)),1.); }""")
_sol = gl.ctx.program(vertex_shader="""#version 330
in vec4 s; in vec2 w; out vec2 q; flat out float L,a,b; void main(){int i=gl_VertexID; vec2 d=s.zw-s.xy; L=max(length(d),1e-3); d/=L; vec2 n=vec2(-d.y,d.x); float e=max(w.x,w.y)+2.; float x=(i&1)==0?-e:L+e,y=(i&2)==0?-e:e; vec2 p=s.xy+d*x+n*y; q=vec2(x,y); a=w.x;b=w.y; gl_Position=vec4(p.x/540.-1.,1.-p.y/960.,0,1);}""", fragment_shader="""#version 330
in vec2 q; flat in float L,a,b; out vec4 o; uniform vec4 col; void main(){ float t=clamp(q.x,0.,L); float d=length(vec2(q.x-t,q.y))-mix(a,b,t/L); float k=smoothstep(1.,-1.,d)*col.a; if(k<=0.) discard; o=vec4(col.rgb*k,k);}""")
_pol = gl.ctx.program(vertex_shader="#version 330\nin vec2 p; void main(){gl_Position=vec4(p.x/540.-1.,1.-p.y/960.,0,1);}", fragment_shader="#version 330\nout vec4 o; uniform vec4 col; void main(){o=vec4(col.rgb*col.a,col.a);}")
_got = gl.ctx.program(vertex_shader="""#version 330
in vec4 a; in float k; out vec2 q; flat out float R,K; void main(){int i=gl_VertexID; q=vec2((i&1)*2-1,1-(i&2))*vec2(1.15,1.); R=a.z; K=k; vec2 p=a.xy+q*vec2(a.z,-a.z*a.w)*1.25; q*=1.25; gl_Position=vec4(p.x/540.-1.,1.-p.y/960.,0,1);}""", fragment_shader="""#version 330
in vec2 q; flat in float R,K; out vec4 o; void main(){ vec2 p=q; float y=p.y; float w=y>-.15?sqrt(max(0.,1.-pow((y+.15)/1.15,1.)))*.80*(1.-.25*max(y,0.)):sqrt(max(0.,1.-pow((y+.15)/.80,2.)))*.80; float d=(abs(p.x)-w); if(y>1.||y<-.95) d=1.; float px=1.3/R; float b=min(.16,4.5/R); float al=smoothstep(px,-px,d); if(al<=0.) discard;
 vec3 c=mix(vec3(.38,.80,.98),vec3(.24,.60,.93),step(.25,p.x+p.y*.3)); if(length((p-vec2(-.30,-.10))/vec2(.55,1.))<.27) c=vec3(1.); c=mix(c,vec3(.10,.063,.22),smoothstep(-b-px,-b+px,d)); if(y<-.95+b*1.2) c=vec3(.10,.063,.22); o=vec4(c,1)*al*K; }""")


def _alfa(): gl.ctx.enable(moderngl.BLEND); gl.ctx.blend_func = moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA
def trazo(dst, P, w, col, al=1.):
    if len(P) < 2: return
    s = np.hstack([P[:-1], P[1:], w[:-1, None], w[1:, None]]).astype("f4"); b = gl.ctx.buffer(s.tobytes()); va = gl.ctx.vertex_array(_sol, [(b, "4f 2f/i", "s", "w")]); dst.use(); _sol["col"].value = (*col, al); _alfa(); va.render(moderngl.TRIANGLE_STRIP, 4, instances=len(s)); gl.ctx.disable(moderngl.BLEND); va.release(); b.release()
def forma(dst, c, P, col, al=1.):
    """Polígono en abanico alrededor de c."""
    P = np.vstack([[c], P, P[:1]]).astype("f4"); b = gl.ctx.buffer(P.tobytes()); va = gl.ctx.vertex_array(_pol, [(b, "2f", "p")]); dst.use(); _pol["col"].value = (*col, al); _alfa(); va.render(moderngl.TRIANGLE_FAN, len(P)); gl.ctx.disable(moderngl.BLEND); va.release(); b.release()
def estrella(c, R, n, seed, t=0., dent=.62):
    r = np.random.default_rng(seed); a = np.arange(2 * n) * math.pi / n + t; k = np.where(np.arange(2 * n) % 2, dent, 1.) * r.uniform(.86, 1.14, 2 * n); return np.asarray(c) + np.stack([np.cos(a), np.sin(a)], 1) * (R * k)[:, None]


# rayo grueso en zigzag, con tres dibujos que se alternan para que "hierva"
Y0, T0 = 7.0, 2.6
def _zig(seed):
    r = np.random.default_rng(seed); q = np.random.default_rng(99); n = 11; y = np.linspace(Y0, T0, n); s = np.where(np.arange(n) % 2, 1, -1); amp = np.r_[.1, np.full(n - 2, .34), .0]
    X = np.stack([s * amp * q.uniform(.7, 1.25, n), y + q.uniform(-.09, .09, n) * (amp > .2), s * amp * q.uniform(-.8, .8, n)], 1) + r.normal(size=(n, 3)) * .026 * (amp > .2)[:, None]; R = [(X, 1.)]
    for k in (2, 4, 5, 7, 8):
        d = np.array([s[k] * q.uniform(.55, .9), -.45, q.uniform(-.8, .8)]); P = [X[k]]; m = 4
        for j in range(m): P.append(P[-1] + d * .42 * (1 - .12 * j) + np.array([0, (.17 if j % 2 else -.14), 0]) + r.normal(size=3) * .03)
        R.append((np.array(P), .5))
    return R
RY = [_zig(s) for s in (1, 2, 3)]
def eje(y): X = RY[0][0][0]; return np.array([np.interp(y, X[::-1, 1], X[::-1, 0]), 0, np.interp(y, X[::-1, 1], X[::-1, 2])])
r = np.random.default_rng(12); NG = 2600; gp = np.stack([r.uniform(-8, 8, NG), r.uniform(.8, 6.6, NG), r.uniform(-8, 8, NG)], 1); gr = r.uniform(.022, .048, NG)
for i, tg in enumerate((1.45, 2.3, 2.95, 3.85, 4.4)): c, l, f = camara(tg); M = base(c, l); gp[i] = c - M[2] * .62 + M[0] * (.30 * (-1) ** i) + M[1] * (.16 - .13 * (i % 3)); gr[i] = .055
_n = np.random.default_rng(3); NUB = np.array([(0, 7.9, 0, 1.45), (1.3, 7.7, .3, 1.1), (-1.35, 7.7, -.2, 1.15), (.2, 7.6, 1.3, 1.1), (-.2, 7.65, -1.35, 1.1), (2.4, 7.8, .5, .85), (-2.45, 7.85, .1, .9), (.9, 8.7, .2, 1.1), (-.9, 8.8, .1, 1.15), (1.1, 7.5, -1.1, .85), (-1.1, 7.5, 1.1, .85), (.3, 7.8, 2.3, .8), (-.4, 7.8, -2.3, .85), (3.2, 7.95, .2, .55), (-3.25, 8.0, .1, .55), (0, 9.2, 0, 1.0)], float)


def proy(P, C, M, foc):
    e = (P - C) @ M.T; z = -e[:, 2]; zz = np.maximum(z, 1e-3); return np.stack([W * .5 + e[:, 0] / zz * foc * H, H * .5 - e[:, 1] / zz * foc * H], 1), z


mu, lz = E.mundo, E.mundo2; fin = gl.Pase("""uniform sampler2D a,b1,b2; uniform vec2 sac; uniform float vel,t,zoom; uniform vec4 fl; void main(){ vec2 q=(uv-.5)/zoom+.5+sac; q=clamp(q,vec2(.001),vec2(.999)); vec3 c=texture(a,q).rgb; vec3 g=texture(b1,q).rgb*.35+texture(b2,q).rgb*.55; c=1.-(1.-c)*(1.-clamp(g,0.,1.));
 if(vel>0.){ vec2 p=(uv-.5)*vec2(1.,1.778); float an=atan(p.y,p.x)*14.; float i=floor(an); float h=fract(sin(i*91.7+floor(t*24.)*7.3)*43758.5); float r=length(p); float w=abs(fract(an)-.5)*2.; float s=step(w,clamp((r-(1.05-.62*vel*h))*1.6,0.,.85))*step(.30,h); c=mix(c,vec3(1.,.98,.88),s*.9); }
 c=mix(c,fl.rgb,fl.a); vec2 e=uv-.5; c*=1.-.35*dot(e,e); o=vec4(clamp(c,0.,1.),1); }""")


def cuadro(t):
    d = t - BUM; boom = d >= 0; C, L, foc = camara(t); M = base(C, L, .10 * math.sin(t * .9) * ss(.4, 1.5, t) * (not boom) + (.10 * rebote(d) if boom else 0)); dc = t - CAE
    if ENTRA - .3 < t < BUM: e = ss(ENTRA - .1, BUM - .15, t); C = C + eje(C[1]) * e; L = L + eje(L[1]) * e; M = base(C, L, .10 * math.sin(t * .9))
    k = min(1, max(0, dc / .07)); luz = min(1., .85 * k) if not boom else .55 + .45 * math.exp(-d * 2)
    ta = min(t, CONGELA) + max(0, t - CONGELA) * .45 if not boom else t; go = max(0, 1.25 * math.exp(-max(0, dc) * 1.1)) * k * (1 + .35 * rebote(dc, 24, 6)) if not boom else 1.3 * math.exp(-d * .8)
    ch = .2 + 7.8 * (1 - math.exp(-d * 1.35)) if boom else -9; N = NUB.copy(); N[:, 3] *= 1 + .05 * np.sin(ta * 3 + np.arange(16)) + .16 * rebote(dc, 16, 5) + (.12 * rebote(d, 14, 4) if boom else 0); pa = max([max(0, 1 - abs(t - x) / .07) for x in (1.9, 2.75, 4.35)] + [0])
    mundo_d(mu, C=tuple(C), M=tuple(M.T.ravel()), foc=foc, luz=luz, ta=ta, ch=ch, golpe=go, onda=math.exp(-d * .9) if boom else 0., parp=pa, nub=[tuple(x) for x in N]); tinta(lz, dict(a=mu.color_attachments[0]), g=2.6); dst = lz
    # rayo
    R = RY[int(t * 11) % 3]; av = min(1, t / CAE + .1); PP = []
    ap = 1 if not boom else max(0, 1 - max(0, d - .55) / .25)
    for i, (P, g) in enumerate(R):
        if (i and av < 1) or ap <= 0: continue
        n = len(P); q = np.linspace(0, 1, n); X = np.stack([np.interp(np.linspace(0, av, 60 if not i else 24), q, P[:, j]) for j in range(3)], 1); Q, z = proy(X, C, M, foc); f = np.linspace(0, 1, len(X)); w = (.052 if not i else .034) * foc * H / np.maximum(z, .08) * ((1.15 - .55 * f) if not i else (1 - f) ** .8 + .02) * (1 + .5 * rebote(dc, 20, 5)) * ap; w = np.minimum(w, 420); a = z > .06
        if a.sum() > 1: PP.append((Q[a], w[a]))
    if PP:
        for Q, w in PP: trazo(dst, Q, w + 5.5 + w * .10, TINTA)
        for Q, w in PP: trazo(dst, Q, w, hx("#FFC933"))
        for Q, w in PP: trazo(dst, Q, w * .72, hx("#FFEE8A"))
        for Q, w in PP[:1]: trazo(dst, Q, w * .42, (1, 1, 1))
    # impacto en la torre
    b, zb = proy(np.array([[0, 2.62 * (1 + .16 * go), 0]]), C, M, foc)
    if zb[0] > .5 and .05 < t < BUM:
        R0 = .20 * foc * H / zb[0] * (1 + .9 * math.exp(-max(0, dc) * 7) + .10 * math.sin(t * 9)); s = int(t * 11) % 3
        for q, c, e in ((1.16, TINTA, 0), (1., hx("#FF8A3D"), 0), (.72, hx("#FFE14D"), 1), (.42, (1, 1, 1), 2)): forma(dst, b[0], estrella(b[0], R0 * q, 9, s, t * .6), c)
    # gotas
    P = gp.copy(); est = 1.25 + .06 * math.sin(t * 5)
    if t < CONGELA: P[:, 1] += (CONGELA - t) ** 1.4 * 8; est = 1.25 + 3.2 * (CONGELA - t) / CONGELA
    elif t < CONGELA + .5: est += .55 * rebote(t - CONGELA, 26, 7)
    if boom: rr = np.hypot(P[:, 0], P[:, 2]); q = rr < ch; m = ((ch * .92 + rr * .08) / np.maximum(rr, .1))[q]; P[q, 0] *= m; P[q, 2] *= m; P[q, 1] += .5
    else: P[:, 1] += .03 * np.sin(t * 2.2 + np.arange(NG))
    Q, z = proy(P, C, M, foc); Ra = gr * foc * H / np.maximum(z, .02); a = (z > .1) & (abs(Q[:, 0] - 540) < 540 + Ra) & (abs(Q[:, 1] - 960) < 960 + Ra * est) & (Ra > 3.2) & (Ra < 230); o = np.argsort(-z[a]); G = np.stack([Q[:, 0], Q[:, 1], Ra, np.full(NG, est), np.clip((Ra - 3.2) / 2, 0, 1)], 1)[a][o].astype("f4")
    if len(G): bu = gl.ctx.buffer(G.tobytes()); va = gl.ctx.vertex_array(_got, [(bu, "4f 1f/i", "a", "k")]); dst.use(); _alfa(); va.render(moderngl.TRIANGLE_STRIP, 4, instances=len(G)); gl.ctx.disable(moderngl.BLEND); va.release(); bu.release()
    # estallido de historieta
    if boom and d < 1.0:
        c = proy(np.array([[0, 3.5, 0]]), C, M, foc)[0][0]; g = (1 - math.exp(-d * 13)) * (1 + .10 * rebote(d, 22, 5)); s = 5 + int(d * 11) % 3; en = 1 - ss(.50, .85, d); Rb = 760 * g * en
        if Rb > 4:
            for q, col, n in ((1.05, TINTA, 15), (1., hx("#FF4F6D"), 15), (.78, hx("#FF9A3C"), 13), (.56, hx("#FFE14D"), 11), (.32, (1, 1, .96), 9)): forma(dst, c, estrella(c, Rb * q + (12 if q > 1.01 else 0), n, 40 + n + s, d * .5, .70), col)
    gl.brillo(E.q1, dict(a=dst.color_attachments[0]), u=.93)
    for w_, h_, f1, f2 in ((270, 480, E.q1, E.q2), (90, 160, E.o1, E.o2)):
        if f1 is E.o1: gl.copia(E.o1, dict(a=E.q1.color_attachments[0]))
        gl.gauss(f2, dict(a=f1.color_attachments[0]), d=(1 / w_, 0)); gl.gauss(f1, dict(a=f2.color_attachments[0]), d=(0, 1 / h_))
    am = .020 * math.exp(-max(0, dc) * 7) * (t > CAE) + (.030 * math.exp(-d * 4.5) if boom else .006 * ss(ENTRA + .4, BUM, t)); f = max(.85 * math.exp(-max(0, dc) / .05) if t >= CAE - .001 else 0, ss(BUM - .13, BUM - .01, t) if not boom else math.exp(-d / .045))
    fin(E.sal, dict(a=dst.color_attachments[0], b1=E.q1.color_attachments[0], b2=E.o1.color_attachments[0]), sac=(am * math.sin(t * 97), am * .6 * math.cos(t * 83)), vel=ss(ENTRA + .25, BUM - .1, t) if not boom else max(0, 1 - d / .35), t=t, zoom=1 + 2 * am, fl=(1., .97, .84, f))
    if boom and d > .07:
        q = (1 - math.exp(-(d - .07) * 16)) * (1 + .22 * rebote(d - .07, 24, 6)) * (1 + .10 * d); T = E.texto("¡BUUUM!", 210, "#FFFFFF", .0); gl.sprite(E.sal, bum_t(), 540, 760, bum_t().width * q, bum_t().height * q, 1 - ss(.95, 1.12, d) * 0, giro=-.13 + .03 * math.sin(d * 40) * math.exp(-d * 3))
    E.subtitulo(t); return np.frombuffer(E.sal.read(components=3), "u1").reshape(H, W, 3)[::-1]


_b = []
def bum_t():
    if not _b:
        from PIL import ImageDraw; f = E.FT(235); im = Image.new("RGBA", (1180, 420)); d = ImageDraw.Draw(im); x = 590 - f.getlength("¡BUM!") / 2
        d.text((x + 10, 76), "¡BUM!", (26, 16, 56, 255), f, stroke_width=26, stroke_fill=(26, 16, 56, 255)); d.text((x, 60), "¡BUM!", "#FF4F6D", f, stroke_width=20, stroke_fill="#1A1038"); d.text((x, 60), "¡BUM!", "#FFE14D", f, stroke_width=7, stroke_fill="#FFFFFF"); _b.append(gl.textura(im))
    return _b[0]


if __name__ == "__main__" and sys.argv[1] == "prueba":
    import time
    for x in sys.argv[3:]: a = time.time(); Image.fromarray(cuadro(float(x))).save(f"{sys.argv[2]}/{float(x):05.2f}.jpg", quality=92); print(x, round(time.time() - a, 2), flush=True)
elif __name__ == "__main__" and sys.argv[1] == "tramo":
    import subprocess; q0, q1 = (round(float(x) * FPS) for x in sys.argv[3:5]); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "20M", "-bufsize", "40M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(cuadro(q / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
