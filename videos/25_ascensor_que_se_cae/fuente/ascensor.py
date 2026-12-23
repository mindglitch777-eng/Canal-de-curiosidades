"""Corto 25, "¿Saltás justo antes del golpe?", en plastilina. Uso: ver plm.py. Las personas salen de medico.glsl (video 24)."""
from plm import *
VEL = 1.25; VOZ, T, F, FIN = motor.encadena("ascensor", VEL, .12)
SALTAS, TRES, DOS, UNO, PUM, RESTA, CRASH, PEOR, UNA, AVION, CHOCA, CLAC, CAE, AIRE, RESORTE, BOCA, FRENOS, CABLE, TIRON = 1.43, 3.45, 4.18, 4.85, 5.80, 9.21, 11.85, 14.74, 19.07, 22.2, 23.30, 25.0, 26.3, 30.35, 31.9, 36.3, 41.95, 43.55, 46.4
LUZ = dict(kl=norm((.35, .80, .75)), kc=(1.70, 1.32, .92), fc=(.18, .25, .40), rl=norm((-.75, .5, -.45)), rc=(1.2, .9, .7))
ROJA = dict(kl=norm((-.3, .7, .8)), kc=(1.95, .85, .55), fc=(.30, .15, .32), rl=norm((.8, .3, -.4)), rc=(1.8, .5, .4))
OCASO = dict(kl=norm((-.5, .62, .7)), kc=(1.85, 1.10, .72), fc=(.28, .22, .46), rl=norm((.8, .3, -.5)), rc=(1.8, .7, .6))
LIB_A = open(AQ + "/medico.glsl").read().replace("inout vec3 c){\n", """inout vec3 c){
 if(m==80){ vec2 g=l.xy*vec2(.95,1.9); g.x+=.5*mod(floor(g.y),2.); vec2 q=abs(fract(g)-.5); float b=smoothstep(.44,.40,max(q.x,q.y)); c=mix(vec3(.10,.10,.17),mix(vec3(.36,.22,.40),vec3(.46,.28,.44),h1(vec3(floor(g),3.))),b); return true; }
 if(m==81){ c=mix(vec3(.93,.60,.22),vec3(.86,.48,.15),step(.5,fract(l.x*1.35))); return true; }
 if(m==82){ c=mix(vec3(.16,.13,.12),vec3(1.,.86,.50),a3.w); EM=.9*a3.w; return true; }
 if(m==83){ vec2 g=l.xy*vec2(4.6,3.1); vec2 q=abs(fract(g)-.5); float w=step(max(q.x*1.25,q.y),.30); float on=step(.45,h1(vec3(floor(g),7.))); c=mix(vec3(.62,.50,.44),on>.5?vec3(1.,.78,.30):vec3(.20,.22,.36),w); if(w*on>.5) EM=.55; return true; }
 if(m==84){ c=mix(vec3(.98,.55,.28),vec3(.42,.24,.52),smoothstep(-1.,7.,l.y)); EM=.5; return true; }
 if(m==85){ c=vec3(1.,.70,.16); EM=.9; return true; }
 if(m==86){ c=vec3(.38,.36,.44); return true; }
 if(m==87){ c=vec3(.55,.85,1.); EM=.25; return true; }\n""", 1) + """
#define INI float d=9e3; int m; vec3 l;
#define ABRE m=M;l=L;
#define TER M=m;L=l; return d;
#define PIBE(q) J(gente(q,gp,ge,7,ga,gz,gr))
#define BETTY(q) J(gente(q,hp,he,2,ha,hl_,hr_))
// hueco del ascensor: ladrillos y puertas que pasan; off = cuánto subieron
float hueco(vec3 p,float off){ float d=9e3; vec3 q=p; q.y-=off; u(d,p.z+2.9-.05*vn(q*2.),80,q); vec3 r=vec3(abs(p.x)-2.02,p.y,p.z+1.7); u(d,caja(r,vec3(.10,30.,.10),.04),10,q); float n=floor(q.y/5.+.5); vec3 k=q-vec3(0,n*5.,-2.75); u(d,caja(k,vec3(3.4,.22,.34),.08),10,k); return d; }
// cabina: piso en y=0, techo en 4.15; cb = cables que quedan sanos (de 4)
float cabina(vec3 q,float cb,float cuelga){ float B=length(max(abs(q-vec3(0,2.2,-.3))-vec3(2.,2.6,1.4),0.)); if(q.y<5.&&B>1.) return B; float d=9e3;
 u(d,caja(q-vec3(0,2.1,-1.35),vec3(1.80,2.1,.10),.05),81,q); u(d,caja(vec3(abs(q.x)-1.82,q.y-2.1,q.z+.45),vec3(.09,2.1,1.0),.05),10,q); u(d,caja(q-vec3(0,-.10,-.40),vec3(1.95,.13,1.08),.06),3,q); u(d,caja(q-vec3(0,4.27,-.40),vec3(1.95,.14,1.08),.06),3,q);
 u(d,cil(q-vec3(0,4.10,-.35),.55,.07,.04),82,q); u(d,cap(q,vec3(-1.6,1.45,-1.12),vec3(1.6,1.45,-1.12),.065),10,q); u(d,caja(q-vec3(1.30,2.55,-1.18),vec3(.20,.52,.08),.04),4,q); vec3 k=q-vec3(1.30,2.55,-1.08); float n=clamp(floor(k.y/.24+.5),-1.,1.); vec3 b=vec3(abs(k.x)-.09,k.y-n*.24,k.z); u(d,esf(b,.065),n>.5?3:n<-.5?33:7,q);
 u(d,caja(q-vec3(0,4.55,-.4),vec3(.55,.16,.30),.08),10,q); for(int i=0;i<4;i++){ float f=float(i); float x=-.36+.24*f; float y1=f<cb?12.:5.1+.35*f*.5; vec3 e=vec3(x+(f<cb?0.:cuelga*sin(t*17.+f*2.)*.25),y1,-.4); u(d,cap(q,vec3(x,4.6,-.4),e,.055)*.9,10,q); } return d; }
// chispas a los costados
float chispas(vec3 p,float k){ float d=9e3; if(k<.02) return d; for(int i=0;i<8;i++){ float f=float(i); float s=mod(f,2.)*2.-1.; float h=fract(t*2.3+f*.37); vec3 c=vec3(s*(1.95-.75*h*fract(f*.7+.3)),1.0+1.6*fract(f*.31)+3.4*h,-1.4+2.2*h); u(d,esf(p-c,.085*k*(1.-h*.7)),85,p); } return d; }
float resorte(vec3 p,float h,float r){ float n=7.; float e=h/n; float y=clamp(floor(p.y/e+.5),0.,n)*e; float d=9e3; vec3 q=vec3(p.x,p.y-y,p.z); q.y+=.12*e*q.x/r; u(d,tor(q,r,.11)*.85,10,p); return d; }
float polvo(vec3 p,float k){ float d=9e3; if(k<=0.||k>=1.) return d; for(int i=0;i<8;i++){ float f=float(i); float s=mod(f,2.)*2.-1.; vec3 c=vec3(s*(.5+.3*f*.5+2.0*k),.25+.35*fract(f*.6)+1.1*k*fract(f*.43),.9+.5*sin(f*2.)); u(d,esf(p-c,.42*sin(3.1416*min(1.,k*.8+.2))),36,p); } return d; }
"""
# a0: (subida del hueco, x de la cabina, y de la cabina, giro)  a1: (cables, latigazo, aplaste, chispas)  a2: (polvo, -, -, -)  a3: (_, _, _, luz de la lámpara)
CAJA = LIB_A + """float escena(vec3 p){ INI d=hueco(p,a0.x); vec3 q=p-vec3(a0.y,a0.z,0); q.xy=R(a0.w)*q.xy; q.y/=a1.z; ABRE J(cabina(q,a1.x,a1.y)) J(chispas(q,a1.w)) if(ge.x>.01) PIBE(q) if(he.x>.01) BETTY(q)
 if(a2.y>.5){ float d2=9e3; u(d2,p.y+.35-.04*vn(p*2.),86,p); J(d2) } if(a2.x>0.) J(polvo(p-vec3(0,-.3,0),a2.x)) TER }"""
