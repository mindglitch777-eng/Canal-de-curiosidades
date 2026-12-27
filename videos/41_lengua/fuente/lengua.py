"""Video 41: te arruino la lengua. Uso y orden de trabajo: LEEME.md."""
from plm import *
VEL = 1.2
VOZ, T, F, FIN = motor.encadena("lengua", VEL, .06)
CORTES = json.load(open(f"{B}/cortes_lengua.json"))
def en(i, x): return T[i] + (x - CORTES[i][1]) / VEL                     # segundo x de la grabación, adentro de la frase i
_med = open(AQ + "/medico.glsl").read()
COLORES = """
 if(m==100){ c=mix(vec3(.62,.10,.20),vec3(.96,.40,.44),smoothstep(-.75,.15,-l.z)); return true; }       // cerebro
 if(m==101){ c=mix(vec3(.34,.04,.30),vec3(.80,.22,.52),smoothstep(-.7,.3,-l.z)); return true; }          // cerebelo
 if(m==102){ c=vec3(.62,.13,.42); return true; } if(m==103){ c=vec3(.90,.30,.36); return true; }
 if(m==104){ c=mix(vec3(.03,.50,.62),vec3(.35,.90,.92),smoothstep(.3,2.6,l.y)); return true; }           // pluma
 if(m==105){ c=vec3(.50,.56,.66); br=1.5; hu=.4; return true; } if(m==106){ c=vec3(1.,.72,.14); EM=.85; return true; }
 if(m==107){ c=vec3(.055,.055,.12); return true; } if(m==108){ c=vec3(.98,.46,.50); return true; }
 if(m==109){ c=mix(vec3(.05,.34,.10),vec3(.18,.56,.12),vn(l*2.5)); return true; }
 if(m==110){ vec2 k=l.xy/vec2(4.0,2.5)+.5; c=pow(texture(PZ,k).rgb,vec3(1.7)); EM=.8; hu=.2; return true; }
 if(m==111){ c=fract(l.y*1.25)<.09?vec3(.10,.12,.22):vec3(.86,.80,.66); return true; }                     // pared de la comisaría
 if(m==112){ c=vec3(1.,.70,.04); return true; } if(m==113){ c=vec3(.10,.72,.70); return true; } if(m==114){ c=vec3(.98,.34,.52); return true; }
 if(m==115){ c=mix(vec3(.62,.88,1.),vec3(.14,.50,.92),smoothstep(0.,7.,l.y)); EM=.4; return true; }
 if(m==118){ c=vec3(.23,.19,.18); return true; } if(m==116){ c=vec3(.10,.012,.03); return true; } if(m==117){ c=vec3(.40,.78,1.); br=2.2; hu=.2; return true; }
 if(m==120){ c=mix(vec3(.84,.13,.24),vec3(1.,.44,.48),smoothstep(-.9,.9,l.y)*.7+.3*vn(l*3.)); c=mix(vec3(.62,.05,.15),c,smoothstep(.02,.20,abs(l.x)+step(l.y,.35)+step(l.z,-.1))); br=1.7; hu=.5; return true; }   // lengua
 if(m==121){ c=mix(vec3(.10,.004,.02),vec3(.60,.05,.10),smoothstep(-5.2,-1.2,p.z)); br=.9; return true; }     // boca por dentro
 if(m==122){ c=vec3(.52,.03,.12); return true; } if(m==123){ c=vec3(1.,.78,.20); br=.9; return true; }
 if(m==124){ c=vec3(.86,.10,.16); br=1.3; return true; } if(m==125){ c=vec3(.95,.36,.42); br=1.1; return true; }
 if(m==126){ c=fract(l.y*2.6)<.5?vec3(.10,.55,.62):vec3(.94,.90,.80); return true; }
 return false; }"""
def cambia(s, a, b): assert a in s, a; return s.replace(a, b, 1)
_med = cambia(_med, " return false; }", COLORES)
_med = cambia(_med, "bool pinta", "uniform float cie; uniform vec4 bz;\nbool pinta")
_med = cambia(_med, "if(fract(t*.41+c.x*.23+float(tipo)*.31)<.05)", "if(cie>.5&&tipo==7) u(d,cap(vec3(f.x,f.y+.10-.9*f.x*f.x,f.z-.19),vec3(-.2,0,0),vec3(.2,0,0),.035)*.8,71,l); if(cie>.5&&tipo==7)")
_med = cambia(_med, "+.045*sin(b.x*22.)", "+.045*sin(b.x*22.)*clamp(-pa.x*6.,0.,1.)")         # boca de nada: una raya
_med = cambia(_med, "-3.7*e.x; if(B>.6)", "-(3.7+bz.x)*e.x; if(B>.6)")               # bz.x: cuánto se estiran los brazos
_med = cambia(_med, "if(g*p.x<-1.) continue;", "if(g*p.x<-1.&&bz.x==0.) continue;")
# dedos que hacen cosquillas en vez de la bolita
_med = cambia(_med, "u(d,ma,sk,l); }", "for(int j=0;j<3;j++){ float f=float(j)-1.; ma=smin(ma,cap(p-h,vec3(0),vec3(-g*.27,f*.17+.06*sin(t*24.+f*2.+g),.20),.075),.06);} u(d,ma,sk,l); }")
LIB = _med + open(AQ + "/cosquillas.glsl").read() + open(AQ + "/lengua.glsl").read()
S = lambda cuerpo: LIB + "float escena(vec3 p){ INI " + cuerpo + " FINN }"
PIBE = " J(gente(p,gp,ge,7,ga,gz,gr)) "
OTRO = " J(gente(p,hp,he,7,ha,hl_,hr_)) "
SESO = " J(seso(p,kp,ke,kg,ki,kd,kx)) "
ROBO = " J(robot(p,rp,rg,ri,rd_)) "
RAY = lambda piso, z=-3.: f"u(d,rayos(p,{z}),50,p); u(d,p.y+.04*vn(p*2.),{piso},p); YA"
PIEZA = " u(d,p.z+3.4-.05*vn(p*.9),16,p); u(d,p.y+.03*vn(p),15,p); u(d,caja(p-vec3(0,.35,-3.3),vec3(30,.40,.18),.08),17,p); YA "

