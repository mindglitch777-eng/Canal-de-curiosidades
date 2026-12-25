"""Video 38: el cerebro que no te deja hacerte cosquillas. Uso y orden de trabajo: LEEME.md."""
from plm import *
VEL = 1.15
VOZ, T, F, FIN = motor.encadena("cosquillas", VEL, .08)
CORTES = json.load(open(f"{B}/cortes_cosquillas.json"))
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
LIB = _med + open(AQ + "/cosquillas.glsl").read()
S = lambda cuerpo: LIB + "float escena(vec3 p){ INI " + cuerpo + " FINN }"
PIBE = " J(gente(p,gp,ge,7,ga,gz,gr)) "
OTRO = " J(gente(p,hp,he,7,ha,hl_,hr_)) "
SESO = " J(seso(p,kp,ke,kg,ki,kd,kx)) "
ROBO = " J(robot(p,rp,rg,ri,rd_)) "
RAY = lambda piso, z=-3.: f"u(d,rayos(p,{z}),50,p); u(d,p.y+.04*vn(p*2.),{piso},p); YA"
PIEZA = " u(d,p.z+3.4-.05*vn(p*.9),16,p); u(d,p.y+.03*vn(p),15,p); u(d,caja(p-vec3(0,.35,-3.3),vec3(30,.40,.18),.08),17,p); YA "

# ---------------------------------------------------------------- decorados
# seis manos haciéndose cosquillas; después se le abre la tapa de la cabeza. a0.x apertura
GANCHO = S(RAY(27, -3.2) + """
 float e=ge.x; if(a0.x<=.001){ J(gente(p,gp,ge,7,ga,gz,gr)) } else { float k=.76; float x=gente(p,gp,ge,7,ga,gz,gr); float y=(p.y-gp.y)/e-k; x=smax(x,y*e,.04); if(x<d){d=x;m=M;l=L; if(y>-.05&&length(p.xz-gp.xz)<.46*e) m=3;}
  vec3 q=p-vec3(0,a0.y,0); q.xy-=gp.xy+vec3(0,k*e,0).xy; q.xy=R(a0.z)*q.xy; q.xy+=gp.xy+vec3(0,k*e,0).xy; float z=length(q-gp-vec3(0,1.15,0)*e)-1.3*e; if(z<.3){ x=gente(q,gp,ge,7,ga,gz,gr); x=smax(x,(k*e-(q.y-gp.y)),.04); J(x*.9) } else d=min(d,z); }
 for(int i=0;i<4;i++){ float s=mod(float(i),2.)*2.-1.,f=floor(float(i)*.5); vec3 q=(p-gp)/e; if(length(q-vec3(s*.9,-1.7-f*.5,.2))>2.6) continue; vec3 a=vec3(s*.74,-1.75-.42*f,-.1),h=vec3(s*(f<.5?.42:.50)+.07*sin(t*17.+f*3.+s),(f<.5?-1.75:-2.65)+.08*sin(t*19.+f*2.+s),.62),z=vec3(s*(1.72-.12*f),-1.75-.75*f+.10*sin(t*13.+s+f),.35); float x=9.; u(x,smin(cap2(q,a,z,.22,.20),cap2(q,z,mix(z,h,.8),.20,.17),.08),33,q); float ma=esf(q-h,.20); for(int j=0;j<3;j++){ float w=float(j)-1.; ma=smin(ma,cap(q-h,vec3(0),vec3(-s*.26,w*.16+.07*sin(t*24.+w*2.+s+f),.12),.07),.06);} u(x,ma,12,q); J(x*e*.9) }
 if(a0.x>.001) {""" + SESO + "}")
CHILLA = S(RAY("a0.y>.5?19:69") + PIBE + " if(a0.x>.02) J(chancho(p,gp,ge.x,ge.y,a0.x)) " + """ { float x=9.; vec3 k=a1.xyz; u(x,cap2(p,gp+vec3(.10,-2.55,.3)*ge.x,k+vec3(0,-.3,-.5),.24,.36),1,p); J(x) } J(pie(p,a1.xyz,.80,.07*sin(t*23.)*a1.w))
 if(a0.y>.5) for(int i=0;i<4;i++){ float f=float(i); float r=fract(t*1.5+f*.27); float s=mod(f,2.)*2.-1.; vec3 q=p-gp-vec3(s*(.75+1.0*r),.35+.9*r-1.6*r*r,.8); float x=9.; u(x,esf(q,.13*(1.-r*.5)),117,q); J(x) } """)
