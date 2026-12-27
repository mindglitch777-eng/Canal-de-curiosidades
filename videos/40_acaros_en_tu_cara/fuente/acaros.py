"""Video 40: los ácaros que hacen bebés en tu cara. Uso y orden de trabajo: LEEME.md."""
from plm import *
VEL = 1.1; CO = json.load(open(f"{B}/cortes_acaros.json")); PAUSA = {1: .10, 4: .12, 6: .14, 8: .12, 10: .12, 13: .06, 16: .12, 18: .12, 19: .16, 22: .10, 23: .14}
T, F, VOZ, _t = [], [], [], .12
for _i, (_s, _a, _b) in enumerate(CO): _t += PAUSA.get(_i, 0 if _a == CO[_i - 1][2] else .05) if _i else 0; T.append(round(_t, 3)); _t += (_b - _a) / VEL; F.append(round(_t, 3)); VOZ.append((_s, _a, _b, T[-1]))
FIN = round((_t + .05) * 12) / 12
def en(i, x): return T[i] + (x - CO[i][1]) / VEL                         # segundo x de la grabación, adentro del pedazo i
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
 if(m==120){ c=mix(vec3(.02,.62,.58),vec3(.45,.80,.10),smoothstep(-.5,-1.7,l.y)); return true; }          // ácaro
 if(m==121){ c=mix(vec3(.95,.16,.42),vec3(.98,.50,.20),smoothstep(-.5,-1.7,l.y)); return true; }            // la novia
 if(m==125){ c=vec3(.98,.70,.10); return true; } if(m==124){ c=vec3(.33,.05,.07); return true; } if(m==126){ c=vn(l*9.)>.62?vec3(.20,.72,.62):vec3(.93,.90,.80); br=.8; return true; }
 if(m==123){ float h=l.z-l.y; c=l.z<0.?vec3(.60,.13,.14):h<.42?mix(vec3(.90,.46,.30),vec3(.84,.36,.24),vn(p*3.)):h<1.75+.12*sin(p.x*3.)?vec3(.90,.28,.27):vec3(.98,.66,.16); return true; }
 if(m==127){ c=mix(vec3(.42,.22,.05),vec3(.74,.50,.10),smoothstep(-.5,.5,l.y)); br=1.9; hu=.4; return true; }                       // babosa
 if(m==128){ vec2 q=fract(l.xy*.95)-.5; c=max(abs(q.x),abs(q.y))>.455?vec3(.80,.90,.92):vec3(.16,.55,.70); br=1.3; return true; }     // azulejos
 if(m==129){ c=vn(l*2.1+4.)>.52?vec3(.12,.60,.16):vec3(.04,.30,.72); return true; } if(m==130){ c=vec3(.93,.95,.98); hu=.3; return true; }
 if(m==131){ c=vec3(.025,.02,.05); br=.1; return true; }
 if(m==132){ vec2 q=floor(p.xy*1.15+vec2(.5,.1)); c=mod(q.x+q.y,2.)<.5?vec3(.85,.10,.22):vec3(.95,.62,.12); return true; }           // acolchado
 if(m==133){ c=mix(vec3(.10,.08,.32),vec3(.20,.13,.46),smoothstep(.2,.24,abs(fract(p.x*.6)-.5))); return true; } if(m==134){ c=vec3(.72,.80,.93); hu=.6; return true; }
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
LIB = _med + open(AQ + "/acaros.glsl").read()
S = lambda cuerpo: LIB + "float escena(vec3 p){ INI " + cuerpo + " FINN }"
PIBE = " J(gente(p,gp,ge,7,ga,gz,gr)) "
RAY = lambda piso, z=-3.: f"u(d,rayos(p,{z}),50,p); u(d,p.y+.04*vn(p*2.),{piso},p); YA "
def ella(pos, e, pa, mi, md, abuela): return " { float x=gente(p,%s,%s,2,%s,%s,%s); %s J(x) } " % (pos, e, pa, mi, md, "if(M==61) M=4; else if(M==22) M=27; else if(M==3) M=2;" if abuela else "")
SOMBRA = " { float x=gente(p,hp,he,7,ha,hl_,hr_); x=min(x,eli(p-hp-vec3(0,.55,0)*he.x,vec3(1.25,1.0,1.1)*he.x)); M=131; J(x*.9) } "