# ---------------------------------------------------------------- decorados
LEN, DEDO = " J(lengua(p,lp,le,lg,li_,ld_,lx)) ", " J(dedo(p,a1.xyz,a1.w,a2.xy)) "
BOCA_ = " d=boca(p,a0.x,a0.y); YA "
LAZO = " { float x=9.; vec3 k=gp+vec3(0,-.62,.72)*ge.x,z=lp+vec3(0,-.35,-.75)*le.x; vec3 w=mix(k,z,.5)+vec3(0,.10+.10*sin(t*8.),.35); u(x,smin(cap2(p,k,w,.15,.24),cap2(p,w,z,.24,.42),.15),120,p); J(x*.9) } "
def coro(n): return f" for(int i=0;i<{n};i++){{ float f=float(i); float k=clamp(a0.z*{n}.-f,0.,1.); if(k<.05) continue; float s=mod(f,2.)*2.-1.; vec3 c=vec3(s*(.75+.95*fract(f*.37+.3)),.75+.78*f+.22*abs(sin(t*9.+f*2.)),.6-.35*f+.8*step(f,1.5)); J(lengua(p,c,vec4((.62-.03*f)*k,.18*sin(t*8.+f*1.7),1.+.12*sin(t*18.+f),-.2*s),vec4(.5+.4*sin(t*19.+f),-.8,-.5*s,-.1),li_,ld_,vec4(0,.7,0,1))) }} "

# ---------------------------------------------------------------- decorados
GANCHO = S(BOCA_ + LEN + DEDO)
CERCA = S(BOCA_ + LEN)
SACA = S(RAY(33) + PIBE + LEN + LAZO + " { float x=9.; vec3 q=p-vec3(lp.x,.04,lp.z+.4); u(x,eli(q,vec3(1.75+.08*sin(t*5.+4.*atan(q.x,q.z)),.10,1.1)),117,p); J(x) } ")
SENALA = S(RAY(3, -4.) + DEDO)
LIVING = S(BOCA_ + """ { float x=9.; vec3 q=p-vec3(0,.55,-.3); u(x,caja(q-vec3(0,.6,0),vec3(1.45,.30,.75),.24),1,p); u(x,caja(q-vec3(0,1.55,-.75),vec3(1.5,1.25,.28),.26),1,p); u(x,caja(vec3(abs(q.x)-1.62,q.y-.75,q.z),vec3(.27,.75,.8),.22),35,p); J(x) } { float x=9.; vec3 q=p-vec3(1.55,3.6,-1.2); u(x,cap(q,vec3(.25,-2.8,0),vec3(.25,.2,0),.06),30,p); u(x,cil(q-vec3(.25,.35,0),.55-.35*q.y,.38,.06)*.8,112,p); J(x) } """ + LEN + " J(mate_(p,a1.xyz,a1.w)) ")
PORQUE = S(RAY(27) + PIBE + LEN)
MUERDE = S(BOCA_ + LEN + """ if(a1.w>.02) for(int i=0;i<5;i++){ float f=float(i); float an=t*4.+f*1.2566; vec3 q=p-a1.xyz-vec3(cos(an)*1.35,.25*sin(an*2.),sin(an)*1.1); q.xy=R(an)*q.xy; float x=9.; vec2 k=abs(q.xy); u(x,(min(max(k.x*3.2+k.y*.6,abs(q.z)),max(k.y*3.2+k.x*.6,abs(q.z)))-.17*a1.w)*.4,22,q); J(x) } """)
VALIJA = S(PIEZA + LEN + " J(valija(p,a1.xyz,a1.w,a2.x)) ")
OMM = S(RAY(27) + PIBE + LEN + """ { float x=9.; u(x,eli(p-vec3(gp.x,.35,0),vec3(1.5,.34,1.1)),19,p); u(x,tor(p-gp-vec3(0,1.65,0)*ge.x,.62,.07),30,p); J(x) } """)
ECHA = S(PIEZA + PIBE + LEN + """ { float x=9.; vec3 q=p-vec3(1.75,2.2,-2.7); u(x,caja(q,vec3(1.15,2.3,.2),.1),17,p); u(x,caja(q-vec3(0,-.1,.12),vec3(.95,2.1,.15),.05),71,p); J(x) } """)
INVADE = S(RAY(3) + PIBE + coro(6))
FLOTA = S(BOCA_ + LEN + """ { float x=9.; vec3 q=p-lp-vec3(0,-.50,0)*le.x; q.xy=R(-le.y)*q.xy; float an=atan(q.x,q.z); u(x,tor(q,1.10*le.x,.30*le.x),abs(fract(an*.955)-.5)<.25?4:32,q); if(a2.z>.5) J(x*.9) } """)
TRAGO = S(RAY(2) + PIBE + """ { float x=9.; float r=fract(a0.x); vec3 c=gp+vec3(0,-.95-1.5*r,.50+.12*r)*ge.x; u(x,esf(p-c,.46*ge.x*sin(3.1416*min(1.,r*1.1+.15))),117,p); if(r<.9) J(x) } """)
YO = S(RAY(33) + LEN + DEDO)
ROTA = S(BOCA_ + LEN + " if(a1.w>.02) { J(mazo(p,a1.xyz,a1.w,a2.x)) } ")
SESON = S(RAY(116, -4.) + SESO + " if(a0.x>0.) for(int i=0;i<10;i++){ float an=float(i)*.628; float r=a0.x*3.2; vec3 q=p-vec3(cos(an)*(.8+r),.2+.3*a0.x,sin(an)*(.6+r*.5)+.4); float x=9.; u(x,esf(q,.42*(1.-a0.x)),4,q); if(a0.x<1.) J(x) } ")
TELON = S("u(d,p.z+4.,50,p); u(d,p.y+.03*vn(p),15,p); YA { float x=telon(p,-.6,a0.x); J(x) } " + LEN + SESO)
VAL2 = S(PIEZA + SESO + LEN + " J(media(p,b1.xyz,b1.w,.15*sin(t*13.),vec4(.6,-.6,.5,.2))) J(valija(p,a1.xyz,a1.w,a2.x)) ")
MEDIA = S(RAY(2) + """ { float x=9.; vec3 k=a1.xyz+vec3(0,1.2,0)*a1.w; u(x,cap2(p,k,k+vec3(0,4.,-.4),.46*a1.w,.62*a1.w),12,p); J(x) } J(media(p,a1.xyz,a1.w,a2.x,vec4(a2.y,.9,0,.2))) """)
SILLA = S(RAY(27) + " J(silla(p,a1.xyz,a1.w,a2.x,vec4(a2.y,.9,0,.9))) " + PIBE)
TODO = S(RAY(3) + PIBE + LEN + " J(media(p,b1.xyz,b1.w,.2*sin(t*15.),vec4(.7,-.8,-.4,.4))) J(silla(p,b2.xyz,b2.w,.15*sin(t*13.),vec4(.7,-.8,.4,.6))) ")
SABIOS = S(PIEZA + " J(gente(p,gp,ge,1,ga,gz,gr)) J(gente(p,hp,he,4,ha,hl_,hr_)) { float x=9.; vec3 q=p-vec3(0,.0,1.1); u(x,cil(q-vec3(0,.55,0),.55,.55,.1),30,q); u(x,cil(q-vec3(0,1.12,0),.80,.08,.04),4,q); J(x) } " + LEN)
BOTON = S(PIEZA + PIBE + LEN + """ J(boton(p,vec3(.55,.95,1.0),a0.x)) { float x=9.; vec3 k=vec3(1.5,.45,1.); u(x,cap(p,k,vec3(1.9,.15,1.3),.07),71,p); u(x,cap(p,vec3(1.9,.15,1.3),vec3(2.0,.45+.06*sin(t*20.),1.5),.07),71,p); J(x) } """)