ELEGI = LIB_A + """float escena(vec3 p){ INI u(d,rayos(p,-2.6),50,p); ABRE PIBE(p) for(int i=0;i<2;i++){ float s=float(i)*2.-1.; float d2=9e3; vec3 q=p-vec3(s*1.29,3.35+.07*sin(t*5.+float(i)*2.),.75); u(d2,cap(q,vec3(0,-3.4,-.15),vec3(0,-.3,-.15),.09),9,q); u(d2,caja(q,vec3(.62,.42,.12),.09),i==0?33:3,q); J(d2) } TER }"""
# velocímetro gigante: a1.x = aguja (0..1), a1.y = salto del pibe
RELOJ = LIB_A + """float escena(vec3 p){ INI d=hueco(p,a0.x); ABRE { float d2=9e3; vec3 q=p-vec3(.25,3.75,-.9); u(d2,cilz(q,1.62,.14,.08),4,q); u(d2,torz(q-vec3(0,0,.1),1.55,.16),3,q); vec2 z=q.xy; float a=atan(z.x,z.y); float n=clamp(floor(a/.42+.5),-5.,5.)*.42; vec2 e=vec2(sin(n),cos(n)); u(d2,cap(q,vec3(e*1.18,.16),vec3(e*1.36,.16),.045),n>1.2?3:5,q); float w=mix(-2.1,2.1,a1.x); vec2 g=vec2(sin(w),cos(w)); u(d2,cap2(q,vec3(-g*.2,.26),vec3(g*1.08,.26),.10,.035),3,q); u(d2,esf(q-vec3(0,0,.22),.19),5,q); u(d2,caja(q-vec3(0,-.78,.10),vec3(.62,.30,.10),.06),5,q); J(d2) }
 { float d2=9e3; vec3 q=p-vec3(-.35,.40,.2); u(d2,caja(q,vec3(1.75,.14,.9),.08),3,q); J(d2) } J(chispas(p,a1.w)) PIBE(p) TER }"""