CAMA = S("J(cama(p,a0.x))" + PIBE + "ACAROS for(int i=0;i<3;i++){ float f=float(i); float x=corazon(p,vec3(a1.x+.5*sin(t*3.+f*2.),a1.y+fract(t*.7+f*.33)*2.2,a1.z),a1.w*(1.-fract(t*.7+f*.33))); if(x<d){d=x;m=32;l=p;} }")
LENTE = S(RAY(27) + "ACAROS")
QUIEN = S(RAY(116) + SOMBRA + PIBE)
POZOS = S("u(d,p.z+3.,133,p.yxz); YA J(corte(p,a0.x)) ACAROS if(a0.y>.02){ for(int i=0;i<13;i++){ float f=float(i); vec3 c=vec3(-2.9+f*.48,a0.x+.12+.10*sin(f*2.+t*5.),.25+.25*sin(f*3.)); float x=esf(p-c,(.27+.10*sin(f*5.))*a0.y); if(x<d){d=x;m=130;l=p;} } } { float x=9.; vec3 q=p-a1.xyz; q.xy=R(a1.w)*q.xy; u(x,caja(q,vec3(.95,.38,.5),.25)*step(.01,a0.y)+9.*step(a0.y,.01),114,q); J(x) } for(int i=0;i<6;i++){ float f=float(i); if(f>=a2.x) break; vec3 c=vec3(-.24+.48*mod(f,2.)+a2.y,a0.x-1.95+.36*floor(f*.5)+.05*sin(t*9.+f),.05); float x=huevo(p,c,min(1.,(a2.x-f)*1.5)); if(x<d){d=x;m=126;l=p-c;} }")
DUCHA = S("u(d,p.z+2.6,128,p); u(d,p.y+.03*vn(p),2,p); YA" + PIBE + " for(int i=0;i<11;i++){ float f=float(i); vec3 c=gp+vec3(.95*cos(f*.62)*(1.-.1*mod(f,3.)),.62+.85*sin(f*.62)*.6+.1*mod(f,2.),.35+.35*sin(f*2.3))*ge.x*1.05; if(i>7) c=gp+vec3((f-9.)*.55,-.72-.08*sin(f*3.),.82)*ge.x; float x=esf(p-c,(.27+.06*sin(f*4.+t*9.))*ge.x*a0.x); if(x<d){d=x*.9;m=130;l=p;} } for(int i=0;i<7;i++){ float f=float(i); float r=fract(t*1.3+f*.31); vec3 c=vec3(sin(f*4.3)*2.1,1.2+4.5*(1.-r),.9+.4*sin(f)); float x=eli(p-c,vec3(.07,.17,.07)); if(x<d){d=x;m=117;l=p;} }")
ESPEJO = S("u(d,p.z+3.2,128,p); YA" + PIBE + "ACAROS { float x=9.; vec3 q=p-vec3(0,2.95,1.9); u(x,max(caja(q,vec3(2.12,2.62,.20),.3),-caja(q,vec3(1.72,2.22,1.),.25))*.9,30,q); J(x) x=9.; q=p-a1.xyz; u(x,torz(q,.62,.11),10,q); u(x,cap(q,vec3(.42,-.48,0),vec3(1.0,-1.25,.05),.13),3,q); u(x,eli(q-vec3(0,0,-.10),vec3(.60,.60,.20)),4,q); vec2 o=vec2(.16*sin(t*5.),.10*sin(t*7.)); u(x,eli(q-vec3(o,.10),vec3(.30,.33,.09)),5,q); u(x,esf(q-vec3(o+vec2(-.1,.13),.18),.08),4,q); J(x) }")
FIESTA = S("u(d,p.z+7.,133,p); YA J(loma(p)) ACAROS if(a0.x>.02){ float x=9.; vec3 q=p-vec3(0,mix(8.,4.75,a0.x),-.6); u(x,cap(q,vec3(0),vec3(0,5,0),.05),10,q); q.xz=R(t*2.)*q.xz; vec3 k=q*6.; u(x,(esf(q,.72)-.02*step(.12,abs(fract(q.y*4.5)-.5))),10,q); J(x) for(int i=0;i<9;i++){ float f=float(i); vec3 c=vec3(sin(f*2.1+t*.9)*2.6,1.9+1.9*fract(f*.37+t*.21),-1.6+sin(f)); x=esf(p-c,.13); if(x<d){d=x;m=i%3==0?106:i%3==1?117:114;l=p;} } } if(a0.y>.02){ float x=9.; vec3 q=p-vec3(0,mix(8.5,4.75,a0.y),-.4); u(x,cap(q,vec3(0,.5,0),vec3(0,5,0),.06),71,q); u(x,cap2(q,vec3(0,.45,0),vec3(0,.75,0),.32,.26),30,q); u(x,esf(q,.55),70,q); J(x) }")
NOVIOS = S("u(d,p.z+7.,133,p); YA J(loma(p)) ACAROS J(babosa(p,a1.xyz,a1.w)) { float x=9.; for(int i=0;i<5;i++){ float a=float(i)*1.257; u(x,esf(p-a2.xyz-vec3(cos(a),sin(a),.2)*.17,.13),i%2==0?32:22,p);} u(x,cap2(p,a2.xyz,a2.xyz-vec3(0,.45,0),.12,.05),33,p); if(a2.w>.5) J(x) for(int i=0;i<3;i++){ float f=float(i); float r=fract(t*.9+f*.33); x=corazon(p,vec3(a3.x+.25*sin(f*2.+t*3.),a3.y+r*1.5,a3.z),a3.w*(1.-r)); if(x<d){d=x;m=32;l=p;} } }")
MATER = S(RAY(114) + PIBE + "ACAROS { float x=9.; vec3 q=p-vec3(0,a0.x,1.0); u(x,caja(q,vec3(2.12,.50,.12),.1),4,q); u(x,caja(q-vec3(0,0,-.04),vec3(2.22,.60,.10),.1),32,q); J(x) }")
INTERRO = S("u(d,p.z+4.,116,p); u(d,p.y+.03*vn(p),118,p); YA" + PIBE + " ACAROS { float x=9.; vec3 q=p-vec3(.95,.62,.6); u(x,caja(q,vec3(.95,.20,.7),.1),9,q); u(x,caja(vec3(abs(q.x)-.75,q.y+.5,q.z),vec3(.10,.45,.10),.04),9,q); q=p-vec3(.15+.16*sin(t*3.),4.42,.6); u(x,cap2(q,vec3(0,.0,0),vec3(0,.45,0),.62,.16),2,q); u(x,esf(q-vec3(0,-.38,.1),.36),70,q); u(x,cap(q,vec3(0,.4,0),vec3(0,5,0),.05),71,q); J(x) x=9.; for(int i=0;i<3;i++) u(x,tor(p-vec3(.95,1.38+.17*float(i),.6),.47,.065),22,p); J(x) for(int i=0;i<4;i++){ float f=float(i); float s=mod(f,2.)*2.-1.; float r=fract(t*1.6+f*.27); x=esf(p-vec3(.95+s*(.5+.6*r),2.5+.6*r-1.3*r*r,.9),.10*(1.-r*.4)); if(x<d){d=x;m=117;l=p;} } }")
MAMA = S(RAY(22) + ella("gp", "ge", "ga", "gz", "gr", False) + " J(bebe(p,a1.xyz,a1.w,a2.x)) ACAROS")
MAMAS = S(RAY(19) + ella("gp", "ge", "ga", "gz", "gr", False) + ella("hp", "he", "ha", "hl_", "hr_", True) + "ACAROS")
HEREDA = S("u(d,p.z+3.4-.05*vn(p*.9),16,p); u(d,p.y+.03*vn(p),15,p); YA" + PIBE + ella("vec3(-1.35,3.95,-1.3)", "vec4(.62,.05*sin(t*9.),0.,0.)", "vec4(.8,.05,.4,-.5)", "vec3(-1.3,.2+.4*sin(t*17.),.4)", "vec3(1.0,-2.2,.6)", False) + ella("vec3(1.35,3.85,-1.3)", "vec4(.58,.05*sin(t*9.+2.),0.,0.)", "vec4(.8,.05,-.4,-.5)", "vec3(-1.0,-2.2,.6)", "vec3(1.3,.2+.4*sin(t*17.+1.),.4)", True) + "ACAROS { float x=9.; vec3 q=p-vec3(0,.80,1.7); u(x,max(caja(q,vec3(.95,.78,.60),.1),-caja(q-vec3(0,.5,0),vec3(.80,.55,.46),.05)),32,q); u(x,max(caja(q,vec3(.16,.81,.63),.04),-caja(q-vec3(0,.5,0),vec3(.80,.55,.46),.05)),22,q); q=p-vec3(0,1.6,1.1); q.yz=R(a0.x)*q.yz; u(x,caja(q-vec3(0,.10,.60),vec3(1.02,.14,.66),.08),32,q); u(x,caja(q-vec3(0,.12,.60),vec3(.17,.16,.69),.05),22,q); J(x) }")
PLANETA = S("u(d,p.z+7.,107,p); YA { vec3 q=p-vec3(0,2.75,0); float x=length(q)-1.75; if(x<.3){ vec3 k=q; k.xz=R(t*.5)*k.xz; x=9.; u(x,(length(q)-1.62-.10*smoothstep(.48,.56,vn(k*2.1+4.)))*.8,129,k); vec3 f=vec3(abs(q.x)-.45,q.y-.25,q.z-1.45); u(x,eli(f,vec3(.30,.36,.20)),4,q); u(x,eli(f-vec3(.05*sin(t*9.),.05*cos(t*7.),.17),vec3(.12,.14,.06)),5,q); u(x,eli(q-vec3(0,-.45,1.58),vec3(.24,.10+.10*abs(sin(t*12.)),.12)),5,q);} J(x) for(int i=0;i<14;i++){ float f=float(i); x=esf(p-vec3(sin(f*4.7)*4.2,3.+4.5*sin(f*2.9),-5.5),.07); if(x<d){d=x;m=70;l=p;} } } ACAROS")