# ---------------------------------------------------------------- dirección
def lerp(a, b, k): return tuple(mez(x, y, k) for x, y in zip(a, b))
MI, MD = (-1.05, -2.45, .35), (1.05, -2.45, .35)
def pibe(x=0, y=2.7, z=0, e=.66, gi=0., paso=0., boca=.5, enojo=0., mx=0., my=0., mi=MI, md=MD): return dict(gp=(x, y, z), ge=(e, gi, paso, 0), ga=(boca, enojo, mx, my), gz=mi, gr=md)
def otro(x=0, y=2.7, z=0, e=.66, gi=0., paso=0., boca=.5, enojo=0., mx=0., my=0., mi=MI, md=MD): return dict(hp=(x, y, z), he=(e, gi, paso, 0), ha=(boca, enojo, mx, my), hl_=mi, hr_=md)
def seso(x=0, y=1.2, z=0, e=1., gi=0., ya=0., tipo=1., boca=.5, enojo=0., mx=0., my=0., mi=(-1.25, -.55, .5), md=(1.25, -.55, .5), parp=0., burro=0.): return dict(kp=(x, y, z), ke=(e, gi, ya, tipo), kg=(boca, enojo, mx, my), ki=mi, kd=md, kx=(parp, burro, 0, 0))
def robo(x=0, y=3.0, z=0, e=.8, gi=0., boca=1., mi=(-1.5, -2.5, .4), md=(1.5, -2.5, .4)): return dict(rp=(x, y, z), rg=(e, gi, boca, 0), ri=mi, rd_=md)
def loc(d, w): c, e = d["gp"], d["ge"][0]; return tuple((a - b) / e for a, b in zip(w, c))        # del mundo a las medidas del pibe
FDO = lambda a, b: dict(f1=a, f2=b)
VERDE, MORA, FUEGO, CELE, ORO, ROJO, GRIS, ROSADO = FDO((.04, .42, .40), (.10, .62, .50)), FDO((.30, .14, .60), (.60, .24, .70)), FDO((.80, .16, .10), (.95, .45, .08)), FDO((.05, .30, .66), (.16, .52, .86)), FDO((.85, .38, .05), (.98, .66, .12)), FDO((.55, .04, .12), (.82, .14, .20)), FDO((.24, .27, .36), (.34, .38, .48)), FDO((.85, .16, .38), (.98, .42, .55))
CAM = lambda x=0., z=10.3, y=2.1: (x, y, z)
_dib = dibuja
def dibuja(gl, t, cam, mir, foc=2.5, **k): return _dib(gl, t, cam, mir, foc, **{**dict(a0=(0,) * 4, a1=(0,) * 4, a2=(0,) * 4, a3=(0, 2.6, t * .12, 0), verde=0., cana=0., cie=0., bz=(0,) * 4, b1=(0,) * 4, b2=(0,) * 4), **MORA, **k})
def len_(x=0., y=2.3, z=0., e=1., gi=0., alto=1., ya=0., boca=.5, enojo=0., mx=0., my=0., mi=(-1.35, -.65, .6), md=(1.35, -.65, .6), parp=0., baba=0., cur=0., man=1.): return dict(lp=(x, y, z), le=(e, gi, alto, ya), lg=(boca, enojo, mx, my), li_=mi, ld_=md, lx=(parp, baba, cur, man))
ROSADA = FDO((.75, .08, .30), (.95, .30, .48))