# una persona sobre rayos; a1.x = aplaste del cuerpo, a1.y = rayitos rojos, a1.z = foco de luz del piso
SOLO = LIB_A + """float escena(vec3 p){ INI u(d,rayos(p,-2.6),50,p); u(d,p.y+.05*vn(p*2.),a2.x>.5?86:36,p); ABRE vec3 q=p; q.y/=a1.x; q.xz/=mix(1.35,1.,a1.x); if(ge.x>.01){ float d2=gente(q,gp,ge,7,ga,gz,gr)*a1.x; J(d2) } if(he.x>.01) BETTY(p)
 if(a1.z>.5){ float d2=9e3; u(d2,cil(p-vec3(0,.03,0),1.35,.08,.05),85,p); J(d2) }
 if(a1.y>.02) for(int i=0;i<4;i++){ float s=mod(float(i),2.)*2.-1.; float up=i<2?0.:1.; vec3 c=p-vec3(s*(1.15+.12*sin(t*22.+float(i))),.55+up*.95*a1.x+up*.35,.55); c.x*=s; c/=a1.y; float d2=9e3; u(d2,min(cap(c,vec3(.45,.30,0),vec3(.12,.06,0),.075),min(cap(c,vec3(.12,.06,0),vec3(.30,.0,0),.075),cap2(c,vec3(.30,.0,0),vec3(-.10,-.26,0),.075,.02))),3,c); J(d2*a1.y*.9) }
 if(a2.y>0.) for(int i=0;i<9;i++){ float f=float(i); vec3 c=vec3(-2.1+.52*f+.2*sin(t*3.+f),6.3-6.5*fract(a2.y*.55+f*.37),-.6+1.4*fract(f*.61)); vec3 q2=p-c; q2.xy=R(t*5.+f)*q2.xy; float d2=9e3; int mm=i%3==0?3:i%3==1?22:2; u(d2,caja(q2,vec3(.13,.08,.03),.02),mm,p); J(d2) } TER }"""
# Nueva York: a0.xy = avión, a0.z = giro, a1.x = nube del golpe
NUEVAYORK = LIB_A + """float nube_(vec3 p,float e){ p/=e; return smin(smin(eli(p,vec3(1.1,.42,.5)),esf(p-vec3(.35,.28,0),.45),.2),esf(p-vec3(-.4,.18,.1),.38),.2)*e; }
float escena(vec3 p){ INI u(d,p.z+9.,84,p); vec3 b=p-vec3(.35,0,-1.2); float e=caja(b-vec3(0,.6,0),vec3(1.25,1.3,.9),.05); e=min(e,caja(b-vec3(0,2.1,0),vec3(.88,1.5,.68),.05)); e=min(e,caja(b-vec3(0,3.6,0),vec3(.62,.75,.5),.05)); u(d,e,83,b); u(d,caja(b-vec3(0,4.45,0),vec3(.42,.22,.36),.06),17,b); u(d,cap2(b,vec3(0,4.6,0),vec3(0,5.05,0),.26,.16),10,b); u(d,cap2(b,vec3(0,5.0,0),vec3(0,5.75,0),.09,.025),10,b);
 { float n=clamp(floor(p.x/1.25+.5),-4.,4.); float h=1.0+1.5*h1(vec3(n,2.,1.)); u(d,caja(p-vec3(n*1.25,h-1.3,-4.2),vec3(.52,h,.5),.05)*.8,83,p+vec3(n*3.7,0,0)); n=clamp(floor(p.x/1.5+.5),-2.,2.); h=.5+.5*h1(vec3(n,5.,1.)); u(d,caja(p-vec3(n*1.5,h-1.6,1.0),vec3(.62,h,.5),.05)*.8,83,p+vec3(n*2.3,1.,0)); }
 for(int i=0;i<5;i++){ float f=float(i); vec3 c=vec3(mod(-3.+1.7*f+t*.35*(1.+.3*f),7.)-3.5,1.6+1.05*f-2.4*step(2.5,f),i%2==0?.9:-2.9); u(d,nube_(p-c,.62)*.9,36,p); }
 ABRE if(a0.w>.5){ vec3 q=p-vec3(a0.x,a0.y,.1); q.xy=R(a0.z)*q.xy; float d2=9e3; u(d2,cap2(q,vec3(.62,0,0),vec3(-.85,.06,0),.23,.10),10,q); u(d2,eli(q-vec3(.72,.05,0),vec3(.20,.17,.17)),8,q); u(d2,caja(q-vec3(.12,.05,0),vec3(.24,.045,1.15),.04),10,q); u(d2,caja(q-vec3(-.82,.10,0),vec3(.13,.035,.48),.03),10,q); vec3 z=vec3(q.xy,abs(q.z)); u(d2,caja(z-vec3(-.84,.24,.45),vec3(.14,.20,.035),.03),3,q); u(d2,cap(z,vec3(.45,.0,.48),vec3(-.05,.0,.48),.12),14,q); vec3 h=z-vec3(.60,.0,.48); h.yz=R(t*40.)*h.yz; u(d2,caja(h,vec3(.02,.36,.04),.02),5,q); J(d2*.9) }
 if(a1.x>0.) for(int i=0;i<8;i++){ float f=float(i); float k=min(1.,a1.x*1.6-.05*f); if(k<=0.) continue; vec3 c=vec3(-.35+.55*sin(f*2.4)*k,3.45+.45*cos(f*1.9)*k+.5*a1.x,-.35+.3*sin(f*3.7)); float d2=9e3; u(d2,esf(p-c,(.24+.22*fract(f*.6))*k),(i<3&&a1.x<.45)?85:i%2==0?36:86,p); J(d2) } TER }"""
