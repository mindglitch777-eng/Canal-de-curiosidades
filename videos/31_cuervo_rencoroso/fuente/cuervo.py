"""Video 31: el cuervo que se acuerda de tu cara. Uso y orden de trabajo: LEEME.md."""
from plm import *
VEL = 1.2
VOZ, T, F, FIN = motor.encadena("cuervo", VEL, .12)
_med = open(AQ + "/medico.glsl").read(); _cu = open(AQ + "/cuervo.glsl").read()
COLORES = """
 if(m==80){ c=mix(vec3(.026,.030,.075),vec3(.046,.042,.115),vn(l*2.2)); br=.9; return true; }        // plumas
 if(m==86){ c=mix(vec3(.050,.062,.155),vec3(.075,.068,.20),vn(l*3.)); br=.9; return true; }               // alas y párpados
 if(m==85){ c=vec3(.095,.095,.23); br=.6; return true; }
 if(m==81){ c=vec3(.20,.21,.27); br=1.3; hu=.4; return true; }                                       // pico y patas
 if(m==82){ c=vec3(.86,.90,.98); EM=.25; return true; } if(m==87){ c=vec3(1.,.80,.20); EM=.7; return true; }
 if(m==83){ c=mix(vec3(.30,.29,.42),vec3(.40,.38,.52),vn(l*4.)); return true; } if(m==84){ c=vec3(.56,.53,.66); return true; }
 if(m==88){ c=mix(vec3(.40,.50,.12),vec3(.50,.55,.18),vn(l*2.)); return true; } if(m==89){ c=vec3(.62,.38,.16); return true; }   // máscara fea
 if(m==90){ c=vec3(.96,.62,.44); br=1.3; hu=.3; return true; } if(m==91){ c=vec3(.95,.48,.34); br=1.2; return true; }           // máscara del político
 if(m==92){ c=mix(vec3(.05,.42,.16),vec3(.16,.56,.14),vn(l*2.5)); return true; }
 if(m==93){ c=mix(vec3(.62,.88,1.),vec3(.14,.50,.92),smoothstep(0.,7.,l.y)); EM=.5; return true; }
 if(m==94){ c=mix(vec3(.20,.60,.12),vec3(.36,.70,.14),vn(l*1.7)); return true; }
 if(m==95){ c=vec3(.88,.74,.48)*(.92+.14*vn(l*5.)); return true; } if(m==96){ c=vec3(.03,.22,.17); return true; }
 return false; }"""
_med = _med.replace(" return false; }", COLORES, 1).replace("if(tipo==1||tipo==4){ u(d,torz", "if(tipo==1||(tipo==4&&!(mk.x>.5&&mk.y<.05))){ u(d,torz", 1).replace("ce.xy=R(-.45*pa.y+.15)*ce.xy; u(d,", "ce.xy=R(-.45*pa.y+.15)*ce.xy; if(!(mk.x>.5&&mk.y<.05)) u(d,", 1).replace("bool pinta", "uniform vec4 mk;\nbool pinta", 1)
LIBM = _med + _cu.replace("uniform vec4 mk; ", "")
S = lambda cuerpo: LIBM + "float escena(vec3 p){ INI " + cuerpo + " FINN }"
PROTA = " J(cuervo(p,kp,ke,kg,kw)) "
SABIO = " J(gente(p,gp,ge,4,ga,gz,gr)) J(mascara(p,gp+vec3(0,mk.y,0),ge.x,ge.y+mk.z,mk.x)) "
PAPELES = """ for(int i=0;i<12;i++){ float f=float(i); float x=9.; vec3 q=p-vec3(-2.3+4.6*fract(f*.618),6.4-6.2*fract(t*.5+f*.37),.9*sin(f*4.)); q.xy=R(t*4.+f)*q.xy; q.yz=R(t*3.+f*2.)*q.yz; int c=i%4; if(length(q)>.5) x=length(q)-.3; else u(x,caja(q,vec3(.13,.09,.03),.02),c==0?30:c==1?2:c==2?4:19,q); J(x)} """

# ---------------------------------------------------------------- decorados
POSTE = S("d=parque(p); u(d,cap2(p,vec3(0,-.2,0),vec3(0,.98,0),.50,.44),9,p.yxz); u(d,cil(p-vec3(0,1.02,0),.46,.06,.04),21,p); YA" + PROTA
    + """ if(a0.x>0.) for(int i=0;i<4;i++){ float f=float(i); float k=clamp(a0.x*2.-f*.25,0.,1.); if(k<=0.) continue; vec3 c=vec3((mod(f,2.)*2.-1.)*(1.45+.35*floor(f/2.)),.05-1.6*(1.-k)+.05*sin(t*9.+f*2.),-1.1-1.4*floor(f/2.)); J(cuervo(p,c,vec4(.62,0,c.x*-.18,0),vec4(0,1.,0,.1),vec4(0,0,0,0))) }""")
ELEGI = S("""u(d,rayos(p,-2.8),50,p); u(d,p.y+.04*vn(p*2.),27,p); for(int i=0;i<3;i++){ float e=i==0?a0.x:i==1?a0.y:a0.z; if(e<.03) continue; float f=float(i)-1.; vec3 q=(p-vec3(-.32*f,4.0-1.18*f+.35,-.35)); q.xy=R(.05*sin(t*5.+f*2.))*q.xy; u(d,caja(q/e,vec3(1.62,.50,.14),.12)*e,i==0?2:i==1?19:7,q); }
 u(d,caja(p-vec3(-2.*(1.-a0.w),6.28,.0),vec3(2.*a0.w+.02,.10,.10),.05),32,p); YA""" + PROTA)