# momentos que mandan
LISTO, AHORA, GORDA, MOJA, TUYA = en(1, 4.29), en(1, 5.02), en(1, 6.34), en(1, 8.0), en(1, 9.40)
DEMO, JUSTO = en(2, 12.60), en(2, 14.10); SUBE, BAJA, CHOCA, CABE = en(3, 15.35), en(3, 17.04), en(3, 18.75), en(3, 19.45)
CUANTO, VUELVE = en(4, 23.60), en(4, 25.03); TRAGA, CIENTOS = en(5, 29.45), en(5, 30.36); ROMPI = en(6, 34.45); CEREB, ESCON = en(7, 36.60), en(7, 37.35)
MEDIAS, CULO, UY, TAMB = en(8, 40.33), en(8, 41.42), en(8, 42.86), en(8, 43.36); NADIE = en(9, 46.96); SOLA = en(10, 49.28)
def gancho(t, d):                                      # d: segundos desde el arranque; negativo en el cierre del bucle
    k = ss(0, LISTO, d) if d >= 0 else 0; h = d - LISTO; g = h > 0; sq = 1 - .45 * exp(h, 5) * cos(h * 19) if g else 1 + .035 * sin(t * 4); ent = ss(-1.25, 0, d); sx, sy = sac(t, h, 5, .16); du = ss(FIN and -2.7, -1.9, d) if d < 0 else 1.
    px = mez(mez(4.4, 1.62, ent), .92, k ** 1.5) if not g else mez(.62, 1.7, ss(.1, .5, h)); py = mez(mez(7.2, 5.35, ent), 4.55, k ** 1.5) if not g else mez(4.10, 5.2, ss(.1, .5, h)); py += .07 * sin(t * 9) * (not g)
    L_ = len_(0, 2.25 - .25 * (1 - sq), .1, 1.12, .035 * sin(t * 3), sq, boca=(.10 + .16 * (.5 + .5 * sin(t * 4))) if not g else .95, enojo=-.25 if not g else -1., mx=.25 if g else 0, my=.7 if g else 0, parp=(.5 * (1 - du) + .5 + .5 * du if d < 0 else 1.) if not g else 0., mi=(-1.15, -.75, .75) if not g else (-1.5, .5 + .2 * sin(t * 30), .6), md=(1.15, -.75, .75) if not g else (1.5, .4 - .2 * sin(t * 30), .6), baba=.5)
    n = int(d / (LISTO / 3)) if d >= 0 else 0; q = d - n * LISTO / 3; tx = [("TU LENGUA", 0, 5.55, 2.0, .54, 22)] + ([(str(3 - min(2, n)), -1.55, 3.95, 2.1, .62 * (pop(q + .12) if n else 1), 2)] if d >= 0 else [])
    if d < 0: tx = [("¿SE FUE?", 0, 5.55, 2.0, .50 * pop(d + 1.9) * (d < -.12), 2)] if d > -1.9 else [("SHHH...", 0, 5.55, 2.0, .50 * pop(d + 2.7), 1)]
    if g: tx = [("¡LISTO!", 0, 5.55, 2.0, .68 * pop(h), 22)]
    return dibuja(GANCHO, t, (sx, 2.9 + sy, 11.6 - .9 * k + .5 * (1 - ent)), (0, 2.75, 0), 2.45, foco=10.4 - .9 * k, ab=.6, a0=(1., 0, 0, 0), a1=(px, py, 1.15, .92), a2=(-.12, -.42, 0, 0), tex=tx, **L_)

