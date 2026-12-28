"""Motor liviano de escenas: OpenGL por software (llvmpipe), sin GPU. Trabaja en 1080x1920."""
import moderngl, numpy as np, math
W, H = 1080, 1920
AMBAR, TURQ, MARFIL, NOCHE = (.905, .397, .0513), (.0545, .672, .631), (.896, .871, .807), (.0052, .0110, .0242)
ctx = moderngl.create_context(standalone=True, backend="egl")
VS = "#version 330\nin vec2 p; out vec2 uv; void main(){uv=p*.5+.5; gl_Position=vec4(p,0,1);}"
_q = ctx.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, 1], "f4"))
RUIDO = """
uniform sampler3D N; uniform sampler2D N2;
float n3(vec3 p){return texture(N,p/32.).r;}
float fbm(vec3 p){return n3(p)*.52+n3(p*2.03+7.1)*.26+n3(p*4.1+3.3)*.14+n3(p*8.3+1.7)*.08;}
float n2(vec2 p){return texture(N2,p/64.).r;}
float f2(vec2 p){return n2(p)*.5+n2(p*2.1+5.)*.27+n2(p*4.3+9.)*.15+n2(p*8.7)*.08;}
"""


class Pase:
    def __init__(s, fs, vs=VS):
        s.p = ctx.program(vertex_shader=vs, fragment_shader="#version 330\nin vec2 uv; out vec4 o;\n" + fs)
        s.v = ctx.vertex_array(s.p, [(_q, "2f", "p")])

    def __call__(self, dst, tex={}, **u):
        dst.use()
        for i, (k, t) in enumerate(tex.items()):
            if k in self.p: t.use(i); self.p[k].value = i
        if "N" in self.p: R3.use(14); self.p["N"].value = 14
        if "N2" in self.p: R2.use(15); self.p["N2"].value = 15
        for k, x in u.items():
            if k in self.p: self.p[k].value = x
        self.v.render(moderngl.TRIANGLE_STRIP)


def lienzo(w=W, h=H, depth=False, c=4):
    t = ctx.texture((w, h), c, dtype="f2"); t.repeat_x = t.repeat_y = False
    return ctx.framebuffer([t], ctx.depth_renderbuffer((w, h)) if depth else None)


def _ruido(n, d, seed):
    """Ruido suave repetible."""
    a = np.random.default_rng(seed).random((n,) * d); k = [np.fft.fftfreq(n)] * d
    g = np.exp(-sum(x ** 2 for x in np.meshgrid(*k, indexing="ij")) * 26); a = np.fft.ifftn(np.fft.fftn(a) * g).real
    a = (a - a.mean()) / a.std(); return np.clip(a * .19 + .5, 0, 1)


R3 = ctx.texture3d((64,) * 3, 1, (_ruido(64, 3, 1) * 65535).astype("u2").tobytes(), dtype="u2"); R3 = R3 if False else ctx.texture3d((64,) * 3, 1, _ruido(64, 3, 1).astype("f4").tobytes(), dtype="f4")
R2 = ctx.texture((256, 256), 1, _ruido(256, 2, 2).astype("f4").tobytes(), dtype="f4")

# ------------------------------------------------------------------ líneas (rayos)
_lin = ctx.program(vertex_shader="""#version 330
in vec4 seg; in vec3 att; in vec2 zz; uniform vec2 R; out vec2 q; flat out float L,w,k; 
void main(){ int i=gl_VertexID; vec2 a=seg.xy,b=seg.zw; vec2 d=b-a; L=max(length(d),1e-3); d/=L; vec2 n=vec2(-d.y,d.x); float e=att.y;
 float s=(i&1)==0?-e:L+e; float m=(i&2)==0?-e:e; vec2 p=a+d*s+n*m; q=vec2(s,m); w=att.x; k=att.z;
 gl_Position=vec4(p.x/R.x*2.-1.,1.-p.y/R.y*2.,(i&1)==0?zz.x:zz.y,1);}""", fragment_shader="""#version 330
in vec2 q; flat in float L,w,k; out vec4 o; uniform vec3 col; uniform float halo;
void main(){ float d=length(vec2(q.x-clamp(q.x,0.,L),q.y)); float c=smoothstep(w+1.,max(w-1.,0.),d);
 float g=halo*(.55*exp(-d/(w*2.2+2.))+.16*exp(-d/(w*5.+14.))); o=vec4((vec3(1.)*c*3.+col*g)*k,1);}""")