# primer plano de los cables: a1.x = sanos
CABLES = LIB_A + """float escena(vec3 p){ INI d=hueco(p,a0.x); ABRE for(int i=0;i<4;i++){ float f=float(i); float x=-1.2+.8*f; float d2=9e3; float k=max(0.,a1.y-f*.13); if(k<=0.){ vec3 q=p; q.y-=0.; u(d2,(length(q.xz-vec2(x+.02*sin(t*60.+f),.2))-.17-.022*sin(atan(q.x-x,q.z-.2)*4.+q.y*9.))*.7,10,q); } else { float g=min(1.6,k*7.); u(d2,cap2(p,vec3(x,9.,.2),vec3(x,3.2+g*.5,.2),.17,.17),10,p); u(d2,cap2(p,vec3(x,3.1+g*.5,.2),vec3(x+.35*sin(t*21.+f),2.8+g*.4,.5),.14,.03),10,p); u(d2,cap2(p,vec3(x,-3.,.2),vec3(x,2.0-g*2.6,.2),.17,.17),10,p); u(d2,cap2(p,vec3(x,2.1-g*2.6,.2),vec3(x-.35*sin(t*19.+f),2.5-g*2.4,.6),.14,.03),10,p); for(int j=0;j<3;j++){ float a=float(j)*2.1+f; u(d2,esf(p-vec3(x+cos(a)*k*3.,2.6+sin(a)*k*3.-6.*k*k,.7),.09*max(.05,1.-k*1.5)),85,p); } } J(d2) } TER }"""
# fondo del hueco con resorte: a0.z = altura de la cabina
FONDO = LIB_A + """float escena(vec3 p){ INI d=hueco(p,1.3); u(d,p.y+.6-.05*vn(p*2.),86,p); ABRE J(resorte(p-vec3(0,-.5,.0),a0.z+.38,1.05)) vec3 q=p-vec3(0,a0.z,0); q.xy=R(a0.w)*q.xy; q/=.70; { float d2=cabina(q,0.,1.)*.70; J(d2) } { float d2=gente(q,hp,he,2,ha,hl_,hr_)*.70; J(d2) }
 if(a1.x>.02) for(int i=0;i<4;i++){ float s=mod(float(i),2.)*2.-1.; float f=float(i); vec3 c=p-vec3(s*(1.72+.25*step(1.5,f)),-.1+1.9*fract(t*1.1+f*.27),.9); c/=a1.x; float d2=9e3; u(d2,min(cap(c,vec3(0,-.34,0),vec3(0,.30,0),.085),min(cap(c,vec3(0,.32,0),vec3(-.22,.08,0),.085),cap(c,vec3(0,.32,0),vec3(.22,.08,0),.085))),87,c); J(d2*a1.x) } TER }"""
# acostado boca arriba: a0.x hueco, a1.x = flechas del reparto, a1.y = hundimiento, a1.z = altura del cuerpo
ACOSTADO = LIB_A + """float escena(vec3 p){ INI d=hueco(p,a0.x); ABRE { float d2=9e3; vec3 q=p-vec3(0,2.0,0); u(d2,caja(q-vec3(0,2.05,-1.5),vec3(2.7,2.2,.1),.05),81,q); u(d2,cap(q,vec3(-2.6,1.55,-1.25),vec3(2.6,1.55,-1.25),.07),10,q); u(d2,caja(q-vec3(0,-.12-a1.y,-.2),vec3(2.7,.14,1.5),.06),3,q);  J(d2) }
 vec3 q=p-vec3(.86,2.0+a1.z,.15); vec3 g=vec3(-q.y,q.x,q.z); g=vec3(q.z,q.x,q.y); g.x=-g.x; PIBE(g)
 if(a1.x>.02) for(int i=0;i<7;i++){ float f=float(i); vec3 c=p-vec3(-1.80+.60*f,1.05+.16*sin(t*9.+f),.95); c/=a1.x; float d2=9e3; u(d2,min(cap(c,vec3(0,-.36,0),vec3(0,.26,0),.085),min(cap(c,vec3(0,.28,0),vec3(-.18,.08,0),.085),cap(c,vec3(0,.28,0),vec3(.18,.08,0),.085))),33,c); J(d2*a1.x) } TER }"""

ARR, ABA, CAB = ((-1.35, -.10, .45), (1.35, -.10, .45)), ((-1.12, -2.70, .15), (1.12, -2.70, .15)), ((-1.0, .15, .75), (1.0, .15, .75))
def gen(x=0, y=0, z=0, e=.62, giro=0., paso=0., boca=.9, ceja=-.3, mira=(0, 0), man=ABA): return (x, y, z), (e, giro, paso, 0), (boca, ceja, *mira), *man
def pibe(*a, **k): return dict(zip(("gp", "ge", "ga", "gz", "gr"), gen(*a, **k)))
def betty(*a, **k): return dict(zip(("hp", "he", "ha", "hl_", "hr_"), gen(*a, **k)))
CERO = dict(a0=(0, 0, 0, 0), a1=(0, 0, 1, 0), a2=(0, 0, 0, 0), a3=(0, 2.4, 0, 1), f1=(.05, .42, .50), f2=(.12, .60, .42), ge=(0, 0, 0, 0), he=(0, 0, 0, 0), verde=0., cana=0., vp=(0, 0, 0), vr=(0, 0, 0, 0))
RJ = dict(f1=(.60, .03, .08), f2=(.20, .03, .16)); AM = dict(f1=(.95, .50, .08), f2=(.98, .70, .20)); NO = dict(f1=(.05, .06, .16), f2=(.09, .10, .24))
def D(gl, t, cam, mir, foc=2.45, **k): return dibuja(gl, t, cam, mir, foc, **{**CERO, **k})
def temb(t, a=1.): return a * .05 * sin(t * 47), a * .06 * cos(t * 53)
def mv(m, dx=0., dy=0.): return tuple((x + dx, y + dy, z) for x, y, z in m)