def cuadro(t):
    E = lambda i: T[i] - .05
    if t < AHORA - .05: return gancho(t, t)
    if t < GORDA - .05:
        d = t - AHORA; return dibuja(CERCA, t, (.1 * sin(t * 3), 2.95, 7.6 - .9 * d), (0, 2.85, 0), 2.45, foco=6.0, ab=.6, a0=(1., 0, 0, 0), **len_(0, 2.25, .3, 1.12, .10 * sin(t * 14), 1 + .06 * sin(t * 28), boca=.6 + .4 * abs(sin(t * 15)), enojo=-1., mi=(-1.15, -.3, .7), md=(1.25, .95 + .1 * sin(t * 26), .7), baba=.6), tex=[("¡HOLA!", 0, 4.42, 1.9, .40 * pop(d - .05), 22)])
    if t < TUYA - .05:
        d, m = t - GORDA, t - MOJA; sl = ss(.0, .45, d); z = ss(-.1, .5, m); w = .07 * sin(t * 40) * (m > 0); g = pibe(-.55 + .02 * sin(t * 50), 4.05, -.9, .72, .05 * sin(t * 13), boca=1., enojo=-1., mx=.5, my=-1., mi=(-1.45, .4 + .3 * sin(t * 23), .4), md=(1.45, .4 - .3 * sin(t * 23), .4))
        return dibuja(SACA, t, lerp((-.3, 2.9, 11.2 - .3 * d), (.5, 2.4, 8.6), z), lerp((0, 2.75, 0), (.35, 2.1, 0), z), 2.45, foco=mez(9.6, 7.0, z), ab=.7, **ROSADA, **g, **len_(.45 + w, mez(3.0, 1.35, sl) + .05 * abs(sin(t * 9)), 1.0, 1.0, -.08 + .5 * w, mez(1.3, .92, sl) + .06 * sin(t * 11), .15 * sin(t * 4), boca=.45 + .3 * sin(t * 13), enojo=-.9, mx=.3 * sin(t * 5), my=.2, baba=.8), tex=[("BABOSA", 0, 5.65, .3, .62 * pop(d - .35) * (m < 0), 22), ("¡PUAJ!", .35, 4.98, .3, .46 * pop(m), 33)][int(m >= 0):][:1] + [("VOS", -1.30, 5.02, .2, .34 * pop(d - .1) * (m < 0), 4)])
    if t < E(2):
        d = t - TUYA; k = pop(d + .05, 11); return dibuja(SENALA, t, CAM(0, 10.3), (0, 2.7, 0), 2.45, foco=6.6, ab=.9, **CELE, a1=(.35, 2.55 + .05 * sin(t * 20), -1.2 + 3.4 * k, 1.05), a2=(-1.36, .06 * sin(t * 17), 0, 0), tex=[("¡LA TUYA!", 0, 5.55, .3, .60 * pop(d - .1), 22)])
    if t < DEMO - .05:
        d = t - T[2]; so = ss(.35, .6, d) * (1 - ss(1.0, 1.15, d)); m = lerp((1.15, 2.2, 1.0), (.42, 2.45, 1.25), so); K = (0, 2.45, .35)
        return dibuja(LIVING, t, (-.3 + .25 * d, 2.95, 11.0 - .6 * d), (0, 2.8, 0), 2.45, foco=9.8, ab=.6, a0=(1., 0, 0, 0), a1=(*m, .50), **len_(*K, .98, .03 * sin(t * 4), 1 + .03 * sin(t * 8), boca=.05 if so > .3 else -.0 + .25 * abs(sin(t * 12)), enojo=-.4, mx=.4, my=0, parp=.42, md=tuple((a - b) / .98 for a, b in zip(m, K)), baba=.3), tex=[("DESDE BEBÉ", 0, 5.55, 2.0, .47 * pop(d - .25), 2)])
    if t < E(3):
        d, j = t - DEMO, t - JUSTO; z = ss(-.05, .15, j); sx, sy = sac(t, j, 5, .12)
        return dibuja(PORQUE, t, (sx, 2.5 + sy, mez(10.6 - .4 * d, 8.6, z)), (.12, mez(2.8, 3.0, z), 0), 2.45, foco=mez(9.4, 7.4, z), ab=.7, **FUEGO, **pibe(-.75, 3.35 + .04 * sin(t * 31), -.2, .80, .08 * sin(t * 19), boca=.8 + .2 * sin(t * 27), enojo=1., mx=.8, my=-.3, mi=(-1.15, .55 + .1 * sin(t * 25), .45), md=(1.15, .55 - .1 * sin(t * 25), .45)), **len_(1.02, 1.75 + .12 * abs(sin(t * 10)), .9, .82, -.12 + .08 * sin(t * 10), 1 + .08 * sin(t * 20), -.25, boca=.35, enojo=-1., mx=-.9, my=.5, baba=.4), tex=[("¿POR QUÉ?" if j < 0 else "¿¡AHORA!?", 0, 5.55 if j < 0 else 5.2, .3, .56 * pop(d if j < 0 else j) * (1 if j < 0 else .9), 4 if j < 0 else 2)])
    if t < BAJA - .05:
        d = t - SUBE; k = ss(-.05, .16, d); r = exp(d - .16, 5) * cos((d - .16) * 21) if d > .16 else 0; sx, sy = sac(t, d - .16, 5, .13)
        return dibuja(MUERDE, t, (sx, 2.9 + sy, 11.2 - .3 * max(0, d)), (0, 2.85, 0), 2.45, foco=10., ab=.6, a0=(1., 0, 0, 0), a1=(0, 0, 0, 0), **len_(0, 2.25 + .55 * k, -.05, 1.10, .03 * sin(t * 9) + .10 * sin(t * 25) * (d > .5), mez(1., 1.52 - .16 * r, k), boca=-.5 if d < .5 else .6, enojo=.9, mx=.2 * sin(t * 15), my=1., mi=(-1.2, .9 + .1 * sin(t * 20), .5), md=(1.2, .9 - .1 * sin(t * 20), .5), baba=.3), tex=[("¡MOLESTA!", 0, 4.75, 2.0, .55 * pop(t - en(3, 16.26)), 22)])
    if t < CABE - .05:
        d, h = t - BAJA, t - CHOCA; k = ss(0, .35, d); a = ss(-.25, 0, h); r = exp(h, 5) * cos(h * 20) if h > 0 else 0; sx, sy = sac(t, h, 5, .2)
        return dibuja(MUERDE, t, (sx, mez(2.9, 2.5, a) + sy, mez(11.0, 9.3, a)), (0, mez(2.85, 2.25, a), 0), 2.45, foco=mez(9.8, 8., a), ab=.6, a0=(mez(1., .80, a), 0, 0, 0), a1=(0, 3.45, .7, pop(h) if h > 0 else 0), a2=(0, 0, 0, 0), **len_(0, mez(mez(2.8, 1.95, k), 2.0, a), mez(-.05, .55, a) - .2 * max(0, r), 1.08, .22 * a * sin(t * 5) * (h > 0), mez(mez(1.5, .8, k), .82, a) - .15 * r, boca=mez(.3, .8, a), enojo=-1., mx=.5 * sin(t * 13) * (h > 0), my=.5 * cos(t * 13) * (h > 0) - .4 * (h < 0), parp=.3 * (h > 0), mi=(-1.35, .2 + .2 * sin(t * 21), .7), md=(1.35, .2 - .2 * sin(t * 21), .7), baba=.3), tex=[("¡TOC!", 0, 4.75, 2.0, .62 * pop(h), 32)])
    if t < E(4):
        d = t - CABE; r = abs(sin(d * 8.5)); ap = mez(.55, 1.25, r); return dibuja(VALIJA, t, CAM(.3 - .3 * d, 10.6 - .4 * d, 2.7), (0, 2.45, 0), 2.45, foco=9.2, ab=.7, pared=VIOL, a1=(0, .95, .7, .98), a2=(-ap, 0, 0, 0), **len_(.05 * sin(t * 30), 2.15 + .30 * r, .75, .98, .10 * sin(t * 17), mez(.72, 1.15, r), boca=.9, enojo=.8, mx=.5 * sin(t * 9), my=.3, mi=(-1.75, -.55, .7), md=(1.75, -.55, .7)), tex=[("¡NO ENTRA!", 0, 5.45, .3, .52 * pop(d - .1), 4)])
    if t < CUANTO - .05:
        d = t - T[4]; a = ss(.55, .85, d); return dibuja(OMM, t, CAM(-.2 + .1 * d, 10.6 - .4 * d, 2.5), (0, 2.75, 0), 2.45, foco=9.4, ab=.7, cie=1., **CELE, **pibe(0, 2.95 + .10 * sin(t * 3), 0, .74, .02 * sin(t * 3), boca=-.0, enojo=-.2 + .9 * a, mi=(-1.25, -1.15, .75), md=(1.25, -1.15, .75)), **len_(mez(3.4, 1.18, a), 3.25 + .10 * sin(t * 8), -.35 + .5 * a, .72, mez(-.6, -.42, a), 1 + .05 * sin(t * 16), -.35, boca=.3 + .3 * abs(sin(t * 14)), enojo=-1., mx=-.8, my=.0, mi=(-1.2, .1 + .2 * sin(t * 17), .7), baba=.5), tex=[("NO PIENSO", 0, 5.65, .3, .55 * pop(d - .3), 4)])
    if t < VUELVE - .05:
        d = t - CUANTO; k = ss(.20, .55, d); sx, sy = sac(t, d - .2, 5, .12); g = pibe(mez(-1.5, -.75, ss(0, .2, d)), 3.05, .2, .74, mez(-.18, .16, ss(.05, .22, d)), boca=.9, enojo=1., mx=.9, mi=(-1.3, -.6, .3), md=(1.65, -1.0, .8), paso=t * 14 if d < .25 else 0.)
        return dibuja(ECHA, t, CAM(.2 + sx, 10.6 - .3 * d, 2.5 + sy), (.1, 2.65, 0), 2.45, foco=9.2, ab=.7, pared=VERD, **g, **len_(mez(.95, 3.7, k) - ss(.80, 1.02, d) * 2.35, 2.15 + 1.0 * sin(pi * k), .5, .95, -1.1 * k + 1.0 * ss(.85, 1.1, d), 1 + .1 * sin(t * 25), -.3, boca=.9 if d < .85 else .4, enojo=-1., mx=-.9, my=.2, baba=.6), tex=[("¡FUERA!", 0, 5.45, .3, .64 * pop(d - .12) * (d < .9), 32), ("¡VOLVÍ!", 0, 5.45, .3, .64 * pop(d - .9), 22)][int(d >= .9):][:1])
    if t < E(5):
        d = t - VUELVE; return dibuja(INVADE, t, CAM(.15 * sin(t * 2), 10.8 - .4 * d, 2.6), (0, 2.85, 0), 2.45, foco=9., ab=.7, a0=(0, 0, min(1., d / .75), 0), **MORA, **pibe(0, 3.45, -.8, .80, .10 * sin(t * 21), boca=1., enojo=-1., mx=.8 * sin(t * 9), my=-.2, mi=(-1.1, .5, .45), md=(1.1, .5, .45)), **{k: v for k, v in len_(mi=(-1.45, .5 + .3 * sin(t * 22), .5), md=(1.45, .5 - .3 * sin(t * 22), .5)).items() if k in ("li_", "ld_")}, tex=[("¡PESADA!", 0, 5.85, .4, .60 * pop(d - .05), 22)])
    if t < CIENTOS - .05:
        d, h = t - T[5], t - TRAGA; y = mez(.2, 3.0, ss(.1, 1.75, d)) * (1 - ss(-.02, .28, h)); c = ss(-.05, .12, h) * (1 - ss(.35, .6, h)); sx, sy = sac(t, h, 4, .14); ly = max(2.0, y + .95) + .08 * sin(t * 7)
        return dibuja(FLOTA, t, (sx, 2.9 + sy, 11.2 - .35 * d + .5 * (h > 0) * 0), (0, 2.85, 0), 2.45, foco=9.8, ab=.6, a0=(mez(1., .25, c), max(0, y), 0, 0), a2=(0, 0, 1., 0), **len_(.12 * sin(t * 2.5), ly - .5 * c, .0 - 1.3 * c, .92, .14 * sin(t * 4) + 2.2 * c, 1 - .25 * c, .2 * sin(t * 2), boca=.5 if h < 0 else 1., enojo=-.9, mx=.3 * sin(t * 6), my=.4, mi=(-1.45, .25 + .35 * sin(t * 13), .6), md=(1.45, .25 - .35 * sin(t * 13), .6)), tex=[("¡BABA!", 0, 5.55, 2.0, .62 * pop(d - .4) * (h < 0), 2), ("¡GLUP!", 0, 5.45, 2.0, .54 * pop(h), 22)][int(h >= 0):][:1])
    if t < E(6):
        d = t - CIENTOS; n = int(mez(1, 585, ss(.05, 1.25, d)) / 13) * 13 if d < 1.25 else 585; f = d * 3.2; return dibuja(TRAGO, t, CAM(0, 10.2 - .5 * d, 2.4), (0, 2.75, 0), 2.45, foco=8.8, ab=.7, a0=(f, 0, 0, 0), **CELE, **pibe(0, 3.05 + .08 * abs(sin(f * pi)), 0, .84, .03 * sin(t * 9), boca=.10 if f % 1 > .2 else .5, enojo=-.8, mx=.0, my=-.5 + f % 1, mi=(-1.3, -.9, .5), md=(1.3, -.9, .5)), tex=[(str(max(1, n)), 0, 5.75, .3, .80 * (1 + .06 * sin(t * 30) * (d < 1.25)), 22), ("POR DÍA", 0, 4.72, .6, .34 * pop(d - .3), 4)])
    if t < ROMPI - .05:
        d = t - T[6]; return dibuja(YO, t, CAM(.2, 10.3 - .3 * d, 2.5), (0, 2.7, 0), 2.45, foco=9., ab=.7, **VERDE, a1=(1.25, 4.55 + .06 * sin(t * 12), .3, .80), a2=(-.1, -1.0 + .25 * sin(t * 10), 0, 0), **len_(-.75, 2.0, .3, 1.05, .07 * sin(t * 13), 1 + .04 * sin(t * 26), .3, boca=-.6, enojo=-1., mx=.8, my=.7, mi=(-1.2, .3, .7), md=(1.2, .25, .8), baba=.9), tex=[("¿QUÉ HICE?", 0, 5.75, .6, .50 * pop(d - .30), 4)])
    if t < E(7):
        d = t - ROMPI; s = sin(t * 16) > 0; L_ = dict(DIA, kc=(2.3, .55, .5) if s else (.6, .75, 2.4)); return dibuja(ROTA, t, (.25 * sin(t * 6), 2.9, 11.0 - 1.4 * d), (0, 2.8, 0), 2.45, foco=9.6, ab=.6, luz=L_, a0=(1., 0, 0, 0), a1=(0, 0, 0, 0), a2=(0, 0, 0, 0), **len_(0, 2.2, .2, 1.15, .06 * sin(t * 30), 1., boca=1., enojo=-1., mx=.0, my=.6, mi=(-.95, .35, .85), md=(.95, .35, .85), cur=1.), tex=[("¿¡ROTA!?", 0, 5.55, 2.0, .60 * pop(d), 22)])
    if t < CEREB - .05:
        d = t - T[7]; q = ss(-.06, .12, d); sx, sy = sac(t, d - .1, 5, .2); return dibuja(SESON, t, CAM(sx, 10.4 - .8 * d, 2.3 + sy), (0, 2.95, 0), 2.45, foco=9., ab=.7, **CELE, a0=(min(1, max(0, d - .1) * 1.7), 0, 0, 0), **seso(0, mez(8, 2.45, q), 0, 1.35, .05 * sin(t * 25), tipo=0., boca=1., enojo=1., mi=(-1.45, .5 + .2 * sin(t * 24), .5), md=(1.45, .5 - .2 * sin(t * 24), .5)), tex=[("¡NO!", 0, 5.65, .4, .92 * pop(d - .02), 32)])
    if t < E(8):
        d, h = t - CEREB, t - ESCON; k = ss(.0, .35, h); return dibuja(TELON, t, (.2 - .2 * d, 2.5, 10.8 - .5 * d), (0, 2.75, 0), 2.45, foco=9.2, ab=.7, **ORO, a0=(k, 0, 0, 0), **len_(.0 + .35 * k, 2.55 + .1 * abs(sin(t * 12)), -1.6, 1.15, .06 * sin(t * 12), 1., boca=.6 + .3 * sin(t * 18), enojo=-1., mx=-.2, mi=(-1.4, .6, .5), md=(1.4, .7 + .2 * sin(t * 22), .5)), **seso(-1.05, 1.45, 1.3, .72, .06 * sin(t * 12), .2, tipo=0., boca=mez(.12, -.5, k), enojo=mez(-.5, -1., k), mx=mez(.9 * sin(t * 6), .9, k), my=mez(0, .8, k), md=(.15, -.30, 1.2) if h < 0 else (1.3, .4, .5)), tex=[("SHHH...", 0, 5.95, .6, .42 * pop(d) * (h < 0), 4), ("¡TE VI!", 0, 5.65, .6, .62 * pop(h - .15), 22)][int(h >= .1):][:1])
    if t < MEDIAS - .05:
        d = t - T[8]; r = abs(sin(d * 9)); return dibuja(VAL2, t, CAM(.2 - .2 * d, 10.8 - .4 * d, 2.8), (0, 2.65, 0), 2.45, foco=9.3, ab=.7, pared=AZUL, a1=(0, .85, .7, 1.), a2=(-.42 - .18 * r, 0, 0, 0), b1=(-.95, 1.65 + .15 * r, 1.25, .42), **seso(.05 * sin(t * 25), 3.25 + .35 * r, .3, .95, .06 * sin(t * 18), tipo=0., boca=.7, enojo=1., my=-.9, mi=(-1.1, -.75, .8), md=(1.1, -.75, .8)), **len_(.80, 1.70 + .12 * r, 1.05, .46, -.2, 1., boca=.7, enojo=-1., my=.6, man=0.), tex=[("ABURRIDO", 0, 5.75, .3, .55 * pop(d - .15), 4)])
    if t < CULO - .05:
        d = t - MEDIAS; k = pop(d + .03, 12); return dibuja(MEDIA, t, CAM(0, 10.0 - .8 * d, 2.4), (0, 2.75, 0), 2.45, foco=8.4, ab=.7, **ORO, a1=(.05 * sin(t * 33), mez(5.5, 2.15, min(1.1, k)), .3, 1.30 + .06 * sin(t * 20)), a2=(.10 * sin(t * 12), .55 + .45 * sin(t * 24), 0, 0), tex=[("¡MEDIAS!", 0, 5.20, 1.5, .52 * pop(d - .05), 32)])
    if t < UY - .05:
        d, h = t - CULO, t - en(8, 42.30); r = abs(sin(d * 10)); sx, sy = sac(t, h, 5, .12); return dibuja(SILLA, t, CAM(sx - .2, 10.4 - .8 * d, 2.3 + sy), (0, 2.6, 0), 2.45, foco=8.9, ab=.7, **MORA, a1=(0, 1.45 + .14 * r, .1, 1.15), a2=(.04 * sin(t * 20), .3 + .7 * r, 0, 0), **pibe(0, 3.95 + .22 * r, -.15, .66, .05 * sin(t * 20), boca=.8 if h > 0 else .2, enojo=-1. if h > 0 else 0., my=-1., mi=(-1.4, .1 + .3 * r, .3), md=(1.4, .1 + .3 * r, .3)), tex=[("LA SILLA", 0, 5.75, .3, .50 * pop(d - .05) * (h < 0), 4), ("¡TU CULO!", 0, 5.75, .3, .58 * pop(h), 22)][int(h >= 0):][:1])
    if t < E(9):
        d, h = t - UY, t - TAMB; k = pop(h + .05, 11) if h > -.05 else 0.02; z = ss(-.1, .15, h); j = lambda a: .16 * abs(sin(t * 11 + a)); sx, sy = sac(t, h, 4, .1)
        return dibuja(TODO, t, (sx, 2.5 + sy, mez(7.4, 10.8 - .3 * max(0, h), z)), (0, mez(3.45, 2.75, z), 0), 2.45, foco=mez(6.4, 9., z), ab=.7, **ROSADA, **pibe(0, 3.45, -.5, .78, .09 * sin(t * 23) * z, boca=mez(.25, 1., z), enojo=-1., mx=.8 * sin(t * 10), my=-.3 * z, mi=(-1.45, .7 + .3 * sin(t * 24), .3), md=(1.45, .7 - .3 * sin(t * 24), .3)), **len_(0, 1.10 + j(0), 1.5, .68 * k, .10 * sin(t * 12), 1 + .08 * sin(t * 22), boca=.8, enojo=-1., my=.2, mi=(-1.4, .6, .5), md=(1.4, .6, .5), baba=.5), b1=(-1.55, 1.75 + j(1), .7, .62 * k), b2=(1.55, 1.45 + j(2), .5, .56 * k), tex=[("¡UY!", 0, 5.25, .3, .55 * pop(d) * (h < 0), 22), ("¡DE NADA!", 0, 5.75, .3, .56 * pop(h - .15), 22)][int(h >= 0):][:1])
    if t < NADIE - .05:
        d = t - T[9]; k = ss(.45, 1.0, d); return dibuja(CERCA, t, (.05 * sin(t * 9), 2.8, 9.0 - 1.4 * d), (0, 2.75, 0), 2.45, foco=mez(8., 4.8, k), ab=.8, a0=(1., 0, 0, 0), **len_(0, 2.15 + .1 * k, .2 + 1.1 * k, 1.2, .16 * sin(t * 11), 1 + .10 * sin(t * 22), boca=.4 + .6 * k, enojo=-.9, mx=.2 * sin(t * 7), mi=(-1.3, .1, .8), md=(1.3, .1, .8), baba=1.), tex=[("¡ASQUITO!", 0, 4.75, 1.9, .42 * pop(d - .55), 33)])
    if t < E(10):
        d = t - NADIE; h = pop(d); sx, sy = sac(t, d, 6, .09); return dibuja(SABIOS, t, CAM(sx, 10.5 - .5 * d, 2.4 + sy), (0, 2.65, 0), 2.45, foco=9., ab=.7, pared=VERD, **pibe(-1.15, 2.95, -.2, .66, .05 * sin(t * 7), boca=-.35, enojo=-1., mx=.6, my=-.4, mi=lerp(MI, (-1.35, -.95, .7), h), md=lerp(MD, (1.25, -.95, .7), h)), **otro(1.15, 2.95, -.2, .66, -.05 * sin(t * 7), boca=-.35, enojo=-1., mx=-.6, my=-.4, mi=lerp(MI, (-1.25, -.95, .7), h), md=lerp(MD, (1.35, -.95, .7), h)), **len_(0, 1.92 + .08 * abs(sin(t * 9)), 1.1, .62, .08 * sin(t * 9), 1., boca=.6 + .3 * sin(t * 15), enojo=-1., mx=.7 * sin(t * 5), mi=(-1.35, -.9, .5), md=(1.35, -.9, .5), baba=.5), tex=[("¡NI IDEA!", 0, 5.35, .3, .60 * pop(d), 32)])
    if t < SOLA - .05:
        d = t - T[10]; r = max(0., sin(d * 19)); g = pibe(-.95, 3.0 - .10 * r, .1, .74, .16 + .05 * r, boca=.8, enojo=1., mx=.7, my=-.7, mi=(-1.3, -.7, .4)); g["gr"] = loc(g, (.50, 1.62 - .30 * r + .35 * (1 - r), 1.0)); return dibuja(BOTON, t, CAM(.1, 10.4 - .5 * d, 2.4), (0, 2.6, 0), 2.45, foco=9.2, ab=.7, pared=AMAR, a0=(r, 0, 0, 0), bz=(.6, 0, 0, 0), **g, **len_(1.40, 2.35 + .35 * abs(sin(t * 9)), -1.0, .85, .08 * sin(t * 12), 1., -.3, boca=.6 + .3 * sin(t * 20), enojo=-1., mx=-.6, my=-.4, mi=(-1.3, .1, .6), md=(1.3, .5, .6), baba=.4), tex=[("¡NO ANDA!", 0, 5.45, .3, .56 * pop(d - .15), 4)])
    return gancho(t, t - FIN)