def lineas(dst, segs, col, halo=1., res=(W, H), modo=moderngl.MAX):
    """segs: (n, 9) = x0 y0 x1 y1 ancho alcance_halo brillo z0 z1, en píxeles."""
    if not len(segs): return
    b = ctx.buffer(np.asarray(segs, "f4").tobytes()); va = ctx.vertex_array(_lin, [(b, "4f 3f 2f/i", "seg", "att", "zz")])
    dst.use(); _lin["R"].value = res; _lin["col"].value = tuple(col); _lin["halo"].value = halo
    ctx.enable(moderngl.BLEND); ctx.blend_equation = modo; ctx.blend_func = moderngl.ONE, moderngl.ONE
    va.render(moderngl.TRIANGLE_STRIP, 4, instances=len(segs)); ctx.blend_equation = moderngl.FUNC_ADD; ctx.disable(moderngl.BLEND); va.release(); b.release()


def rayo(seed, a=(0, 1.), b=(0, 0), rug=.17, ramas=9, niv=7):
    """Rayo fractal entre a y b: lista de (puntos Nx2, grosor, brillo, avance del inicio)."""
    r = np.random.default_rng(seed)

    def frac(a, b, rug, niv):
        P = [np.array(a, float), np.array(b, float)]
        for i in range(niv):
            Q = [P[0]]
            for p, q in zip(P, P[1:]):
                d = q - p; m = (p + q) / 2 + np.array([-d[1], d[0]]) * r.normal() * rug; Q += [m, q]
            P = Q; rug *= .93
        return np.array(P)
    T = frac(a, b, rug, niv); out = [(T, 1., 1., 0.)]; L = np.linalg.norm(np.subtract(b, a))
    for i in range(ramas):
        k = int(len(T) * r.uniform(.12, .86)); d = T[min(k + 6, len(T) - 1)] - T[k]; an = math.atan2(d[1], d[0]) + r.choice([-1, 1]) * r.uniform(.35, .95)
        l = L * r.uniform(.10, .34); B = frac(T[k], T[k] + l * np.array([math.cos(an), math.sin(an)]), .16, 5); out.append((B, .42, .5, k / len(T)))
        if r.random() < .6:
            j = r.integers(8, 26); an += r.choice([-1, 1]) * .7; out.append((frac(B[j], B[j] + l * .4 * np.array([math.cos(an), math.sin(an)]), .16, 4), .25, .3, k / len(T) + .1))
    return out


# ------------------------------------------------------------------ esferas (moléculas)
_esf = ctx.program(vertex_shader="""#version 330
in vec4 pr; in vec4 cl; uniform mat3 M; uniform vec3 C; uniform vec2 F; out vec2 q; out vec3 v; flat out float r; flat out vec4 c; out vec3 w;
void main(){ int i=gl_VertexID; q=vec2((i&1)==0?-1.:1.,(i&2)==0?-1.:1.); vec3 e=M*(pr.xyz-C); r=pr.w; c=cl; v=e; w=pr.xyz;
 vec3 p=e+vec3(q*r*1.04,0); float z=-p.z; gl_Position=vec4(p.xy*F,(z-.1)/(30.-.1)*2.*z-z,z); if(z<.5) gl_Position=vec4(9,9,9,1); q*=1.04;}""", fragment_shader="""#version 330
in vec2 q; in vec3 v,w; flat in float r; flat in vec4 c; out vec4 o; uniform mat3 M; uniform vec3 luz; uniform float eje; uniform vec3 niebla;
void main(){ float k=1.-dot(q,q); if(k<0.) discard; vec3 n=vec3(q,sqrt(k)); vec3 nw=transpose(M)*n; vec3 a=normalize(vec3(-w.x,0.,-w.z)); float d=length(w.xz);
 float dif=max(dot(nw,a)*.75+.25,0.)*eje/(.25+d*d); float am=.10+.16*max(nw.y,0.); vec3 h=normalize(M*a+vec3(0,0,1)); float sp=pow(max(dot(n,h),0.),42.)*eje/(.4+d*d);
 float ri=pow(1.-n.z,3.); vec3 x=c.rgb*(am+dif*luz)+luz*sp*.9+c.rgb*ri*.35+c.rgb*c.a*(.55+.45*n.z);
 float f=exp(-max(-v.z-2.,0.)*.17); o=vec4(mix(niebla,x,f),1);}""")


