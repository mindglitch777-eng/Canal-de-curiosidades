"""Video 24: el médico que se tomó un vaso de bacterias. Uso y orden de trabajo: LEEME.md."""
from plm import *
VEL = 1.19
VOZ, T, F, FIN = motor.encadena("bacterias", VEL, .12, cola=.12)
_dib = dibuja
def dibuja(gl, t, cam, mir, foc=2.55, tex=(), **k): return _dib(gl, t, cam, mir, foc, tex=[(*q[:4], q[4] * .93, *q[5:]) for q in tex], **k)          # carteles con un poco de aire a los costados
LIBM = open(AQ + "/medico.glsl").read()
S = lambda cuerpo, antes="": LIBM + antes + "float escena(vec3 p){ INI " + cuerpo + " FINN }"

# ---------------------------------------------------------------- decorados
HOOK = S("u(d,rayos(p,-2.6),50,p); YA BARRY J(vaso(p))")
GRUPO = S("""u(d,rayos(p,-3.4),50,p); u(d,p.y+.04*vn(p*2.),27,p); YA BARRY
 J(gente(p,vec3(-1.55-a0.x,3.15+a0.y,.1),vec4(.66,-.10+a0.w,0,0),1,a1,vec3(-1.1,-2.5,.5),a2.xyz)) J(gente(p,vec3(1.55+a0.x,3.15+a0.z,.1),vec4(.66,.10-a0.w,0,0),1,vec4(a1.x,a1.y,-a1.z,a1.w),vec3(-a2.x,a2.yz),vec3(1.1,-2.5,.5)))""")
ARDE = S("""d=sala(p,-3.); YA for(int i=0;i<3;i++){ float f=float(i)-1.; vec3 c=vec3(f*1.42,2.75-.42*abs(f)+a0.y*abs(sin(t*9.+f*2.)),-.4*abs(f)+.2); if(abs(p.x-c.x)>1.6) {d=min(d,abs(p.x-c.x)-1.3); continue;}
  J(gente(p,c,vec4(.52,.06*sin(t*22.+f*2.)*a0.x,0,0),i==0?3:i==1?7:6,a1,vec3(-.62,-2.55,.75),vec3(.62,-2.55,.75))) J(llama(p-c-vec3(0,-1.10,.42),.50*a0.x)) }""")
ESTRES = S("""d=sala(p,-3.); YA 
 J(gente(p,vec3(-1.05,3.45,0),vec4(.74,-.05+a0.x,0,0),1,a1,vec3(-1.0,-2.2,.7),a2.xyz)) J(gente(p,vec3(1.15,2.75,.3),vec4(.60,.05*sin(t*25.),0,0),7,vec4(-.8,-.6,-.8,.5),vec3(-.62,-2.55,.75),vec3(.62,-2.55,.75))) J(llama(p-vec3(1.15,1.5,.78),.56+.25*a0.y))""")
MICRO = S("""d=sala(p,-3.); YA {float x=9.; u(x,caja(p-vec3(0,1.0,.3),vec3(3.2,.14,1.1),.08),19,p); vec3 q=p-vec3(.75,1.14,.6); if(length(q-vec3(0,1.,0))<2.4){ u(x,caja(q-vec3(.1,.10,0),vec3(.62,.12,.45),.1),1,q); u(x,cap2(q,vec3(.55,.2,0),vec3(.62,1.25,0),.16,.16),1,q); u(x,cap2(q,vec3(.62,1.25,0),vec3(.10,1.65,0),.16,.14),1,q); u(x,caja(q-vec3(-.02,.52,0),vec3(.45,.05,.34),.04),10,q); vec3 k=q-vec3(-.05,1.35,0); k.xy=R(-.28)*k.xy; u(x,cil(k,.20,.50,.05),4,k); u(x,cil(k-vec3(0,-.58,0),.12,.16,.03),10,k); u(x,cil(k-vec3(0,.62,0),.15,.16,.04),71,k); u(x,cilz(q-vec3(.62,.75,.2),.17,.06,.03),30,q);} else x=min(x,length(q-vec3(0,1.,0))-2.); J(x)} BARRY
 for(int i=0;i<3;i++){ vec3 b=p-vec3(-1.9+.42*float(i),1.42,.75); float x=9.; if(length(b)<.8){ u(x,cil(b,.13,.28,.04),65,b); u(x,cil(b-vec3(0,.30,0),.10,.06,.02),i==0?3:i==1?30:33,b);} else x=length(b)-.6; J(x)}""")
LENTE = S("""u(d,p.z+1.2-.05*vn(p*2.),70,p); u(d,max(caja(p-vec3(0,0,.4),vec3(9,14,.35),.05),-cilz(p-vec3(0,2.35,0),2.05,3.,.1)),71,p); u(d,torz(p-vec3(0,2.35,.75),2.05,.10),10,p); YA
 J(bicho(p,vec3(a0.xy,.1),1.05*a0.z,a0.w,t*7.,vec3(.9,0,0))) for(int i=0;i<4;i++){ float f=float(i); J(bicho(p,vec3(1.45*cos(f*1.57+.6+t*.5),2.35+1.45*sin(f*1.57+.6+t*.5),-.6),.34,f*1.9+t*.7,t*7.+f,vec3(.2,0,0))) }""")
ACIDO = S("""u(d,rayos(p,-3.),50,p); float o_=.95+.10*sin(p.x*2.+t*4.)+.07*sin(p.z*3.-t*3.); u(d,(p.y-o_)*.8,64,p); for(int i=0;i<6;i++){ float f=float(i); float k=fract(t*.8+f*.37); u(d,esf(p-vec3(-2.+.8*f,.9+1.5*k,.5+.8*sin(f*4.)),.17*(1.-k)+.03),64,p);} YA
 vec3 c=vec3(0,1.75+.10*sin(t*4.),.6); {float x=9.; vec3 q=p-c-vec3(0,-.50,0); q.xy=R(.08*sin(t*3.))*q.xy; float an=atan(q.x,q.z); u(x,tor(q,1.12,.34),sin(an*5.)>0.?3:4,q); J(x)} J(bicho(p,c+vec3(0,.25,0),1.25,.35+.08*sin(t*3.),t*4.,vec3(.1,0,1.)))""")