def caida(t, d, grito=1.):       # cabina cayendo con el pibe flotando adentro
    sx, sy = temb(t); return dict(a0=(t * 17, sx * .6, .25 + sy, .035 * sin(t * 9)), a1=(0, 1, 1, 1), **pibe(.12 * sin(t * 5), 2.95 + .14 * sin(t * 6), 0, .60, .10 * sin(t * 7), t * 13, grito, -.4, (.7 * sin(t * 4), .2), mv(ARR, 0, .25 * sin(t * 19))))

def cuadro(t):
    E = lambda i: T[i] - .06
    if t >= FIN - .10: t -= FIN
    if t < E(1):
        d = max(0, t); return D(CAJA, t, (.5 * sin(t * .9), 2.7, 10.8 - .35 * d), (0, 2.75, 0), foco=10.2, ab=.55, luz=LUZ, tex=[("¿SALTÁS?", 0, 5.55, .9, .60 * pop(t - SALTAS))], a3=(0, 0, 0, .35 + .65 * (sin(t * 31) > -.3)), **caida(t, d))
    if t < E(2):
        d = t - T[1]; n = ("3", TRES) if t < DOS else ("2", DOS) if t < UNO else ("1", UNO); sx, sy = sac(t, t - n[1], 9, .06); g = sin(t * 7)
        return D(ELEGI, t, (sx, 2.4 + sy, 9.8 - .3 * d), (0, 2.55, 0), foco=9.2, ab=.5, a3=(0, 2.5, t * .5, 1), tex=[("ELEGÍ", 0, 5.5, .5, .66 * pop(d)) if t < TRES else (n[0], 0, 5.15, .7, .95 * pop(t - n[1], 14), {"3": 33, "2": 22, "1": 3}[n[0]]), ("SÍ", -1.29, 3.35 + .07 * sin(t * 5), .92, .36, 4), ("NO", 1.29, 3.35 + .07 * sin(t * 5 + 2), .92, .36, 4)], **pibe(0, 2.75, 0, .62, .08 * g, 0, -.7, -.5, (sin(t * 6), .2), CAB))
    if t < E(3):
        d = t - T[2]; e = t - PUM; k = ss(-.16, 0, e); sx, sy = sac(t, e, 7, .16); s1, s2 = temb(t, .7)   # atraviesa el techo con la cabeza
        y = 2.75 - .18 * ss(.1, .35, d) * (1 - k) + 2.32 * k + .06 * sin(max(0, e) * 14) * exp(e, 3); piernas = t * 16 if e > 0 else 0
        return D(CAJA, t, (.3 + sx, 3.0 + .5 * k + sy, 10.8 + .7 * k), (0, 2.95 + .35 * k, 0), foco=10.3 + .7 * k, ab=.5, a0=(t * 17, s1 * .5, .1 + s2, .03 * sin(t * 9)), a1=(0, 1, 1, 1), tex=[("¿SALTASTE?", 0, 5.55, 1., .50 * pop(d) * (e < -.05)), ("¡PUM!", 0, 1.75, 1.1, .60 * pop(e, 14), 3)], **pibe(0, y, .05, .60, .05 * sin(t * 12), piernas, .9 if e < 0 else -.8, -.5, (0, 1.) if e < 0 else (sin(t * 11), cos(t * 11)), ARR if e < 0 else mv(ABA, 0, .5 + .2 * sin(t * 15))))
    if t < E(4):
        d = t - T[3]; e = t - RESTA; sal = max(0, sin(min(pi, max(0, e) * 5))) * .55; v = .905 * ss(-.1, .9, d) + .012 * sin(t * 30) - .06 * ss(0, .3, e); num = "80" if e < .35 else "75"
        s1, s2 = temb(t, .5); return D(RELOJ, t, (.35 * sin(d) + s1, 2.7 + s2, 10.6 - .15 * d), (0, 2.8, 0), foco=10., ab=.5, a0=(t * 17, 0, 0, 0), a1=(v, 0, 1, 1), tex=[(num, .25, 2.97, -.62, .36 * (1 + .25 * exp(e - .35, 6)), 22), ("KM/H", .25, 4.32, -.70, .22, 5), ("-5", 1.35, 1.55, .9, .62 * pop(e), 33)], **pibe(-1.30, 2.15 + sal, .5, .37, .10 * sin(t * 8), 0, .9, -.3, (.6, .8), ARR if sal > .02 else mv(ABA, 0, .3 * sin(t * 13))))
    if t < E(5):
        d = t - T[4]; e = t - CRASH; k = ss(-.05, .05, e); ap = 1 - .42 * k * (1 + .35 * sin(max(0, e) * 22) * exp(e, 5)); sx, sy = sac(t, e, 5, .28); s1, s2 = temb(t, 1 - k)
        return D(CAJA, t, (.2 + sx, 2.6 + sy, 11.0 - .5 * d), (0, 2.6, 0), foco=10.4, ab=.5, luz=LUZ if e < 0 else ROJA, a0=(t * 17 if e < 0 else CRASH * 17, s1, mez(.25 + 1.2 * ss(.4, 0, -e) * 0 + s2, -.05, k), .06 * k), a1=(0, 1, ap, 1 - k), a2=(max(0, e) * .85, float(e > -.08), 0, 0), a3=(0, 0, 0, 1 if e < 0 else .2 * (sin(t * 40) > 0)), tex=[("¡BRAVO!", 0, 5.4, .9, .62 * pop(d) * (e < -.05), 22), ("¡75 KM/H!", 0, 5.2, .9, .56 * pop(e), 3)],
                 **pibe(0, mez(2.85, 2.70, k), .15, .60, .1 * sin(t * 9), 0, .5 if e < 0 else -.9, .1 if e < 0 else -.6, (0, 0) if e < 0 else (sin(t * 12), cos(t * 12)), ARR if e < 0 else mv(ABA, .0, .2)))
    if t < E(6):
        d = t - T[5]; e = t - PEOR; k = ss(-.06, .04, e); ap = 1 - .36 * k * (1 + .45 * sin(max(0, e) * 17) * exp(e, 2.6)); sx, sy = sac(t, e, 5, .22)
        return D(SOLO, t, (.4 * sin(d * .8) + sx, 2.5 + sy, 10.0 - .2 * d), (0, 2.55, 0), foco=9.3, ab=.5, luz=DIA if e < 0 else ROJA, a1=(ap, .85 * pop(e - .75), 0, 0), a3=(0, 2.4, t * (.12 if e < 0 else .4), 1), **(RJ if e > 0 else AM), tex=[("¿DURITO?", 0, 5.45, .6, .62 * pop(d - .35) * (e < -.05), 4), ("¡PEOR!", 0, 5.35, .7, .66 * pop(e), 22)], **pibe(0, 2.90 + (1.6 * (1 - ss(-.40, 0, e)) if e > -.40 else 0), 0, .66, 0 if e < 0 else .06 * sin(t * 20), 0, -.2 if e < 0 else -1., .6 if e < 0 else -.6, (0, 0) if e < 0 else (0, .9), mv(ABA, 0, 0)))
    if t < E(7):
        d = t - T[6]; e = t - UNA
        if e < 0: return D(SOLO, t, (.3 * sin(d), 2.3, 10.2 - .9 * d), (0, 2.6, 0), foco=9.4 - .9 * d, ab=.5, luz=LUZ, a1=(1, 0, 0, 0), a3=(0, 2.4, t * .1, 1), **NO, tex=[("¿NADIE?", 0, 5.2, .5, .70 * pop(d - .2), 4)], **pibe(0, 2.80, 0, .64, .08 * sin(t * 3), 0, -.8, -.8, (.9 * sin(t * 3), .1), CAB))
        sx, sy = sac(t, e, 7, .08); return D(SOLO, t, (sx, 2.4 + sy, 9.8 - .5 * e), (0, 2.6, 0), foco=9.1, ab=.5, a1=(1, 0, 1, 0), a2=(0, e, 0, 0), a3=(0, 2.6, t * .4, 1), tex=[("¡UNA!", 0, 5.35, .6, .82 * pop(e), 22)], **betty(0, 2.95 + .12 * abs(sin(t * 9)), 0, .64, .08 * sin(t * 6), 0, .7, .4, (0, 0), (ARR[0], (1.45, .1 + .35 * sin(t * 14), .5))))
    if t < E(8):
        d = t - T[7]; e = t - CHOCA; u_ = t - AVION; x = mez(-4.2, -.75, min(1, max(0, (u_ + .75) / (CHOCA - AVION + .75)))); sx, sy = sac(t, e, 4.5, .22)
        return D(NUEVAYORK, t, (-.5 + .25 * d + sx, 2.0 + .1 * d + sy, 10.8 - .25 * d), (.1, 2.75, 0), foco=11.2, ab=.5, luz=OCASO, a0=(x, 3.45 + .10 * sin(t * 5), .06 * sin(t * 4), float(e < .02)), a1=(max(0, e) * .9, 0, 0, 0), tex=[("NUEVA YORK", 0, 5.65, 1., .46 * pop(d) * (u_ < -.3), 4), ("1945", 0, 5.55, 1., .74 * pop(d - 1.0), 22)][(1 if d > 1.0 else 0):])
    if t < E(9):
        d = t - T[8]; e = t - CLAC
        if t < CAE - .1: sx, sy = sac(t, e, 5, .10); return D(CABLES, t, (.3 + sx, 2.6 + sy, 7.6 - .4 * d), (0, 2.6, 0), foco=7.2, ab=.6, luz=LUZ, a1=(0, max(0, e), 0, 0), tex=[("¡CLAC!", 0, 4.6, .9, .50 * pop(e - .1), 3)])
        c = t - CAE; k = min(1, max(0, c / 2.3)); piso = max(1, round(75 - 74 * k ** 1.15)); s1, s2 = temb(t, 1.1)
        return D(CAJA, t, (.4 * sin(c * 2), 2.7, 10.9 - .3 * c), (0, 2.8, 0), foco=10.3, ab=.5, luz=ROJA, a0=(t * 24, s1, .1 + s2, .05 * sin(t * 11)), a1=(0, 1, 1, 1), a3=(0, 0, 0, .3 + .7 * (sin(t * 37) > 0)), tex=[(f"PISO {piso}", 0, 5.45, .9, .60, 22)], **betty(.1 * sin(t * 6), 2.95 + .12 * sin(t * 7), 0, .60, .12 * sin(t * 8), 0, 1., -.7, (0, -.6), mv(ARR, 0, .25 * sin(t * 21))))
    if t < E(10):
        d = t - T[9]; sx, sy = sac(t, d, 6, .10); return D(SOLO, t, (sx, 2.4 + sy, 9.4 - .5 * d), (0, 2.6, 0), foco=8.8, ab=.45, a1=(1, 0, 1, 0), a2=(0, d + .2, 0, 0), a3=(0, 2.6, t * .6, 1), **AM, tex=[("¡VIVE!", 0, 5.3, .7, .72 * pop(d + .05), 3)], **betty(0, 2.95 + .35 * abs(sin(d * 7)), 0, .64, .1 * sin(t * 9), 0, 1., .3, (0, 0), mv(ARR, 0, .2 * sin(t * 18))))
    if t < E(11):
        d = t - T[10]; k = exp(d, .55); h = 1.25 + .75 * cos(d * 6.2) * k + 1.8 * (1 - ss(0, .25, d)); return D(FONDO, t, (.7 * sin(d * .7), 2.4, 10.6 - .1 * d), (0, 2.45, 0), foco=9.9, ab=.5, luz=LUZ, a0=(0, 0, h, .05 * sin(d * 5) * k), a1=(.95 * pop(t - AIRE + .2), 0, 0, 0), tex=[("AIRE", 0, 5.45, .8, .72 * pop(t - AIRE) * (t < RESORTE - .04), 35), ("RESORTE", 0, 5.45, .8, .62 * pop(t - RESORTE), 22)], **betty(0, 2.80 + .10 * sin(d * 6.2) * k, 0, .60, .06 * sin(t * 5), 0, .3 + .5 * abs(sin(t * 5)), -.3, (0, -.6), mv(CAB, 0, .1 * sin(t * 9))))
    if t < E(12):
        d = t - T[11]; q_ = caida(t, d); q_.update(pibe(0, 2.80, 0, .60, .05 * sin(t * 6), 0, .5, -.5, (-.9 if d < .6 else .9 if d < 1.1 else 0, -.7 if d < 1.1 else 0), ((-1.6, -1.3, .5), (1.6, -1.3, .5)))); return D(CAJA, t, (-.3 + .3 * d, 2.7, 10.4 - .9 * d), (0, 2.85, 0), foco=10. - .9 * d, ab=.55, tex=[("¿Y VOS?", 0, 5.4, .7, .66 * pop(d))], **q_)
    if t < E(13):
        d = t - T[12]; k = ss(0, .35, d); s1, s2 = temb(t, .5); tapa = ss(37.75, 38.0, t); sonr = .3
        man = tuple(tuple(np.array(a) * (1 - tapa) + np.array(b) * tapa) for a, b in zip(((-1.5, -2.3, .1), (1.5, -2.3, .1)), ((-.75, .45, 1.0), (.75, .45, 1.0))))
        return D(ACOSTADO, t, (.5 - .5 * d * .4 + s1, 3.6 + s2, 9.6 - .35 * d), (0, 2.75, 0), foco=9.2, ab=.45, a0=(t * 17, 0, 0, 0), a1=(0, 0, .72 + 1.3 * (1 - k) + .03 * sin(t * 23), 0), tex=[("¡ACOSTATE!", 0, 5.25, .5, .50 * pop(d + .02) * (t < BOCA - .04), 22), ("BOCA ARRIBA", 0, 5.25, .5, .45 * pop(t - BOCA) * (t < 37.62), 4), ("TAPATE", 0, 5.25, .5, .54 * pop(t - 37.66), 33)][(0 if t < BOCA - .04 else 1 if t < 37.62 else 2):], **pibe(0, 0, 0, .60, 0, 0, sonr, .1, (.5 * sin(t * 3), .2), man))
    if t < E(14):
        d = t - T[13]; e = d - .12; g = .16 * sin(max(0, e) * 20) * exp(e, 4); sx, sy = sac(t, e, 6, .16)
        return D(ACOSTADO, t, (-.4 + .4 * d + sx, 3.2 + sy, 9.4), (0, 2.55, 0), foco=9., ab=.45, a0=(T[13] * 17, 0, 0, 0), a1=(.95 * pop(d - .35), .10 * exp(e, 4), .72 + g, 0), tex=[("SE REPARTE", 0, 5.1, .5, .50 * pop(d - .35), 33)], **pibe(0, 0, 0, .60, 0, 0, -.2 if d < .8 else .4, -.1, (0, .3), ((-.75, .45, 1.0), (.75, .45, 1.0))))
    if t < E(15):
        d = t - T[14]; e = t - FRENOS; c = t - CABLE; v = 1 - ss(0, .45, e) if e > 0 else 1; off = t * 6 if e < 0 else FRENOS * 6 + .9 * ss(0, .45, e); sx, sy = sac(t, e, 7, .08)
        return D(CAJA, t, (.35 * sin(d) + sx, 2.9 + sy, 11.0 - .2 * d), (0, 3.1, 0), foco=10.5, ab=.5, a0=(off, 0, .15 - .12 * exp(c, 5) * (c > 0), .02 * sin(t * 6) * exp(c, 1.5)), a1=(4 if c < 0 else 1, 1, 1, float(0 < e < .7)), tex=[("¡FRENOS!", 0, 5.75, 1.1, .55 * pop(e) * (c < -.04), 33), ("AGUANTA", 0, 5.65, 1.1, .56 * pop(c), 22)], **pibe(-.62, 2.42, .1, .50, .05 * sin(t * 4), 0, .6 if e < 0 else .3, .1, (.7, 0), ((-1.35, -1.6, .5), (1.12, -2.6, .2))), **betty(.68, 2.42, .1, .50, -.05 * sin(t * 4 + 1), 0, .3, .2, (-.7, 0), (ABA[0], (1.3, -.2 + .2 * sin(t * 7), .5) if c > .3 else ABA[1])))
    d = t - T[15]; e = t - TIRON; osc = ss(45.75, 45.85, t); par = float(sin(t * 33) > -.2) if 45.3 < t < 45.85 else 1.; tir = -.22 * exp(e, 4) * abs(sin(e * 14)) if e > 0 else 0; sx, sy = sac(t, e, 5, .10)
    lz = {k: tuple(np.array(v) * (1 - .72 * osc)) if k in ("kc", "fc") else tuple(np.array(v) * (1 - .3 * osc)) if k == "rc" else v for k, v in LUZ.items()}
    caeya = max(0, t - 47.75); return D(CAJA, t, (.3 * (1 - d / 3) + sx, 2.75 + sy, 10.8 - .3 * min(d, 2.4) + .3 * caeya), (0, 2.8, 0), foco=10.2 - .3 * min(d, 2.4), ab=.55, luz=lz, a0=(48 + caeya * 9, 0, .15 + tir, .03 * sin(t * 9) * (e > 0)), a1=(4 if e < 0 else 1 if t < 47.6 else 0, 1, 1, float(t > 47.6)), a3=(0, 0, 0, par * (1 - osc)), tex=[("¿Y LA LUZ?", 0, 5.5, .9, .50 * pop(t - 45.85) * (e < -.04), 4), ("¡AY!", 0, 5.45, .9, .70 * pop(e), 3)], **pibe(0, 2.80 + .12 * caeya * 3, 0, .60, 0, 0, .15 if osc < .5 else .5 if e < 0 else 1., .2 if osc < .5 else -.6, (0, -.1) if osc < .5 else (.9 * sin(t * 5), .7) if e < 0 else (0, 0), ABA if e < 0 else CAB if t < 47.7 else ARR))

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt; cl = lambda t, g=.9: (pon(p, R.crac(), t, g), pon(p, campana(1400, .25), t, .18))
    def viento(a, b, g=.35): pon(p, soplo(b - a, 250, 1700, .4), a, g); [pon(p, campana(2600 + 500 * (i % 3), .10), a + .16 * i, .05, .5 * (-1) ** i) for i in range(int((b - a) / .16))]
    cl(.02, .5); viento(0, T[1], .22); pon(p, vocecita(620, .4, r, 1.4), 1.18, .16); pon(p, plop(520, .2), SALTAS, .5)
    for i, q in enumerate((TRES, DOS, UNO)): pon(p, campana(R.nota(72 + 4 * i), .6), q, .3); pon(p, tic(True), q, .4)
    viento(T[2], T[3]); pon(p, desliza(300, 900, .2), PUM - .2, .3); R.golpe(p, PUM, .9); pon(p, boing(170, .6), PUM + .05, .5); [pon(p, campana(1700 + 250 * i, .3), PUM + .3 + .09 * i, .08) for i in range(6)]
    viento(T[3], T[5] - 1.4); pon(p, desliza(150, 700, .9), T[3], .22); pon(p, boing(300, .35), RESTA, .35); pon(p, plop(300, .3), RESTA + .35, .5); R.tada(p, T[4], (72, 76, 79), .16); R.golpe(p, CRASH, 1.2); cl(CRASH + .05, 1.)
    pon(p, desliza(900, 200, .4), PEOR - .4, .25); R.golpe(p, PEOR, .9); pon(p, boing(110, .9), PEOR, .6); [pon(p, R.crac(), PEOR + .75 + .12 * i, .3) for i in range(2)]
    pon(p, desliza(300, 150, .7), T[6] + .3, .18); R.tada(p, UNA, (72, 76, 79, 84), .18); pon(p, vocecita(700, .3, r), UNA + .2, .22)
    n = tt(1.5); pon(p, np.tanh(3 * sen_(95 + 14 * n, n)) * np.minimum(1, n / 1.2) * .8, CHOCA - 1.5, .35); R.golpe(p, CHOCA, 1.2); [cl(CLAC + .13 * i, .7) for i in range(4)]; viento(CAE - .1, T[9], .55); pon(p, desliza(900, 130, 2.3), CAE, .22); pon(p, vocecita(720, 1.2, r, 1.3), CAE + .2, .25)
    R.tada(p, T[9], (72, 76, 79, 84), .22); [pon(p, boing(140 + 25 * i, .7), T[10] + .15 + 1.01 * i, .45 / (1 + .4 * i)) for i in range(4)]; pon(p, soplo(1.2, 500, 5000, .4), AIRE, .5); viento(T[11], T[13], .4); pon(p, plop(260, .3), T[11] + .1, .4); pon(p, plop(200, .3), T[12] + .3, .5); pon(p, plop(420, .2), BOCA, .4); pon(p, plop(560, .2), 37.66, .4)
    R.golpe(p, T[13] + .12, .8); [pon(p, campana(R.nota(72 + 2 * i), .3), T[13] + .4 + .07 * i, .13) for i in range(7)]; pon(p, desliza(2200, 700, .6), FRENOS, .22); pon(p, bum(.4, 120, 50), FRENOS + .4, .6); [cl(CABLE + .06 * i, .5) for i in range(3)]; R.tada(p, CABLE + .3, (76, 79, 84), .13)
    [pon(p, tic(i % 2), 45.3 + .11 * i, .3) for i in range(5)]; pon(p, desliza(300, 60, .5), 45.8, .3); pon(p, bum(.7, 90, 35), TIRON, 1.); cl(TIRON, .6); [pon(p, bum(.25, 80, 50), 46.8 + .4 * i, .4) for i in range(2)]; cl(47.62, 1.)
def sen_(f, t): return np.sin(2 * np.pi * np.cumsum(f) / 44100)

if __name__ == "__main__": correr("ascensor", cuadro, FIN, VEL, VOZ, efectos, calla=[(TRES, UNO + .4), (PUM - .3, PUM + .4), (CRASH - .1, CRASH + .6), (CHOCA - .6, T[9]), (45.8, 47.6)])
