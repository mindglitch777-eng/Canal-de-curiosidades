"""Video 30: el hombre de los siete rayos. Uso y orden de trabajo: LEEME.md."""
from plm import *
VEL = 1.22
VOZ, T, F, FIN = motor.encadena("rayos", VEL, .12)
LIBR = open(AQ + "/rayos.glsl").read(); GENTE = open(AQ + "/gente.glsl").read()
S = lambda cuerpo, antes="": LIBR + antes + "float escena(vec3 p){ INI " + cuerpo + " FINN }"

# ---------------------------------------------------------------- decorados
CAMPO = S("d=bosque(p,a0.x); YA")
RAYF = S("""u(d,rayos(p,-3.2),50,p); u(d,p.y+.04*vn(p*2.),27,p); YA for(int i=0;i<6;i++){ float f=float(i); J(iconito(p-vec3((f-2.5)*.72,a0.y+.06*sin(t*7.+f),.7),clamp(a0.x-f,0.,1.15)*a0.z)) }
 if(a1.x>.01){ float x=9.; float X=mix(-1.75,1.75,a1.x); vec3 q=p-vec3(0,a1.y,.8); q.y+=.07*sin(q.x*4.); u(x,cap(q,vec3(-1.9,0,0),vec3(X,0,0),.085),4,q); J(x) J(llama(q-vec3(X+.05,0,.1),.42)) }""")
ZAPATO = S("""d=bosque(p,2.); YA { vec3 q=p-vec3(-.1,.10+a0.y,.3); q.yz=R(-.12)*q.yz; q.xz=R(-.62)*q.xz; float x=9.; if(length(q-vec3(0,1.6,0))<4.6){ float c=smin(eli(q-vec3(0,.72,.55),vec3(.98,.78,1.65)),cap(q,vec3(0,.9,-.55),vec3(0,2.5,-.65),.80),.35); c=smax(c,-(q.y-.14),.1); vec3 h=q-vec3(0,1.28,1.25); c=smax(c,-(length(h)-.62-.07*sin(atan(h.x,h.z)*7.)),.08); u(x,c*.85,9,q); u(x,smax(eli(q-vec3(0,.16,.42),vec3(1.10,.9,1.86)),abs(q.y-.08)-.13,.06),71,q); u(x,tor((q-vec3(0,2.62,-.65)),.78,.17),81,q);
  for(int i=0;i<4;i++){ float f=float(i); u(x,cap(q,vec3(-.45,1.55+.27*f,.42-.20*f+.04*f*f),vec3(.45,1.67+.27*f,.42-.20*f+.04*f*f),.10),73,q); }
  vec3 k=q-vec3(-.02,1.12,1.22); u(x,eli(k,vec3(.52,.30,.52)),71,k); k-=vec3(0,.10+.16*a0.x,.10); k.xy=R(.35*sin(t*15.))*k.xy; u(x,smin(cap2(k,vec3(0,-.3,0),vec3(0,.42,.12),.27,.30),esf(k-vec3(0,.42,.12),.30),.1),12,k); u(x,eli(k-vec3(0,.52,.36),vec3(.17,.19,.09)),13,k); u(x,cap(q,vec3(0,2.4,-.65),vec3(0,6.,-.8),.62),83,q); } else x=length(q-vec3(0,1.6,0))-4.2; J(x*.9) }""")
RUTA = S("d=bosque(p,a0.x); u(d,max(p.y-.06-.03*vn(vec3(p.x+a0.x,p.yz)*2.),abs(p.z-.2)-1.9+.1*sin((p.x+a0.x)*2.)),95,p+vec3(a0.x,0,0)); YA J(camion(p-a1.xyz,a1.w))")
JARDIN = S("""d=bosque(p,.8); YA J(casa((p-vec3(-1.15,0,-2.6))/1.05,0.)*1.05) { float n=clamp(floor(p.x/.42+.5),-8.,8.); vec3 q=p-vec3(n*.42,.45,-.85); float x=9.; u(x,caja(q,vec3(.13,.52,.05),.05),4,q); u(x,caja(p-vec3(0,.52,-.92),vec3(4.,.07,.04),.03),4,p); J(x) }
 for(int i=0;i<6;i++){ float f=float(i); J(flor((p-vec3(-2.1+.84*f+.2*sin(f*5.),0,1.2+.5*sin(f*3.)))/1.1,i%3==0?3:i%3==1?19:27)) }
 if(a1.w<90.){ float x=9.; vec3 q=p-a1.xyz; if(length(q)<1.3){ q.xy=R(-a1.w)*q.xy; u(x,cil(q,.30,.32,.06),30,q); u(x,cap(q,vec3(-.2,-.15,0),vec3(-.72,.28,0),.07),30,q); u(x,eli(q-vec3(-.76,.32,0),vec3(.10,.17,.17)),30,q); u(x,torz(q-vec3(.12,.30,0),.26,.05),30,q); } else x=length(q)-.9; J(x) if(a0.y>.5) for(int i=0;i<8;i++){ float f=float(i); float k=fract(t*1.7+f*.38); J((M=35,L=p,esf(p-a1.xyz-vec3(-.80-.55*k,.25-1.5*k*k,.10*sin(f*9.)),.065))) } }""")
GARITA = S("""d=bosque(p,3.1); YA { float x=9.; vec3 q=p-vec3(0,0,-.1); vec3 k=vec3(abs(q.x),q.yz); u(x,caja(q-vec3(0,.62,.75),vec3(1.75,.62,.28),.1),15,q.yxz); u(x,caja(q-vec3(0,1.28,.80),vec3(1.92,.09,.45),.06),30,q); u(x,cap(k,vec3(1.72,0,.5),vec3(1.72,4.7,.5),.13),9,q); u(x,cap(k,vec3(1.72,0,-1.),vec3(1.72,4.7,-1.),.13),9,q); vec3 r=q-vec3(0,4.75,-.2); u(x,max(abs(abs(r.x)*.42+r.y-.75)-.13,max(abs(r.x)-2.25,abs(r.z)-1.4))*.85-.04,98,q);
  vec3 s=q-vec3(-1.05,1.62+a0.y,1.0); u(x,caja(s,vec3(.42,.05,.32),.03),4,s); u(x,caja(s+vec3(-.05,.08,0),vec3(.46,.05,.34),.03),4,s); s=q-vec3(1.15,1.62,.95); u(x,cil(s,.20,.24,.05),19,s); u(x,torz(s-vec3(.24,0,0),.13,.05),19,s); J(x) }""")