PLUMA = S(RAY(2) + PIBE + " J(pluma(p,a1.xyz,a1.w,a2.x,a2.y)) J(pluma(p,a2.zwz*vec3(1,1,0)+vec3(0,0,1.1),a0.x,a0.y,a0.z)) ")
AMARGO = S(PIEZA + """ { float x=9.; u(x,caja(p-vec3(0,1.02,-.3),vec3(1.45,.30,.75),.24),1,p); u(x,caja(p-vec3(0,1.9,-1.05),vec3(1.5,1.25,.28),.26),1,p); u(x,caja(vec3(abs(p.x)-1.62,p.y-1.2,p.z+.3),vec3(.27,.75,.8),.22),35,p); u(x,caja(vec3(abs(p.x)-1.4,p.y-.3,p.z-.2),vec3(.12,.35,.12),.05),9,p); J(x) } """ + SESO + " J(mate_(p,a1.xyz,a1.w)) J(pluma(p,vec3(a2.x,a2.y,1.0),1.05,a2.z,a2.w)) ")
CIEGO = S(RAY(27) + PIBE + """ for(int i=0;i<9;i++){ float f=float(i)/8.; if(f<a0.x) continue; vec3 c=mix(a1.xyz,a2.xyz,f)+vec3(0,.55*sin(f*3.14159),.3); float x=9.; u(x,esf(p-c,.075),22,p); J(x) } { vec3 q=p-a2.xyz-vec3(0,0,.12); float x=9.; q.xy=R(.785)*q.xy; u(x,caja(q,vec3(.34,.085,.06)*a0.y,.05*a0.y),32,q); q.xy=q.yx; u(x,caja(q,vec3(.34,.085,.06)*a0.y,.05*a0.y),32,q); if(a0.y>.05) J(x) } """)
PANTALLA = S("""u(d,p.z+3.-.05*vn(p),71,p); u(d,p.y+.03*vn(p),27,p); { vec3 q=p-vec3(0,4.15,-1.); u(d,caja(q,vec3(2.22,1.52,.20),.16),10,q); if(q.z>.0) u(d,caja(q-vec3(0,0,.14),vec3(2.0,1.25,.10),.03),110,q); u(d,caja(p-vec3(0,1.6,-1.3),vec3(.3,1.5,.2),.1),10,p); } YA """ + SESO + """ { float x=9.; vec3 q=p-vec3(0,.55,1.35); u(x,caja(q,vec3(2.3,.42,.45),.14),36,q); for(int i=0;i<5;i++){ float f=float(i)-2.; u(x,esf(q-vec3(f*.62,.44+.05*step(.5,fract(t*2.3+f*.37)),.05),.15),i==0?32:i==1?22:i==2?33:i==3?2:7,q);} J(x) } """)
SORPRESA = S("u(d,p.z+6.,115,p); u(d,p.y+.04*vn(p*2.),109,p); YA" + PIBE + OTRO + " J(ninja(p,hp,he.x,he.y,a0.x)) J(arbusto(p,vec3(1.75,.75,.9))) J(arbusto(p,vec3(-2.6,.5,-2.))) ")
NUCA = S("u(d,rayos(p,-3.),50,p); YA" + """ { vec3 q=p-gp; q.xz=-q.xz; q+=gp; float x=gente(q,gp,ge,7,ga,gz,gr); vec3 h=p-a1.xyz; float ag=caja(h,vec3(.60,.66,.62),.12); if(-ag>x){ x=-ag; M=116; L=h; } J(x) } { float x=9.; vec3 h=p-a1.xyz-vec3(0,0,.30); u(x,max(caja(h,vec3(.74,.80,.12),.10),-caja(h,vec3(.58,.64,.5),.08)),15,h.yxz); vec3 q=p-a1.xyz-vec3(-.66,0,.42); q.xz=R(-a0.x*2.1)*q.xz; u(x,caja(q-vec3(.62,0,0),vec3(.60,.66,.07),.05),9,q.yxz); u(x,esf(q-vec3(1.06,0,.12),.09),30,q); J(x) } """ + SESO)
FICHA = S("u(d,p.z+1.6-.04*vn(p*1.5),111,p-vec3(0,.05,0)); u(d,p.y+.03*vn(p),9,p); YA" + SESO + """ { float x=9.; vec3 q=p-kp-vec3(0,-1.02,1.25); q.xy=R(a0.x)*q.xy; u(x,caja(q,vec3(1.72,.40,.08),.06),71,q); u(x,caja(q-vec3(0,0,-.02),vec3(1.80,.48,.07),.06),4,q); J(x) } """)
GRITA = S(RAY(3) + SESO + " J(megafono(p,a1.xyz,a1.w,a2.xy)) J(ondas(p,a1.xyz+vec3(-.75,.12,.65),vec3(-1.,.10,.55),t*2.6)) ")
CAMINO = S(RAY(27) + """ { float x=9.; u(x,cap2(p,vec3(-4.,1.15,0),vec3(1.5,1.2,0),.62,.50),12,p); vec3 q=p-vec3(1.75,1.25,.05); float h=eli(q,vec3(.62,.50,.42)); for(int i=0;i<4;i++){ float f=float(i); h=smin(h,cap(q,vec3(.2,.30-.2*f,.05),vec3(1.05,.42-.27*f+.05*sin(t*9.+f),.12),.15),.1);} u(x,h,12,q); J(x) } """ + SESO + " J(mazo(p,a1.xyz,a1.w,a2.x)) J(cosq(p,a0.xyz,.72,t*22.,a0.w,112.)) if(a2.y>.02){ J(cosq(p,vec3(a0.x,1.9+a2.y,.3),.46,t*8.,2.,4.)) float x=9.; vec3 q=p-vec3(a0.x,2.42+a2.y,.3); u(x,tor(q,.24,.05),30,q); J(x) } if(a2.z>0.) for(int i=0;i<8;i++){ float f=float(i); float an=f*.42+.2; vec3 q=p-vec3(a0.x,1.8,.5)-vec3(cos(an)*2.6,sin(an)*3.2-4.*a2.z,.8*sin(f*2.))*a2.z; float x=9.; u(x,esf(q,.12*(1.-a2.z)),i%2==0?112:22,q); J(x) } ")
GIGANTE = S(RAY(116, -4.) + SESO + PIBE)
LLEGA = S(RAY(1) + ROBO + """ if(a0.x>0.) for(int i=0;i<10;i++){ float an=float(i)*.628; float r=a0.x*3.2; vec3 q=p-vec3(cos(an)*(.8+r),.2+.3*a0.x,sin(an)*(.6+r*.5)+.4); float x=9.; u(x,esf(q,.42*(1.-a0.x)),4,q); if(a0.x<1.) J(x) } """)
COPIA = S(PIEZA + PIBE + ROBO + """ { float x=9.; vec3 b=vec3(-1.88,0,.75),q=p-b; u(x,caja(q-vec3(0,.32,0),vec3(.32,.40,.28),.1),2,q); u(x,cap(q,vec3(0,.6,0),a1.xyz-b,.07),10,q); u(x,esf(p-a1.xyz,.19),3,p); q=p-a0.xyz; u(x,eli(q-vec3(.05,.04,.05),vec3(.30,.13,.26)),12,q); for(int i=0;i<4;i++){ float f=float(i)-1.5; u(x,cap(q,vec3(.22,.05,.05+f*.12),vec3(.50,.10+.05*sin(t*20.+f),.05+f*.15),.075),12,q);} J(x) } J(pluma(p,a2.xyz,.42,a2.w,.2)) """)
RELOJ = S(RAY(2) + """ { float x=9.; vec3 q=p-vec3(.0,3.35,-.3); q.xy=R(a0.y)*q.xy; u(x,cilz(q,1.75,.22,.12),30,q); u(x,cilz(q-vec3(0,0,.16),1.52,.12,.04),4,q); u(x,cap(q,vec3(0,1.7,0),vec3(0,2.1,0),.20),30,q); u(x,caja(q-vec3(0,2.2,0),vec3(.36,.14,.2),.08),3,q); for(int i=0;i<12;i++){ float an=float(i)*.5236; u(x,esf(q-vec3(sin(an)*1.3,cos(an)*1.3,.28),i%3==0?.10:.06),5,q);} float an=atan(q.x,q.y); if(an>-.02&&an<a0.x+.02&&length(q.xy)<1.36) u(x,abs(q.z-.29)-.03,32,q); u(x,cap(q,vec3(0,0,.36),vec3(sin(a0.x)*1.2,cos(a0.x)*1.2,.36),.065),5,q); u(x,esf(q-vec3(0,0,.36),.14),3,q); J(x*.9) } """ + SESO)
PAGANDO = S("u(d,p.z+7.,115,p); u(d,p.y+.04*vn(p*2.)+.05,63+31,p); u(d,p.y+.04*vn(p*2.),abs(p.z)<2.6?95-0:14,p); YA".replace("63+31", "14").replace("95-0", "21") + SESO + """ J(megafono(p,a1.xyz,a1.w,a2.xy)) { vec3 q=p-vec3(a0.x,.52+.35*abs(sin(t*6.)),1.4); float x=length(q)-.6; if(x<.2){ q.xy=R(a0.x*2.)*q.xy; vec3 k=q; x=9.; for(int i=0;i<4;i++){ k.xy=R(.8)*k.xy; k.yz=R(1.1)*k.yz; u(x,torz(k,.40,.035),21,q);} } J(x) } """)
FIESTA = S(RAY(19) + PIBE + """ for(int i=0;i<4;i++){ float f=float(i); float r=fract(t*1.7+f*.27); float s=mod(f,2.)*2.-1.; vec3 q=p-gp-vec3(s*(.6+1.3*r),.35+1.2*r-1.9*r*r,.85); float x=9.; u(x,esf(q,.15*(1.-r*.5)),117,q); J(x) }
 for(int i=0;i<12;i++){ float f=float(i); float s=mod(f,2.)*2.-1.; vec3 c; if(i<6){ c=gp+vec3(s*(.55+.25*fract(f*.4)),-1.35-.42*floor(f*.5)+.0,.55)*ge.x; c+=vec3(.10*sin(t*11.+f*2.),.12*abs(sin(t*13.+f)),.1);} else { float w=t*2.1+f*1.7; c=vec3(s*(1.35+.55*fract(f*.31)),.42+1.5*abs(sin(w))*(.4+.8*fract(f*.77)),.9+.5*sin(f*3.)); } c=mix(vec3(c.x*2.5,-1.2,2.),c,a0.x); int k=i%3; J(cosq(p,c,i<6?.34:.46,t*20.+f,0.,k==0?112.:k==1?113.:114.)) } """)