# los subtítulos siguen los silencios de la grabación: [frase, (texto, segundo en que empieza), ...]
PARTES = {1: [("¡LISTO!", 3.64), ("¡Ahora la sentís!", 4.95), ("¡Una babosa gorda y mojada tirada adentro de", 6.25), ("TU boca!", 9.40)], 2: [("¡Pero si vive ahí desde que naciste!", 10.84), ("¿¡Por qué demonios te molesta justo AHORA!?", 12.55)],
 3: [("¡La subís y molesta!", 15.172), ("¡La bajás, pero choca con los dientes!", 17.10), ("¡No entra en NINGÚN lado!", 19.45)], 4: [("Entonces decís:", 21.524), ("¡no la pienso más!", 22.55), ("¡Pero cuanto más la echás, más vuelve la muy pesada!", 23.55)],
 5: [("¡Y encima se te llenó la boca de baba!", 27.019), ("¡TRAGASTE!", 29.40), ("¡Lo hacés cientos de veces por día y ni te enterás!", 30.36)], 6: [("Entonces, ¿¡qué te hice!?", 33.273), ("¿¡Te rompí la boca!?", 34.45)], 7: [("¡NO!", 35.887), ("¡Tu cerebro te la estaba ESCONDIENDO!", 36.58)],
 8: [("¡Te esconde todo lo aburrido!", 38.957), ("¡Las medias!", 40.30), ("¡La silla aplastándote el culo!", 41.42), ("¡Uy!", 42.85), ("¡Ahora TAMBIÉN las sentís!", 43.33)], 9: [("¿Por qué da TANTO asquito?", 45.536), ("¡NADIE lo tiene claro!", 46.95)],
 10: [("¿Y cómo se apaga?", 48.423), ("¡Se va sola, cuando te olvidás!", 49.25), ("Pero justo cuando te estás olvidando...", 50.95)]}
def voz():
    P_ = []
    for i, (s, a, b, m) in enumerate(VOZ): q = PARTES.get(i, [(s, a)]); assert " ".join(x[0] for x in q) == s, s; P_ += [(x, c, (q + [(0, b)])[j + 1][1], m + (c - a) / VEL) for j, (x, c) in enumerate(q)]
    r = f"{B}/lengua_tiempos.json"; motor.voz("lengua", FIN, VEL, P_); j = open(r).read(); motor.voz("lengua", FIN, VEL, VOZ); open(r, "w").write(j)          # el audio va entero; de las partes salen sólo los subtítulos

if __name__ == "__main__":
    if MODO == "voz": voz(); sys.exit()
    from sonidos_lengua import efectos
    correr("lengua", cuadro, FIN, VEL, VOZ, efectos, calla=[(LISTO - .12, LISTO), (UY - .05, TAMB - .05), (NADIE - .05, NADIE + .4), (SOLA + .6, FIN)])