RIO = S("""d=bosque(p,1.1); { float o_=1.15+.22*sin(p.x*1.5+.6); u(d,max(p.y-.12-.05*sin(p.z*4.+t*3.+sin(p.x*2.))-.03*sin(p.x*5.-t*2.),o_-p.z)*.8,93,p); u(d,length(vec2(p.y*.8,p.z-o_))-.22-.05*vn(p*4.),95,p); } YA
 if(a0.w>.5){ float x=9.; u(x,cap2(p,a0.xyz,a1.xyz,.085,.03),9,p); u(x,cap(p,a1.xyz,vec3(a1.x+.2,.15,2.3),.016)*.8,4,p); u(x,esf(p-vec3(a1.x+.2,.22+.05*sin(t*5.),2.3),.12),3,p); u(x,torz(p-mix(a0.xyz,a1.xyz,.12)-vec3(0,-.12,.05),.10,.05),10,p); J(x) }
 if(a2.x<90.){ float x=9.; vec3 q=p-vec3(a2.x,.50,.55); if(length(q-vec3(0,.4,0))<1.5){ float r=.46+.12*q.y; u(x,max(cil(q,r,.48,.05),-cil(q-vec3(0,.2,0),r-.08,.45,.03))*.9,10,q); u(x,tor(q-vec3(0,.47,0),.52,.05),3,q); } else x=length(q-vec3(0,.4,0))-1.; J(x) for(int i=0;i<3;i++){ float f=float(i)-1.; if(f>a2.y) continue; vec3 k=q-vec3(f*.22,.62,.05*f); k.xy=R(-1.57-f*.3+.08*sin(t*13.+f*2.))*k.xy; J(trucha(k,.50)) } }
 if(o1.w>.02) J(oso(p,o1.xyz,vec3(o1.w,a2.z,0),o2,o3,o4)) if(a3.w>.02){ vec3 k=p-a3.xyz; k.xy=R(-.5-.35*sin(t*12.))*k.xy; J(trucha(k,a3.w)) } J(palo(p))
 if(a1.w>.02) for(int i=0;i<5;i++){ float f=float(i)*1.2566+t*5.; float x=9.; vec3 q=p-o1.xyz-vec3(1.15*cos(f),1.05+.12*sin(f*2.),.9*sin(f))*o1.w; u(x,esf(q,.14*a1.w),30,q); J(x) }""")
MONTE = S("""u(d,p.z+14.,84,p); { float an=atan(p.x,p.z); float h=a2.w; vec3 q=p; float k=(length(p.xz)*(1.+.07*sin(an*7.)+.04*sin(an*13.+p.y*2.))*1.15+p.y-h+.22*vn(p*2.2)); k=smax(k,p.y-h+.30,.3)*.55; u(d,k,85,p); for(int i=0;i<4;i++){ float f=float(i); vec3 c=p-vec3(-6.+4.*f,-1.2,-7.5-sin(f*3.)); u(d,(length(c.xz)*1.2+c.y-3.4-.8*sin(f*5.)+.2*vn(p*2.))*.55,85,vec3(p.x,c.y+a2.w-3.4-.8*sin(f*5.),p.z)); } } YA
 { vec2 o_=vec2(sin(floor(atan(p.x,p.z+.001)*1.6+.5)/1.6),cos(floor(atan(p.x,p.z+.001)*1.6+.5)/1.6)); vec3 c=vec3(o_.x*3.1,a2.w-3.55,o_.y*3.1); J(pino(p-c,.62)) }
 J(nube(p-vec3(-2.9*a0.x,-.65,.2))) J(nube(p-vec3(2.9*a0.x,-.75,.1))) if(a0.y>.02){ J(rayo(p-vec3(-1.25*a0.x,-.4,.1),vec4(b0.xyz,a0.y),b1)) J(rayo(p-vec3(1.3*a0.x,-.45,.1),vec4(b0.xyz,a0.y),b1)) }""")
ADENTRO = S("""d=bosque(p,2.2); YA J(casa((p-vec3(.55,0,-1.9))/1.42,a0.x)*1.42) if(a0.y>.5){ PASO=a0.z; J(persona(p,a1.xyz,a1.w,.05*sin(t*9.)*a0.w,0,a2,1.)) }""")
DUDA = S("""u(d,rayos(p,-3.2),50,p); u(d,p.y+.04*vn(p*2.),27,p); YA J(gente(p,a0.xyz,vec4(a0.w,a2.w,0,0),1,a1,vec3(-1.05,-2.45,.35),a2.xyz)) J(llama(p-a0.xyz-vec3(0,.95,.1)*a0.w,a3.w*a0.w))""", GENTE)

# ---------------------------------------------------------------- dirección
FDO = lambda a, b: dict(f1=a, f2=b)
CIELO, MORA, FUEGO, VERDE, ORO, ROJO = FDO((.05, .30, .66), (.16, .52, .86)), FDO((.20, .10, .52), (.45, .16, .62)), FDO((.80, .16, .10), (.95, .45, .08)), FDO((.04, .42, .40), (.10, .62, .50)), FDO((.80, .30, .04), (.96, .58, .08)), FDO((.55, .04, .12), (.80, .12, .20))
SOL = dict(kl=norm((.55, .80, .65)), kc=(1.75, 1.35, .90), fc=(.16, .27, .38), rl=norm((-.75, .5, -.55)), rc=(1.3, 1.0, .6)), dict(c1=(.12, .50, .92), c2=(.72, .90, 1.))
TORM = dict(kl=norm((.45, .80, .75)), kc=(1.30, 1.20, 1.55), fc=(.26, .22, .50), rl=norm((-.75, .4, -.6)), rc=(1.9, .8, 1.5)), dict(c1=(.16, .10, .42), c2=(.62, .32, .66))
OCASO = dict(kl=norm((-.5, .62, .7)), kc=(1.85, 1.10, .72), fc=(.28, .20, .46), rl=norm((.8, .3, -.5)), rc=(1.8, .6, .6)), dict(c1=(.42, .16, .50), c2=(1., .52, .20))
CAIDOS = ((-1.05, -2.45, .35), (1.05, -2.45, .35)); lerp = lambda a, b, k: tuple(mez(x, y, k) for x, y in zip(a, b))
BASE = dict(gp=(0, -90, 0), ge=(0, 0, 0, 0), ga=(0, 0, 0, 0), gz=CAIDOS[0], gr=CAIDOS[1], rs=(1, 0, 0, 0), so=(0, 0, 0, 0), ray=0., nu=(0, 0, 0, 0), nc=(0, 0, 0, 0), b0=(0, 0, 0, 0), b1=(0, 1, 0, 0), hm=(0, 0, 0, 0), bi=(0, 0, 0, 99), ch=(0, 0, 0, 0),
            o1=(0, 0, 0, 0), o2=(0, 0, 0, 0), o3=(-1.4, -2.4, .5), o4=(1.4, -2.4, .5), pl=(0, 0, 0, 99), a0=(0, 0, 0, 0), a1=(0, 0, 0, 0), a2=(99, 0, 0, 5), a3=(0, 2.4, 0, 0), **MORA)
def D(gl, t, cam, mir, cl=SOL, foc=2.45, foco=None, ab=.6, tex=(), dest=0., **k):
    """Un cuadro. dest: destello del rayo (0 a 1)."""
    l = dict(cl[0]); l["kc"] = tuple(v * (1 + .55 * dest) + w * dest for v, w in zip(l["kc"], (.2, .3, .7))); l["fc"] = tuple(v * (1 + .9 * dest) for v in l["fc"])
    return dibuja(gl, t, cam, mir, foc, foco=foco, ab=ab, luz=l, tex=[(*q[:4], q[4] * .93, *q[5:]) for q in tex], **{**BASE, **cl[1], **k})