ROMPE = S("""u(d,rayos(p,-2.8),50,p); u(d,p.y+.04*vn(p*2.),19,p); if(a0.x<=0.){ vec3 q=p-vec3(1.12,3.35,.2); q.xy=R(.05*sin(t*20.))*q.xy; u(d,caja(q,vec3(1.08,.62,.14),.12),2,q);} else for(int i=0;i<9;i++){ float f=float(i); float g=a0.x; vec3 v=vec3(1.0+2.*fract(f*.37),2.5*fract(f*.71)+.8,2.*fract(f*.53)-.4); vec3 q=p-vec3(.45+.68*mod(f,3.),2.95+.40*floor(f/3.),.2)-v*g*1.5+vec3(0,5.5,0)*g*g; q.xy=R(g*(4.+f))*q.xy; q.yz=R(g*(3.+f*.6))*q.yz; u(d,caja(q,vec3(.32,.19,.12),.08),i%2==0?2:4,q); }
 if(a0.y>0.) for(int i=0;i<3;i++){ float r=fract(a0.y*1.6+float(i)/3.); vec3 q=p-vec3(-.25,2.40,1.); q.xz=R(.75)*q.xz; float x=torz(q-vec3(0,0,.4+2.2*r),.25+.75*r,.06*(1.-r)+.015); u(d,x*.9,22,p);} YA""" + PROTA)
SEATTLE = S("d=parque(p); YA" + SABIO)
RED = S("d=parque(p); u(d,red_(p-vec3(0,a0.x,.2),2.15),4,p); u(d,tor(p-vec3(0,a0.x+.05,.2),2.15,.09),30,p); YA" + SABIO + """
 for(int i=0;i<7;i++){ float f=float(i); vec3 c=i<3?vec3((f-1.)*1.08,.05,1.15):vec3((f-4.5)*.84,.30,-.15); float v=clamp(a0.y*1.5-f*.07,0.,1.5); vec3 k=c+vec3((c.x+.12)*1.1*v,3.2*v*v+.8*v+.08*abs(sin(t*11.+f*2.))*(1.-min(v,1.)),.8*v); float al=v>0.?.62+.42*sin(t*34.+f):.12*abs(sin(t*18.+f)); J(cuervo(p,k,vec4(.44,.10*sin(t*13.+f*2.),-.25*c.x,.4*sin(t*4.+f)),vec4(v>0.?.7:.25,v>0.?.5:-.4,0.,.4),vec4(al,al,0,0))) }""")
# la vereda: un cable con cinco cuervos y alguien que pasa por abajo. a0.x pico, a0.y enojo, a0.z cuánto lo siguen con la mirada, a0.w dormido
CALLE = S("d=parque(p); u(d,cable(p,3.72,-.7),71,p); u(d,cap2(p,vec3(-2.62,0,-.9),vec3(-2.62,5.6,-.9),.17,.13),9,p.yxz); YA" + SABIO + """
 for(int i=0;i<5;i++){ float f=float(i)-2.; float z=a0.x*(.55+.45*sin(t*21.+f*2.3)); float sa=a0.x*.14*abs(sin(t*13.+f*1.7)); vec3 c=vec3(f*.92,3.74+.012*f*f+sa,-.7); J(cuervo(p,c,vec4(.43,.10*a0.x*sin(t*17.+f),.25*(gp.x-c.x),.35*(gp.x-c.x)*a0.z),vec4(z,a0.y,(gp.x-c.x)*.4*a0.z,mix(.2,-.9,a0.z)),vec4(.75*a0.x*abs(sin(t*15.+f)),.75*a0.x*abs(cos(t*15.+f)),0.,a0.w>0.?(i==1||i==4?1.:.45):0.))) }""")
CAMBIA = S("u(d,rayos(p,-3.),50,p); u(d,p.y+.04*vn(p*2.),1,p); YA" + SABIO + " if(a0.x>0.) {" + PAPELES + "}")
BUSCA = S("""u(d,p.z+1.0-.05*vn(p*2.),15,p.yxz); u(d,p.y+.03*vn(p),9,p); { vec3 q=p-vec3(-.35,3.45,-.80); q.xy=R(a0.x)*q.xy; u(d,caja(q,vec3(1.42,1.98,.07),.05),95,q); u(d,caja(q-vec3(0,-.10,.05),vec3(1.12,1.15,.05),.04),4,q); u(d,esf(q-vec3(0,1.90,.10),.09),1,q); } YA { vec3 q=p-vec3(-.35,3.45,-.80); q.xy=R(a0.x)*q.xy; q.z/=.45; J(mascara(q,vec3(0,-.18,.35),.74,0.,1.)*.45) }
 if(a0.y>.02){ vec3 q=(p-vec3(-.35,3.30,.25))/a0.y; float x=9.; u(x,torz(q,1.12,.11),32,q); J(x*a0.y) }""" + PROTA)