RATON = S("""u(d,rayos(p,-3.),50,p); u(d,p.y+.04*vn(p*2.),2,p); YA J(raton(p,vec3(-.72,2.35+a0.x,0),1.0,a0.y)) J(bicho(p,vec3(1.22,1.25+a0.z,1.),.56,a0.w,t*5.,vec3(.0,-1.,0)))
 for(int i=0;i<3;i++){ float f=float(i)*2.094+t*5.; vec3 q=p-vec3(1.32+.5*cos(f),2.15+a0.z,1.+.4*sin(f)); float x=9.; u(x,esf(q,.10),30,q); J(x)}""")
PROHI = S("""d=sala(p,-3.); YA J(gente(p,gp,ge,3,ga,gz,gr)) J(vaso(p)) if(a0.x>.02){ vec3 q=(p-vec3(0,2.40,2.1))/a0.x; float x=9.; u(x,torz(q,1.75,.20),32,q); q.xy=R(.785)*q.xy; u(x,caja(q,vec3(1.72,.19,.12),.08),32,q); J(x*a0.x)}""")
QUIEN = S("""u(d,p.y+.04*vn(p*2.),27,p); u(d,p.z+3.4,1,p); u(d,cil(p-vec3(0,.02,.0),1.75*a0.y+.01,.06,.03),70,p); YA BARRY
 J(gente(p,vec3(-1.45-a0.x,3.0+a0.z,-.3),vec4(.60,.05,a0.w,0),1,vec4(-.5,0,a1.x,0),vec3(-1.,-2.4,.4),vec3(1.,-2.4,.4))) J(gente(p,vec3(1.45+a0.x,3.0+a0.z,-.3),vec4(.60,-.05,a0.w,0),4,vec4(-.5,0,-a1.x,0),vec3(-1.,-2.4,.4),vec3(1.,-2.4,.4)))""")
CALDO = S("""d=sala(p,-3.); YA {float x=9.; u(x,caja(p-vec3(0,.72,.3),vec3(3.2,.14,1.3),.08),15,p); J(x)} J(gente(p,vec3(-1.25,3.1,-.9),vec4(.72,.04*sin(t*20.),0,0),7,vec4(.95,-.5,.8,-.3),vec3(-1.,-2.4,.4),vec3(1.,-2.4,.4)))
 { float x=9.; vec3 q=p-vec3(.75,1.75,.6); float r=1.15; float c=max(cil(q,r,.95,.08),-cil(q-vec3(0,.2,0),r-.13,.95,.05)); c=max(c,-caja(q-vec3(0,.05,1.2),vec3(.85,.68,.8),.2)); u(x,c*.9,65,q); u(x,tor(q-vec3(0,.94,0),r-.02,.08),65,q); u(x,cil(q-vec3(0,-.20,0),r-.15,.62+.03*sin(q.x*5.+t*12.),.05)*.9,64,q); vec3 h=vec3(.55*cos(t*9.),0,.45*sin(t*9.)); u(x,cap(q,h+vec3(0,-.1,0),h*.6+vec3(.5,2.5,0),.09),15,q.yxz); J(x) }
 for(int i=0;i<4;i++){ float f=float(i); J(bicho(p,vec3(.75+.68*sin(t*4.+f*1.57),1.35+.25*sin(f*2.+t*3.),1.45+.12*cos(t*4.+f*1.57)),.26,t*2.+f,t*8.+f,vec3(.8,0,0))) }
 for(int i=0;i<4;i++){ float f=float(i); float k=a0.x*1.9-f*.27; if(k>0.&&k<1.) J(bicho(p,vec3(mix(-1.2,.75,k),2.75+1.5*sin(3.14159*k)*1.1-.1*k,mix(.0,.8,k)),.30,-3.*k,t*8.+f,vec3(1.,0,0))) }""")
DIAS = S("""d=sala(p,-3.); YA BARRY {float x=9.; vec3 q=p-vec3(1.14,3.15,.2); q.xy=R(-.04+a0.x)*q.xy; u(x,caja(q,vec3(.98,1.12,.14),.08),4,q); u(x,caja(q-vec3(0,.86,.05),vec3(1.0,.30,.16),.08),3,q); for(int i=0;i<2;i++) u(x,torz(q.zyx-vec3(.05,1.15,i==0?-.5:.5),.16,.045),10,q); if(a0.y>0.&&a0.y<1.){ vec3 k=q-vec3(1.6*a0.y,-.2-2.6*a0.y*a0.y+1.2*a0.y,.5+1.*a0.y); k.xy=R(-2.5*a0.y)*k.xy; k.yz=R(2.*a0.y)*k.yz; u(x,caja(k,vec3(.9,.78,.03),.02)*.8,4,k);} J(x)} J(bicho(p,vec3(-1.95,.55,1.3),.42*a0.z,.2,t*7.,vec3(.8,0,0)))""")
VOMITO = S("""d=sala(p,-3.); YA BARRY {float x=9.; vec3 q=p-vec3(1.05,.85,1.); float r=.72+.18*q.y; u(x,max(cil(q,r,.75,.06),-cil(q-vec3(0,.2,0),r-.12,.8,.04))*.85,35,q); u(x,cil(q-vec3(0,.35,0),r-.1,.12,.05),68,q); u(x,tor(q-vec3(0,.75,0),.86,.07),10,q); J(x)}
 if(a0.x>0.){ float x=9.; vec3 A=a1.xyz; for(int i=0;i<7;i++){ float k=(float(i)+fract(t*5.))/7.; if(k>a0.x) break; vec3 c=mix(A,vec3(1.05,1.25,1.),k)+vec3(.35*sin(3.14*k),.65*sin(3.14159*k),0); x=smin(x,esf(p-c,.20+.06*sin(float(i)*3.)),.22); } M=68; L=p; J(x*.9) }""".replace("ga,gz", "ga,gz"))