# ---------------------------------------------------------------- dirección
def lerp(a, b, k): return tuple(mez(x, y, k) for x, y in zip(a, b))
MI, MD = (-1.05, -2.45, .35), (1.05, -2.45, .35)
def pibe(x=0, y=2.7, z=0, e=.66, gi=0., paso=0., boca=.5, enojo=0., mx=0., my=0., mi=MI, md=MD): return dict(gp=(x, y, z), ge=(e, gi, paso, 0), ga=(boca, enojo, mx, my), gz=mi, gr=md)
def otro(*a, **k): d = pibe(*a, **k); return dict(hp=d["gp"], he=d["ge"], ha=d["ga"], hl_=d["gz"], hr_=d["gr"])
def loc(d, w): c, e = d["gp"], d["ge"][0]; return tuple((a - b) / e for a, b in zip(w, c))
def ac(x, y, z, e, gi=0., ya=0., fa=0., dis=0, boca=.5, enojo=0., mx=0., my=0.): return (x, y, z, e), (gi, ya, fa, float(dis)), (boca, enojo, mx, my)
def bichos(L): L = [b for b in L if b[0][3] > .02][:10]; L = L + [ac(0, -99, 0, 0)] * (10 - len(L)); return dict(ap=[b[0] for b in L], ae=[b[1] for b in L], ag=[b[2] for b in L])
FDO = lambda a, b: dict(f1=a, f2=b)
VERDE, MORA, FUEGO, CELE, ORO, ROJO, GRIS, ROSADO = FDO((.04, .42, .40), (.10, .62, .50)), FDO((.30, .14, .60), (.60, .24, .70)), FDO((.80, .16, .10), (.95, .45, .08)), FDO((.05, .30, .66), (.16, .52, .86)), FDO((.85, .38, .05), (.98, .66, .12)), FDO((.55, .04, .12), (.82, .14, .20)), FDO((.24, .27, .36), (.34, .38, .48)), FDO((.85, .16, .38), (.98, .42, .55))
CAM = lambda x=0., z=10.3, y=2.1: (x, y, z)
_dib = dibuja
def dibuja(gl, t, cam, mir, foc=2.5, b=(), **k): return _dib(gl, t, cam, mir, foc, **{**dict(a0=(0,) * 4, a1=(0,) * 4, a2=(0,) * 4, a3=(0, 2.6, t * .12, 0), verde=0., cana=0., cie=0., bz=(0,) * 4), **MORA, **bichos(list(b)), **k})
LUNA = dict(kl=norm((-.45, .75, .65)), kc=(1.15, 1.10, 1.45), fc=(.30, .20, .50), rl=norm((.75, .35, -.65)), rc=(2.2, 1.05, .35))
baile = lambda t, k, a=.12: a * abs(sin(t * 8.6 + k * 1.3))