def roy(x=0, z=0, e=.62, y=None, gi=0., paso=0., boca=.5, enojo=0., mx=0., my=0., mi=CAIDOS[0], md=CAIDOS[1], cejas=1, pelo=0, hollin=0., fuego=0., som=(0, 0, 0, 0), salto=0.):
    return dict(gp=(x, 4.28 * e if y is None else y, z) if not salto else (x, (4.28 * e if y is None else y) + salto, z), ge=(e, gi, paso, 0), ga=(boca, enojo, mx, my), gz=mi, gr=md, rs=(cejas, pelo, hollin, fuego), so=som)
SIN = (0, 0, 0, 99)                                                                 # sin sombrero
def nube(x, y, e=.8, z=-.2, boca=.1, enojo=.8, mx=0., my=-.8): return dict(nu=(x, y, z, e), nc=(boca, enojo, mx, my))
def golpe(e, A, B, g=.20):
    """El rayo que cae en e=0: el dibujo del rayo, el esqueleto y el destello."""
    return dict(b0=(*A, min(1, max(0, (e + .13) / .12)) if -.12 < e < .40 else 0), b1=(*B, g * (1 + .25 * sin(e * 60))), ray=float(0 <= e < .24 or .32 <= e < .49), dest=exp(e, 7) if e >= 0 else 0.)
TIEMBLA = lambda t, e: (.05 * sin(t * 90) if 0 <= e < .5 else 0.)
ESTIRA = ((-1.65, -.95, .3), (1.65, -.95, .3))
vuela = lambda e, h=1.3, d=.75: (0, h * sin(pi * min(1, max(0, e / d))), 0, .5 * sin(2 * pi * min(1, max(0, e / d))))    # el sombrero salta y vuelve a caer

def gancho(t, d):                                   # d: segundos desde el arranque; negativo en el cierre del bucle
    e = d - .62; sx, sy = sac(t, e, 6, .16); g = golpe(e, (-.05, 4.6, .3), (0, 3.55, .35), .22); v = pop(d - 1.10, 12); q = d > 1.5; c = ss(-1.05, 0, d); u = d - 1.55
    huye = lambda w: .80 * sin(max(0, w) * 4.6) * ss(0, .3, w)                           # Roy se escapa y la nube lo sigue
    return D(CAMPO, t, (.35 - .16 * d + sx, 2.2 + sy, 10.2 - .32 * d - .5 * ss(1.4, 1.8, d)), (0, 2.75, 0), TORM, foco=9., a0=(1.2, 0, 0, 0),
        tex=[("¡VIVE!", 0, 4.32, 1.0, .62 * v * (not q), 33), ("¿CUÁNTOS MÁS?", 0, 5.85, .4, .68 * pop(u), 22)],
        hm=(huye(u), 3.3, 0, ss(.5, .8, e)), **g, **nube(.04 * sin(t * 60) * (e < 0) * c + huye(u - .22), 5.35 if e < 0 else 5.35 + .12 * sin(t * 6) - .5 * ss(0, .3, u), .86, boca=.1 if e < -.1 else .9, enojo=1. if e < .2 else .5, mx=.0),
        **roy(TIEMBLA(t, e) + huye(u), 0, .62, y=4.28 * .62 + .10 * abs(sin(t * 15)) * q, gi=.03 * sin(t * 6) - .14 * cos(u * 4.6) * q, paso=t * 15 * q, boca=.35 if e < 0 else 1. if e < .5 else .55 + .3 * sin(t * 9) if not q else -.6, enojo=-.3 if e < 0 else -.8, mx=.3 * sin(t * 3) if e < .5 else 0, my=.0 if not q else .9, mi=CAIDOS[0] if e < 0 or e > .5 else ESTIRA[0], md=CAIDOS[1] if e < 0 else ESTIRA[1] if e < .5 else lerp(CAIDOS[1], (1.35, -.75, .8), v if not q else 1 - ss(1.5, 1.7, d)), cejas=1, pelo=float(e > 0), hollin=.75 * (e > .4), som=vuela(e) if e > 0 else (0, 0, 0, 0)))