GRILLA = S("""u(d,p.z+3.-.10*vn(p),93,p); u(d,p.y+.04*vn(p*2.),94,p); YA { float r=clamp(floor((p.y-1.72)/.62),0.,5.); float x=cap(p-vec3(0,1.75+.62*clamp(floor((p.y-1.75)/.62+.5),0.,5.),-.6),vec3(-9,0,0),vec3(9,0,0),.028); if(x<d){d=x;m=71;l=p;} float i=clamp(floor(p.x/.50+.5),-4.,4.); float id=r*9.+i+4.; float ra=mod(id*20.,53.); if(id<52.5){ float en=clamp(a0.x-ra,0.,1.); if(en>.03){ float ca=ra<46.5?1.:0.; float gr=a0.y*ca*(.6+.4*sin(t*23.+id*2.1)); vec3 q=p-vec3(i*.50+.03*gr*sin(t*31.+id),1.77+.62*r+.05*gr,-.6); float s=.205*en; J(cuervin(q/s,gr,a0.y>.2&&ca<.5?1.:0.,sin(id*7.)*.7)*s) } } if(abs(p.z+.6)<.7&&p.y>1.5&&p.y<5.6) d=min(d,.26); }""" + SABIO)
DUDA = S("u(d,rayos(p,-3.),50,p); u(d,p.y+.04*vn(p*2.),2,p); YA" + SABIO + """ for(int i=0;i<2;i++){ float f=float(i)*2.-1.; J(cuervo(p,vec3(f*1.62,mix(-2.6,.05,a0.x),.6),vec4(.68,.04*sin(t*6.+f),-f*.45,0),vec4(.0,.2,-f*.9,.6),vec4(0,0,0,.25))) }""")
CHISME = S("d=parque(p); u(d,cap(p,vec3(-9,1.0,0),vec3(9,1.15,0),.24),9,p); YA" + PROTA + " J(cuervo(p,vec3(-1.02,1.22,0),vec4(.88,-.10+.03*sin(t*18.),.95,.0),vec4(.25+.25*abs(sin(t*19.)),.6,.8,0),vec4(0.,.95,0,0))) ")
CLASE = S("""u(d,p.z+2.4-.05*vn(p*.9),16,p); u(d,p.y+.03*vn(p),15,p); { vec3 q=p-vec3(.62,3.55,-2.1); u(d,caja(q,vec3(1.62,1.62,.12),.08),21,q); u(d,caja(q-vec3(0,0,.08),vec3(1.48,1.48,.08),.03),96,q); } YA { vec3 q=p-vec3(.75,3.45,-1.92); q.z/=.4; J(mascara(q,vec3(0,0,.3),.86,0.,1.)*.4) } if(a0.x>.02){ vec3 q=p-vec3(.75,3.42,-1.2); float x=9.; q.xy=R(.785)*q.xy; u(x,caja(q,vec3(1.55*a0.x,.13,.08),.06),32,q); q.xy=q.yx; u(x,caja(q,vec3(1.55*a0.x,.13,.08),.06),32,q); J(x) }
 { float x=9.; vec3 A=kp+vec3(1.12,2.0,.45),Z=vec3(.35+.12*sin(t*9.),2.75+.12*cos(t*9.),-.7); u(x,cap(p,A,Z,.055),4,p); J(x) }""" + PROTA + """
 { float x=9.; vec3 q=p-vec3(.82,.42,1.2); if(length(q)>2.4) x=length(q)-2.; else { float an=atan(q.x,q.z); u(x,tor(q*vec3(1,1,1.4),1.05,.30+.05*sin(an*17.+q.y*14.))*.65,9,q); u(x,tor((q-vec3(0,.2,0))*vec3(1,1,1.4),1.08,.16+.05*sin(an*13.-q.y*16.))*.65,21,q);} J(x) }
 for(int i=0;i<3;i++){ float f=float(i)-1.; float g=a0.y*(.5+.5*sin(t*20.+f*2.)); J(cuervo(p,vec3(.82+f*.66,.38+.12*abs(sin(t*10.+f*1.4))*(.3+a0.y),1.15),vec4(.42,.08*sin(t*9.+f),-.30,-.25*(1.-a0.y)),vec4(g,a0.y,-.5*(1.-a0.y),.7*(1.-a0.y)),vec4(a0.y*.7*abs(sin(t*18.+f)),a0.y*.7*abs(sin(t*18.+f)),3.,0))) }""")
TORTA = S("""u(d,rayos(p,-3.),50,p); u(d,p.y+.04*vn(p*2.),27,p); { vec3 q=p-vec3(0,0,.2); u(d,cil(q-vec3(0,.62,0),1.28,.55,.12),19,q); u(d,cil(q-vec3(0,1.62,0),.86,.48,.12),4,q); float an=atan(q.x,q.z); u(d,tor(q-vec3(0,1.16-.10*abs(sin(an*5.)),0),1.20,.15)*.7,4,q); u(d,tor(q-vec3(0,2.08-.08*abs(sin(an*4.)),0),.78,.13)*.7,19,q); } YA
 for(int i=0;i<2;i++){ float f=float(i)*2.-1.; J(llama(p-vec3(f*.25-.02,3.34,.2),.27*a0.x)) J(cuervo(p,vec3(f*1.52,.05+.18*abs(sin(t*9.+f)),1.0),vec4(.64,.10*sin(t*9.+f),-f*.5,0),vec4(a0.x*(.6+.4*sin(t*20.+f)),1.,-f*.3,.2),vec4(a0.x*.8*abs(sin(t*12.)),a0.x*.8*abs(sin(t*12.)),1.,0))) } if(a0.x>.5) {""" + PAPELES + "}")