ALIENTO = S("""d=sala(p,-3.); YA BARRY J(gente(p,vec3(1.35+a0.y*.5,3.3-a0.y*.9,0),vec4(.66,-a0.y*1.15,0,0),1,vec4(a0.y>.1?.9:-.4,-.5*a0.y,-.9,0),mix(vec3(-1.,-2.4,.4),vec3(-1.5,-.7,.4),a0.y),mix(vec3(1.,-2.4,.4),vec3(1.5,-.5,.4),a0.y)))
 {float x=9.; for(int i=0;i<8;i++){ float f=float(i); float k=fract(f/8.+t*.9); if(k>a0.x) continue; x=smin(x,esf(p-vec3(mix(-.55,1.5,k),2.75+.35*sin(f*2.4+t*4.)*k,.9),.13+.42*k*(1.2-k)),.25);} M=68; L=p; J(x)}
 {float x=9.; vec3 q=p-vec3(.45,.5,1.4); u(x,cil(q,.34+.1*q.y,.42,.05)*.9,7,q); vec3 k=q-vec3(0,.4,0); float w=a0.y; for(int i=0;i<3;i++){ float g=float(i)-1.; vec3 e=vec3(g*.35+w*.85,1.1-w*1.0-.15*abs(g),0); u(x,smin(cap(k,vec3(0),vec3(g*.15+w*.3,.6-.1*w,0),.05),cap2(k,vec3(g*.15+w*.3,.6-.1*w,0),e,.06,.17),.08),w>.5?9:33,q);} J(x)}""")
PANZA = S("""float a=atan(p.x,p.y-2.4); float r=length(p.xy-vec2(0,2.4)); float pl=.38*abs(sin(a*4.+p.z*.8+sin(p.z*1.3)))+.16*sin(p.z*2.6+t*2.); u(d,(3.25+pl*-1.+.12*sin(t*5.)-r)*.55,67,p); u(d,p.z+7.,67,p); u(d,(p.y-.35-.10*sin(p.x*2.+t*3.)-.08*sin(p.z*2.-t*3.))*.8,64,p);
 for(int i=0;i<5;i++){ float f=float(i); float b=f*1.35-2.7+.3; vec3 c=vec3(sin(b)*2.75,2.4+cos(b)*2.65,-1.6+.7*sin(f*5.)); u(d,smin(eli(p-c,vec3(.62,.62,.62)),eli(p-c*vec3(.9,1,1)-vec3(0,0,.4),vec3(.3)),.1),32,p); } YA
 for(int i=0;i<6;i++){ float f=float(i); float b=a0.y*abs(sin(t*8.+f*1.7)); vec3 c=i==0?vec3(-.1,2.1+.35*b,1.6):vec3(1.75*sin(f*1.257),2.6+1.45*cos(f*1.257)+.3*b,-.4+.3*cos(f*3.)); J(bicho(p,c,(i==0?.92:.52)*a0.x,.35*sin(t*6.+f*2.),t*8.+f,vec3(.9,0,i==0||i==3?1.:0.))) }
 {float x=9.; vec3 q=p-vec3(a0.z,a0.w,2.4); u(x,cap(q,vec3(0),vec3(1.2,3.2,1.8),.20),71,q); u(x,esf(q,.26),10,q); u(x,esf(q-vec3(-.10,-.12,.10),.17),70,q); J(x)}""")
CORRE = S("""u(d,rayos(p,-3.),50,p); u(d,p.y+.04*vn(p*2.),19,p); YA BARRY for(int i=0;i<12;i++){ float f=float(i); float x=9.; vec3 q=p-vec3(-2.3+4.6*fract(f*.618),6.4-6.2*fract(t*.55+f*.37),.6*sin(f*4.)); q.xy=R(t*4.+f)*q.xy; q.yz=R(t*3.+f*2.)*q.yz; int c=i%4; if(length(q)>.5) x=length(q)-.3; else u(x,caja(q,vec3(.13,.09,.03),.02),c==0?30:c==1?2:c==2?4:33,q); J(x)}""")
CASA = S("""u(d,p.y+.03*vn(p*vec3(.35,1,1.5)),15,p); u(d,p.z+3.-.05*vn(p*.8),16,p); u(d,caja(p-vec3(0,.35,-2.9),vec3(30,.40,.18),.08),17,p); { float x=cuadrito(p-vec3(-1.3,4.2,-2.85),vec2(.50,.62)); if(x<d) d=x; else {M=16;L=p; if(p.y+.03*vn(p*vec3(.35,1,1.5))<p.z+3.-.05*vn(p*.8)) M=15; if(caja(p-vec3(0,.35,-2.9),vec3(30,.40,.18),.08)<=d) M=17;} } YA BARRY J(gente(p,hp,he,2,ha,hl_,hr_))
 for(int i=0;i<5;i++){ float f=float(i); float k=clamp(a0.x*2.2-f*.22,0.,1.); if(k<=0.) continue; vec3 A=gp+vec3(0,.6,.3),Z=i==0?vec3(-1.3,5.05,-2.4):i==1?vec3(-2.0,.45,1.1):i==2?vec3(-.05,.45,1.7):i==3?hp+vec3(.1,.98,.25):vec3(2.0,.45,1.3); vec3 c=mix(A,Z,k); c.y+=.7*sin(3.14159*k)+.10*abs(sin(t*9.+f))*step(1.,k); J(bicho(p,c,.36,.3*sin(t*6.+f),t*8.+f,vec3(.9,0,0))) }""")
PILA = S("""u(d,rayos(p,-3.),50,p); u(d,p.y+.04*vn(p*2.),29,p); YA for(int i=0;i<3;i++){ float f=float(i)-1.; vec3 q=p-vec3(f*1.35,.75,.3-.5*abs(f)); q.y=(q.y+.70)/a0.y-.70; q.xz/=mix(1.45,1.,a0.y); J(bicho(q,vec3(0),.62,0.,t*7.+f,vec3(a0.x>2.?1.:.0,-1.,0))*min(a0.y,1.)) }
 {float x=9.; vec3 q=p-vec3(0,a0.x,.3); q.xy=R(a0.z)*q.xy; u(x,cap(q,vec3(-1.05,0,0),vec3(1.05,0,0),.86),72,q); u(x,caja(q,vec3(.05,.89,.89),.8)+9.,4,q); q.x-=1.1; q.x=abs(q.x)-.0; J(x)}
 if(a0.w>0.) for(int i=0;i<8;i++){ float f=float(i); vec3 c=vec3((f-3.5)*.7*(1.+a0.w),.3+1.5*a0.w*(1.-a0.w)*(1.+fract(f*.6)),1.2); float x=9.; u(x,esf(p-c,.22*(1.-a0.w)+.01),63,p-c); J(x)}""")