# momentos que mandan
BEB, CARA = en(0, 2.40), en(0, 2.95); PORO, RON = en(5, 11.30), en(5, 12.02); NOVES = en(9, 19.95); JODA = T[13]; HORA = en(14, 27.42); DES = en(18, 36.30); ESTA = T[25]
GP, GE = (0, 3.35, -.35), 1.72                                          # la cara gigante en la cama
def gancho(t, d):                                                        # d: segundos desde el arranque; negativo en el cierre del bucle
    b, c = d - BEB, d - CARA; sx, sy = sac(t, b, 6, .09); w = lambda x, y, z: (GP[0] + GE * x, GP[1] + GE * y, GP[2] + GE * z)
    entra = lambda k: ss(-.75, -.25, d - .06 * k) if d < 0 else 1.
    L = [ac(*w(-.19, -.24 + baile(t, 0, .06), 1.12), .50, .10 * sin(t * 8.6), .35, t * 9, 2, .7, .12, .8), ac(*w(.21, -.24 + baile(t, 2, .06), 1.12), .50, -.10 * sin(t * 8.6), -.35, t * 9 + 1, 1, .7, .12, -.8)]
    for k, (x, y, z, di) in enumerate([(-.72, -.22, .85, 5), (.74, -.24, .85, 0), (-.50, 1.0, .82, 0), (.52, .98, .84, 5)]): L.append(ac(*w(x, y + baile(t, k + 1, .10), z), .44, .30 * sin(t * 8.6 + k), 0, t * 11 + k, di, .9, .12, .5 * sin(t * 5 + k)))
    for k, (x, y, z) in enumerate([(-.33, .60, .98), (.35, .60, .98), (.0, .66, 1.02), (.0, -.80, .98)]): e = pop(b - .07 * k, 12) if b > .07 * k else 0; L.append(ac(*w(x, y + baile(t, k, .10), z), .36 * e, .25 * sin(t * 12 + k), 0, t * 14 + k, 3, .5, 0, 0, .3))
    L = [((p[0], p[1] - 3.4 * (1 - entra(k)), p[2] + .5 * (1 - entra(k)), p[3]), e, g) for k, (p, e, g) in enumerate(L)]
    ron = .5 + .5 * sin(t * 5.2); g = pibe(*GP, GE, .02 * sin(t * 2.6), boca=.12 + .25 * ron, enojo=-.3 + .2 * ron)
    ab_ = 0. if d < -.95 else 1.                                         # antes del bucle está con los ojos abiertos
    if not ab_: g = pibe(*GP, GE, 0, boca=-.7, enojo=-1., mx=.5 * sin(t * 14), my=.3)
    z = ss(-.05, .20, c) * (d > 0)
    return dibuja(CAMA, t, (sx, 3.0 + sy, mez(9.6 - .22 * max(0, d), 8.2, z)), (0, mez(3.0, 3.15, z), 0), 2.45, L, foco=7.6, ab=.7, luz=LUNA, cie=ab_, a0=(.95, 0, 0, 0), a1=(.08, 4.0, 1.75, .42 if 0 <= d < BEB else 0), **g, tex=[("¡EN TU CARA!", 0, 5.78, 1.0, .46 * pop(c) * (d > 0) * (1 + .03 * sin(t * 18)), 22)])

def poros(t, L, ys=3.5, cam=None, mir=None, **k): return dibuja(POZOS, t, cam or CAM(0, 10.2, 2.7), mir or (0, 2.75, 0), 2.45, L, foco=9.4, ab=.7, **{**dict(a0=(ys, 0, 0, 0), a1=(0, -20, 0, 0)), **k})