SABIOS = S(PIEZA + """ J(gente(p,gp,ge,1,ga,gz,gr)) J(gente(p,hp,he,4,ha,hl_,hr_)) { float x=9.; vec3 q=p-vec3(0,.0,1.1); u(x,cil(q-vec3(0,.55,0),.55,.55,.1),30,q); u(x,cil(q-vec3(0,1.12,0),.68,.08,.04),4,q); J(x) } J(cosq(p,vec3(0,1.72+.10*abs(sin(t*9.)),1.1),.72,t*16.,0.,112.)) """)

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
def dibuja(gl, t, cam, mir, foc=2.5, **k): return _dib(gl, t, cam, mir, foc, **{**dict(a0=(0,) * 4, a1=(0,) * 4, a2=(0,) * 4, a3=(0, 2.6, t * .12, 0), verde=0., cana=0., cie=0., bz=(0,) * 4), **MORA, **k})

# el mapa que mira el cerebro: silueta, camino punteado y blanco
def mapa(d):
    su = skia.Surface(1024, 640); c = su.getCanvas(); c.clear(0xFF062A33); P_ = skia.Paint; L = lambda col, w: P_(Color=col, AntiAlias=True, Style=P_.kStroke_Style, StrokeWidth=w, StrokeCap=P_.kRound_Cap)
    for i in range(0, 1024, 64): c.drawLine(i, 0, i, 640, L(0xFF0E5560, 3))
    for i in range(0, 640, 64): c.drawLine(0, i, 1024, i, L(0xFF0E5560, 3))
    s = L(0xFF42D6D0, 16); c.drawCircle(400, 480, 95, s); c.drawRoundRect(skia.Rect(300, 90, 500, 365), 60, 60, s); c.drawLine(300, 320, 200, 180, s); c.drawLine(500, 330, 610, 440, s); k = ss(.0, 1.1, d); P0, P1, P2_ = (890, 140), (780, 560), (520, 300)
    q = lambda u: tuple((1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * e for a, b, e in zip(P0, P1, P2_))
    for i in range(15):
        u = i / 14; x, y = q(u); c.drawCircle(x, y, 13, P_(Color=0xFFF4A940, AntiAlias=True))
    r = 34 + 10 * sin(d * 18); c.drawLine(520 - r, 300 - r, 520 + r, 300 + r, L(0xFFFF3040, 24)); c.drawLine(520 - r, 300 + r, 520 + r, 300 - r, L(0xFFFF3040, 24)); x, y = q(k); c.drawCircle(x, y, 38, P_(Color=0xFFF3F0E8, AntiAlias=True)); c.drawCircle(x, y, 38 + 90 * ((d * 2.2) % 1), L(0xFFF3F0E8, 7))
    return su.toarray(colorType=skia.kRGBA_8888_ColorType)

# momentos que mandan
NOPO, TAPA = en(0, 1.24), en(0, 2.35); SABO = en(0, 3.30); NADA1, NADA2 = en(1, 7.475), en(1, 8.351); PERO = en(2, 10.747); YASABE = en(3, 16.15)
TRAI, AQUIEN, NABO = en(4, 20.024), en(4, 20.935), en(4, 22.09); CEREB = en(5, 26.077); MATA = en(6, 30.43); PAF = MATA + .52; SI, ROB, VOS, EL, TARDO = T[8], en(8, 36.207), en(8, 37.517), en(8, 38.478), en(8, 39.895); PAGA, VUELVEN = en(9, 42.672), en(9, 44.62); NADIE, CREES, DALE = en(10, 48.284), en(10, 50.21), en(10, 50.863)
def gancho(t, d):                                      # d: segundos desde el arranque; negativo en el cierre del bucle
    n, b, s = d - NOPO, d - TAPA, d - SABO; z = ss(-.05, .12, n) * (1 - ss(-.12, .12, b)); a = pop(b, 13); sube = ss(-.08, .14, b); sx, sy = sac(t, b, 6, .10); s2 = sac(t, s, 5, .10); w = .05 * sin(t * 15) * (1 - z)
    g = pibe(0, 3.30, 0, .86, w, boca=-.02 if d < TAPA else mez(.0, .55, sube), enojo=.3 if d < TAPA else -.9, mx=0 if d < TAPA else .1 * sin(t * 30), my=0 if d < TAPA else 1., mi=(-.50 + .08 * sin(t * 18), -1.22 + .07 * sin(t * 21), .72), md=(.50 + .08 * sin(t * 18 + 1), -1.22 + .07 * sin(t * 21 + 2), .72))
    k = seso(.05 * sin(t * 22), 3.30 + .86 * .76 - .6 + 1.22 * a, 0, .80, .06 * sin(t * 18), tipo=0., boca=.6 + .4 * abs(sin(t * 17)), enojo=1., my=-.4 * ss(.2, .4, b), mi=(-1.35, .55 + .25 * sin(t * 19), .4), md=(1.35, .55 - .25 * sin(t * 19), .4)) if b > -.08 else {}
    cam = lerp(lerp((0, 2.5, 8.9 - .10 * d), (0, 3.2, 5.0), z), (0, 3.1, 11.2 - .35 * max(0, b)), sube); mir = lerp(lerp((0, 2.85, 0), (0, 3.25, 0), z), (0, 3.85, 0), sube); q = [("COSQUILLAS", 0, 5.10, .3, .55 * (d < NOPO - .04) * (d > -.7 or 0) * (1 + .03 * sin(t * 16)), 32), ("0 RISAS", 0, mez(5.1, 4.80, z), .3, .27 * pop(n) * (b < -.05), 4), ("¡SABOTAJE!", 0, 6.62, .3, .56 * pop(s), 22)]
    if d < 0: q = [("¡PROBÁ!", 0, 5.10, .3, .62 * pop(d + 1.0) * (d < -.10), 32)] if d > -1.1 else [("¿NO?", 0, 5.10, .3, .7 * pop(d + 1.75), 4)]
    return dibuja(GANCHO, t, (cam[0] + sx + s2[0], cam[1] + sy + s2[1], cam[2]), mir, 2.5, foco=cam[2] - .8, ab=.7, a0=(max(0, sube), 1.22 * a + .12 * (b > 0), .22 * a + .05 * sin(t * 20) * (b > 0), 0), tex=q, **(ROJO if b > -.02 else ORO), **g, **k)

def cuadro(t):
    E = lambda i: T[i] - .05
    if t < E(1): return gancho(t, t)
    if t < E(2):
        d, u = t - T[1], t - NADA1; pi_ = (.88, 1.55, 1.9)
        if u < -.05:
            c = d - .55; ch = ss(.0, .15, c); tq = max(0., sin(t * 20)) * ch; g = pibe(-.62 + .06 * sin(t * 47) * ch, 3.75 + .05 * sin(t * 53) * ch, -.6, .78, .10 * sin(t * 31) * ch, boca=mez(.1, 1., ch), enojo=mez(-.5, -1., ch), mx=.4, my=-.6, mi=(-1.5, .7 + .35 * sin(t * 27), .3) if c > 0 else MI, md=(1.5, .7 - .35 * sin(t * 27), .3) if c > 0 else MD); sx, sy = sac(t, c, 3, .08)
            return dibuja(CHILLA, t, CAM(sx, 10.4 - .3 * d, 2.5 + sy), (0, 2.75, 0), 2.45, foco=8.4, ab=.7, a0=(pop(c - .55, 14) if c > .55 else 0, 1., 0, 0), a1=(*pi_, ch), **ROSADO, **g, ma=mano(mez(4.6, 2.72, ss(.1, .5, d)) - .10 * tq, 1.65 + .12 * sin(t * 20), 2.45, ry(-pi / 2) @ rx(.05), .60, .02), tex=[("¡IIIIIII!", 0, 5.75, .3, .66 * pop(c - .1) * (1 + .05 * sin(t * 40)), 22)])
        g = pibe(-.62, 3.75, -.6, .78, 0, boca=-.02, enojo=.15, mx=.1, my=-.1); g["gr"] = loc(g, (.85 + .10 * sin(t * 14), 1.75 + .16 * sin(t * 17), 2.45))
        return dibuja(CHILLA, t, CAM(0, 10.2 - .5 * u, 2.5), (0, 2.75, 0), 2.45, foco=8.4, ab=.7, a0=(0, 0, 0, 0), a1=(*pi_, 0.), bz=(4., 0, 0, 0), **GRIS, **g, tex=[("NADA.", 0, 5.75, .3, .78 * pop(t - NADA2), 4)])
    if t < PERO - .05:
        d = t - T[2]; g = pibe(-.15, 3.2, 0, .80, .02 * sin(t * 6), boca=-.02, enojo=.2, mx=.6 * sin(t * 9), my=.2, md=(1.10, -.75 + .12 * sin(t * 16), 1.0)); e = pop(d - .02, 12)
        return dibuja(PLUMA, t, CAM(.2, 10.4 - .5 * d, 2.4), (0, 2.65, 0), 2.5, foco=9.4, ab=.7, a1=(.85, 2.45 + .1 * sin(t * 16), .95, .95 * e), a2=(-.85 - .35 * sin(t * 16), -.6, 0, 0), a0=(0, 0, 0, 0), **VERDE, **g, tex=[("¡PLUMA!", 0, 5.55, .3, .70 * pop(d - .25), 22)])
    if t < E(3):
        d = t - PERO; so = ss(.15, .4, d) * (1 - ss(.9, 1.1, d)); m = lerp((.95, 1.75, 1.05), (.27, 1.40, 1.15), so); e = .98; k = (0, 2.35, .15); x = -1.15 + .45 * sin(t * 12)
        return dibuja(AMARGO, t, CAM(-.2 + .1 * d, 10.0 - .6 * d, 2.5), (0, 2.6, 0), 2.45, foco=9., ab=.7, pared=VIOL, a1=(*m, .56), a2=(-2.05 + .25 * sin(t * 13), 1.9, -.55 - .22 * sin(t * 13), .5), **seso(*k, e, .02 * sin(t * 4), tipo=0., boca=-.05, enojo=.1, mx=.5, my=.1, md=tuple((a - b) / e for a, b in zip(m, k)), mi=(-1.15, -.55, .5), parp=.52), tex=[("NI AHÍ", 0, 5.15, -.2, .66 * pop(d - .35), 4)])
    if t < YASABE - .05:
        d = t - T[3]; k = ss(.5, 2.4, d); g = pibe(-.25, 3.25, 0, .82, .03 * sin(t * 5), boca=-.45, enojo=-.4); A_, Z_ = (1.75, 3.9, .9), (.22, 1.75, .72); h = lerp(A_, Z_, k); h = (h[0], h[1] + .55 * sin(k * pi), h[2] + .35); g["gr"] = loc(g, h); u = t - en(3, 14.83)
        return dibuja(CIEGO, t, CAM(.4 - .2 * d, 10.2 - .3 * d, 2.4), (0, 2.65, 0), 2.45, foco=9.2, ab=.7, cie=1., bz=(1., 0, 0, 0), a0=(k, max(0, pop(u)), 0, 0), a1=(*A_, 0), a2=(*Z_, 0), **CELE, **g, tex=[("SIN MIRAR", 0, 5.55, .3, .56 * pop(d - .1) * (u < 0), 4), ("¡DA IGUAL!", 0, 5.55, .3, .52 * pop(u), 32)])
    if t < E(4):
        d = t - YASABE; return dibuja(PANTALLA, t, (.5 - .3 * d, 2.7, 10.3 - .7 * d), (0, 2.95, 0), 2.45, foco=9.6, ab=.5, piz=mapa(d), luz=NOCHE, **seso(-.05, 1.95, .6, .82, .06 * sin(t * 13), -.12, tipo=0., boca=.5 + .5 * abs(sin(t * 15)), enojo=1., mx=.2, my=.3, md=(1.05, 1.0 + .1 * sin(t * 18), .0), mi=(-1.2, -.35 + .2 * sin(t * 15), .6)), tex=[("¡LA AXILA!", 0, 6.05, -.6, .52 * pop(d - .45), 22)])
    if t < E(5):
        d, s, q, n = t - T[4], t - TRAI, t - AQUIEN, t - NABO; sal = ss(-.12, .30, s); saca = 1 - ss(.0, .25, q)
        if q < 0: g = pibe(-.95, 2.75, 0, .66, .04 * sin(t * 6), boca=mez(-.4, .9, ss(.25, .3, s)), enojo=mez(0, -1, ss(.25, .3, s)), mx=mez(-.4 * sin(t * 3), .9, ss(.25, .3, s)), my=.1); o = otro(mez(1.75, .55, sal), mez(1.75 + .25 * ss(.2, .6, d) + .08 * sin(t * 10), 3.0, sal) + 1.0 * sin(pi * min(1, max(0, sal))), mez(-.1, .2, sal), .66, .25 * sal, boca=.2, enojo=1., mx=-.9, mi=(-1.5, .1 + .3 * sin(t * 25), .8) if s > -.1 else MI, md=(.8, .5 + .3 * sin(t * 25), .8) if s > -.1 else MD)
        else:
            tn = n > -.03; v = .06 * abs(sin(t * 12)) * tn; g = pibe(-.95, 2.75 + v, 0, .66, -.04 + .05 * sin(t * 12) * tn, boca=.7 if tn else .12, enojo=-.7, mx=.0 if tn else .95, my=.0, mi=MI, md=(.95, -1.0, .9) if not tn else (1.0, .5 + .2 * sin(t * 20), .5)); o = otro(.85, 2.75 + v, .1, .66, .04 - .05 * sin(t * 12) * tn, boca=.7 if tn else .12, enojo=-.7, mx=.0 if tn else -.95, mi=(-.95, -1.0, .9) if not tn else (-1.0, .5 + .2 * sin(t * 20), .5), md=MD)
        sx, sy = sac(t, s - .2, 6, .10); s3 = sac(t, n, 6, .09)
        return dibuja(SORPRESA, t, CAM(sx + s3[0], mez(10.4, 9.4, ss(-.05, .15, n)), 2.3 + sy + s3[1]), (0, 2.5, 0), 2.45, foco=9.2, ab=.7, a0=(1. if q < 0 else saca, 0, 0, 0), **g, **o, tex=[("SHHH...", .9, 5.1, .3, .46 * pop(d - .2) * (s < -.1), 4), ("¡AJÁ!", 0, 5.35, .3, .80 * pop(s - .05) * (q < 0), 22), ("¿EH?" if n < 0 else "¡SOS VOS!", 0, 5.35, .3, .62 * pop(q if n < 0 else n), 4 if n < 0 else 32)][1 if s >= -.1 and q < 0 else 2 if q >= 0 else 0:][:1])
    if t < CEREB - .05:
        d = t - T[5]; a = pop(d - .30, 12) if d > .3 else 0; b = ss(.45, .75, d); z = ss(.2, 1.0, d); y0 = 2.95
        return dibuja(NUCA, t, (.5 - .2 * d, 2.8, mez(10.6, 8.0, z)), (0, mez(3.1, 2.75, z), 0), 2.45, foco=mez(9, 5.8, z), ab=.8, a0=(a, 0, 0, 0), a1=(0, y0 - .15, 1.20, 0), **VERDE, **pibe(0, 3.45, 0, 1.45, .02 * sin(t * 6), boca=.2), **seso(.05 * sin(t * 9), y0 - .28 + .04 * abs(sin(t * 11)), mez(.75, 1.85, b), .46, .07 * sin(t * 9), .25 * sin(t * 4), 1., boca=-.6, enojo=.9, mx=.9 * sin(t * 5), my=.0, mi=(-1.0, .2, .8), md=(1.2, .75 + .15 * sin(t * 14), .5)), tex=[("BUCHÓN", 0, 4.90, 1.9, .42 * pop(d - .55), 32)])
    if t < E(6):
        d = t - CEREB; sx, sy = sac(t, d, 6, .10); return dibuja(FICHA, t, (sx, 2.4 + sy, 9.6 - .7 * d), (0, 2.6, 0), 2.45, foco=8.6, ab=.7, luz=dict(DIA, kc=tuple(c * (1 + 2.2 * exp(d - .02, 9) + 1.6 * exp(d - .5, 9)) for c in DIA["kc"])), a0=(.03 * sin(t * 7), 0, 0, 0), **seso(0, 2.75, 0, 1.12, .03 * sin(t * 7), .0, 1., boca=-.5, enojo=.8, mx=-.7 if d < .5 else .7, my=.3, mi=(-1.56, -.95, 1.0), md=(1.56, -.95, 1.0)), tex=[("CEREBELO", 0, 1.75, 1.42, .48, 22)])
    if t < MATA - .05:
        d = t - T[6]; k = .5 + .5 * sin(t * 26); u = t - T[6] - .55; sx, sy = sac(t, u, 3, .06); mg = (.05, 2.35, 1.35); kk = (.75, 2.05 + .10 * abs(sin(t * 14)), 0); e = 1.05
        return dibuja(GRITA, t, CAM(sx - .2, 10.4 - .25 * d, 2.4 + sy), (0, 2.75, 0), 2.45, foco=9.2, ab=.7, a1=(*mg, .62), a2=(-.85, -.05, 0, 0), **FUEGO, **seso(*kk, e, .07 * sin(t * 26), -.42, 1., boca=.75 + .25 * k, enojo=1., mx=-.8, my=.0, mi=(-.95, .05, 1.0), md=(1.2, .9 + .2 * sin(t * 22), .3)), ma=mano(mez(-5.2, -2.0, ss(.0, .5, d)), 1.05 + .10 * sin(t * 7), .9, ry(pi / 2) @ rx(-.28 + .16 * sin(t * 10)), .62, .1), tex=[("¡AHÍ VIENE!", 0, 5.45, .3, .47 * pop(u) * (1 + .04 * sin(t * 30)), 4)])
    if t < E(7):
        d, h = t - MATA, t - PAF; x = mez(-2.6, -.15, ss(-.1, .52, d) if h < 0 else 1); sx, sy = sac(t, h, 5, .16); an = mez(1.15, 2.86, ss(-.16, 0, h)) - .35 * ss(.35, .7, h); y = 2.02 + .20 * abs(sin(t * 18)) * (h < 0)
        return dibuja(CAMINO, t, CAM(sx, 10.0 - .2 * d, 2.5 + sy), (0, 2.65, 0), 2.45, foco=9.2, ab=.7, a0=(x, y if h < 0 else 1.92, .1, 0. if h < 0 else 1.), a1=(1.60, 2.55, .45, .95), a2=(an, max(0, h - .12) * 2.6, min(1, max(0, h)) * (0 < h < 1), 0), **ORO, **seso(1.35, 3.35, -.75, .88, .05 * sin(t * 12), -.40, 1., boca=.9 if h > 0 else -.4, enojo=1., mx=-.7, my=-.6, mi=(-.55, -.75, 1.1), md=(.35, -.85, 1.25)), tex=[("¡PAF!", -.15, 5.35, .4, .74 * pop(h), 32)])
    if t < E(8):
        d = t - T[7]; return dibuja(GIGANTE, t, (-.3 + .15 * d, 1.7, 10.2 - .3 * d), (0, 2.85, 0), 2.45, foco=8.6, ab=.8, luz=dict(TARDE, kl=norm((-.4, .8, .75))), **ROJO, **seso(.25, 3.65, -1.7, 1.95, .05 * sin(t * 15), .0, 1., boca=.55 + .45 * abs(sin(t * 15)), enojo=1., mx=-.2, my=-.8, mi=(-1.15, -.45 + .1 * sin(t * 15), .8), md=(1.15, -.45 - .1 * sin(t * 15), .8)), **pibe(-.35, 1.75, 1.9, .40, .06 * sin(t * 20), boca=.9, enojo=1., mx=.2, my=1., mi=(-1.3, .5 + .4 * sin(t * 21), .4), md=(1.3, .5 - .4 * sin(t * 21), .4)), tex=[("TRAIDOR", 0, 6.05, .1, .66 * pop(d - 1.55), 4)])
    if t < VOS - .05:
        d, r = t - SI, t - ROB; q = ss(-.02, .20, d); sx, sy = sac(t, d - .18, 5, .18); arr = .5 + .35 * sin(t * 12)
        return dibuja(LLEGA, t, CAM(sx, 10.8 - .5 * d, 2.3 + sy), (0, 2.95, 0), 2.45, foco=9.4, ab=.7, a0=(min(1, max(0, d - .16) * 1.6), 0, 0, 0), **CELE, **robo(0, mez(8.5, 3.05, q) + .10 * exp(d - .2, 4) * abs(sin(d * 20)), 0, .86, .06 * sin(t * 12) * (d > .4), 1., mi=(-1.75, .3 + arr, .4), md=(1.75, .3 + .85 - arr, .4)), tex=[("¡SÍ!", 0, 5.65, .4, .85 * pop(d - .05) * (r < 0), 22), ("¡ROBOT!", 0, 5.65, .4, .70 * pop(r), 22)][int(r >= 0):][:1])
    if t < E(9):
        d, el, ta = t - VOS, t - EL, t - TARDO; mv = lambda x: sin(max(0., x - VOS) * 7.5); a, b = mv(t), mv(t - .36) * ss(-.15, .1, el); pal = (-1.88 + .20 * a, 1.45 + .05 * abs(a), 1.05); mano_ = (.10, 1.85, 1.0)
        g = pibe(-.92, 2.85, 0, .70, .05 * sin(t * 20) * ss(0, .3, ta), boca=mez(.15, .9, ss(-.05, .1, ta)), enojo=mez(-.4, -1., ss(-.05, .1, ta)), mx=.8, my=-.6); g["gz"] = loc(g, pal); g["gr"] = loc(g, mano_); pl = (.98 + .12 * b, 2.62 + .05 * b, 1.0); R_ = robo(1.28, 3.0, -.1, .70, .03 * b, .6); R_["ri"] = tuple((x - y) / .70 for x, y in zip(pl, R_["rp"]))
        return dibuja(COPIA, t, CAM(.2 - .1 * d, 10.4 - .25 * d, 2.35), (0, 2.55, 0), 2.45, foco=9.2, ab=.7, pared=AZUL, a1=(*pal, 0), a2=(*pl, 2.18 + .14 * b), a0=(*mano_, 0), **g, **R_, tex=[("VOS", -1.0, 4.75, .3, .50 * pop(d) * (ta < 0), 22), ("ÉL", 1.28, 4.75, .3, .55 * pop(el) * (ta < 0), 2), ("¡TARDE!", 0, 5.35, .5, .62 * pop(ta), 32)][2 * (ta >= 0):])
    if t < PAGA - .05:
        d = t - T[9]; return dibuja(RELOJ, t, CAM(-.3 + .2 * d, 10.4 - .5 * d, 2.4), (0, 2.8, 0), 2.45, foco=9.2, ab=.7, a0=(1.257 * ss(.1, .95, d), .03 * sin(t * 30), 0, 0), **MORA, **seso(1.1, 1.25, 1.35, .60, .05 * sin(t * 9), -.35, 1., boca=.25, enojo=-.6, mx=-.8, my=.9, mi=(-1.2, .5, .5)), tex=[("0,2 SEG", 0, 5.98, .5, .56 * pop(d), 4)])
    if t < VUELVEN - .05:
        d = t - PAGA; b = pop(d - .95, 12) if d > .95 else 0; mg = (-.95, 1.35, 1.35) if d > .5 else (-.6, 2.4, 1.3); k = (.1, 2.05, 0); e = 1.12
        return dibuja(PAGANDO, t, CAM(.3 - .2 * d, 10.8 - 1.1 * d, 2.3), (0, 2.6, 0), 2.45, foco=9.4 - .9 * d, ab=.7, a0=(mez(3.6, -3.2, d / 1.75), 0, 0, 0), a1=(*mg, .55), a2=(-.6, -.6 if d > .5 else 0, 0, 0), **seso(*k, e, .03 * sin(t * 4), -.15 * sin(d * 3), 1., boca=.10, enojo=-1., mx=.9 * sin(t * 7), my=.2, mi=tuple((x - y) / e + z for x, y, z in zip(mg, k, (0, -.35, -.15))), md=(1.2, -.55, .5), parp=.18, burro=max(.03, b)), tex=[("¿Y? ¿Y?", 0, 5.35, .3, .60 * pop(d - .15) * (d < .95), 4), ("¡TARADO!", 0, 5.55, .3, .60 * pop(d - .95), 22)][int(d >= .95):][:1])
    if t < E(10):
        d = t - VUELVEN; sx, sy = sac(t, d, 3, .08); return dibuja(FIESTA, t, CAM(sx, 10.4 - .6 * d, 2.3 + sy), (0, 2.65, 0), 2.45, foco=9.2, ab=.7, cie=float(d > .3 and sin(d * 6) > -.3), a0=(ss(-.05, .30, d), 0, 0, 0), **ROSADO, **pibe(.05 * sin(t * 41), 3.05 + .08 * abs(sin(t * 16)), 0, .76, .17 * sin(t * 17), boca=.85 + .15 * sin(t * 30), enojo=-1., mx=.4 * sin(t * 13), my=.5, mi=(-1.55, .3 + .45 * sin(t * 23), .4), md=(1.55, .3 - .45 * sin(t * 23), .4)), tex=[("¡JA JA JA!", 0, 5.55, .3, .54 * pop(d - .05) * (1 + .05 * sin(t * 28)), 22)])
    if t < CREES - .05:
        d, n = t - T[10], t - NADIE; h = pop(n) if n > 0 else 0; g = pibe(-1.15, 2.85, -.1, .66, .05 * sin(t * 7), boca=.5 if n < 0 else -.35, enojo=.6 if n < 0 else -1., mx=.7 if n < 0 else 0, my=-.7 if n < 0 else 0, mi=lerp(MI, (-1.35, -.95, .7), h), md=lerp((.75, -1.5, 1.), (1.25, -.95, .7), h)); o = otro(1.15, 2.85, -.1, .66, -.05 * sin(t * 7), boca=.2 if n < 0 else -.35, enojo=.6 if n < 0 else -1., mx=-.7 if n < 0 else 0, my=-.7 if n < 0 else 0, mi=lerp((-.75, -1.5, 1.), (-1.25, -.95, .7), h), md=lerp(MD, (1.35, -.95, .7), h)); sx, sy = sac(t, n, 6, .09)
        return dibuja(SABIOS, t, CAM(-.2 + .15 * d + sx, 10.5 - .35 * d, 2.4 + sy), (0, 2.65, 0), 2.45, foco=9., ab=.7, pared=VERD, **g, **o, tex=[("¿PARA QUÉ?", 0, 5.35, .3, .52 * pop(d - .1), 4), ("¡NI IDEA!", 0, 5.35, .3, .60 * pop(n), 32)][int(n >= 0):][:1])
    return gancho(t, t - FIN)

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt; S_ = R.S
    def cosqui(a, b, g=.16, f=700): [pon(p, plop(f * r.uniform(.8, 1.5), .06), x, g, r.uniform(-.6, .6)) for x in np.arange(a, b, .07)]          # deditos
    def risitas(a, b, n, g=.2): [pon(p, vocecita(r.uniform(620, 980), .10, r, 1.25), r.uniform(a, b) + .11 * j * 0, g * r.uniform(.6, 1.), r.uniform(-.8, .8)) for _ in range(n) for j in range(1)]
    def carcajada(t, f=230, n=6, g=.3): [pon(p, vocecita(f * (1.1 - .04 * k), .11, r, 1.15), t + .13 * k, g) for k in range(n)]
    def fsh(t, g=.6): pon(p, soplo(.22, 400, 3000, .5), t - .1, g)                                                                               # cambio de escena
    def crrr(t, d=.5, g=.4): x = tt(d); pon(p, S_.fil(S_.ruido(d), [600, 3500], "band") * (np.sin(2 * np.pi * 31 * x) > .3) * np.sin(np.pi * x / d), t, g)
    cosqui(0., NOPO, .3); R.golpe(p, .02, .5); pon(p, desliza(260, 120, .5), NOPO, .35); pon(p, boing(140, .4), NOPO + .05, .25)
    pon(p, plop(180, .3), TAPA, 1.); pon(p, boing(230, .5), TAPA + .03, .5); R.golpe(p, TAPA, .6); R.golpe(p, SABO, .8); carcajada(SABO + .1, 260, 5, .25)
    a = T[1]; fsh(a); cosqui(a + .5, NADA1 - .1, .25, 900); x = tt(1.1); pon(p, desliza(700, 1500, 1.1) * (1 + .4 * np.sin(2 * np.pi * 14 * x)), a + .55, .22); [pon(p, R.prrt(.22, 130, 170, k), a + 1.12 + .3 * k, .5) for k in range(3)]
    pon(p, desliza(500, 90, .35), NADA1 - .1, .4); R.golpe(p, NADA2, .7); [pon(p, plop(300, .07), NADA1 + .2 * k, .25) for k in range(3)]
    a = T[2]; fsh(a); pon(p, campana(R.nota(79), .6), a + .25, .25); [pon(p, soplo(.16, 1500, 4000, .5), a + .2 * k, .35, (-1) ** k * .5) for k in range(5)]; fsh(PERO); [pon(p, soplo(.2, 1200, 3200, .5), PERO + .26 * k, .2, -.5) for k in range(6)]; crrr(PERO + .4, .7, .35); pon(p, desliza(180, 120, .4), PERO + .35, .25)
    a = T[3]; fsh(a); R.pasos(p, a + .4, 6, .28, .2); [pon(p, tic(k % 2), a + .5 + .22 * k, .3) for k in range(8)]; R.golpe(p, en(3, 14.83), .4); [pon(p, campana(1250, .22), YASABE + .30 * k, .3) for k in range(4)]; pon(p, desliza(300, 900, .3), YASABE - .05, .3); R.golpe(p, YASABE + .45, .5)
    a = T[4]; fsh(a); [pon(p, tic(k % 2), a + .25 * k, .3) for k in range(5)]; pon(p, soplo(.35, 300, 3500, .6), TRAI - .15, .9); R.golpe(p, TRAI + .2, .8); R.tada(p, TRAI + .2, (60, 64, 69), .2); pon(p, desliza(600, 200, .45), AQUIEN, .35); R.golpe(p, NABO, .7); [pon(p, boing(200 + 60 * k, .4), NABO + .05 + .15 * k, .35) for k in range(2)]
    a = T[5]; fsh(a); crrr(a + .25, .35, .5); pon(p, desliza(140, 260, .35), a + .28, .3); pon(p, plop(260, .2), a + .55, .8); x = tt(.12); [pon(p, S_.fil(S_.ruido(.12), 2500, "high") * np.exp(-x * 40), CEREB + k, .9) for k in (.0, .08, .5)]; R.golpe(p, CEREB, .6)
    a = T[6]; fsh(a); pon(p, R.sirena(1.3), a + .55, .13); [pon(p, vocecita(330, .16, r, 1.3), a + .6 + .24 * k, .30) for k in range(5)]
    fsh(MATA); [pon(p, plop(520 + 60 * (k % 3), .06), MATA + .06 * k, .35, -.6 + .06 * k) for k in range(8)]; pon(p, soplo(.16, 500, 2500, .7), PAF - .16, .8); R.golpe(p, PAF, 1.2); pon(p, R.splat(260), PAF, 1.); [pon(p, campana(R.nota(m), .8), PAF + .3 + .09 * k, .16) for k, m in enumerate((84, 88, 91))]
    a = T[7]; fsh(a); R.golpe(p, a, .6); carcajada(a + .2, 150, 7, .4); carcajada(a + 1.25, 140, 6, .35)
    a = SI; pon(p, desliza(1400, 200, .22), a - .05, .35); R.golpe(p, a + .18, 1.2); R.tada(p, a + .2, (67, 72, 76, 79), .25); [pon(p, tic(True), ROB + .09 * k, .4) for k in range(5)]; [pon(p, campana(600 + 250 * (k * 7 % 5), .12), ROB + .11 * k, .22) for k in range(8)]
    a = VOS; fsh(a); [(pon(p, crr, a + .42 * k, .25, -.5), pon(p, crr * .9, a + .42 * k + .36, .25, .6)) for crr in [desliza(160, 320, .2)] for k in range(5)]; R.golpe(p, TARDO, .8); carcajada(TARDO + .1, 420, 4, .25)
    a = T[9]; fsh(a); [pon(p, tic(k % 2), a + .1 * k, .5) for k in range(10)]; pon(p, campana(2000, .5), a + .95, .35)
    a = PAGA; fsh(a); x = tt(.30); gr = np.sin(2 * np.pi * 4300 * x) * (np.sin(2 * np.pi * 28 * x) > 0) * np.sin(np.pi * x / .30); [pon(p, gr, a + .1 + .45 * k, .16, .4 * (-1) ** k) for k in range(3)]; pon(p, desliza(240, 90, .5), a + .95, .4); pon(p, boing(150, .5), a + .98, .5)
    a = VUELVEN; R.golpe(p, a, .9); R.tada(p, a, (72, 76, 79, 84, 88), .25); risitas(a, T[10] - .1, 26, .25); cosqui(a, T[10] - .1, .2, 900)
    a = T[10]; fsh(a); [pon(p, campana(R.nota(72 - 2 * k), .4), a + .2 * k, .18) for k in range(4)]; R.golpe(p, NADIE, .7); [pon(p, desliza(f, f * .7, .3), NADIE + .05 + .3 * k, .25) for k, f in enumerate((400, 320))]; risitas(NADIE, CREES - .2, 5, .12)
    pon(p, desliza(150, 330, .4), CREES, .3); R.golpe(p, DALE, .5); cosqui(DALE, FIN - .02, .3)

if __name__ == "__main__": correr("cosquillas", cuadro, FIN, VEL, VOZ, efectos, calla=[(NOPO, TAPA), (NADA1 - .05, T[2] - .1), (AQUIEN, NABO), (PAGA, VUELVEN - .05), (NADIE - .05, NADIE + .4)])