NOBEL = S("""u(d,rayos(p,-3.4),50,p); u(d,p.y+.04*vn(p*2.),27,p); u(d,caja(p-vec3(-.98,.45,0),vec3(.95,.50,.8),.1),30,p); u(d,caja(p-vec3(.98,.33,0),vec3(.95,.38,.8),.1),4,p); YA BARRY J(gente(p,hp,he,4,ha,hl_,hr_))
 for(int i=0;i<2;i++){ vec3 c=i==0?gp:hp; c+=vec3(0,-1.95,.62)*.68; float x=9.; vec3 q=p-c; if(length(q)>1.2) x=length(q)-1.; else { u(x,cilz(q,.30,.05,.03),73,q); u(x,torz(q,.29,.045),73,q); u(x,caja(q-vec3(0,.02,.05),vec3(.05,.14,.04),.03),7,q); vec3 k=vec3(abs(q.x),q.yz); u(x,cap(k,vec3(.02,.30,-.02),vec3(.24,.80,-.12),.05),35,q);} J(x)}
 for(int i=0;i<12;i++){ float f=float(i); float x=9.; vec3 q=p-vec3(-2.3+4.6*fract(f*.618),6.4-6.2*fract(t*.4+f*.37),.9*sin(f*4.)); q.xy=R(t*4.+f)*q.xy; q.yz=R(t*3.+f*2.)*q.yz; int c=i%4; if(length(q)>.5) x=length(q)-.3; else u(x,caja(q,vec3(.13,.09,.03),.02),c==0?30:c==1?2:c==2?4:33,q); J(x)}""")
SANO = S("""d=sala(p,-3.); YA J(gente(p,gp,ge,7,ga,gz,gr)) J(llama(p-gp-vec3(0,-1.72,.62),.78*a0.x)) {float x=9.; if(a0.y>0.){ vec3 q=p-a1.xyz; q.xy=R(t*7.)*q.xy; u(x,cap(q,vec3(-.22,0,0),vec3(.22,0,0),.19),72,q); J(x)} }
 if(a0.z>0.) for(int i=0;i<4;i++){ float f=float(i); float k=a0.z; float x=9.; u(x,esf(p-gp-vec3((mod(f,2.)*2.-1.)*(.35+1.1*k)+.1*sin(f*3.+t*3.),-1.5+2.6*k*(.6+.15*f),.8),.30*(1.-k)+.01),62,p); J(x)}""")

# ---------------------------------------------------------------- dirección
MA = lambda x=1.: ((-1.05 * x, -2.45, .35), (1.05 * x, -2.45, .35))          # brazos caídos
def barry(x=0, y=2.6, z=0, e=1., gi=0., paso=0., boca=.5, enojo=0., mx=0., my=0., mi=(-1.05, -2.45, .35), md=(1.05, -2.45, .35), verde=0., cana=0.):
    return dict(gp=(x, y, z), ge=(e, gi, paso, 0), ga=(boca, enojo, mx, my), gz=mi, gr=md, verde=verde, cana=cana)
def otro(x, y, z=0, e=1., gi=0., boca=.5, enojo=0., mx=0., my=0., mi=(-1.05, -2.45, .35), md=(1.05, -2.45, .35)): return dict(hp=(x, y, z), he=(e, gi, 0, 0), ha=(boca, enojo, mx, my), hl_=mi, hr_=md)
def lerp(a, b, k): return tuple(mez(x, y, k) for x, y in zip(a, b))
FDO = lambda a, b: dict(f1=a, f2=b)
PANZ = dict(kl=norm((.25, .35, .9)), kc=(1.75, 1.35, 1.05), fc=(.34, .20, .34), rl=norm((-.5, .6, -.6)), rc=(1.4, .7, .5))
VERDE, MORA, FUEGO, CIELO, ORO, ROJO = FDO((.04, .42, .40), (.10, .62, .50)), FDO((.20, .10, .52), (.45, .16, .62)), FDO((.80, .16, .10), (.95, .45, .08)), FDO((.05, .30, .66), (.16, .52, .86)), FDO((.80, .30, .04), (.96, .58, .08)), FDO((.55, .04, .12), (.80, .12, .20))
CAM = lambda x=0., z=10.3, y=2.1: (x, y, z)

def toma(t, k, giro, cam, sorb=0., tex=(), cara=None, ab=.55, **q):
    """El médico con el vaso. k: 0 lo muestra a cámara, 1 en la boca. sorb: cuánto ya tomó."""
    e = 1.05; x, y = -.30 + .15 * k, 2.55; mano = lerp((1.20, -.62, 1.10), (1.42, -.62, .52), k); w = lerp((x + 1.22 * e, y - .50 * e, 1.45), (x + .93 * e, y - .50 * e + .02 * sin(t * 25) * k, 1.12), k)
    c = dict(boca=.7, enojo=-.3, mx=.9, my=-.4) if cara is None else cara
    return dibuja(HOOK, t, cam[0], cam[1], 2.35, foco=cam[2], ab=ab, tex=tex, a3=(0, 2.4, t * .12, 0), **{**VERDE, **q}, **barry(x, y, 0, e, .03 * sin(t * 5) + .08 * k, md=mano, mi=(-1.05, -2.3, .5), **c), vp=w, vr=(giro, 1 - sorb, .98 - .10 * k, 0))
def gancho(d, t):                                  # d: segundos desde el arranque del video; negativo en el cierre del bucle
    k = ss(2.15, 2.5, d); s = ss(2.55, 3.35, d); z = ss(-.2, 1.5, d); sx, sy = sac(t, d - 2.62, 7, .08)
    cam = ((lerp((.75, 2.35, 5.0), (0, 2.35, 9.4), z)[0] + sx, 2.35 + sy, mez(5.0, 9.2, z)), (mez(.62, .0, z), mez(2.15, 2.5, z), .4), mez(3.6, 7.9, z))
    cara = dict(boca=.75 + .2 * sin(t * 11), enojo=-.4, mx=.9, my=-.5) if k < .3 else dict(boca=.8 if s < .97 else -.6, enojo=.4 if s < .97 else -.5, mx=.5 * (1 - s), my=.2)
    return toma(t, k, mez(.12 * sin(t * 4), 1.45 + .45 * s, k), cam, sorb=.98 * s, cara=cara, tex=[("BACTERIAS", 0, 5.05, .3, .74 * pop(d - .95) * (d < 2.55), 33), ("¡A PROPÓSITO!", 0, 5.05, .3, .76 * pop(d - 2.60))])