CIELO = S("""u(d,p.z+7.,93,p); float nu=9.; for(int i=0;i<7;i++){ float f=float(i); nu=smin(nu,eli(p-vec3((f-3.)*.95,-.15+.16*sin(f*2.3),.2*sin(f*3.)),vec3(.85,.62+.12*sin(f*5.),.8)),.25);} u(d,nu*.9,4,p); for(int i=0;i<3;i++){ float f=float(i); vec3 c=vec3(-2.+2.1*f,3.2+1.3*sin(f*4.),-4.); u(d,smin(eli(p-c,vec3(.9,.35,.3)),esf(p-c-vec3(.1,.25,0),.4),.2),4,p);} YA""" + PROTA
    + """ for(int i=0;i<2;i++){ float f=float(i)*2.-1.; float al=.55+.3*sin(t*13.+f*2.); J(cuervo(p,vec3(f*1.55,2.75+a0.x+.18*sin(t*4.+f*2.),-1.6),vec4(.52,.08*sin(t*3.),-f*.4,0),vec4(0,.9,-f*.4,-.5),vec4(al,al,2.,0))) }
 if(a0.y>.02) { float g=.6+.4*sin(t*22.); J(cuervo(p,vec3(.0,.55-2.2*(1.-a0.y)+.12*abs(sin(t*12.)),1.9),vec4(.70,.06*sin(t*17.),.45,-.1),vec4(g,1.,.1,.0),vec4(.8*abs(sin(t*16.)),.8*abs(sin(t*16.)),3.,0))) }""")

# ---------------------------------------------------------------- dirección
def cu(x=0, y=0, z=0, e=1., gi=0., ya=0., cab=0., pico=0., enojo=0., mx=0., my=0., ai=0., ad=0., tipo=0., parp=0.):
    """El cuervo. ya > 0 mira hacia la derecha de la pantalla; pico 0..1; enojo -1..1; ai y ad: alas levantadas."""
    return dict(kp=(x, y, z), ke=(e, gi, ya, cab), kg=(pico, enojo, mx, my), kw=(ai, ad, tipo, parp))
def sabio(x=0, y=2.6, z=0, e=.62, gi=0., paso=0., boca=.5, enojo=0., mx=0., my=0., mi=(-1.05, -2.45, .35), md=(1.05, -2.45, .35), mas=0., falta=0., ladeo=0.):
    return dict(gp=(x, y, z), ge=(e, gi, paso, 0), ga=(boca, enojo, mx, my), gz=mi, gr=md, mk=(mas, falta, ladeo, 0), verde=0., cana=0.)
def lerp(a, b, k): return tuple(mez(x, y, k) for x, y in zip(a, b))
FDO = lambda a, b: dict(f1=a, f2=b)
VERDE, MORA, FUEGO, CELE, ORO, ROJO = FDO((.04, .42, .40), (.10, .62, .50)), FDO((.30, .14, .60), (.60, .24, .70)), FDO((.80, .16, .10), (.95, .45, .08)), FDO((.05, .30, .66), (.16, .52, .86)), FDO((.85, .38, .05), (.98, .66, .12)), FDO((.55, .04, .12), (.82, .14, .20))
CAM = lambda x=0., z=10.3, y=2.1: (x, y, z)
_dib = dibuja
def dibuja(gl, t, cam, mir, foc=2.5, **k):            # los parámetros libres arrancan siempre en cero
    return _dib(gl, t, cam, mir, foc, **{**dict(a0=(0,) * 4, a1=(0,) * 4, a2=(0,) * 4, a3=(0, 2.4, t * .12, 0), mk=(0,) * 4), **MORA, **k})

TOQUE = (.42, .80); GIRA = 1.22; CRA = T[2] + .72; MASCARA = T[3] + 2.75; REDCAE = T[3] + 3.55; INSULTO = T[5] + 2.25; POLI = T[6] + 1.75; GRITAN = T[10] + 2.15; CLASE_ = T[12] + .98; ANOS = T[13] + .92; CHI = T[14] + 1.95; VUELVE = FIN - 1.35
def gancho(d, t):                                     # d: segundos desde el arranque; negativo en el cierre del bucle
    k = ss(GIRA - .05, GIRA + .12, d); z = ss(GIRA, 2.6, d); em = sum(exp(d - q, 7) for q in TOQUE); sx, sy = sac(t, d - GIRA, 7, .07)
    toca = max(ss(q - .14, q, d) * (1 - ss(q + .05, q + .22, d)) for q in TOQUE); X = 3.15 - .72 * toca + 3.2 * ss(GIRA - .1, GIRA + .22, d) + 2.8 * ss(-.45, -1.2, d)
    c = cu(-.12 * em, 1.05, 0, 1.12, .16 * em * cos(t * 40) + .10 * em, mez(.55, .0, k), mez(.35, 0, k), pico=.35 * em * (1 - k), enojo=mez(-.5 if d > TOQUE[0] else .0, 1., k), mx=mez(.95 if d > -.6 else 0., 0, k), my=mez(.0, .05, k), ai=.45 * em, ad=.45 * em, parp=0.)
    return dibuja(POSTE, t, (sx, mez(2.55, 2.95, z) + sy, mez(9.0, 4.9, z)), (0, mez(2.45, 3.0, z), 0), 2.4, foco=mez(8., 4.1, z), ab=.9, tex=[("¡TOC TOC!", 0, 4.95, .3, .56 * pop(d - TOQUE[0]) * (d < GIRA - .06), 4), ("¿CUÁNTO?", 0, mez(5.0, 4.62, z), .3, mez(.62, .40, z) * pop(d - GIRA - .10))], ma=mano(X, 2.2, .7, ry(-pi / 2) @ rx(.05), .80, .02) if X < 6 else None, **c)
def calle(t, tipo, x, **k): return dict(**sabio(x, 2.52 + .05 * abs(sin(t * 9)), .7, .60, .05 * sin(t * 9), t * 9, mas=tipo, **k))