def cuadro(t):
    E = lambda i: T[i] - .05
    if t < E(1): return gancho(t, t)
    if t < E(2):
        d = t - T[1]; k = ss(-.05, .16, d); sx, sy = sac(t, d - .1, 5, .14)
        return dibuja(LENTE, t, CAM(sx, 10.2, 2.5 + sy), (0, 2.75, 0), 2.45, [ac(0, mez(2.4, 3.05, k), mez(-2, 3.2, k), 1.65, .07 * sin(t * 16), .0, t * 9, 0, .9, -.2, 0, 0)] + [ac(s * 1.75, 2.3 + baile(t, s, .3), .3, .75, -.2 * s, -s * .4, t * 11 + s, 5, .9, .12) for s in (-1, 1)], foco=6.6, ab=.7, **FUEGO, tex=[("¡LA TUYA!", 0, 5.75, 1.2, .56 * pop(d - .22), 4)])
    if t < E(4):
        d, c = t - T[2], t - T[3]; cae = ss(-.02, .32, c); sx, sy = sac(t, c - .30, 5, .16); an = -1.45 * cae
        g = pibe(mez(-.95, -.1, cae), mez(2.35, 1.05, cae) + .6 * sin(pi * cae), .9, .56, .04 * sin(t * 20) if c < 0 else an, boca=.25 if c < 0 else .95, enojo=-.7 if c < 0 else -1., mx=.8 if c < 0 else 0, my=.6, mi=(-1.3, .3 + .3 * sin(t * 25), .4) if c > 0 else MI, md=(1.3, .3 - .3 * sin(t * 25), .4) if c > 0 else (.95, -1.0, .9))
        return dibuja(QUIEN, t, CAM(sx, 10.4 - .25 * d, 2.3 + sy), (0, 2.75, 0), 2.45, foco=9., ab=.7, **ROJO, **g, **otro(.95, 3.45, -.9, .80 + .02 * d, .03 * sin(t * 6), boca=.2, mi=(-1.25, -2.0, .5), md=(1.25, -2.0, .5)), tex=[("¿?", .95, 3.45, .35, .85 * pop(d - .12) * (1 + .05 * sin(t * 15)), 22), ("¡PLAF!", 0, 5.75, .4, .66 * pop(c - .30), 4)])
    if t < E(5):
        d = t - T[4]; an = .10 * sin(t * 9)
        return dibuja(LENTE, t, CAM(-.4 + .4 * d, 10.2 - .5 * d, 2.4), (0, 2.65, 0), 2.45, [ac(0, 3.05 + baile(t, 0, .12), .2, 1.62, an, .45 * sin(t * 4), t * 15, 0, .7, .5, .3 * sin(t * 7))], foco=9., ab=.7, **MORA, tex=[("8 PATAS", 0, 5.55, .4, .66 * pop(d - .30), 22)])
    if t < E(6):
        d, r = t - T[5], t - RON; L = []
        for k, x in enumerate((-1.55, 0, 1.55)):
            c = d - .12 - .30 * k; f = ss(0, .30, c); y = mez(6.8, 1.92, f ** 1.6) + .12 * exp(c - .3, 6) * sin(c * 40) * (c > .3); L.append(ac(x, y, .0, .98, pi + .05 * sin(t * 17 + k) * (c > .3), .3 * sin(t * 3 + k), t * (22 if c < .3 else 12) + k, (0, 5, 2)[k], .8 if c < .3 else .4, -.6 if c < .3 else .3, 0, 0))
        sx, sy = sac(t, (d - .42) % .30 if .42 < d < 1.3 else 9, 9, .07); z = ss(-.1, .2, r)
        return poros(t, L, 3.5, CAM(sx, 10.4 - 1.3 * z, 2.7 + sy), (0, mez(2.85, 2.5, z), 0), luz=TARDE, tex=[("TUS POROS", 0, 5.30, .5, .50 * pop(t - PORO), 4)])
    if t < E(7):
        d = t - T[6]; g = pibe(.05 * sin(t * 33), 3.15, 0, .92, .07 * sin(t * 21), boca=-.8, enojo=1.); g["gz"], g["gr"] = (-.80 + .15 * sin(t * 31), -.35 + .30 * sin(t * 27), 1.0), (.80 + .15 * sin(t * 29), -.25 + .30 * sin(t * 25 + 2), 1.0)
        return dibuja(DUCHA, t, CAM(.2, 10.0 - .5 * d, 2.5), (0, 2.75, 0), 2.45, foco=8.8, ab=.7, cie=1., a0=(1.15 * ss(-.05, .3, d) + .01, 0, 0, 0), **g, tex=[("¡FROTÁ!", 0, 5.75, .6, .66 * pop(d - .15) * (1 + .04 * sin(t * 30)), 22)])
    if t < E(8):
        d = t - T[7]; x = mez(-3.2, 3.2, .5 + .5 * sin(d * 5.2 - 1.3)); L = [ac(0, 2.60 + .04 * sin(t * 9), .15, 1.0, .07 * sin(t * 5), 0, t * 5, 4, -.6, .5, .5 * sin(t * 3), .8), ac(-1.55, 1.92, 0, .95, pi, .2, t * 6, 0, .1, 0), ac(1.55, 1.92, 0, .95, pi, -.2, t * 6 + 2, 0, .1, 0)]
        return poros(t, L, 3.9, CAM(0, 10.2 - 1.0 * d, 2.8), (0, 2.8, 0), a0=(3.9, 1., 0, 0), a1=(x, 4.62, .5, .2 * sin(t * 10)), tex=[("¿Y EL JABÓN?", 0, 5.62, .5, .44 * pop(d - .5), 4)])
    if t < E(10):
        d, n = t - T[8], t - T[9]; v = t - NOVES; g = pibe(0, 3.05 + .02 * sin(t * 9), 0, 1.10, .05 * sin(t * 3), boca=.12 if v < 0 else -.7, enojo=.7 if v < 0 else -.9, mx=.3 * sin(t * 5), my=-.3, mi=(-1.05, -2.3, .3), md=(1.35, -1.6, 1.0)); lup = (.98 + .08 * sin(t * 4), 3.38 + .06 * sin(t * 5), 2.0)
        L = [ac((k - 1) * .27 - .12, 3.02 + baile(t, k, .10), 1.45, .25 * pop(d - .2, 12), .4 * sin(t * 9 + k), 0, t * 12 + k, (5, 1, 2)[k], .9, .12) for k in range(3)]; z = ss(-.05, .25, n) * (1 - ss(-.05, .15, v))
        return dibuja(ESPEJO, t, (0, mez(2.6, 3.05, z), mez(10.3 - .15 * d, 7.4, z)), (0, mez(2.85, 3.05, z), 0), 2.45, L, foco=mez(8.8, 5.9, z), ab=.7, a1=(*lup, 0), **g, tex=[("0,3 MM", 0, 4.55, 1.95, .34 * pop(n - .25) * (v < 0), 22), ("¡NADA!", 0, 5.18, 2.2, .48 * pop(v), 32)])
    if t < E(14):
        d, lu, ap_, jo = t - T[10], t - T[11], t - T[12] - .38, t - JODA; luz = lu > 0 and ap_ < 0; joda = ap_ >= 0; tt_ = t if not luz else T[11]; L = []
        for k, (x, y, z, di) in enumerate([(-1.35, 1.75, .9, 5), (0, 1.95, 1.4, 2), (1.35, 1.75, .9, 1), (-2.0, 2.45, -1.0, 0), (-.7, 2.6, -1.1, 5), (.75, 2.6, -1.1, 0), (2.05, 2.45, -1.0, 2)]):
            v = 1.35 if joda else 1.; L.append(ac(x, y + baile(tt_ * v, k, .42 if joda else .28), z, .86, .38 * sin(tt_ * 8.6 * v + k * 1.7), .5 * sin(tt_ * 4.3 * v + k), tt_ * 13 + k, di, .9 if not luz else -.5, -.3 if not luz else -1., 0 if luz else .5 * sin(t * 6 + k), 0))
        cl = [(1.9, .45, 1.3), (.35, 1.5, 1.7), (1.8, 1.4, .3), (.6, .6, 2.1)][int(t * 4.4) % 4]; LZ = DIA if luz else dict(LUNA, kc=cl, fc=(.34, .16, .55)) if joda else LUNA; sx, sy = sac(t, lu if luz else jo, 6, .10)
        q = [("¡QUIETOS!", 0, 5.85, .8, .50 * pop(lu - .1), 32)] if luz else [("¡JODAAA!", 0, 5.95, .8, .62 * pop(jo) * (1 + .06 * sin(t * 26)), 22)] if joda else [("¡CLIC!", 0, 5.65, .8, .6 * pop(d - .45), 4)]
        return dibuja(FIESTA, t, CAM(sx + (.35 * sin(t * 2.2) if joda else 0), 10.6 - .15 * d, 2.7 + sy), (0, 2.6, 0), 2.45, L, foco=9., ab=.7, luz=LZ, a0=(ss(-.1, .25, ap_ + .0) if joda else 0, ss(-.35, -.05, lu) if not joda else 0, 0, 0), tex=q)
    if t < E(16):
        d, h, b = t - T[14], t - HORA, t - T[15]; xb = mez(-5.2, 5.2, ss(.0, 1.25, b) if b > 0 else 0) if b > -.0 else -9; apl = ss(.42, .52, b) * (1 - ss(1.0, 1.25, b)); nx = -1.25 + .10 * d
        nov = ac(nx, 1.65 + .10 * abs(sin(t * 6)) - .95 * apl, .8, .92 * (1 - .15 * apl), .10 * sin(t * 6) - 1.35 * apl, .55, t * 6, 2, .3 if b < 0 else .9, -.3 if b < 0 else -1., .8, 0); ella_ = ac(1.38, 1.75 + baile(t, 1, .10), .3, .92, -.08 * sin(t * 5), -.55, t * 5, 1, .3 if b < .3 else .9, -.4 if b < .3 else -1., -.8, 0); sx, sy = sac(t, b - .48, 5, .13)
        return dibuja(NOVIOS, t, CAM(sx + .1, 10.2 - .15 * d, 2.4 + sy), (0, 2.55, 0), 2.45, [nov, ella_], foco=9., ab=.7, luz=LUNA, a1=(xb, 1.45 + .35 * sin(pi * min(1, max(0, b / 1.25))) , 1.5, .98 if b > 0 else 0), a2=(nx + .72, 1.45, 1.25, 1. if b < .42 else 0.), a3=(1.38, 2.6, .5, .5 if b < .3 else 0), tex=[("1 CM / HORA", 0, 5.55, .4, .48 * pop(h) * (b < 0), 22), ("¡FIUUUM!", 0, 5.55, .4, .56 * pop(b - .15), 4)])
    if t < E(17):
        d = t - T[16]; n = max(0, (d - .35) * 3.6); sx, sy = sac(t, (d - .35) % .28 if .35 < d < 1.9 else 9, 9, .04)
        L = [ac(0, 4.05 + .10 * abs(sin(t * 11)), .15, 1.02, .05 * sin(t * 11), 0, t * 10, 1, .15 + .5 * abs(sin(t * 11)), .5, 0, -.6), ac(-1.55, 4.15 + baile(t, 1), .2, .80, .1 * sin(t * 7), .5, t * 9, 2, .9, .12, .8, -.3), ac(1.55, 1.92, 0, .95, pi, 0, t * 8, 0, .3, 0)]
        return poros(t, L, 3.5, CAM(sx, 10.3 - .55 * d, 2.8 + sy), (0, 2.75, 0), a0=(3.5, 0, 0, 0), a2=(min(6, n), 0, 0, 0), luz=TARDE, tex=[("¡PLOP!", 0, 5.85, .5, .52 * pop((d - .35) % .56) * (d > .35), 22)])
    if t < E(18):
        d = t - T[17]; y0, e = 2.75, 1.25; L = []
        for k, (x, y, z) in enumerate([(-.62, -.12, .85), (.62, -.12, .85), (-.12, .20, 1.10), (-.45, -.55, .95), (.45, -.55, .95), (-.95, .55, .55), (.95, .55, .55), (.10, .92, .85)]): q = pop(d - .06 * k, 12) if d > .06 * k else 0; L.append(ac(e * x, y0 + e * (y + baile(t, k, .12)), e * z + .1, .42 * q, .3 * sin(t * 12 + k), 0, t * 14 + k, 3, .5, 0, 0, 0))
        ce = sin(t * 19); return dibuja(MATER, t, CAM(0, 10.2 - .5 * d, 2.5), (0, 2.8, 0), 2.45, L, foco=8.6, ab=.7, **CELE, **pibe(0, y0, 0, e, .03 * sin(t * 10), boca=-.8, enojo=ce, mx=.6 * sin(t * 9), my=.2, mi=(-1.05, -2.3, .3), md=(1.05, -2.3, .3)), a0=(mez(7.5, 5.15, ss(-.05, .25, d)), 0, 0, 0), tex=[("MATERNIDAD", 0, 5.15, 1.18, .50 * (d > .1), 32)])
    if t < E(19):
        d, c = t - T[18], t - DES; g = pibe(-1.0 + .05 * sin(t * 30), 3.25, .2, .82, .10 + .05 * sin(t * 23), boca=.55 + .4 * abs(sin(t * 17)), enojo=1., mx=.9, my=-.3, mi=(-1.2, -.9, .5), md=(1.55, -.75 + .15 * sin(t * 24), .7))
        return dibuja(INTERRO, t, CAM(-.3 + .2 * d, 10.4 - .6 * d, 2.5), (0, 2.75, 0), 2.45, [ac(.95 + .03 * sin(t * 40), 2.15, .6, .92, .03 * sin(t * 37), -.45, t * 3, 0, -.6, -1., -.6, .6)], foco=9., ab=.7, luz=dict(DIA, kl=norm((.10, .9, .5)), kc=(2.0, 1.5, .8), fc=(.10, .12, .24)), **g, tex=[("¿QUIÉN FUE?", 0, 5.62, 1.4, .45 * pop(d - .30), 4)])
    if t < E(21):
        d, b = t - T[19], t - T[20]; sx, sy = sac(t, d - .05, 5, .16); k = ss(-.1, .2, b); bb = (.55, 1.52 + .06 * sin(t * 9), 1.55); g = pibe(-.30, 3.75, 0, .84, .04 * sin(t * 8), boca=.85, enojo=.05, mx=mez(0, .5, k), my=mez(0, -.7, k), mi=lerp((-1.5, .3 + .4 * sin(t * 20), .5), (-.55, -2.75, 1.5), k), md=(1.45, -2.7, 1.3)); L = []
        for j in range(5):
            u = (b - .05 - .17 * j) / .42; u = min(1, max(0, u)); A_, Z_ = (-.86 + .28 * j, 4.72 + .12 * (j % 2), .55), (.25 + .17 * j, 1.85 + .22 * (j % 2), 2.22); q = lerp(A_, Z_, u); L.append(ac(q[0] + .6 * sin(pi * u), q[1] + 1.1 * sin(pi * u) + .05 * sin(t * 12 + j), q[2] + .5 * sin(pi * u), .34 * (pop(d - .25) if d > .25 else 0), -3. * u * (u < 1) + .2 * sin(t * 11 + j), 0, t * 13 + j, 5 if j % 2 else 0, .9, .12))
        return dibuja(MAMA, t, CAM(sx, mez(10.6, 9.7, ss(0, .3, d)) - .2 * d, 2.4 + sy), (0, 2.75, 0), 2.45, L, foco=9., ab=.7, **FUEGO, **g, a1=(*bb, .62), a2=(.12 * sin(t * 6), 0, 0, 0), tex=[("¡TU MAMÁ!", 0, 5.85, .5, .54 * pop(d - .05) * (b < 0), 32), ("¡DE BEBÉ!", 0, 5.85, .5, .54 * pop(b), 4)])
    if t < E(22):
        d = t - T[21]; en_ = pop(d, 11) if d > 0 else 0; L = []
        for j in range(8): u = (j / 8 + d * .55) % 1; x = mez(1.55, -1.45, u); L.append(ac(x, 4.45 + .55 * abs(sin(u * pi * 3)), .35, .38 * min(1, 8 * u, 8 * (1 - u)), .3 * sin(t * 12 + j), .6, t * 15 + j, (0, 5, 2, 1)[j % 4], .9, .12))
        return dibuja(MAMAS, t, CAM(0, 10.5 - .3 * d, 2.4), (0, 2.8, 0), 2.45, L, foco=9., ab=.7, **VERDE, **pibe(-1.1, 2.9, 0, .72, .05 * sin(t * 9), boca=.2, enojo=-1., mx=.9, my=.1, mi=MI, md=(.9, -1.4, .9)), **otro(mez(4.5, 1.1, en_), 2.8, .1, .70, .06 * sin(t * 13), boca=.8, enojo=.05, mx=-.6, mi=(-1.2, .2 + .4 * sin(t * 19), .5), md=MD), tex=[("¡LA ABUELA!", 0, 5.95, .5, .47 * pop(d - .2), 4)])
    if t < E(23):
        d = t - T[22]; op = ss(.15, .45, d); L = [ac((k - 2.5) * .33 * (.3 + .9 * op), 1.35 + (1.15 + .25 * (k % 2)) * pop(d - .3 - .04 * k, 9) * (d > .3 + .04 * k) + baile(t, k, .12), 1.65 + .1 * (k % 2), .37 * (d > .22), .3 * sin(t * 10 + k), 0, t * 13 + k, (0, 1, 5, 2, 3, 6)[k], .9, .12, 0, 0) for k in range(6)]; sx, sy = sac(t, d - .35, 5, .10)
        return dibuja(HEREDA, t, CAM(sx, 10.4 - .5 * d, 2.5 + sy), (0, 2.75, 0), 2.45, L, foco=8.8, ab=.7, pared=AMAR, a0=(1.9 * op, 0, 0, 0), **pibe(0, 3.15 + .04 * sin(t * 30), -.1, .72, .04 * sin(t * 25), boca=-.8, enojo=-1., mx=.2 * sin(t * 9), my=-.9, mi=(-1.35, -2.0, 1.4), md=(1.35, -2.0, 1.4)), tex=[("HERENCIA", 0, 5.95, .4, .54 * pop(d - .35), 32)])
    if t < E(24):
        d = t - T[23]; g = pibe(*GP, GE, 0, boca=-.8, enojo=-1., mx=.7 * sin(t * 8), my=.1); L = [ac(-1.75, 2.35 + baile(t, 0, .1), 1.75, .85, .12 * sin(t * 6), .7, t * 6, 6, .6, .12, .8, .4), ac(1.75, 2.35 + baile(t, 2, .1), 1.75, .85, -.12 * sin(t * 6), -.7, t * 6, 2, .6, .12, -.8, .4), ac(0, 4.75 + baile(t, 1, .08), 1.35, .52, .1 * sin(t * 7), 0, t * 9, 1, .7, .12, 0, -.6)]
        return dibuja(CAMA, t, (0, 3.0, 9.9 - .3 * d), (0, 3.0, 0), 2.45, L, foco=7.8, ab=.7, luz=LUNA, a0=(mez(.2, 1.25, ss(.05, .5, d)), 0, 0, 0), **g, tex=[("¡A DORMIR!", 0, 5.85, 1., .48 * pop(d - .1), 4)])
    if t < E(25):
        d = t - T[24]; L = []
        for k in range(10): a = k * .628 + t * .9; q = pop(d - .04 * k, 12) if d > .04 * k else 0; L.append(ac(2.02 * sin(a) * .98, 2.75 + 2.42 * cos(a), .1, .56 * q, a, 0, t * 12 + k, (0, 5, 1, 2, 6)[k % 5], .9, .12, 0, 0))
        return dibuja(PLANETA, t, CAM(.1, mez(8.5, 11.6, ss(0, .5, d)), 2.6), (0, 2.65, 0), 2.45, L, foco=10., ab=.6, luz=dict(DIA, fc=(.25, .22, .50)), tex=[("CASI TODOS", 0, 6.15, .8, .50 * pop(d - .45), 22)])
    return gancho(t, t - FIN)