def cuadro(t):
    E = lambda i: T[i] - .06
    if t < E(1): return gancho(t, t)
    if t < E(2):
        d = t - T[1]; j = d > .55; g = .10 * sin(t * 16) * j
        return dibuja(GRUPO, t, CAM(.3 - .3 * d, 10.6 - .5 * d), (0, 2.45, 0), 2.45, foco=9.8, ab=.7, a0=(.9 * (1 - ss(.35, .6, d)) * 2.5, .12 * abs(sin(t * 9)), .12 * abs(cos(t * 9)), g), a1=(.8, .8, .9, -.3), a2=(1.55, -1.45, .8, 0), a3=(0, 2.4, t * .1, 0), **MORA,
            **barry(0, 2.35 - .25 * j, .5, .62, 0, boca=-.7, enojo=-1., mx=.5 * sin(t * 9), my=.5, mi=(-1.1, -1.9, .7), md=(1.1, -1.9, .7)), tex=[("¿POR QUÉ?", 0, 5.15, .5, .76 * pop(d) * (d < .62)), ("¡MENTIROSO!", 0, 5.15, .5, .76 * pop(d - .62), 32)])
    if t < E(3):
        d = t - T[2]; b = d - 1.40; f = pop(b, 13); sx, sy = sac(t, b, 7, .10)
        return dibuja(ARDE, t, CAM(-.5 + .25 * d + sx, 10.4 - .45 * d, 2.1 + sy), (0, 2.25, 0), 2.5, foco=9.6, ab=.8, pared=AMAR, a0=(max(0, f), .10 * (b > 0), 0, 0), a1=(.95, -.9, .3 * sin(t * 13), .5) if b > 0 else (.1, 0, 0, 0), tex=[("AÑOS 80", 0, 4.95, .3, .72 * pop(d) * (b < -.03), 4), ("¡ARDE!", 0, 5.0, .3, .74 * pop(b) * (d < 2.85), 7), ("ÚLCERAS", 0, 5.0, .3, .76 * pop(d - 2.88), 32)])
    if t < E(4):
        d = t - T[3]; c = d - 2.0
        return dibuja(ESTRES, t, CAM(.35 - .15 * d, 10.3 - .3 * d), (0, 2.25, 0), 2.5, foco=9.3, ab=.8, pared=VERD, a0=(.05 * sin(t * 3), pop(c), 0, 0), a1=(.35 + .35 * abs(sin(t * 12)), -.3, .8, -.2), a2=(1.62, -1.60 + .16 * sin(t * 12) * (c > 0), .7, 0), tex=[("ES EL ESTRÉS", .1, 5.15, .3, .72 * pop(d - 1.1) * (c < 0), 4), ("TRANQUI...", .1, 5.15, .3, .72 * pop(c))])
    if t < E(5):
        d = t - T[4]; v = d - 2.58
        if v < 0:
            m = ss(2.1, 2.28, d); return dibuja(MICRO, t, CAM(-.4 + .3 * d, 9.6 - .7 * d, 2.4), (.1, 2.45, 0), 2.5, foco=8.4 - .6 * d, ab=.8, pared=AZUL, tex=[("BARRY MARSHALL", 0, 5.25, .2, .74 * pop(d - .05) * (m < .1), 4), ("NO.", 0, 4.85, .2, .50 * pop(d - 2.18), 32)],
                **barry(mez(-.25, -.45, m), mez(3.18, 3.55, m), -.35, .80, mez(-.26, .06 * sin(t * 26), m), boca=.05 if m < .5 else .5, enojo=.3, mx=.8 * (1 - m), my=-.9 * (1 - m), mi=(-1.2, -2.35, .9), md=(1.35, -2.15, .9)))
        z = pop(v - .02, 11); return dibuja(LENTE, t, (.0, 2.35, 9.4 - .6 * v), (0, 2.35, 0), 2.35, foco=9.0, ab=.5, a0=(-.05 + .08 * sin(t * 6), 2.35 + .12 * abs(sin(t * 8)), max(.03, z), .18 * sin(t * 7)), tex=[("¡HOLA!", 0, 4.95, 1.2, .62 * pop(v - .25), 33)])
    if t < E(6):
        d = t - T[5]; v = d - 1.45
        if v < 0: return dibuja(ACIDO, t, CAM(-.4 + .4 * d, 9.6 - .5 * d, 2.7), (0, 2.35, 0), 2.35, foco=8.6, ab=.7, a3=(0, 2., t * .1, 0), **ROJO, tex=[("ÁCIDO", 0, 4.6, .3, .74 * pop(d - .1), 22)])
        sx, sy = sac(t, v, 5, .08); return dibuja(GRUPO, t, CAM(sx, 10.2 - .4 * v, 2.1 + sy), (0, 2.45, 0), 2.45, foco=9.4, ab=.7, a0=(0, .22 * abs(sin(t * 13)), .22 * abs(cos(t * 13)), .13 * sin(t * 13)), a1=(.7 + .3 * sin(t * 24), -.7, .8, -.4), a2=(1.35, -1.35 + .1 * sin(t * 20), .8, 0), a3=(0, 2.4, t * .15, 0), **FUEGO,
            **barry(0, 1.95, .7, .52, 0, boca=-.9, enojo=-1., mx=.2 * sin(t * 5), my=-.6), tex=[("¡JA JA JA!", 0, 5.2, .5, .76 * pop(v) * (1 + .06 * sin(t * 26)))])
    if t < E(7):
        d = t - T[6]; v = d - 1.30; f = ss(0, .2, v); return dibuja(RATON, t, CAM(.4 - .3 * d, 10. - .4 * d), (.1, 2.35, 0), 2.45, foco=9., ab=.7, a0=(.10 * abs(sin(t * 7)), sin(t * 7) * (.4 + .6 * f), .28 * abs(sin(t * 10)) * (1 - f), mez(.2 * sin(t * 9), 3.0, f)), a3=(-.5, 2.2, t * .12, 0), **CIELO, tex=[("RATONES", 0, 5.1, .3, .72 * pop(d) * (v < 0), 4), ("RE SANO", 0, 5.1, .3, .76 * pop(v))])
    if t < E(8):
        d = t - T[7]; v = d - .62; sx, sy = sac(t, v, 8, .12); x, y, e = 0, 3.0, .86; m = (.95, -1.15, 1.0)
        return dibuja(PROHI, t, CAM(sx, 10.2 - .3 * d, 2.1 + sy), (0, 2.35, 0), 2.45, foco=8., ab=.5, pared=VIOL, a0=(max(0, pop(v, 14)) * (1.6 - .6 * ss(0, .1, v)) if v > 0 else 0, 0, 0, 0), vp=(x + 1.0 * e, y - 1.0 * e, 1.15), vr=(.15, .85, .62, 0), tex=[("PROHIBIDO", 0, 5.35, .5, .78 * pop(v), 32)], **barry(x, y, 0, e, 0, boca=.7 if v < 0 else -.8, enojo=-.5, mx=.8 if v < 0 else 0, my=-.5 if v < 0 else .3, md=m))
    if t < E(9):
        d = t - T[8]; g = d - .72; s = ss(.05, .62, d); z = ss(0, .22, g)
        return dibuja(QUIEN, t, (0, 2.2 + .5 * z, 10.2 - 2.5 * z), (0, 2.35 + .5 * z, 0), 2.45, foco=10. - 2.6 * z, ab=.6, luz=NOCHE, a0=(3.0 * s, pop(g), .12 * abs(sin(t * 18)) * (s < 1), t * 20 * (0 < s < 1) + .01), a1=(-.9, 0, 0, 0), tex=[("¿QUIÉN QUEDA?", 0, 5.15, .3, .74 * pop(d) * (g < 0), 4), ("ÉL.", 0, 4.75, .3, .60 * pop(g))],
            **barry(0, 3.0, .2, .70, 0, boca=-.3 if g < .15 else .55, enojo=-.8, mx=.95 * sin(t * 11) * (1 - z), my=.2 * (1 - z), md=lerp((1.05, -2.45, .35), (.35, -1.95, .95), pop(g))))
    if t < E(10):
        d = t - T[9]; v = d - 2.72
        if v < 0:
            k = ss(1.15, 2.2, d); return dibuja(CALDO, t, (mez(-.3, .75, k), mez(2.5, 3.3, k), mez(10.2, 7.0, k)), (mez(0, .7, k), mez(2.45, 1.95, k), .3), 2.45, foco=mez(9.4, 5.9, k), ab=.8, pared=ROSA, a0=(max(0, d) * .75, 0, 0, 0), tex=[("BICHOS DE OTRO", 0, 5.35, .1, .74 * pop(d) * (d < 1.4), 4), ("CALDITO", .72, 3.62, 2.2, .37 * pop(d - 1.5))])
        s = ss(.05, .72, v); return toma(t, 1., 1.45 + .5 * s, ((.2 - .2 * v, 2.35, 7.6 - .7 * v), (.1, 2.45, .4), 6.2), sorb=.98 * s, cara=dict(boca=.8, enojo=.6, mx=.2, my=.7), tex=[("¡FONDO BLANCO!", 0, 4.45, .3, .58 * pop(v))], **ORO)
    if t < E(11):
        d = t - T[10]; v = d - 1.38; b = v > 0; w = v if b else d; h = pop(w - .42, 12); nada = [(-1.45, -1.55, .7), (1.35, -1.55, .7)]
        return dibuja(DIAS, t, CAM(-.3 + .2 * d, 10.2 - .3 * d), (.05, 2.35, 0), 2.5, foco=9.3, ab=.7, pared=AMAR if not b else ROSA, a0=(.12 * exp(w, 6) * sin(w * 30), min(1, v / .45) if b else 0, ss(1.0, 1.3, v), 0), tex=[("DÍA 3" if b else "DÍA 1", 1.14, 3.0, .32, .34 * (pop(v) if b else 1), 3), ("NADA", 0, 5.15, .3, .66 * pop(w - .45))],
            **barry(-1.12, 3.05 + .12 * max(0, h), 0, .72, .06 * sin(t * 6), boca=.35, enojo=-.5 * h, mx=.5, my=.3 if w < .4 else 0, mi=lerp(MA()[0], nada[0], h), md=lerp(MA()[1], nada[1], h)))
    if t < E(12):
        d = t - T[11]; v = d - 1.52
        if v < 0:
            f = ss(.55, .75, d); sx, sy = sac(t, d - .7, 4, .07); x, y, e, gi = -.55 + .15 * f, 3.0 - .1 * f, .82, -.05 - .30 * f + .02 * sin(t * 40); a = -.62 * e; b = (x + sin(gi) * .62 * e * -1 * -1, y - .62 * e * cos(gi), .85)
            return dibuja(VOMITO, t, CAM(.2 + sx, 10. - .4 * d, 2.1 + sy), (.05, 2.35, 0), 2.45, foco=9., ab=.7, pared=VIOL, a0=(ss(.68, .95, d), 0, 0, 0), a1=(x + .62 * e * sin(gi), y - .62 * e * cos(gi), .9, 0), tex=[("DÍA 5", 0, 5.1, .3, .66 * pop(d) * (d < .62), 4), ("¡BUAAA!", 0, 5.15, .3, .74 * pop(d - .68), 33)], **barry(x, y, 0, e, gi, boca=-.9 if f < .3 else 1., enojo=-.9, mx=.6, my=-.4, mi=(-.5, -2.55, .8), md=(.9, -2.2, .8), verde=.45 + .5 * ss(0, .5, d)))
        w = pop(v - .55, 9); w = min(1.05, max(0, w)); return dibuja(ALIENTO, t, CAM(-.2 + .2 * v, 10.2 - .4 * v), (.05, 2.35, 0), 2.45, foco=9.4, ab=.7, pared=AZUL, a0=(min(1, v / .5), w, 0, 0), tex=[("¡QUÉ BARANDA!", 0, 5.15, .3, .74 * pop(v - .1), 33)], **barry(-1.15, 3.2, 0, .78, -.10, boca=1., enojo=-.5, mx=.9, verde=.6))
    if t < E(13):
        d = t - T[12]; v = d - 1.95; k = ss(-.1, 1.3, d); w = pop(d - 2.55); return dibuja(PANZA, t, (.25 * sin(d * 1.3), 2.5, 10.2 - 2.6 * k), (0, 2.45, 0), 2.1, foco=mez(8.6, 6.2, k), ab=.8, luz=PANZ, a0=(pop(d - .55, 10), 1. if d > 1.0 else .4, mez(1.9, 1.35, k), mez(4.6, 3.75, k) + .08 * sin(t * 5)), tex=[("DÍA 10", 0, 4.3, 1.3, .54 * pop(d) * (d < 1.7), 4), ("INFLAMADO", 0, 4.2, 1.3, .56 * pop(d - 1.7) * (d < 2.5), 22), ("¡FIESTA!", 0, 4.1, 1.3, .52 * pop(d - 2.5), 22)])
    if t < E(14):
        d = t - T[13]; c = d - .95; b = abs(sin(t * 10)); u = ss(-.1, .1, c); x = mez(0, -1.0 + 1.9 * ss(0, 1.3, c), u)
        return dibuja(CORRE, t, CAM(.3 - .2 * d, 10. - .3 * d), (0, 2.45, 0), 2.45, foco=9., ab=.7, a3=(0, 2.4, t * .3, 0), **ORO, tex=[("¡TENÍA RAZÓN!", 0, 5.2, .3, .78 * pop(d) * (c < 0), 4), ("¡MI AMOR!", 0, 5.2, .3, .74 * pop(c), 32)],
            **barry(x, 3.1 + .45 * b * (1 - .6 * u), .3, .78, mez(.08 * sin(t * 10), -.16, u), t * 16, boca=1., enojo=-.6, mx=.7 * u, mi=lerp((-1.45, .15, .3), (-1.3, -1.5 + .7 * sin(t * 16), .8), u), md=lerp((1.45, .15, .3), (1.3, -1.5 - .7 * sin(t * 16), .8), u), verde=.12))
    if t < E(15):
        d = t - T[14]; v = d - 1.0; sx, sy = sac(t, v, 6, .06); return dibuja(CASA, t, CAM(-.3 + .15 * d + sx, 10.3 - .4 * d, 2.1 + sy), (0, 2.4, 0), 2.45, foco=9.3, ab=.7, pared=VERD, a0=(max(0, v) * .85, 0, 0, 0), tex=[("¿HICISTE QUÉ?", 0, 5.55, -.5, .76 * pop(d - .05) * (v < -.03), 4), ("¡NI TE ACERQUES!", 0, 5.55, -.5, .72 * pop(v), 32)],
            **barry(-1.02, 2.95, .1, .66, .04 * sin(t * 6), boca=.5 if v < 0 else -.6, enojo=-1., mx=.8, my=.3, mi=(-1.2, -1.9, .6), md=(1.0, -1.7, .8)), **otro(1.0, 3.45, 0, .76, .03 * sin(t * 28) * (v > 0), boca=-.9 if v < 0 else .95, enojo=1., mx=-.8, my=-.3, mi=lerp((-.75, -2.55, .75), (-1.70, -1.35, .7), pop(v)), md=(.90, -2.65, .55)))
    if t < E(16):
        d = t - T[15]; I = .34; e = d - I; q = 1 - .80 * ss(-.02, .06, e); y = mez(6.6, .80, ss(0, I, d) ** 1.5) + .35 * exp(e, 6) * abs(sin(e * 13)); sx, sy = sac(t, e, 6, .20)
        return dibuja(PILA, t, CAM(.2 * d + sx, 9.8 - .3 * d, 2.3 + sy), (0, 2.3, 0), 2.45, foco=9., ab=.6, a0=(y, q, .10 + .25 * exp(e, 3) * sin(e * 12) if e > 0 else .4, min(1, max(0, e / .6))), a3=(0, 1.2, t * .1, 0), **CIELO, tex=[("ANTIBIÓTICO", 0, 5.0, .3, .74 * pop(e + .1) * (d < .88), 4), ("¡CURADO!", 0, 5.0, .3, .68 * pop(d - .9), 33)])
    if t < E(17):
        d = t - T[16]; v = d - 1.25; h = pop(v, 11); a = abs(sin(t * 8)); up = lambda s: lerp((s * 1.05, -2.45, .35), (s * 1.30, .05 + .15 * a, .4), h)
        return dibuja(NOBEL, t, CAM(-.35 + .2 * d, 10.6 - .4 * d, 2.3), (0, 2.65, 0), 2.45, foco=9.7, ab=.6, a3=(0, 2.6, t * .15, 0), **MORA, tex=[("21 AÑOS DESPUÉS", 0, 5.75, .1, .74 * pop(d) * (v < -.03), 4), ("NOBEL 2005", 0, 5.75, .1, .76 * pop(v))],
            **barry(-.98, 3.75 + .1 * a * h, 0, .68, .04 * sin(t * 8), boca=.9, enojo=-.5, mx=.4, mi=up(-1), cana=.75), **otro(.98, 3.55 + .1 * (1 - a) * h, 0, .68, -.04 * sin(t * 8), boca=.8, enojo=-.4, mx=-.4, md=up(1)))
    if t < FIN - 1.05:
        d = t - T[17]; v = d - .95; k = ss(.35, .92, d); g = ss(.95, 1.1, d); return dibuja(SANO, t, CAM(.3 - .2 * d, 10. - .4 * d), (0, 2.4, 0), 2.45, foco=9.1, ab=.7, pared=AMAR, a0=(1 - g, 1. if 0 < k < 1 else 0, max(0, min(1, v / .9)), 0), a1=(mez(2.2, 0, k), mez(4.6, 2.65, k) + .9 * sin(pi * k), 1.4, 0), tex=[("¡CHAU, ÚLCERA!", 0, 5.2, .3, .76 * pop(v), 33)],
            **barry(0, 3.2 + .15 * abs(sin(t * 8)) * g, 0, .84, .05 * sin(t * 20) * (1 - g), boca=.95 if (k > .3 or g) else -.8, enojo=-.7, mx=.7 * (1 - g), my=.6 * (1 - g), mi=lerp((-.62, -2.5, .8), (-1.45, -.2, .4), g), md=lerp((.62, -2.5, .8), (1.45, -.2, .4), g)))
    d = t - FIN; z = ss(-1.05, 0, d); return toma(t, 0, mez(.12 * sin(t * 4), 0, ss(-.4, 0, d)), ((mez(-.4, .75, z), 2.35, mez(9.4, 5.0, z)), (mez(0, .62, z), mez(2.5, 2.15, z), .4), mez(8.2, 3.6, z)), cara=dict(boca=.75, enojo=-.4, mx=.9, my=-.5))

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt, nota = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt, R.nota
    voz = lambda f, d, t, g=.25, sube=1.2, pan=0.: pon(p, vocecita(f, d, r, sube), t, g, pan)
    globo = lambda t, f=420, g=.45: pon(p, plop(f, .15), t, g)                                  # aparece un cartel
    fuego = lambda t, d, g=.4: pon(p, soplo(d, 300, 1500, .8) * (1 + .5 * np.sin(2 * pi * 11 * tt(d))), t, g)
    def risa(t, n, f, pan): [voz(f * (1 - .03 * i), .11, t + .15 * i, .28, 1.25, pan) for i in range(n)]
    globo(.95, 380); R.glu(p, .1, 8, r, .16); globo(2.6, 520, .6); pon(p, bum(.4, 130, 50), 2.62, .7); R.glu(p, 2.65, 9, r, .28)
    globo(T[1]); pon(p, soplo(.35, 500, 4000, .5), T[1] + .35, .6); pon(p, bum(.4, 130, 45), T[1] + .62, .8); [voz(230 + 60 * (i % 2), .12, T[1] + .65 + .16 * i, .2, .9, (-1) ** i * .6) for i in range(7)]
    globo(T[2]); fuego(T[2] + 1.4, 2.1, .6); [voz(q, .4, T[2] + 1.42 + .06 * i, .2, 1.4, i - 1) for i, q in enumerate((420, 520, 620))]; pon(p, boing(260, .4), T[2] + 2.88, .4)
    globo(T[3] + 1.1); fuego(T[3], 3., .22); fuego(T[3] + 2., .9, .6); pon(p, desliza(500, 250, .4), T[3] + 2., .2)
    [pon(p, tic(i % 2), T[4] + .2 + .28 * i, .22, .3) for i in range(7)]; pon(p, bum(.4, 140, 50), T[4] + 2.18, .8); voz(700, .35, T[4] + 2.65, .3, 1.5); pon(p, boing(420, .35), T[4] + 2.6, .35)
    R.glu(p, T[5], 16, r, .22); globo(T[5] + .1, 300); risa(T[5] + 1.45, 8, 250, -.6); risa(T[5] + 1.53, 8, 205, .6); pon(p, bum(.4, 130, 45), T[5] + 1.45, .7)
    voz(900, .18, T[6] + .1, .22, 1.4, -.4); [pon(p, boing(330, .2), T[6] + .3 * i, .14, .5) for i in range(4)]; pon(p, desliza(800, 200, .35), T[6] + 1.3, .28, .5); R.tada(p, T[6] + 1.35, (72, 76, 79), .13)
    pon(p, soplo(.3, 400, 3000, .8), T[7] + .35, .5); R.golpe(p, T[7] + .62, .9)
    R.pasos(p, T[8] + .1, 7, .08, .4); pon(p, soplo(.5, 500, 4000, .5), T[8] + .12, .5); pon(p, campana(660, .9), T[8] + .72, .35); pon(p, bum(.5, 90, 40), T[8] + .72, .8)
    [pon(p, plop(500 + 90 * i, .12), T[9] + .15 + .26 * i, .35, .3) for i in range(4)]; [pon(p, campana(r.uniform(1500, 2100), .12), T[9] + 1.2 + .17 * i, .10, .3) for i in range(8)]; R.glu(p, T[9] + 1.2, 12, r, .15); globo(T[9] + 2.72, 520, .5); R.glu(p, T[9] + 2.8, 11, r, .32)
    pon(p, tic(True), T[10] + .02, .5); pon(p, soplo(.3, 1500, 6000, .3), T[10] + 1.38, .7, .4); [pon(p, boing(200, .35), T[10] + q, .28) for q in (.45, 1.83)]
    voz(150, .5, T[11] + .05, .28, .75); voz(210, .6, T[11] + .68, .45, .7); [pon(p, R.splat(230 + 40 * (i % 3)), T[11] + .8 + .13 * i, .5, .3) for i in range(5)]; pon(p, soplo(.9, 200, 1100, .7), T[11] + 1.5, .7); voz(330, .5, T[11] + 2.0, .25, .6, .5); R.golpe(p, T[11] + 2.35, .6)
    globo(T[12]); pon(p, soplo(.8, 200, 900, .6), T[12], .5); R.glu(p, T[12] + .5, 20, r, .16); pon(p, boing(150, .5), T[12] + 1.7, .4); [pon(p, bum(.2, 130, 50), T[12] + .55 + .26 * i, .5) for i in range(12)]; [pon(p, campana(nota(72 + (0, 4, 7, 12)[i % 4]), .2), T[12] + 2.5 + .1 * i, .12) for i in range(11)]
    R.tada(p, T[13], (72, 76, 79, 84), .2); voz(480, .5, T[13] + .05, .25, 1.4); R.pasos(p, T[13] + .95, 10, .125, .4)
    pon(p, bum(.7, 80, 38), T[14] + .05, .8); voz(560, .35, T[14] + 1.0, .3, 1.5, .5); [pon(p, boing(380 + 40 * i, .25), T[14] + 1.1 + .26 * i, .24, (-1) ** i * .6) for i in range(5)]
    pon(p, desliza(1200, 300, .34), T[15], .25); R.golpe(p, T[15] + .34, 1.1); pon(p, R.splat(260), T[15] + .34, .8); R.tada(p, T[15] + .9, (76, 79, 84), .16)
    globo(T[16]); [pon(p, S_(r), T[16] + 1.25 + .035 * i, .22, r.uniform(-.9, .9)) for i in range(50)]; R.tada(p, T[16] + 1.25, (67, 72, 76, 79, 84), .2); voz(420, .6, T[16] + 1.3, .2, 1.4, -.5); voz(330, .6, T[16] + 1.35, .2, 1.4, .5)
    fuego(T[17], .95, .5); pon(p, desliza(400, 1100, .5), T[17] + .4, .16); R.glu(p, T[17] + .9, 3, r, .3); pon(p, soplo(.5, 4000, 900, .4), T[17] + .97, .8); R.tada(p, T[17] + 1.0, (72, 76, 79), .13); R.glu(p, FIN - .9, 7, r, .16); pon(p, soplo(.8, 300, 2500, .8), FIN - 1.0, .35)
def S_(r): d = .05; x = np.linspace(0, 1, int(48000 * d)); return r.normal(size=len(x)) * np.exp(-x * 7)          # un aplauso

if __name__ == "__main__": correr("bacterias", cuadro, FIN, VEL, VOZ, efectos)