def cuadro(t):
    E = lambda i: T[i] - .06
    if t < E(1): return gancho(t, t)
    if t < E(2):
        d = t - T[1]; q = [d - x for x in (.62, 1.22, 1.86)]; act = max([i for i, v in enumerate(q) if v > 0] or [0]); P = ((.32, 5.53), (0, 4.35), (-.32, 3.17))
        return dibuja(ELEGI, t, CAM(.3 - .2 * d, 10.6), (0, 2.45, 0), 2.45, foco=9.6, ab=.6, a0=(*[max(0, pop(v + .06)) for v in q], 1 - ss(0, 2.55, d)), **CELE, **cu(0, -.35, 1.3, 1.02, .05 * sin(t * 10), pico=.0, enojo=.75, mx=(.35, 0, -.35)[act], my=(1., .9, .7)[act], ai=.12 * abs(sin(t * 10)), ad=.12 * abs(sin(t * 10))),
            tex=[(s, P[i][0], P[i][1] - .18 * 0 - .0, -.12, .50 * pop(q[i]), 4) for i, s in enumerate(("1 DÍA", "1 MES", "AÑOS"))])
    if t < E(3):
        d, c = t - T[2], t - CRA; g = ss(-.04, .08, c) * (1 - ss(.55, .70, c)); sx, sy = sac(t, c, 5, .12); cu_ = cu(-.85, .02, .5, 1.12, .06 * sin(t * 25) * g, .75, .05, pico=g * (.85 + .15 * sin(t * 40)) + .3 * ss(.75, .8, c) * abs(sin(t * 15)), enojo=1., mx=.5, my=.35, ai=1.0 * g, ad=.9 * g)
        return dibuja(ROMPE, t, CAM(.2 + sx, 10.2 - .5 * d, 2.3 + sy), (0, 2.4, 0), 2.45, foco=9.2, ab=.6, a0=(max(0, c), max(0, c) * (c < .65), 0, 0), **ORO, **cu_, tex=[("1 DÍA", 1.12, 3.35, .45, .36 * (c < 0), 4), ("¡CRAAA!", 0, 5.05, .5, .64 * pop(c) * (c < .72), 32), ("NI CERCA", 0, 5.05, .5, .72 * pop(c - .75), 4)])
    if t < REDCAE - .06:
        d, m = t - T[3], t - MASCARA; b = ss(-.55, 0, m); sx, sy = sac(t, m, 7, .10); arr = lerp((.95, -1.9, .7), (1.35, .15, .75), ss(-.9, -.5, m)); k = ss(1.45, 1.9, d)
        return dibuja(SEATTLE, t, (.7 - .25 * d + sx, 2.2 + sy, mez(10.4, 7.0, k)), (0, mez(2.3, 2.75, k), 0), 2.5, foco=mez(9.6, 6.4, k), ab=.8, **sabio(-.25, 2.72, .3, .66, .04 * sin(t * 7), boca=.8 if m < 0 else -.3, mx=.4 * sin(t * 3), my=.8 * ss(-1., -.6, m), mi=arr if False else (-arr[0], arr[1], arr[2]), md=arr, mas=1. if d > 1.55 else 0., falta=3.2 * (1 - b), ladeo=.5 * (1 - b)),
            tex=[("SEATTLE", 0, 5.35, .3, .74 * pop(d) * (d < 1.5)), ("2006", 0, 4.45, .3, .70 * pop(d - .62) * (d < 1.5), 4), ("¡QUÉ FEA!", 0, 4.42, .3, .50 * pop(m - .02), 32)])
    if t < E(5):
        d, u = t - REDCAE, t - T[4]; k = ss(0, .22, d); s = ss(.05, .55, u); sx, sy = sac(t, d - .2, 7, .10)
        return dibuja(RED, t, CAM(-.4 + .2 * d + sx, 10.4, mez(4.4, 2.6, s) + sy), (0, mez(2.2, 2.35, s), 0), 2.45, foco=9., ab=.8, a0=(4.6 * (1 - k) + 6.5 * s, max(0, u - .25), 0, 0), **sabio(0, 3.35, -1.7, .78, .05 * sin(t * 8), mas=1., mi=(-1.5, -.6 + .3 * sin(t * 9) * (u > 0), .5), md=(1.5, -.6 - .3 * sin(t * 9) * (u > 0), .5)), tex=[("7 CUERVOS", 0, 5.35, .3, .70 * pop(d - .35) * (u < 0)), ("¡LIBRES!", 0, 5.35, .3, .74 * pop(u), 33)])
    if t < E(6):
        d, c = t - T[5], t - INSULTO; g = ss(-.05, .1, c); x = mez(-1.9, .55, ss(0, 3.4, d)); sx, sy = sac(t, c, 5, .10)
        return dibuja(CALLE, t, CAM(-.3 + .15 * d + sx, 10.4 - .25 * d, 2.3 + sy), (0, 2.45, 0), 2.45, foco=9.4, ab=.7, a0=(g, .5 + .5 * g, 1., 0), **calle(t, 1., x, mi=lerp((-1.05, -2.45, .35), (-1.15, .55, .6), g), md=lerp((1.05, -2.45, .35), (1.15, .55, .6), g)), tex=[("¡#@%&!", 0, 5.42, .3, .72 * pop(c) * (1 + .05 * sin(t * 30)), 32)])
    if t < E(7):
        d, m = t - T[6], t - POLI; b = ss(-.35, 0, m); sx, sy = sac(t, m, 7, .10); f = ORO if m < 0 else CELE
        return dibuja(CAMBIA, t, CAM(.35 - .1 * d + sx, 9.6 - .5 * d, 2.4 + sy), (0, 2.75, 0), 2.4, foco=8.8, ab=.6, a0=(1. * (m > 0), 0, 0, 0), **f, **sabio(0, 3.0, .3, .74, .05 * sin(t * 6), boca=.2, enojo=-.3, mx=.7 * sin(t * 4), my=.5, mi=lerp((-.55, -1.05, 1.0), (-1.75, -.1 + .25 * sin(t * 16), .5), b), md=lerp((1.05, -2.4, .5), (1.75, -.1 - .25 * sin(t * 16), .5), b), mas=2. if m > -.4 else 0., falta=3.4 * (1 - b)), tex=[("¿A TODOS?", 0, 5.15, .3, .70 * pop(d) * (m < -.35), 4), ("¡VOTAME!", 0, 5.15, .3, .62 * pop(m), 22)])
    if t < E(8):
        d = t - T[7]; x = mez(-1.6, 1.0, ss(0, 2.7, d)); return dibuja(CALLE, t, CAM(.2 - .1 * d, 10.2 - .2 * d, 2.3), (0, 2.45, 0), 2.45, foco=9.4, ab=.7, a0=(0, 0, 1., 1.), **calle(t, 2., x, mi=(-1.05, -2.3, .4), md=(1.55, .15 + .25 * sin(t * 15), .5)), tex=[("CRI... CRI...", 0, 5.42, .3, .52 * pop(d - .35), 4)])
    if t < E(9):
        d, u = t - T[8], t - T[8] - 1.18; em = exp(d - .45, 6) + exp(u, 6) if d > .45 else 0; sx, sy = sac(t, u, 7, .08)
        return dibuja(BUSCA, t, (.5 - .3 * d + sx, 2.5 + sy, 9.4 - .8 * d), (0, 2.75, 0), 2.35, foco=8.8 - .8 * d, ab=.6, luz=TARDE, a0=(.03 * sin(t * 9) * exp(d, 2) + .02, max(0, pop(u)), 0, 0), **cu(1.05, .02, 1.0, .74, .05 * sin(t * 8), -.55, -.15, pico=.8 * min(1, em), enojo=1., mx=-.5, my=.6, ai=.9 + .08 * sin(t * 12), ad=0.), tex=[("SE BUSCA", -.35, 4.93, -.62, .42 * pop(d + .1), 32), ("SOLO ESA", -.35, 1.74, -.55, .38 * pop(u), 32)])
    if t < E(11):
        d, e, g = t - T[9], t - T[10], t - GRITAN; n = mez(3, 16, ss(.2, 1.3, d)) + 37 * ss(1.55, 2.75, d); r = ss(-.05, .1, g); sx, sy = sac(t, g, 5, .09); a = ("+1 AÑO", "+2 AÑOS", "+3 AÑOS")[min(2, max(0, int((d - .05) / .62)))]
        tx = [(a, 0, 5.72, .2, .52 * pop((d - .05) % .62 if d < 1.29 else d - 1.29) * (d < 1.9), 22), ("¡MÁS Y MÁS!", 0, 5.72, .2, .52 * pop(d - 1.92) * (e < 0), 32)] if e < 0 else [("53 CUERVOS", 0, 5.72, .2, .52 * pop(e - .3) * (g < 0), 4), ("47 GRITAN", 0, 5.72, .2, .56 * pop(g), 32)]
        return dibuja(GRILLA, t, CAM(.3 * sin(d * .8) + sx, 10.9 - .3 * ss(0, 3, e), 2.6 + sy), (0, 2.65, 0), 2.45, foco=11., ab=.4, a0=(n, max(r, .12 * (d > 1.5) * (e < 0)), 0, 0), **sabio(mez(-1.7, .9, ss(0, 6.4, d)), 1.48 + .04 * abs(sin(t * 9)), 1.3, .36, .05 * sin(t * 9), t * 9, mas=1., mi=lerp((-1.05, -2.45, .35), (-1.15, .6, .6), r), md=lerp((1.05, -2.45, .35), (1.15, .6, .6), r)), tex=tx)
    if t < E(12):
        d, u = t - T[11], t - T[11] - 1.72; k = ss(1.45, 1.75, d)
        return dibuja(DUDA, t, CAM(.3 - .15 * d, 9.4 - .5 * d, 2.4), (0, 2.6, 0), 2.4, foco=8.6, ab=.6, a0=(k, 0, 0, 0), **ROJO, **sabio(0, 2.95, .2, .72, .10 * sin(t * 2.4), boca=.15 if u < 0 else .8, enojo=-.3, mx=.0 if d < .4 else (.8 if u < 0 else .9 * sin(t * 9)), my=.6 if u < 0 and d > .4 else 0, mi=(-1.05, -2.3, .5), md=(.42, -1.12, 1.05)), tex=[("¡PARÁ!", 0, 5.1, .3, .62 * pop(d) * (d < .45), 22), ("¿NO ERAN 7?", 0, 5.1, .3, .60 * pop(d - .47) * (u < 0), 4), ("¿Y EL RESTO?", 0, 5.1, .3, .58 * pop(u), 22)])
    if t < CLASE_ - .04:
        d = t - T[12]; o = ss(.4, .6, d); return dibuja(CHISME, t, CAM(.2, 9.2 - .9 * d, 2.6), (0, 2.7, 0), 2.4, foco=8.2, ab=.8, **cu(1.02, 1.27, 0, .88, .05 * sin(t * 30) * o, -.35 * (1 - o), -.3 * (1 - o), pico=.7 * o, enojo=-.6, mx=-.8 * (1 - o), my=0, parp=.2 * (1 - o)), tex=[("PSST...", 0, 4.75, .3, .62 * pop(d), 4)])
    if t < E(13):
        d = t - CLASE_; u = d - 1.35; g = ss(-.03, .08, u); return dibuja(CLASE, t, CAM(-.35 + .15 * d, 10.2 - .35 * d, 2.3), (0, 2.45, 0), 2.45, foco=9.2, ab=.6, pared=AMAR, a0=(max(0, pop(u)), g, 0, 0), **cu(-1.32, .02, .3, 1.0, .03 * sin(t * 8), .35, .25, pico=.45 * abs(sin(t * 13)), enojo=.9, mx=.6, my=.1, ai=0., ad=.62 + .05 * sin(t * 9)), tex=[("CLASE 1", 0, 5.75, -.4, .52 * pop(d) * (u < 0), 4), ("¡ODIALO!", 0, 5.75, -.4, .54 * pop(u), 32)])
    if t < E(14):
        d, u = t - T[13], t - ANOS; b = ss(-.03, .05, u); n = 1 + int(15.9 * ss(.05, .88, d)); sx, sy = sac(t, u, 6, .11)
        return dibuja(TORTA, t, CAM(.4 - .2 * d + sx, 10.2 - .5 * d, 2.5 + sy), (0, 2.6, 0), 2.45, foco=9.4, ab=.6, **(ROJO if u < 0 else ORO), a0=(max(0, pop(u)), 1. , 0, 0), tex=[(str(n if u < 0 else 17), 0, 2.76, .2, (.78 + .10 * max(0, sin(t * 40)) * (u < 0)) * (1 if u < 0 else .85 + .15 * pop(u)), 22 if u >= 0 else 4), ("¡17 AÑOS!", 0, 5.35, .3, .68 * pop(u), 4)])
    if t < E(15):
        d, u = t - T[14], t - CHI; k = ss(-.02, .2, u); al = .5 + .32 * sin(t * 13); sx, sy = sac(t, u - .1, 7, .09)
        return dibuja(CIELO, t, CAM(.3 - .12 * d + sx, 10.2 - .2 * d, 2.3 + sy), (0, 2.45, 0), 2.45, foco=mez(9.8, 8.4, k), ab=.4, a0=(.8 * k, max(0, pop(u)), 0, 0), **cu(0, 1.45 + .12 * sin(t * 4) + 1.05 * k, -.4, .92 - .15 * k, .05 * sin(t * 3), .2, 0, pico=0., enojo=.9, my=-.3 - .5 * k, ai=al, ad=al, tipo=2.), tex=[("Q.E.P.D.", 0, 5.4, .3, .62 * pop(d - .2) * (u < 0), 1), ("¡ES ESE!", 0, 5.55, .3, .66 * pop(u), 32)])
    if t < VUELVE:
        d = t - T[15]; z = ss(0, 1.3, d); h = d - 1.45; return dibuja(POSTE, t, (.12 * sin(t * .9), mez(2.6, 2.9, z) , mez(8.8, 5.4, z) + 1.9 * ss(0, .25, h)), (0, mez(2.45, 2.95, z) - .3 * ss(0, .25, h), 0), 2.4, foco=mez(7.8, 4.6, z) + 1.9 * ss(0, .25, h), ab=.9, a0=(ss(1.35, 2.1, d), 0, 0, 0), **cu(0, 1.05, 0, 1.12, .10 * sin(t * 1.6) * (h < 0), 0, 0, enojo=1., parp=1. * (abs(d - .75) < .05)), tex=[("HACÉ MEMORIA", 0, 5.15, .3, .60 * pop(h), 22)])
    return gancho(t - FIN, t)

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt; S_ = R.S
    def cra(t, g=.5, f=430, d=.34, pan=0.):          # graznido: garganta áspera y resonancia de pico
        x = tt(d); fr = f * (1.12 - .30 * x / d) * (1 + .05 * np.interp(x, np.linspace(0, d, 20), r.normal(size=20))); y = 2 * ((np.cumsum(fr) / R.SR) % 1) - 1; y = y * (.55 + .45 * np.sign(np.sin(2 * np.pi * 62 * x))) + .35 * r.normal(size=len(x))
        y = 1.2 * S_.fil(y, [900, 1700], "band") + .8 * S_.fil(y, [2100, 3400], "band") + .3 * S_.fil(y, [350, 900], "band"); pon(p, np.tanh(2.6 * y) * np.minimum(1, x / .015) * np.minimum(1, (d - x) / .09), t, g, pan)
    def aleteo(t, n, g=.3, pan=0.): [pon(p, soplo(.10, 200, 1400, .5), t + .075 * i, g, pan) for i in range(n)]
    def coro(a, b, n, g=.16): [cra(r.uniform(a, max(a + .01, b - .3)), g * r.uniform(.6, 1.1), r.uniform(330, 620), r.uniform(.2, .34), r.uniform(-.8, .8)) for _ in range(n)]
    for q in TOQUE: pon(p, plop(260, .15), q, .8); pon(p, boing(300, .3), q + .02, .3); aleteo(q + .03, 2, .3)
    R.golpe(p, GIRA, .8); pon(p, desliza(120, 60, 1.3), GIRA, .35)
    a = T[1]; [pon(p, campana(R.nota(72 + 4 * i), .6), a + x, .32) for i, x in enumerate((.62, 1.22, 1.86))]; [pon(p, plop(400 + 90 * i), a + x, .5) for i, x in enumerate((.62, 1.22, 1.86))]; [pon(p, tic(i % 2), a + .2 * i, .3) for i in range(12)]
    cra(CRA, 1., 400, .6); pon(p, R.crac(), CRA + .02, .9); R.golpe(p, CRA, .7); [pon(p, plop(180 + 40 * i, .1), CRA + .35 + .06 * i, .25) for i in range(5)]; pon(p, desliza(500, 180, .4), CRA + .8, .2)
    a = T[3]; R.tada(p, a + .05, (67, 72, 76), .15); pon(p, plop(500), a + .62, .4); pon(p, desliza(900, 200, .5), MASCARA - .55, .25); R.golpe(p, MASCARA, .7); pon(p, S_.fil(S_.ruido(.2), [300, 2500], "band") * np.exp(-tt(.2) * 20), MASCARA, .6); pon(p, vocecita(170, .5, r, .7), MASCARA + .1, .3)
    pon(p, soplo(.3, 2000, 300, .6), REDCAE, .8); pon(p, bum(.4, 120, 50), REDCAE + .2, .8); [pon(p, campana(R.nota(72 + i), .3), REDCAE + .3 + .07 * i, .12) for i in range(7)]; coro(REDCAE + .3, T[4], 7, .22)
    a = T[4]; pon(p, soplo(.5, 300, 3000, .5), a, .7); [aleteo(a + .25 + .06 * i, 9, .20, (i - 3) / 4) for i in range(7)]; R.tada(p, a, (72, 76, 79, 84), .15); coro(a + .3, F[4], 4, .15)
    a = T[5]; R.pasos(p, a, 6, .35, .35); pon(p, desliza(100, 140, 1.8), a, .2); coro(INSULTO, E_(6), 14, .34); R.golpe(p, INSULTO, .5); aleteo(INSULTO, 14, .2)
    a = T[6]; pon(p, boing(220, .4), a, .3); pon(p, desliza(1000, 250, .35), POLI - .35, .25); R.golpe(p, POLI, .5); R.tada(p, POLI + .03, (72, 76, 79, 84, 88), .2); [pon(p, R.crac(), POLI + .1 + .09 * i, .12, r.uniform(-.7, .7)) for i in range(12)]
    a = T[7]; R.pasos(p, a, 8, .35, .35); x = tt(.32); gr = np.sin(2 * np.pi * 4300 * x) * (np.sin(2 * np.pi * 28 * x) > 0) * np.sin(np.pi * x / .32); [pon(p, gr, a + .35 + .62 * i, .16, .4 * (-1) ** i) for i in range(4)]
    a = T[8]; pon(p, bum(.3, 150, 60), a, .8); cra(a + .45, .5); R.golpe(p, a + 1.18, .8); cra(a + 1.2, .5, 380)
    a = T[9]; [pon(p, campana(R.nota(67 + 3 * i), .6), a + .05 + .62 * i, .28) for i in range(3)]; [pon(p, plop(300 + 25 * i, .08), a + 1.55 + .045 * i, .22, r.uniform(-.7, .7)) for i in range(26)]; coro(a + 1.7, F[9], 7, .14)
    R.pasos(p, T[10], 6, .35, .25); pon(p, desliza(90, 170, 1.9), T[10], .25); coro(GRITAN, E_(11), 24, .32); R.golpe(p, GRITAN, .8)
    a = T[11]; x = tt(.35); pon(p, S_.fil(S_.ruido(.35), [500, 4000], "band") * np.sign(np.sin(2 * np.pi * (30 + 60 * x / .35) * x)) * np.exp(-x * 6), a - .06, .7); pon(p, boing(180, .4), a + .47, .3); [pon(p, plop(240, .16), a + 1.5 + .06 * i, .5, (-1) ** i * .6) for i in range(2)]
    a = T[12]; [pon(p, S_.fil(S_.ruido(.09), 3500, "high") * np.exp(-tt(.09) * 30), a + .09 * i, .22, -.4) for i in range(9)]; pon(p, desliza(300, 900, .25), a + .42, .25); a = CLASE_; [pon(p, campana(2100, .15), a + .07 * i, .12) for i in range(5)]; [pon(p, tic(True), a + .3 + .35 * i, .4) for i in range(3)]; R.golpe(p, a + 1.35, .7); [cra(a + 1.37 + .13 * i, .32, 900 + 130 * (i % 3), .18, (i % 3 - 1) * .6) for i in range(5)]
    a = T[13]; [pon(p, tic(i % 2), a + .05 * i, .4) for i in range(17)]; pon(p, desliza(200, 900, .85), a + .05, .2); R.golpe(p, ANOS, .9); R.tada(p, ANOS, (72, 76, 79, 84, 88), .22); coro(ANOS + .1, F[13] + .1, 5, .25); pon(p, desliza(500, 900, .5), ANOS + .1, .14)
    a = T[14]; [pon(p, campana(R.nota(m), 1.2), a + .10 * i, .16) for i, m in enumerate((72, 76, 79, 83, 86, 91))]; aleteo(a, 18, .12); pon(p, plop(200, .3), CHI, .9); R.golpe(p, CHI, .5); [cra(CHI + .05 + .22 * i, .55, 850, .2) for i in range(3)]
    a = T[15]; pon(p, desliza(75, 60, 1.6), a, .5); [pon(p, bum(.3, 80, 45), a + .1 + .5 * i, .55) for i in range(3)]; pon(p, boing(170, .5), a + 1.45, .35); [pon(p, plop(260 + 40 * i, .16), a + 1.42 + .14 * i, .4, (-1) ** i * .5) for i in range(4)]; pon(p, soplo(.6, 300, 1200, .5), FIN - 1.1, .4)
E_ = lambda i: T[i] - .06
if __name__ == "__main__": correr("cuervo", cuadro, FIN, VEL, VOZ, efectos, calla=[(GIRA - .05, T[1] - .1), (CRA - .1, CRA + .6), (T[7], F[7]), (T[11] - .05, T[11] + .45), (ANOS - .1, ANOS + .2)])