def esferas(dst, pr, cl, M, C, F, luz, eje, niebla):
    b = ctx.buffer(np.hstack([pr, cl]).astype("f4").tobytes()); va = ctx.vertex_array(_esf, [(b, "4f 4f/i", "pr", "cl")])
    dst.use(); _esf["M"].write(np.asarray(M, "f4").T.tobytes()); _esf["C"].value = tuple(C); _esf["F"].value = F
    for k, x in dict(luz=luz, eje=eje, niebla=niebla).items(): _esf[k].value = x
    ctx.enable(moderngl.DEPTH_TEST); va.render(moderngl.TRIANGLE_STRIP, 4, instances=len(pr)); ctx.disable(moderngl.DEPTH_TEST); va.release(); b.release()


# ------------------------------------------------------------------ pases de pantalla
nubes = Pase(RUIDO + """
uniform float t,f,hz,asp,luz,cob; uniform vec3 cam; uniform vec2 rx; uniform vec3 tinte;   // rx: x,z del rayo
void main(){ vec3 rd=normalize(vec3((uv.x-.5)*asp,uv.y-hz,f)); float y=max(rd.y,0.);
 vec3 sky=mix(vec3(.030,.062,.105),vec3(.007,.014,.030),smoothstep(0.,.55,y)); float dx=atan(rd.x,rd.z)-atan(rx.x-cam.x,rx.y-cam.z);
 sky+=tinte*luz*.10*exp(-dx*dx*7.)*exp(-y*2.5); vec3 c=vec3(0); float T=1.;
 if(rd.y>.012){ float a=(1.55-cam.y)/rd.y,b=(3.1-cam.y)/rd.y; b=min(b,a+7.); float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5); float ds=(b-a)/22.;
  for(int i=0;i<22;i++){ vec3 p=cam+rd*(a+(float(i)+j)*ds); float hh=(p.y-1.55)/1.55; vec3 q=p*vec3(1.5,2.3,1.5)+vec3(t*.10,0,t*.05);
   float den=fbm(q*1.25+2.*n3(q*.45)); den=smoothstep(cob,cob+.20,den+.10*(1.-abs(hh*2.-1.)))*(1.-smoothstep(.75,1.,hh)); if(den<.01) continue;
   float lo=smoothstep(.30,.75,fbm(q*1.25+vec3(0,.55,0))); vec2 e=p.xz-rx; float dr=dot(e,e)+.8*(p.y-1.7)*(p.y-1.7);
   vec3 l=mix(vec3(.060,.100,.165),vec3(.012,.020,.040),lo)*(.65+.7*hh)+tinte*luz*(1.0/(.35+dr*1.1))*(1.15-.75*lo);
   float al=1.-exp(-den*ds*3.6); float fg=exp(-length(p-cam)*.055); c+=T*al*mix(vec3(.030,.062,.105),l,fg); T*=1.-al; if(T<.03) break; } }
 o=vec4(c+sky*T,1);}""")

cielo = Pase(RUIDO + """
uniform sampler2D nub; uniform float f,hz,asp,luz; uniform vec3 cam; uniform vec2 rx; uniform vec3 tinte; uniform float choque; uniform vec2 rr;
void main(){ vec2 u=uv; vec3 rd=vec3((uv.x-.5)*asp,uv.y-hz,f); vec2 dh=normalize(rd.xz), to=rx-cam.xz; float al=dot(to,dh), b=abs(to.x*dh.y-to.y*dh.x);
 float alt=rd.y/length(rd.xz)*max(al,.1)+cam.y; float R=choque*(1.+.10*(n2(vec2(alt*9.,3.))-.5)+.05*(n2(vec2(alt*31.,8.))-.5)); float s=0.;
 if(choque>0.){ float w=.05+.04*R; float k=(b-R)/w; s=exp(-k*k)*step(0.,al); u.x+=sign(to.x*dh.y-to.y*dh.x)*s*k*.035; }
 vec3 c=texture(nub,u).rgb; float az=atan(rd.x,rd.z)+cam.x*.02; float el=rd.y/length(rd.xz);
 for(int i=0;i<3;i++){ float fi=float(i); float m=.125-.036*fi; float hgt=m*(.25+1.1*f2(vec2(az*(7.+5.*fi)+13.*fi+cam.x*.03*fi,2.+7.*fi))); 
  float e=smoothstep(.0012,-.0012,el-hgt); float gr=f2(vec2(az*70.,el*110.+fi*5.)); vec3 mc=mix(vec3(.024,.050,.086),vec3(.006,.012,.022),fi/2.); float dx=az-atan(to.x,to.y);
  mc*=.75+.5*gr; mc+=tinte*luz*(.16-.05*fi)*exp(-dx*dx*9.)*smoothstep(.25,.75,gr)*smoothstep(hgt-.05,hgt,el); c=mix(c,mc,e);}
 if(choque>0.) c+=vec3(.0545,.672,.631)*(s*.55+.05*smoothstep(R,R*.6,b)*step(0.,al))*exp(-max(alt,0.)*.25)*rr.x;
 o=vec4(c,1);}""")