NOF = 13.90; NOC = 21.57                            # vuelan las cejas; "por las dudas"
def cuadro(t):
    E = lambda i: T[i] - .06; nb = nube
    if t < E(1): return gancho(t, t)
    if t < E(2):                                    # elegí: tres números y una mecha
        d = t - T[1]; o = [(3.61, "0", 35), (4.15, "1", 22), (4.46, "6", 32)]; r = t >= 3.55
        return D(RAYF, t, (.2 - .1 * d, 2.3, 10.2 - .3 * d), (0, 2.6, 0), foco=9.2, a3=(0, 2.6, t * .4, 0), a1=(1 - d / 1.72, 3.55, 0, 0), **VERDE,
            tex=[(s, (i - 1) * 1.45, 4.95 + .08 * sin(t * 8 + i), .5, 1.15 * pop(t - q, 13), c) for i, (q, s, c) in enumerate(o)] if r else [("¡ELEGÍ!", 0, 4.9, .5, .70 * pop(d))],
            **roy(0, .1, .56, gi=.04 * sin(t * 9), boca=-.7, enojo=-.8, mx=mez(-1, 1, ss(3.7, 4.6, t)), my=.9, mi=(-.62, -.75, .95), md=(.62, -.75, .95)))
    if t < E(3):                                    # el cero se lleva un rayo; faltan seis
        d = t - T[2]; e = t - 5.70; w = t - 6.25; sx, sy = sac(t, e, 6, .16); k = max(0, e - .12); g = golpe(e, (.2, 7.2, .8), (0, 5.4, .9), .25); g["ray"] = 0.; caida = 4.75 - 7 * k * k
        return D(RAYF, t, (sx, 2.3 + sy, 10.1), (0, 2.6, 0), foco=9.2, a3=(0, 2.6, -t * .3, 0), a0=((t - 6.35) / .13 if w > 0 else 0, 4.35, .92, 0), hm=(0, 4.2, .4, float(0 < e < .5)), **{**(CIELO if e < 0 else ROJO), **g},
            tex=[("0", .04 * sin(t * 70) * (e > 0), caida, .5, 1.6 * pop(d) * (caida > -1 and w < 0), 35 if e < 0 else 5), ("¡ERROR!", 0, 5.55 if w > 0 else 4.3, .9, (.62 if w < 0 else .0) * pop(e - .15), 4), ("LE FALTAN", 0, 5.4, .6, .72 * pop(w), 22)],
            **roy(0, .1, .60, gi=.03 * sin(t * 9) + TIEMBLA(t, e), boca=.4 if e < 0 else 1., enojo=-.2 if e < 0 else -1., my=.9, mi=lerp(CAIDOS[0], (-.95, -.3, .85), pop(e)), md=lerp(CAIDOS[1], (.95, -.3, .85), pop(e))))
    if t < 9.98:                                    # Roy se presenta; el primero
        d = t - T[3]; e = t - 9.62; h = pop(d - .25, 12); sx, sy = sac(t, e, 6, .14); w = t - 8.98; p_ = ss(8.95, 9.2, t)
        return D(CAMPO, t, (-.5 + .25 * d + sx, 2.2 + sy, mez(8.2, 10.0, ss(0, .6, d))), (0, 2.55, 0), SOL if w < 0 else TORM, foco=8.9, a0=(4.2, 0, 0, 0), tex=[("ROY SULLIVAN", 0, 5.25, .4, .60 * pop(d - .1) * (w < 0), 4), ("RAYO 1", 0, 3.62, 1.2, .0)],
            **golpe(e, (1.35, 4.7, .5), (.42, .35, .75)), **nb(mez(3.6, 1.35, p_), 5.1, .78, boca=.9, enojo=1., mx=-.5),
            **roy(TIEMBLA(t, e), 0, .72, gi=.03 * sin(t * 5), boca=.7 if w < 0 else -.3, enojo=.1 if w < 0 else -.7, mx=.9 * p_, my=.7 * p_, md=lerp(CAIDOS[1], (1.02, .42, .75), h * (1 - p_)), mi=(-1.10, -2.45, .3)))
    if t < E(4):                                    # el zapato con el agujero
        d = t - 9.98; return D(ZAPATO, t, (.9 - .35 * d, 2.7, 9.6 - .7 * d), (0, 2.0, .3), OCASO, foco=7.6, ab=.8, a0=(pop(d - .5, 11), .10 * abs(sin(t * 8)), 0, 0), hm=(-.55, 2.0, 1.5, 1.6 * (1 - .4 * ss(0, 1.2, d))), tex=[("RAYO 1", 0, 4.5, 2.1, .55 * pop(d + .1))])
    if t < 13.62:                                   # el segundo, en el camión
        d = t - T[4]; e = t - 12.72; sx, sy = sac(t, e, 6, .16); return D(RUTA, t, (.3 - .1 * d + sx, 2.3 + sy, 10.6), (0, 2.75, 0), TORM, foco=9.4, a0=(t * 6.5, 0, 0, 0), a1=(.0, 0, 0, 1.), tex=[("RAYO 2", 0, 5.3, .5, .82 * pop(e - .05))],
            **golpe(e, (-1.55, 4.75, 1.0), (-.25, 3.05, .8)), **nb(mez(-3.6, -1.55, ss(.1, .9, d)), 5.15, .78 if e < 0 else .001, boca=.9, enojo=1., mx=.6),
            **roy(-.05 + TIEMBLA(t, e), -.05, .50, y=2.62 + .05 * sin(t * 31), boca=.0 if e < 0 else 1., enojo=0 if e < 0 else -1., mx=.9 if e < 0 else 0, som=SIN, mi=(-.8, -1.6, .9), md=(.8, -1.6, .9), hollin=.0 if e < .4 else .6))
    if t < E(5):                                    # chau cejas: se van volando
        d = t - 13.62; k = max(0, t - NOF); CE = "{ float x=9.; for(int i=0;i<2;i++){ float g=float(i)*2.-1.; vec3 q=p-vec3(g*(.40+.35*a0.w),3.62+a0.w*2.1,1.05+a0.w); q.xy=R(g*.35*sin(t*22.))*q.xy; q.y-=.25*abs(q.x)*a1.z; u(x,cap2(q,vec3(-.28,0,0),vec3(.28,0,0),.13,.10),61,q); } if(a1.w>.5) J(x) }"
        return D(RAYF.replace("if(a1.x>.01)", CE + " if(a1.x>.01)"), t, (.3 - .4 * d, 2.7, 9.0 - .5 * d), (0, 3.0, 0), foco=8., a3=(0, 2.9, t * .3, 0), a0=(0, 0, 0, min(1.3, k * 1.7)), a1=(0, 0, sin(t * 25), 1), hm=(0, 3.9, -.2, 1.2), tex=[("¡CHAU, CEJAS!", 0, 5.45, .4, .62 * pop(k), 4)], **CIELO,
            **roy(0, 0, 1.0, y=2.75, gi=.03 * sin(t * 7), boca=-.8, enojo=-1., my=.9 * ss(0, .3, k), cejas=0, hollin=.6, som=SIN, pelo=0, mi=(-1.1, -2.5, .3), md=lerp((1.1, -2.5, .3), (1.45, -.55 + .2 * sin(t * 18), .7), ss(.05, .25, k))))
    if t < E(6):                                    # el tercero, regando
        d = t - T[5]; e = t - 15.38; sx, sy = sac(t, e, 6, .16); f = max(0, e); reg = (-.72, 1.62, .75, .12 * sin(t * 4) - .15) if e < 0 else (-.72 - 1.1 * f, max(.35, 1.62 + 2.2 * f - 6 * f * f), .9, -4 * min(f, .7))
        return D(JARDIN, t, (.4 - .2 * d + sx, 2.3 + sy, 10.3), (0, 2.6, 0), SOL if e < -.35 else TORM, foco=9.2, a0=(0, float(e < 0), 0, 0), a1=reg, tex=[("¡EN SU CASA!", 0, 5.85, .3, .70 * pop(e - .45), 4) if e > .42 else ("RAYO 3", -.0, 5.85, .3, .74 * pop(e - .02))],
            **golpe(e, (1.25, 4.35, .5), (.50, 3.40, .45)), **nb(1.45, mez(7.2, 4.72, ss(.15, .7, d)), .66, boca=.1 if e < 0 else .9, enojo=1., mx=-.7), hm=(.4, 3.3, 0, float(e > .5)),
            **roy(.42 + TIEMBLA(t, e), 0, .60, gi=.05 * sin(t * 4), boca=.1 if e < 0 else 1., enojo=-.2 if e < 0 else -1., mx=-.7 if e < .5 else .8, my=-.3 if e < .5 else .8, cejas=0, hollin=.25 if e < .4 else .6, mi=(-1.35, -2.0, .9) if e < 0 else ESTIRA[0], md=CAIDOS[1] if e < 0 else ESTIRA[1], som=vuela(e, 1.) if e > 0 else (0, 0, 0, 0)))
    if t < E(7):                                    # el cuarto: el pelo prendido fuego
        d = t - T[6]; e = t - 17.52; f = ss(.45, .75, e); sx, sy = sac(t, e, 6, .16); g = golpe(e, (0, 7.2, .9), (0, 3.7, .55)); a = abs(sin(t * 11)); w = t - 18.27
        return D(GARITA, t, (-.4 + .2 * d + sx, 2.4 + sy, mez(10.6, 9.6, ss(1.3, 2.2, d))), (0, 2.75, 0), TORM, foco=9.4, a0=(0, .08 * abs(sin(t * 12)) * (e < 0), 0, 0), tex=[("RAYO 4", 0, 5.55, 1.4, .80 * pop(e - .02) * (w < 0)), ("¡FUEGO!", 0, 5.6, 1.4, .64 * pop(w), 32)], **g,
            **roy(TIEMBLA(t, e) + .5 * sin(t * 7) * f, -.35, .66, y=2.92, gi=.12 * sin(t * 14) * f, boca=.1 if e < 0 else 1., enojo=.2 if e < 0 else -1., my=-.6 if e < 0 else .9 * f, cejas=0, hollin=.2 if e < .4 else .7, fuego=1.0 * f, pelo=float(e > 0), som=(0, 0, 0, 0) if e < 0 else (1.2 * e, 3.4 * e, -.2, -5 * e) if e < .8 else SIN, mi=(-.9, -1.75 - .25 * (sin(t * 12) > 0), 1.4) if e < 0 else ESTIRA[0] if e < .5 else (-1.35, .1 + .35 * a, .5), md=(.7, -1.95, 1.4) if e < 0 else ESTIRA[1] if e < .5 else (1.35, .45 - .35 * a, .5)))
    if t < E(8):                                    # el bidón
        d = t - T[7]; h = pop(t - 20.85, 11); q = t - NOC; paso = t * 9; e_ = .66; x = -.15; y = 4.28 * e_ + .10 * abs(sin(paso)); bx, by = mez(x + 1.12 * e_, .95, h), mez(y - 2.75 * e_, y + .35, h); md = ((bx - x) / e_ + .05, (by - y) / e_ + (.55 if h < .5 else -.85), .75)
        return D(CAMPO, t, (.4 - .15 * d, 2.3, 10.2 - .3 * d), (0, 2.6, 0), SOL, foco=9.2, a0=(t * 1.8, 0, 0, 0), tex=[("POR LAS DUDAS", 0, 5.5, .3, .72 * pop(q), 4)], bi=(bx, by, .55, .10 * sin(paso)),
            **nb(mez(-3.4, -1.55, ss(.3, 1.0, d)), 4.75 - .08 * sin(t * 4), .62, z=-1., boca=.0, enojo=-.6 if q < 0 else .9, mx=.8 if (t % 1.2) < .7 else -.6, my=-.2 if q < 0 else -.8), hm=(x - .1, y + .6, -.1, .7),
            **roy(x, 0, e_, y=y, gi=.05 * sin(paso), paso=paso, boca=-.3 if q < 0 else .5, enojo=.4 if q < 0 else -.1, mx=-.9 if q > 0 else .3, my=.3, cejas=0, pelo=1, hollin=.45, som=SIN, md=md, mi=(-1.05, -2.2, .35 + .5 * sin(paso))))
    if t < 24.52:                                   # el quinto: la nube lo persigue
        d = t - T[8]; a = ss(23.5, 24.2, t); nx = mez(mez(-4., -1.35, ss(.1, .7, d)), -3.9, ss(23.75, 24.35, t)); return D(RUTA, t, (.3, 2.2, 10.6), (0, 2.75, 0), OCASO, foco=9.4, a0=(t * 7 + 9 * max(0, t - 23.5), 0, 0, 0), a1=(.15 + .45 * a, 0, 0, 1.4), hm=(-1.9, 1.0, .8, 1.5 * a), tex=[("¡ACELERÁ!", .15, 5.75, .5, .80 * pop(t - 23.6), 4)],
            **nb(nx, 4.85 + .1 * sin(t * 12), .74, z=.2, boca=.9, enojo=1., mx=.9, my=-.4), **roy(.10 + .45 * a, -.05, .50, y=2.60 + .05 * sin(t * 31), boca=.2 if a < .5 else .8, enojo=-1. if a < .7 else .2, mx=-.9 if a < .6 else .9, my=.4, cejas=0, pelo=1, hollin=.45, som=SIN, mi=(-.8, -1.6, .9), md=(.8, -1.6, .9)))
    if t < E(9):                                    # se baja... pum; el bidón
        d = t - 24.52; e = t - 25.28; f = ss(.45, .7, e); w = t - 26.02; ap = ss(26.25, 26.5, t); sx, sy = sac(t, e, 6, .18); x, e_ = .55, .66; y = 4.28 * e_; k = ss(-.05, .25, w); g = golpe(e, (.35, 4.65, .5), (x, y + .8, .5), .23); bx, by = mez(x + 1.12 * e_, x + .78, k), mez(y - 2.75 * e_, y + 1.52, k); gi = mez(0, 2.0, ss(.15, .35, w))
        md = ((bx - x) / e_ + .25, (by - y) / e_ + (.55 if k < .5 else -.30), .5)
        return D(RUTA, t, (-.3 + .15 * d + sx, 2.3 + sy, 10.3), (0, 2.7, 0), OCASO if e < -.1 else TORM, foco=9.3, a0=(12.3, 0, 0, 0), a1=(-1.0, 0, -2.2, 0), bi=(bx, by, .45, gi), ch=(x, y + .75, .35, float(ap > 0 or w > .3)), hm=(x, y + .9, .0, 1.8 * (ap > .5)),
            tex=[("¡SE SALVÓ!", 0, 5.55, .4, .76 * pop(d - .1), 33) if e < -.08 else ("RAYO 5", -.0, 6.0, .4, .70 * pop(e - .02) * (w < .25)), ("¡BIDÓN!", 0, 5.75, .3, .74 * pop(w - .25), 35)], **g,
            **nb(.35, mez(8.0, 5.05, ss(-.32, -.1, e)) + 3 * ss(.5, .8, e), .74, boca=.9, enojo=1.), **roy(x + TIEMBLA(t, e), 0, e_, gi=.10 * sin(t * 16) * f * (1 - ap), boca=.6 if e < 0 else 1. if w < .3 else -.5, enojo=.0 if e < 0 else -1., my=-.1 if w < 0 else .8, cejas=0, pelo=1, hollin=.45 if e < .4 else .8, fuego=1.1 * f * (1 - ap), som=SIN, mi=(-.55, .55 + .1 * sin(t * 14), .85) if e < -.02 else ESTIRA[0], md=md))
    if t < E(10):                                   # el sexto
        d = t - T[9]; e = t - 28.86; c = ss(28.3, 28.8, t); sx, sy = sac(t, e, 6, .18); paso = t * 17; co = float(e < 0); x = .35 + .15 * sin(t * 4); y = 4.28 * .62 + .14 * abs(sin(paso)) * co
        return D(CAMPO, t, (.5 - .2 * d + sx, 1.7 + sy, 9.9 - .2 * d), (0, 2.75, 0), TORM, foco=9., a0=(min(t, 28.86) * 5, 0, 0, 0), tex=[("OTRA NUBE", 0, 6.0, .3, .72 * pop(t - 27.65) * (t < 28.30), 4), ("¡CORRÉ!", 0, 5.65, .3, .0, 4), ("RAYO 6", .0, 6.0, .5, .72 * pop(e - .02))],
            **golpe(e, (x - .1, 4.55, .45), (x, y + .75, .45), .22), **nb(mez(mez(-3.8, -1.5, ss(.35, .8, d)), x - .1, c), 4.95 + .1 * sin(t * 11), .78, boca=.95, enojo=1., mx=.8 * (1 - c)),
            **roy(x + TIEMBLA(t, e), 0, .62, y=y, gi=-.16 * co, paso=paso if e < 0 else 0, boca=.9, enojo=-1., mx=-.9 * (1 - c), my=.5, cejas=0, pelo=1, hollin=.55 if e < .4 else .95, som=SIN, mi=(-1.15, -1.7 + .5 * sin(paso), .6) if e < 0 else ESTIRA[0], md=(1.15, -1.7 - .5 * sin(paso), .6) if e < 0 else ESTIRA[1]), hm=(x, y + .9, 0, float(e > .45)))
    if t < E(11):                                   # ¿y el séptimo?
        d = t - T[10]; w = t - 30.38; l = t - 31.12; sx, sy = sac(t, w, 7, .10); return D(RAYF, t, (sx, 2.4 + sy, 10.2 - .5 * d), (0, 2.75, 0), foco=8.8, a3=(0, 2.6, t * (.15 if l < 0 else .9), 0), a0=(min(6., d / .09) if w < 0 else 0, 5.25, .85, 0), **(MORA if w < 0 else FUEGO), hm=(0, 3.55, -.1, .9),
            tex=[("7", 0, 5.05, .5, 1.75 * pop(w, 12) * (1 + .05 * sin(t * 30) * (l > 0)), 22)], **roy(0, .1, .64, gi=.02 * sin(t * 7) + .10 * sin(t * 26) * (l > 0), boca=-.7 if l < 0 else .95, enojo=-.7, my=.85 if w > 0 else 0, mx=.8 * sin(t * 5) * (w < 0), cejas=0, pelo=1, hollin=.7, som=SIN, mi=lerp(CAIDOS[0], (-1.1, -.1, .7), pop(l)), md=lerp(CAIDOS[1], (1.1, -.1, .7), pop(l))))
    if t < E(12):                                   # pescando; y un oso
        d = t - T[11]; e = t - 32.60; f = ss(.55, .85, e); b = t - 34.50; r = ss(35.25, 35.5, t); sx, sy = sac(t, e, 6, .18); sx2, sy2 = sac(t, b - .15, 5, .08); x, e_ = -1.08, .56; y = 4.28 * e_ + .12; px = 1.18; oy = mez(-2.6, 2.98, pop(b + .1, 9) if b > -.1 else 0); a = abs(sin(t * 12))
        h = lerp((-1.35, -2.0, .8), (-1.05, -2.15, 1.1), 1 - r) if r < 1 else (-1.25, -.75, 1.0); om = lerp((-1.35, -2.2, .8), (-1.38, .30 + .1 * sin(t * 9), .8), ss(35.4, 35.65, t))
        cana_ = e < .55; mm = (x + 1.25 * e_, y - 1.75 * e_, .75)
        return D(RIO, t, (-.2 + .06 * d + sx + sx2, 2.4 + sy + sy2, mez(9.6, 10.8, ss(34.2, 34.7, t))), (0, 2.75, 0), OCASO if e < -.1 else TORM, foco=9.4, a0=(*mm, float(cana_)), a1=(x + 2.35, y + .95 + .06 * sin(t * 5), 1.35, 0), a2=(.35 if b < -.2 else .15, 1. if r < .6 else 0., .04 * sin(t * 8), 5),
            tex=[("RAYO 7", 0, 6.05, .4, .70 * pop(e - .02) * (t < 33.4)), ("¡EL PELO!", 0, 5.65, .4, .66 * pop(t - 33.5) * (b < -.05), 32), ("¡UN OSO!", 0, 5.85, .3, .80 * pop(b - .05), 4)], hm=(x, y + .9, 0, float(.4 < e < 1.)),
            **golpe(e, (x + .1, 4.6, .5), (x, y + .75, .5), .22), **nb(x + .1, mez(7.5, 5.0, ss(.1, .6, d)) + 3 * ss(.9, 1.2, e), .74, boca=.9, enojo=1.),
            o1=(px, oy, -.55, .76 if b > -.12 else 0), o2=(.2 if r < 1 else .9, .3, -.9 if r < .1 else -.4, -.9 if r < 1 else -.1), o3=om, a3=(px - 1.12, 3.62 + .1 * sin(t * 9), .25, .56 * (r > .9)),
            **roy(x + TIEMBLA(t, e), 0, e_, y=y + .10 * a * f * (b < 0), gi=.12 * sin(t * 15) * f * (b < .1), boca=.3 if e < 0 else 1., enojo=.1 if e < 0 else -1., mx=.7 if e < 0 else (.95 if b > 0 else 0), my=-.5 if e < 0 else .8 if b < 0 else .4, cejas=0, pelo=1, hollin=.5 if e < .4 else .95, fuego=1.1 * f, som=SIN, mi=(.2, -1.9, 1.1) if e < 0 else ESTIRA[0] if e < .55 else (-1.35, .1 + .35 * a, .5) if b < 0 else (-1.2, -.35, .7), md=(1.25, -1.75, 1.2) if e < .5 else (1.35, .45 - .35 * a, .5) if b < 0 else (1.2, -.35, .7)))
    if t < E(13):                                   # contra el oso
        d = t - T[12]; e = t - 37.78; w = ss(-.62, -.35, e); z = ss(-.09, 0, e); sx, sy = sac(t, e, 6, .18); x, e_ = -1.12, .58; y = 4.28 * e_ + .12 + .35 * sin(pi * ss(-.30, .05, e)); px = 1.12 + .10 * pop(e, 10); a = mez(mez(-.12, .75, w), -1.02, z) + (.16 * exp(e, 7) * sin(e * 40) if e > 0 else 0)
        m = lerp(lerp((1.15, -1.7, .8), (.85, .25, .6), w), (1.55, .30, .8), z); hu = ss(.55, .95, e)
        return D(RIO, t, (.25 - .12 * d + sx, 2.4 + sy, 10.6 - .25 * d), (0, 2.75, 0), OCASO, foco=9.3, a2=(99, 0, -.18 * z + .03 * sin(t * 9), 5), a1=(0, 0, 0, ss(.05, .25, e)), pl=(x + m[0] * e_, y + m[1] * e_, m[2] * e_ + .05, a), tex=[("¿SALE CORRIENDO?", 0, 5.7, .3, .74 * pop(d - .12) * (t < 37.2), 4), ("¡TOC!", 0, 5.55, .5, 1.0 * pop(e, 13), 22)],
            o1=(px, 2.98 - .12 * z, -.55, .76), o2=((.55 + .4 * sin(t * 14)) if e < 0 else -.1, .3 if e < 0 else -1., -.7 if e < 0 else .8 * sin(t * 12), -.1 if e < 0 else .9 * cos(t * 12)), o3=(-1.38, .30, .8) if e < 0 else (-1.5, -1.9, .7), a3=(px - 1.12, 3.62 + .1 * sin(t * 9), .25, .56) if e < 0 else (-.05 - .1 * e, max(.45, 3.62 + 1.5 * e - 8 * e * e), 1.1, .56), hm=(x, y + .9, -.1, .8),
            **roy(x, 0, e_, y=y, gi=.08 * w - .16 * z, boca=-.6 if w < .5 else .95, enojo=1., mx=.95, my=.2, cejas=0, pelo=1, hollin=.9, som=SIN, md=m, mi=lerp((-.9, -2.35, .5), lerp((.35, .15, .7), (1.1, -.75, .9), z), w)))
    if t < 42.10:                                   # ¿por qué a él?
        d = t - T[13]; b = t - 40.05; q = t - 40.95; e = t - 40.42; e2 = t - 41.35; sx, sy = sac(t, e if e2 < 0 else e2, 6, .10); g = golpe(e, (-1.35, 4.9, .2), (-1.45, .1, .6), .19) if e2 < -.13 else golpe(e2, (1.35, 4.9, .2), (1.45, .1, .6), .19); g["ray"] = 0.; v = e if e2 < 0 else e2; j = .55 * sin(pi * min(1, max(0, v / .38))); lado = -1.35 if e2 < -.45 else mez(-1.35, 1.35, ss(-.45, -.15, e2))
        return D(CAMPO, t, (.3 * sin(d * .7) + sx, 2.3 + sy, 10.3 - .1 * d), (0, 2.7, 0), TORM if b > 0 else SOL, foco=9.3, a0=(6.4, 0, 0, 0), tex=[("¿POR QUÉ ÉL?", 0, 5.65, .4, .76 * pop(d - .1) * (b < 0), 4), ("MALA SUERTE", 0, 5.85, .4, .74 * pop(b) * (q < 0), 32), ("AL AIRE LIBRE", 0, 5.85, .4, .74 * pop(q), 33)],
            **g, **nb(lado, 4.75 + .07 * sin(t * 4), .70, boca=.0 if b < 0 else .95, enojo=-.8 if b < 0 else 1., mx=.8 if (b < 0 and (t % .9) < .5) else -.7 if lado > 0 else .5, my=.2 if b < 0 else -.7),
            **roy(.05 + (.35 if e2 < 0 else -.35) * ss(0, .3, v), 0, .66, salto=j, gi=.04 * sin(t * 6), boca=-.6 if b < 0 else 1., enojo=-.8, mx=(-.8 if e2 < 0 else .8), my=.5, cejas=0, pelo=1, hollin=.5, som=SIN, mi=(-1.45, -1.15 + .12 * sin(t * 10), .7), md=(1.45, -1.15 + .12 * sin(t * 10), .7)))
    if t < E(14):                                   # en plena montaña
        d = t - 42.10; k = ss(.0, .75, d); pk = 3.35; bb = (d - .30) % .42; on = bb < .26 and d > .3
        return D(MONTE, t, (.25 * sin(d), mez(4.6, 2.9, k), mez(3.6, 12.2, k)), (0, mez(4.35, 2.9, k), 0), TORM, foc=2.35, foco=mez(3.6, 12., k), ab=.5, a0=(1., min(1, bb / .08) * on, 0, 0), a2=(0, 0, 0, pk), b0=(.15, 5.2, .2, 0), b1=(.0, 4.0, .25, .13), dest=.25 * on, tex=[("¡Y EN LA PUNTA!", 0, 6.65, .3, .80 * pop(d - .45), 22)],
            **nb(.0, 5.75, .62, boca=.95, enojo=1.), **roy(0, .15, .27, y=pk - .28 + 4.28 * .27, gi=.05 * sin(t * 12), boca=-.8, enojo=-1., my=.9, cejas=0, pelo=1, hollin=.6, som=SIN, mi=(-1.3, .1, .4), md=(1.3, .1, .4)))
    if t < E(15):                                   # ¿y vos? ¡adentro!
        d = t - T[14]; e = t - 44.16; c = ss(44.62, 45.02, t); z = t - 45.08; sx, sy = sac(t, z, 8, .12); po = lerp((-.75, 2.52, 2.3), (-.33, 2.12, -1.6), c); e_ = mez(.58, .48, c)
        return D(ADENTRO, t, (.2 + sx, 2.4 + sy, 11.4), (0, 2.75, 0), SOL if e < 0 else TORM, foco=mez(8.9, 11.4, ss(44.7, 45., t)), a0=(1 - ss(-.12, 0, z), float(z < -.02), t * 18 if e > .3 else 0, 1), a1=(*po, e_), a2=(.6 if e < 0 else .95, .1 if e < 0 else -1., 0 if e < 0 else .9, 0 if e < 0 else .9), tex=[("¿Y VOS?", .0, 5.9, .4, .86 * pop(d - .02) * (e < 0), 22), ("¡BRUUUM!", 0, 5.95, 1.6, .74 * pop(e) * (t < 44.70), 4), ("¡ADENTRO!", 0, 5.95, 1.6, .74 * pop(t - 44.72), 33)], dest=exp(e, 5) if e > 0 else 0,
            **nb(mez(4., 1.35, ss(-.05, .2, e)), 4.75 - .35 * ss(0, .3, z), .80, z=1.2, boca=.95 if z < .05 else -.1, enojo=1. if z < .05 else -1., mx=-.7, my=-.7))
    if t < 47.40:                                   # el que se las sabe todas
        d = t - T[15]; e1, e2 = t - 46.62, t - 47.06; e = e1 if e2 < -.12 else e2; g = golpe(e, (.05, 7.3, .5), (0, 4.35, .55), .24); g["ray"] = 0.; sx, sy = sac(t, e, 6, .18); f = ss(.15, .35, e2)
        return D(DUDA, t, (.3 - .15 * d + sx, 2.4 + sy, 9.9 - .2 * d), (0, 2.75, 0), foco=8.9, a3=(0, 2.7, t * .3, 1.1 * f), **{**(CIELO if e1 < 0 else ROJO), **g}, a0=(TIEMBLA(t, e), 3.35 + .05 * abs(sin(t * 7)), 0, .80), a1=((.35 + .35 * sin(t * 16)) if e1 < 0 else 1., .5 if e1 < 0 else -1., 0, .2 if e1 < 0 else .9), a2=(*((1.25, -.55 + .15 * sin(t * 13), .7) if e1 < 0 else (1.6, -.7, .4)), .04 * sin(t * 6)), hm=(0, 4.4, 0, float(e1 > .3)),
            tex=[("NO CAE DOS VECES", 0, 5.65, .4, .80 * pop(t - 45.9) * (e1 < -.05), 4), ("¡UNO!", -1.12, 5.5, .8, .37 * pop(e1), 22), ("¡DOS!", 1.12, 5.5, .8, .37 * pop(e2), 22)])
    return gancho(t, t - FIN)

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt, nota = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt, R.nota
    voz = lambda f, d, t, g=.25, sube=1.2, pan=0.: pon(p, vocecita(f, d, r, sube), t, g, pan)
    globo = lambda t, f=420, g=.45: pon(p, plop(f, .15), t, g)
    fuego = lambda t, d, g=.4: pon(p, soplo(d, 300, 1500, .8) * (1 + .5 * np.sin(2 * pi * 11 * tt(d))), t, g)
    def zap(d=.5):
        x = tt(d); y = np.sign(np.sin(2 * pi * 62 * x)) * (.5 + .5 * np.sign(np.sin(2 * pi * 23 * x + 1))) + .7 * r.normal(size=len(x)) * (r.random(len(x)) < .25); return R.S.fil(y, [300, 5200], "band") * np.exp(-x * 5) * np.minimum(1, x / .003)
    def rayo(t, g=1., grita=0.):
        pon(p, desliza(2400, 300, .13), t - .12, .22 * g); pon(p, R.crac(), t, 1.0 * g); pon(p, zap(), t, .55 * g); R.golpe(p, t, .85 * g); pon(p, bum(.8, 90, 28), t, .8 * g)
        if grita: voz(grita, .45, t + .05, .28, 1.35)
    risita = lambda t, n=4, f=300, pan=0.: [voz(f * (1 - .04 * i), .10, t + .13 * i, .22, 1.3, pan) for i in range(n)]
    corre = lambda a, b, g=.3, q=.185: R.pasos(p, a, int((b - a) / q), q, g)
    motor_ = lambda a, b, f0, f1, g=.3: pon(p, R.S.fil(np.sign(np.sin(2 * pi * np.cumsum(np.linspace(f0, f1, len(tt(b - a)))) / R.SR)), [60, 700], "band") * np.minimum(1, tt(b - a) / .1) * np.minimum(1, (b - a - tt(b - a)) / .12), a, g)
    rayo(.62, 1., 430); globo(1.10, 600); risita(1.25, 4); globo(1.55, 340)
    globo(T[1]); fuego(3.55, 1.35, .35); [globo(q, f, .6) for q, f in ((3.61, 380), (4.15, 480), (4.46, 600))]; [pon(p, tic(i % 2), 3.3 + .2 * i, .3) for i in range(8)]
    globo(T[2]); rayo(5.70); pon(p, desliza(700, 120, .5), 5.85, .22); [pon(p, campana(nota(72 + 2 * i), .4), 6.37 + .13 * i, .22) for i in range(6)]
    R.tada(p, T[3] + .1, (67, 72, 76), .16); voz(300, .25, 8.98, .2, .8, .5); rayo(9.62, 1., 460); fuego(9.98, 1.3, .3); globo(10.5, 700, .5); [pon(p, boing(330, .25), 10.6 + .3 * i, .20) for i in range(2)]
    motor_(T[4], 13.6, 75, 95); risita(11.9, 3, 300, -.6); rayo(12.72, 1., 520); pon(p, desliza(500, 1500, .45), NOF, .25); [pon(p, soplo(.09, 900, 4000, .4), NOF + .09 * i, .35) for i in range(6)]
    pon(p, soplo(.85, 3500, 6000, .4), T[5], .25); pon(p, desliza(900, 500, .3), T[5] + .2, .15); rayo(15.38, 1., 450); pon(p, bum(.2, 400, 200), 15.98, .4); [pon(p, campana(1500 - 200 * i, .2), 15.98 + .1 * i, .14) for i in range(3)]
    [pon(p, bum(.12, 220, 110), T[6] + .1 + .26 * i, .5) for i in range(3)]; rayo(17.52, 1., 480); fuego(18.0, 1.5, .6); [voz(500 + 60 * (i % 2), .25, 18.35 + .3 * i, .2, 1.4) for i in range(4)]
    corre(T[7], T[8] - .1, .28, .35); R.glu(p, 20.85, 8, r, .28); globo(20.85, 500); globo(NOC, 420); risita(21.7, 3, 340, -.6)
    motor_(T[8], 23.5, 80, 90); motor_(23.5, 24.5, 95, 190, .38); globo(23.6); pon(p, soplo(.6, 500, 3500, .5), 23.6, .4); voz(260, .4, 24.1, .2, .7, -.7); pon(p, bum(.3, 160, 70), 24.52, .5); R.tada(p, 24.62, (72, 76, 79), .13)
    rayo(25.28, 1.1, 430); fuego(25.75, .75, .55); pon(p, desliza(300, 900, .25), 26.0, .2); R.glu(p, 26.25, 10, r, .3); pon(p, soplo(.8, 5000, 1200, .4), 26.35, .7)
    globo(27.65, 300); corre(T[9], 28.8, .4, .15); voz(300, .3, 27.7, .2, .8, -.6); rayo(28.86, 1.1, 520)
    [pon(p, campana(nota(67 + 2 * i), .3), T[10] + .09 * i, .16) for i in range(6)]; pon(p, bum(.8, 90, 30), 30.38, 1.); pon(p, campana(nota(84), 1.), 30.38, .25); R.pasos(p, 29.5, 8, .11, .25); voz(520, .4, 31.15, .25, 1.5)
    pon(p, desliza(1500, 600, .25), T[11], .16); R.glu(p, T[11] + .25, 4, r, .2); rayo(32.60, 1.1, 480); fuego(33.15, 1.7, .55); [voz(480 + 70 * (i % 2), .2, 33.4 + .25 * i, .18, 1.4) for i in range(3)]
    x = tt(.9); gru = R.S.fil(2 * ((np.cumsum(75 * (1 + .3 * np.sin(2 * pi * 19 * x))) / R.SR) % 1) - 1, [80, 1000], "band") * np.sin(pi * x / .9) * 1.6; pon(p, gru, 34.42, .75, .4); pon(p, bum(.6, 90, 35), 34.5, 1.); pon(p, plop(260, .25), 35.4, .5, .3); [pon(p, plop(200 + 40 * (i % 2), .14), 35.7 + .2 * i, .35, .4) for i in range(4)]
    globo(T[12] + .12); [pon(p, plop(200 + 40 * (i % 2), .14), 36.6 + .22 * i, .3, .4) for i in range(5)]; pon(p, soplo(.22, 500, 5000, .5), 37.60, .7); pon(p, bum(.25, 420, 210), 37.78, 1.3); R.golpe(p, 37.78, .6); pon(p, boing(170, .7), 37.8, .5); [pon(p, campana(1700 + 250 * (i % 3), .25), 37.9 + .11 * i, .12, .4) for i in range(7)]; pon(p, R.splat(300), 38.25, .4)
    globo(T[13] + .1); [pon(p, desliza(nota(84 + a), nota(84 + a), .13), T[13] + .3 + .15 * i, .08, -.5) for i, a in enumerate((0, 4, 7, 4, 0))]; globo(40.05, 260); rayo(40.42, .75, 500); globo(40.95); rayo(41.35, .75, 540)
    pon(p, soplo(.8, 300, 3500, .6), 42.1, .5); [rayo(42.42 + .42 * i, .4) for i in range(2)]; globo(42.55, 500)
    globo(T[14]); pon(p, R.S.trueno(1.4, .8, 5), 44.16, 1.0); pon(p, bum(.9, 80, 28), 44.16, .9); voz(560, .3, 44.3, .25, 1.4); corre(44.6, 45.02, .45, .09); pon(p, bum(.3, 170, 60), 45.08, 1.3); pon(p, R.crac(), 45.08, .3); voz(260, .35, 45.2, .22, .65, .5)
    globo(45.9); rayo(46.62, .9, 420); rayo(47.06, 1., 520); fuego(47.2, .3, .4); pon(p, soplo(.95, 300, 2600, .8), 47.5, .35); [pon(p, zap(.12), 47.8 + .22 * i, .16) for i in range(3)]

def corta_subs():                                   # la frase del rayo 7 entraba en tres renglones
    f = f"{B}/rayos_tiempos.json"; g = json.load(open(f)); o = []
    for x in g:
        i = next((k + 1 for k, w in enumerate(x) if w[0].endswith(",")), 0) if len(" ".join(w[0] for w in x)) > 27 else 0; o += [x[:i], x[i:]] if 0 < i < len(x) else [x]
    json.dump(o, open(f, "w"), ensure_ascii=False)
if __name__ == "__main__":
    correr("rayos", cuadro, FIN, VEL, VOZ, efectos, calla=[(5.6, 6.3), (25.1, 25.7), (34.2, 34.9), (37.6, 38.1), (44.1, 44.7)])
    if MODO == "voz": corta_subs()