def efectos(p, r, R):
    pon, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt; S_ = R.S
    def fsh(t, g=.6): pon(p, soplo(.22, 400, 3000, .5), t - .1, g)                                                                               # cambio de escena
    def jiji(a, b, n, g=.2, f=(620, 1050)): [pon(p, vocecita(r.uniform(*f), .10, r, 1.25), r.uniform(a, b), g * r.uniform(.6, 1.), r.uniform(-.8, .8)) for _ in range(n)]      # ácaros festejando
    def patitas(a, b, g=.12, f=900): [pon(p, plop(f * r.uniform(.8, 1.4), .05), x, g, r.uniform(-.6, .6)) for x in np.arange(a, b, .08)]
    def carcajada(t, f=230, n=6, g=.3): [pon(p, vocecita(f * (1.1 - .04 * k), .11, r, 1.15), t + .13 * k, g) for k in range(n)]
    def ronca(t, d=.8, g=.3): x = tt(d); pon(p, S_.fil(S_.ruido(d), [90, 700], "band") * (.4 + .6 * (np.sin(2 * np.pi * 24 * x) > 0)) * np.sin(np.pi * x / d), t, g)
    R.golpe(p, .02, .5); ronca(.1); ronca(1.35); jiji(0., BEB, 9, .16); R.tada(p, .25, (67, 72, 76), .16); [pon(p, plop(420 + 90 * k, .12), BEB + .07 * k, .7) for k in range(4)]; R.golpe(p, CARA, .7); jiji(BEB, T[1] - .1, 8, .24, (900, 1300))
    a = T[1]; pon(p, soplo(.25, 300, 3500, .6), a - .15, .8); R.golpe(p, a + .1, 1.); carcajada(a + .2, 420, 4, .25)
    a = T[2]; fsh(a); [pon(p, desliza(110 + 8 * k, 100, .28), a + .05 + .3 * k, .35) for k in range(4)]; pon(p, desliza(900, 160, .32), T[3] - .02, .4); R.golpe(p, T[3] + .30, 1.2); pon(p, boing(150, .5), T[3] + .32, .4)
    a = T[4]; fsh(a); patitas(a + .1, T[5] - .05, .25); pon(p, boing(240, .4), a + .3, .35)
    a = T[5]; fsh(a); [(pon(p, desliza(1300, 300, .28), a + .12 + .3 * k, .25, (k - 1) * .5), pon(p, plop(170 + 30 * k, .25), a + .42 + .3 * k, 1., (k - 1) * .5)) for k in range(3)]; R.golpe(p, PORO, .5); jiji(RON - .3, T[6] - .1, 6, .2)
    a = T[6]; fsh(a); x = tt(T[7] - a); pon(p, S_.fil(S_.ruido(len(x) / R.SR), [1800, 6500], "band")[:len(x)] * (.4 + .6 * abs(np.sin(2 * np.pi * 4.2 * x))), a, .35); R.glu(p, a, 10, r, .2)
    a = T[7]; fsh(a); [pon(p, desliza(300, 700, .3), a + .1 + .6 * k, .18) for k in range(3)]; R.glu(p, a, 14, r, .14); pon(p, desliza(170, 110, .4), a + .55, .35)
    a = T[8]; fsh(a); [pon(p, campana(1100 + 200 * (k % 2), .15), a + .3 * k, .15) for k in range(5)]; a = T[9]; pon(p, desliza(250, 900, .3), a - .05, .3); jiji(a + .2, NOVES, 5, .22, (1200, 1600)); pon(p, desliza(400, 90, .5), NOVES, .4); R.golpe(p, NOVES, .6)
    a = T[10]; fsh(a); jiji(a, T[11] - .1, 8, .2); patitas(a, T[11] - .1); pon(p, tic(True), T[11] - .05, 1.2); R.golpe(p, T[11], .6); [pon(p, vocecita(700 + 60 * k, .08, r, 1.3), T[11] + .02 * k, .25) for k in range(3)]; [pon(p, campana(2600, .10), T[11] + .35 + .3 * k, .10) for k in range(2)]; pon(p, tic(False), T[12] + .33, 1.2)
    a = JODA; R.golpe(p, a, 1.); R.tada(p, a, (72, 76, 79, 84), .25); [pon(p, R.bum(.25, 140, 45), a + .23 * k, .8) for k in range(6)]; [pon(p, soplo(.06, 4000, 9000, .5), a + .115 + .23 * k, .5) for k in range(5)]; jiji(a, T[14] - .1, 14, .28)
    a = T[14]; fsh(a); [pon(p, plop(240, .10), a + .15 + .52 * k, .4) for k in range(4)]; [pon(p, campana(R.nota(m), .7), a + .3 + .12 * k, .14) for k, m in enumerate((76, 79, 83, 88))]; pon(p, campana(1500, .4), HORA, .3)
    a = T[15]; x = tt(1.2); f = 160 + 260 * np.exp(-((x - .5) / .28) ** 2); pon(p, np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / R.SR)) * np.sin(np.pi * x / 1.2) ** .6, a, .28); R.golpe(p, a + .48, 1.1); pon(p, R.splat(230), a + .48, .9); pon(p, soplo(.5, 300, 4000, .5), a + .4, .7)
    a = T[16]; fsh(a); [(pon(p, plop(330 + 40 * k, .16), a + .35 + .28 * k, .9), pon(p, boing(300 + 30 * k, .25), a + .36 + .28 * k, .15)) for k in range(6)]
    a = T[17]; fsh(a); R.golpe(p, a + .2, .6); [pon(p, vocecita(1000 + 90 * (k * 5 % 7), .22, r, .8), a + .10 * k, .26, (-1) ** k * .6) for k in range(14)]
    a = T[18]; fsh(a); R.golpe(p, a, .7); [pon(p, plop(130, .1), a + .2 + .22 * k, .5) for k in range(6)]; [pon(p, vocecita(560, .12, r, .8), a + .4 + .35 * k, .22) for k in range(3)]
    a = T[19]; R.golpe(p, a, 1.3); R.tada(p, a + .03, (60, 64, 67, 72, 76, 79), .28); a = T[20]; [(pon(p, desliza(350, 1100, .2), a + .05 + .17 * k, .22), pon(p, plop(500 + 50 * k, .08), a + .47 + .17 * k, .5, .4)) for k in range(5)]; jiji(a, T[21], 6, .18)
    a = T[21]; pon(p, soplo(.3, 300, 3000, .6), a - .1, .8); R.golpe(p, a + .15, .7); R.pasos(p, a + .3, 6, .13, .25); jiji(a + .2, T[22], 6, .2)
    a = T[22]; fsh(a); pon(p, desliza(160, 420, .3), a + .12, .35); R.golpe(p, a + .35, .8); R.tada(p, a + .35, (72, 76, 79, 84, 88), .26); [pon(p, plop(450 + 70 * k, .1), a + .3 + .04 * k, .5) for k in range(6)]; jiji(a + .4, T[23] - .1, 10, .24)
    a = T[23]; fsh(a); [pon(p, campana(R.nota(m), .7), a + .2 * k, .18) for k, m in enumerate((79, 76, 72))]; a = T[24]; pon(p, desliza(1200, 250, .5), a - .05, .3); [pon(p, plop(400 + 60 * k, .08), a + .04 * k, .45) for k in range(10)]; R.golpe(p, a + .45, .6); jiji(a + .3, T[25], 9, .2)
    a = T[25]; fsh(a); ronca(a, .6, .3); patitas(a, FIN - .05, .25)

if __name__ == "__main__": correr("acaros", cuadro, FIN, VEL, VOZ, efectos, calla=[(T[3] - .02, T[3] + .30), (T[11], JODA - .02), (T[18], T[19])])