agua = Pase(RUIDO + """
uniform sampler2D m; uniform float f,hz,asp,t,luz; uniform vec3 cam; uniform vec2 rx; uniform vec3 tinte; uniform float choque; uniform vec2 rr;
void main(){ float dy=hz-uv.y; if(dy<=0.){o=texture(m,uv);return;} float z=cam.y*f/dy; vec2 p=vec2((uv.x-.5)*asp/f*z,z)+cam.xz;
 vec2 g=vec2(f2(p*vec2(9.,5.)+t*vec2(.5,.9)),f2(p*vec2(8.,5.)+40.-t*vec2(.4,.7)))-.5; g+=.5*(vec2(n2(p*31.+t),n2(p*33.-t))-.5); float at=1./(1.+z*.22);
 float d=length(p-rx); float s=0.; if(choque>0.){ float k=(d-choque)/(.05+.03*choque); s=exp(-k*k); g+=normalize(p-rx)*s*k*.8; }
 vec2 u=vec2(uv.x+g.x*.055*at,2.*hz-uv.y+g.y*.24*at*(.25+dy*2.)); vec3 c=texture(m,clamp(u,vec2(.002),vec2(.998,.998))).rgb;
 float fr=mix(.38,.85,exp(-dy*7.)); c=c*fr*vec3(.80,.95,1.05)+vec3(.0025,.0065,.0125);
 c+=tinte*luz*.10*pow(max(g.y*2.+.35,0.),3.)/(.3+d*d*.35)+vec3(.0545,.672,.631)*s*(.35+.9*max(g.x+g.y+.2,0.))*rr.x; o=vec4(c,1);}""")

suma = Pase("uniform sampler2D a,b; uniform float ka,kb; void main(){o=vec4(texture(a,uv).rgb*ka+texture(b,uv).rgb*kb,1);}")
copia = Pase("uniform sampler2D a; void main(){o=texture(a,uv);}")
brillo = Pase("uniform sampler2D a; uniform float u; void main(){vec3 c=texture(a,uv).rgb; float m=max(c.r,max(c.g,c.b)); o=vec4(min(c*max(m-u,0.)/(m+1e-4),vec3(6.)),1);}")
gauss = Pase("uniform sampler2D a; uniform vec2 d; void main(){vec3 c=vec3(0); float s=0.; for(int i=-8;i<=8;i++){float w=exp(-float(i*i)/26.); c+=texture(a,uv+d*float(i)).rgb*w; s+=w;} o=vec4(c/s,1);}")
revelar = Pase("""uniform sampler2D a,b1,b2; uniform float gan,ex; uniform vec3 fundido;
void main(){vec3 c=texture(a,uv).rgb+gan*(texture(b1,uv).rgb*.55+texture(b2,uv).rgb*.75); c*=ex; vec2 q=uv-.5; c*=1.-.62*dot(q,q)*1.5; c+=fundido;
 c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14); c=clamp(c,0.,1.); o=vec4(mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,c)),1);}""")
final = Pase(RUIDO + """uniform sampler2D a; uniform vec4 an[6]; uniform int na; uniform vec3 mu; uniform float t,lluvia,luz; uniform vec2 sac;
void main(){vec2 px=vec2(uv.x*1080.,(1.-uv.y)*1920.); vec2 u=px+sac; for(int i=0;i<na;i++){vec2 d=px-an[i].xy; float l=length(d); float k=(l-an[i].z)/60.; u-=d/max(l,1.)*exp(-k*k)*k*an[i].w;}
 if(mu.y>0.){float l=abs(px.x-540.); float k=(l-mu.x)/mu.z; u.x-=sign(px.x-540.)*exp(-k*k)*k*mu.y;}
 u=abs(u); u=vec2(1080.,1920.)-abs(vec2(1080.,1920.)-u); vec3 c=texture(a,vec2(u.x/1080.,1.-u.y/1920.)).rgb;
 if(lluvia>0.){ for(int i=0;i<3;i++){float fi=float(i); vec2 r=vec2(px.x*(.030+.018*fi)+px.y*.004,px.y*.0016*(1.4-.3*fi)-0.+t*(4.6-fi)+fi*3.); vec2 id=floor(r*vec2(1,1)); float h=fract(sin(dot(id,vec2(127.1,311.7))+fi)*43758.5); vec2 g=fract(r)-vec2(.2+.6*h,.5);
   c+=vec3(.55,.75,.9)*lluvia*step(.72,h)*smoothstep(.055,.0,abs(g.x))*smoothstep(.5,.0,abs(g.y))*(.10+.30*luz)*(1.-.25*fi);} }
 float gn=fract(sin(dot(px+fract(t)*97.,vec2(12.9898,78.233)))*43758.5)-.5; o=vec4(c+gn*.018,1);}""")
_spr = ctx.program(vertex_shader="""#version 330
uniform vec4 r; uniform float g; out vec2 uv; void main(){int i=gl_VertexID; vec2 q=vec2((i&1),(i>>1)); uv=vec2(q.x,q.y); vec2 p=(q-.5)*r.zw; float c=cos(g),s=sin(g); p=vec2(p.x*c-p.y*s,p.x*s+p.y*c)+r.xy; gl_Position=vec4(p.x/540.-1.,1.-p.y/960.,0,1);}""",
    fragment_shader="#version 330\nin vec2 uv; out vec4 o; uniform sampler2D a; uniform float al; uniform vec3 mul; void main(){vec4 c=texture(a,uv); o=vec4(c.rgb*mul,c.a)*al;}")
_sv = ctx.vertex_array(_spr, [])


def sprite(dst, tex, cx, cy, w, h, al=1., mul=(1, 1, 1), giro=0.):
    """Imagen RGBA premultiplicada, centrada en (cx, cy) en píxeles."""
    dst.use(); tex.use(0); _spr["a"].value = 0; _spr["r"].value = (cx, cy, w, h); _spr["al"].value = al; _spr["mul"].value = mul; _spr["g"].value = giro
    ctx.enable(moderngl.BLEND); ctx.blend_func = moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA; _sv.render(moderngl.TRIANGLE_STRIP, 4); ctx.disable(moderngl.BLEND)


def textura(im):
    a = np.asarray(im.convert("RGBA")).astype("u2"); a[..., :3] = a[..., :3] * a[..., 3:] // 255
    t = ctx.texture(im.size, 4, a.astype("u1").tobytes()); t.build_mipmaps(); t.filter = moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR; t.repeat_x = t.repeat_y = False
    return t


sol = Pase(RUIDO + """uniform float t; uniform vec4 s[5]; uniform vec3 fondo;
void main(){vec2 px=vec2(uv.x*1080.,(1.-uv.y)*1920.); vec3 c=fondo*(1.-.5*length(uv-.5)); for(int i=0;i<5;i++){ if(s[i].z<1.) continue; vec2 q=(px-s[i].xy)/s[i].z; float r=length(q); 
  if(r<1.){float z=sqrt(1.-r*r); vec3 n=vec3(q,z); float a=t*.25+float(i)*2.; n.xz=mat2(cos(a),sin(a),-sin(a),cos(a))*n.xz; float g=fbm(n*7.+fbm(n*4.+t*.3)*3.); float m=smoothstep(.36,.66,g);
   vec3 k=mix(vec3(.75,.13,.012),vec3(1.7,.80,.20),m); k*=.45+.75*z; c=mix(c,k,smoothstep(1.,.985,r)); }
  else { float a=atan(q.y,q.x); float e=.7+.6*n3(vec3(cos(a)*3.,sin(a)*3.,t*.6+float(i))); c+=vec3(1.1,.40,.06)*exp(-(r-1.)*7./e)*.55; } }
 o=vec4(c,1);}""")
