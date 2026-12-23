"""Corto 27, "El camaleón no se esconde", en plastilina. Uso: ver plm.py."""
from plm import *
VEL = 1.2; VOZ, T, F, FIN = motor.encadena("camaleon", VEL, .12)
TRES, DOS, UNO, ERROR, NEON = 2.80, 3.51, 4.37, 7.02, 7.90
CUAD, NIAHI, QUIETO, RAMA, PELEA = 13.95, 15.07, 18.62, 19.62, 21.92
AMA, MASAMA, LUCES, RAPIDO = 24.35, 26.10, 28.94, 31.12
MARRON, PERDON, MEIBA, PINTURA, SEPARA, CAMBIA, GRITA = 34.62, 35.24, 36.40, 38.12, 40.96, 41.88, 44.85
SOL = dict(kl=norm((.55, .80, .65)), kc=(1.75, 1.35, .90), fc=(.16, .27, .38), rl=norm((-.75, .5, -.55)), rc=(1.3, 1.0, .6))
SELVA_L = dict(kl=norm((.45, .75, .75)), kc=(1.70, 1.42, .95), fc=(.14, .32, .34), rl=norm((-.75, .5, -.4)), rc=(.8, 1.3, .9))
OSCURO = dict(kl=norm((-.4, .75, .6)), kc=(.75, .70, 1.25), fc=(.22, .12, .42), rl=norm((.75, .35, -.6)), rc=(1.8, .5, 1.3))
# paletas: base, rayas, brillo
VERDE = ((.10, .52, .10), (.03, .33, .10), 0.); RAMITA = ((.27, .30, .08), (.17, .15, .05), 0.); NEONP = ((.02, .62, .66), (.95, .10, .42), .0); NEONX = ((.03, .85, .85), (1., .10, .50), .55)
AMARI = ((.98, .66, .03), (.10, .50, .12), .15); AMARI2 = ((1.05, .80, .05), (.98, .28, .02), .42); MARR = ((.17, .10, .06), (.09, .055, .04), 0.); LIMA = ((.42, .60, .08), (.10, .38, .10), 0.)
NADA = np.zeros((4, 4))
def cha(x, y, z, e, ya=0., bo=0., parp=1., infla=0., ojo=(0, 0), ojo2=None, paso=0., leng=0., cuerpo=1., guantes=0.):
    o2 = ojo if ojo2 is None else ojo2; return np.array([[x, y, z, e], [ya, bo, parp, infla], [*ojo, *o2], [paso, leng, cuerpo, guantes]], float).T
def pal(a, b=None, w=0., cuadros=0.): b = b or a; return np.array([[*a[0], cuadros], [*a[1], w], [*b[0], a[2]], [*b[1], b[2]]], float).T
Z4 = (0., 0., 0., 0.)
def D(gl, t, cam, mir, foc=2.45, A=NADA, B=NADA, pA=None, pB=None, a0=Z4, a1=Z4, a2=Z4, a3=Z4, **k):
    V = pal(VERDE); return dibuja(LIB_C + gl, t, cam, mir, foc, K0=A, K1=B, H0=V if pA is None else pA, H1=V if pB is None else pB, a0=a0, a1=a1, a2=a2, a3=a3, **k)
LIB_C = open(AQ + "/camaleon.glsl").read()
# a0: hojas abiertas, sacudón del señuelo, tamaño de la X, -
SELVA = """float escena(vec3 p){ INI u(d,p.z+4.6,50,p); YA J(follaje(p,-3.5,1.5,1.,52)) J(follaje(p+vec3(.7,.6,0),-2.5,1.75,5.,51))
 J(rama(p,vec3(-4.,1.02,-.3),vec3(4.,1.38,-.3),.20)) J(cama(p,K0,0))
 J(flor(p,vec3(-1.75,2.35,.35),.62,55,.2+.05*sin(t))) J(flor(p,vec3(1.72,3.25,.0),.66,54,.5+.05*sin(t*1.3))) J(flor(p,vec3(-1.05,4.35,-.9),.58,56,.1)) J(flor(p,vec3(1.75,.35,.55),.58,54,.0)) J(flor(p,vec3(-.35,.18,.7),.50,55,.3)) J(flor(p,vec3(.62,4.55,-1.2),.50,55,.7))
 { float s=a0.y; vec3 q=p-vec3(-1.45,3.42+.05*sin(t*22.)*s,.15); q.xy=R(.10*sin(t*19.)*s)*q.xy; float d2=9.; if(length(q)<1.6){ u(d2,espi(vec3(-q.x-.62,q.y+.02,q.z),.36,.11),33,q); vec3 w=q-vec3(.05,.10,0); w.xy=R(1.35)*w.xy; u(d2,hoja(w,.36,.72),51,w); w=q-vec3(.42,.30,.12); w.xy=R(-.6)*w.xy; u(d2,hoja(w,.26,.52),51,w); u(d2,esf(q-vec3(.55,.12,.28),.10),33,q);} else d2=length(q)-1.3; J(d2) }
 for(int i=0;i<7;i++){ float f=float(i); vec3 c=i==6?vec3(1.72,2.12,.75):i==0?vec3(-.55,1.9,.55):i==1?vec3(.12,2.35,.62):i==2?vec3(.55,1.45,.70):i==3?vec3(-.25,1.25,.8):i==4?vec3(1.62,1.35,.6):vec3(-1.35,1.25,.7); float g=i==6?-1.05:i==0?.5:i==1?-.35:i==2?-1.5:i==3?1.7:i==4?-.7:.9; float s=c.x<.1?-1.:1.; vec3 q=p-c-vec3(s*2.7,-.6+.3*f,.5)*a0.x; q.xy=R(g+s*1.1*a0.x+.05*sin(t*1.7+f*2.))*q.xy; float d2=9.; u(d2,hoja(q,.50,.86),mod(f,2.)<.5?51:52,q); J(d2) }
 if(a0.z>.02) J(equis(p-vec3(-1.25,3.45,1.0),.72*a0.z,3)) TER }"""
# lupa de la cuenta regresiva: a2.xy centro, a2.z tamaño
LUPA = SELVA.replace(" TER }", " if(a2.z>.02){ vec3 q=(p-vec3(a2.xy,1.7))/a2.z; float d2=9.; u(d2,torz(q,.80,.10),30,q); u(d2,cap(q,vec3(.62,-.62,0),vec3(1.25,-1.25,0),.15),3,q); J(d2*a2.z) } TER }")
LETRERO = """float escena(vec3 p){ INI u(d,p.z+3.2+.05*vn(p*2.),27,p); YA J(rama(p,vec3(-4.,.95,-.3),vec3(4.,1.15,-.3),.20)) J(cama(p,K0,0))
 { vec3 q=p-vec3(0,2.35,-1.7); vec2 b=abs(q.xy)-vec2(1.85,1.60)+.5; float r=length(max(b,0.))+min(max(b.x,b.y),0.)-.5; float d2=9.; u(d2,length(vec2(r,q.z))-.085,57,q); u(d2,length(vec2(r+.27,q.z))-.055,58,q); J(d2*.9) }
 { vec3 q=p-vec3(0,4.62+.12*sin(t*9.),.1); float d2=9.; if(length(q)<1.4){ vec3 k=vec3(abs(q.x),q.yz); u(d2,min(cap(k,vec3(0,-.60,0),vec3(.50,-.12,0),.13),cap(q,vec3(0,-.5,0),vec3(0,.55,0),.13)),56,q);} else d2=length(q)-1.; J(d2) }
 { vec3 q=p-vec3(0,2.35,-1.5); float s=sign(q.x); q.x=abs(q.x); float y=clamp(floor(q.y/.42+.5),-3.,3.)*.42; J((u(d,9e3,59,q),M=59,L=vec3(y*1.6),esf(q-vec3(2.12,y,0),.11))) } TER }"""
PIBE = """float escena(vec3 p){ INI u(d,rayos(p,-3.),61,p); YA J(persona(p,vec3(0,1.55,0),.95,.05*sin(t*3.),0,vec4(a0.x,a0.y,a0.z,a0.w),1.)) J(cama(p,K0,0)) TER }"""
AJEDREZ = """float peon(vec3 q,int mt){ float B=length(q-vec3(0,.7,0))-1.; if(B>.4) return B; float d=9.; float r=.42-.26*smoothstep(0.,.55,q.y)+.0*q.y; u(d,smin(cil(q-vec3(0,.10,0),.44,.10,.06),max(length(q.xz)-r,abs(q.y-.5)-.5)*.7,.1),mt,q); u(d,cil(q-vec3(0,.98,0),.27,.05,.04),mt,q); u(d,esf(q-vec3(0,1.28,0),.29),mt,q); vec3 k=vec3(abs(q.x),q.yz); u(d,esf(k-vec3(.11,1.32,.24),.095),mt==4?5:4,q); u(d,esf(k-vec3(.11+a0.x*.04,1.32,.31),.05),mt==4?4:5,q); return d; }
float escena(vec3 p){ INI u(d,max(caja(p-vec3(0,-.22,0),vec3(6.,.22,4.8),.05),-9.),60,p); u(d,p.z+7.,16,p); YA J(cama(p,K0,0)) J(peon(p-vec3(-1.9,0,-1.9),5)) J(peon(p-vec3(-.63,.0,-2.85),5)) J(peon(p-vec3(.95,.12*abs(sin(t*6.)),-2.85),4)) J(peon(p-vec3(1.9,0,-1.9),4)) if(a0.z>.02) J(equis(p-vec3(0,1.9,2.),1.25*a0.z,3)) TER }"""
QUIETA = """float escena(vec3 p){ INI u(d,p.z+9.,62,p); YA J(follaje(p-vec3(0,-3.2-.5*sin(p.x),0),-5.5,1.7,2.,52)) J(rama(p,vec3(-4.,.9,-.3),vec3(4.,1.25,-.3),.20)) J(cama(p,K0,0))
 { float d2=9.; vec3 q=p-vec3(1.9,1.15,-.3); q.xy=R(-.7)*q.xy; J(rama(q,vec3(0),vec3(0,1.6,0),.09)) vec3 w=q-vec3(.25,1.6,0); w.xy=R(-.9)*w.xy; u(d2,hoja(w,.26,.5),51,w); w=p-vec3(-2.0,1.5,-.2); w.xy=R(.5)*w.xy; u(d2,hoja(w,.26,.52),51,w); J(d2) }
 if(a0.x>.02){ float e=a0.x*.8; vec3 q=(p-vec3(-.1,3.30+a0.y,-.3))/e; float d2=9.; if(length(q)<1.7){ float s=sign(q.z-0.); vec3 k=vec3(q.xy,abs(q.z)); u(d2,smin(eli(q,vec3(.60,.48,.46)),esf(q-vec3(.42,.42,0),.36),.15),3,q); u(d2,eli(q-vec3(.1,-.14,0),vec3(.45,.36,.42)),4,q); u(d2,cap2(q,vec3(.70,.42,0),vec3(1.02,.36+.0*a0.z,0),.13,.02),7,q); u(d2,esf(k-vec3(.52,.50,.28),.10),4,q); u(d2,esf(k-vec3(.55,.50,.35),.055),5,q); vec3 w=k-vec3(-.12,.08,.42); w.yz=R(a0.z)*w.yz; u(d2,eli(w,vec3(.42,.22,.10)),32,q); u(d2,cap2(q,vec3(-.45,.05,0),vec3(-1.05,.28,0),.18,.09),32,q); u(d2,cap(k,vec3(.05,-.4,.15),vec3(.08,-.72,.15),.045),7,q);} else d2=length(q)-1.3; J(d2*e*.9) } TER }"""
RING = """float escena(vec3 p){ INI u(d,rayos(p,-4.),61,p); u(d,p.y-.10+.03*vn(p*3.),35,p); for(int i=0;i<3;i++){ float y=1.05+.62*float(i); u(d,cap(p,vec3(-5.,y,-2.4),vec3(5.,y,-2.4),.075),i==1?4:3,p); } vec3 q=vec3(abs(p.x)-2.45,p.y,p.z+2.4); u(d,cap(q,vec3(0,0,0),vec3(0,2.6,0),.17),30,q); YA J(cama(p,K0,0)) J(cama(p,K1,1))
 if(a0.x>.02){ vec3 k=(p-vec3(0,4.05,.3))/a0.x; float d2=9.; if(length(k)<1.5){ u(d2,max(eli(k-vec3(0,-.3,0),vec3(.62,.80,.62)),-k.y-.3),30,k); u(d2,cil(k-vec3(0,-.32,0),.70,.07,.05),30,k); u(d2,esf(k-vec3(.12*sin(t*40.),-.52,0),.17),10,k); u(d2,esf(k-vec3(0,.58,0),.12),10,k);} else d2=length(k)-1.2; J(d2*a0.x) } TER }"""
DUELO = """float escena(vec3 p){ INI u(d,p.z+4.6,50,p); YA J(follaje(p,-3.5,1.5,1.,52)) J(follaje(p+vec3(.7,.6,0),-2.5,1.75,5.,51)) J(rama(p,vec3(-4.,a0.x,-.3),vec3(4.,a0.x+a0.y,-.3),.20)) J(cama(p,K0,0)) J(cama(p,K1,1)) TER }"""
LUCESE = """float escena(vec3 p){ INI u(d,p.z+4.-.04*vn(p*2.),27,p); { vec2 b=floor(p.xy/.9+.5); vec3 q=p-vec3(b*.9,-3.9); u(d,caja(q,vec3(.36,.36,.12),.07),h1(vec3(b,floor(t*4.)))>.72?(h1(vec3(b,2.))>.5?57:58):5,q); } YA J(rama(p,vec3(-4.,1.0,-.3),vec3(4.,1.0,-.3),.20)) J(cama(p,K0,0)) J(cama(p,K1,1))
 { vec3 q=p-vec3(0,4.05,-.6); float d2=9.; u(d2,cap(q,vec3(0,.4,0),vec3(0,5.,0),.04),10,q); if(length(q)<1.){ vec3 k=q; k.xz=R(t*1.5)*k.xz; vec2 a=vec2(atan(k.x,k.z),asin(clamp(k.y/length(k),-1.,1.)))*2.2; d2=min(d2,esf(k,.62)-.05*smoothstep(.45,.25,max(abs(fract(a.x)-.5),abs(fract(a.y)-.5)))); M=mod(floor(a.x)+floor(a.y),3.)<.5?58:10; L=k; d2*=.8;} else d2=min(d2,length(q)-.75); J(d2) } TER }"""
# a0.xy: cuánto se llenó cada barra; a0.z: corona
BARRAS = """float barra(vec3 q,float k,int mt){ float d=9.; u(d,caja(q,vec3(.98,.26,.16),.14),5,q); float w=.88*k; if(k>.03) u(d,caja(q-vec3(-.88+w,0,.10),vec3(w,.17,.16),.12),mt,q); return d; }
float escena(vec3 p){ INI u(d,rayos(p,-4.),61,p); u(d,p.y-.75-.04*vn(p*3.),27,p); YA J(cama(p,K0,0)) J(cama(p,K1,1)) J(barra(p-vec3(-1.12,4.35,.3),a0.x,30)) J(barra(p-vec3(1.12,4.35,.3),a0.y,30))
 if(a0.z>.02){ vec3 k=(p-a2.xyz)/a0.z; float d2=9.; if(length(k)<1.){ float a=atan(k.x,k.z); float n=floor(a*6./6.28318+.5)*6.28318/6.; u(d2,max(abs(length(k.xz)-.40)-.05,abs(k.y)-.16)*.8,30,k); vec3 z=k; z.xz=R(-n)*z.xz; vec3 w=vec3(sin(n)*.40,0,cos(n)*.40); u(d2,cap2(k,w+vec3(0,.10,0),w*1.1+vec3(0,.44,0),.13,.03)*.9,30,k); u(d2,esf(k-w*1.12-vec3(0,.48,0),.075),3,k);} else d2=length(k)-.75; J(d2*a0.z) } TER }"""
APAGA = """float escena(vec3 p){ INI u(d,p.z+4.6,50,p); YA J(follaje(p,-3.5,1.5,1.,52)) J(follaje(p+vec3(.7,.6,0),-2.5,1.75,5.,51)) J(rama(p,vec3(-5.,1.0,-.3),vec3(5.,1.0,-.3),.20)) J(cama(p,K0,0)) J(cama(p,K1,1))
 if(a0.x>.02) for(int i=0;i<3;i++){ float f=float(i); float k=fract(t*.8+f*.33); J((M=35,L=p,smin(esf(p-a2.xyz-vec3(.25*(f-1.),-.7*k,0),.11*a0.x),cap2(p-a2.xyz-vec3(.25*(f-1.),-.7*k,0),vec3(0),vec3(0,.24,0),.07*a0.x,.01),.04))) } TER }"""
PINTA = """float escena(vec3 p){ INI u(d,rayos(p,-3.5),61,p); u(d,p.y-.72-.03*vn(p*3.),4,p); YA J(cama(p,K0,0))
 { vec3 q=p-vec3(1.35,.72,1.5); float d2=9.; u(d2,max(cil(q-vec3(0,.45,0),.46+.08*q.y,.45,.05),-cil(q-vec3(0,.8,0),.38,.4,.03)),10,q); u(d2,cil(q-vec3(0,.72,0),.42,.05,.03),30,q); for(int i=0;i<4;i++){ float f=float(i); u(d2,cap(q,vec3(-.42+.22*f,.86,.36-.06*abs(f-1.5)),vec3(-.42+.22*f,.60-.22*fract(f*.6),.44-.06*abs(f-1.5)),.09),30,q); } J(d2*.9) }
 { vec3 q=p-a2.xyz; q.xy=R(a2.w)*q.xy; float d2=9.; u(d2,cap2(q,vec3(0,.9,0),vec3(0,2.6,0),.13,.10),15,q.yxz); u(d2,cil(q-vec3(0,.72,0),.21,.18,.04),10,q); u(d2,eli(q-vec3(0,.28,0),vec3(.24,.46,.17)),30,q); J(d2*.9) }
 if(a0.x>.02) J(equis(p-vec3(0,2.6,2.3),1.35*a0.x,3)) TER }"""
# a0.x separación, a0.y largo del rayo que vuelve; a1 color que devuelven
CRIST = """float escena(vec3 p){ INI u(d,p.z+3.-.10*vn(p*1.3)-.25*smoothstep(.5,.2,length(fract(p.xy*.55)-.5)),65,p); YA
 { vec3 q=p-vec3(0,1.75,-.6); float s=a0.x; vec3 n=vec3(clamp(floor(q.x/s+.5),-2.,2.),clamp(floor(q.y/s+.5),-2.,2.),clamp(floor(q.z/s+.5),-1.,0.)); q-=n*s; q.y-=.03*sin(t*4.+n.x*2.+n.y); q.xz=R(.5+.12*sin(t*2.+n.x))*q.xz; q.xy=R(.785)*q.xy; J((M=63,L=q,caja(q,vec3(.20,.20,.20),.05)*.85)) }
 { float k=a0.z; J((M=64,L=p,cap(p,vec3(-3.4,6.2,1.6),mix(vec3(-3.4,6.2,1.6),vec3(-.35,2.6,.35),k),.12))) if(a0.y>.02){ vec3 a=vec3(-.35,2.6,.35),b=mix(a,vec3(3.4,6.0,1.6),a0.y); J((M=63,L=p,cap(p,a,b,.17))) } } TER }"""
GRITO = """float escena(vec3 p){ INI u(d,rayos(p,-4.5),61,p); YA J(rama(p,vec3(-4.,.75,-.6),vec3(4.,.75,-.6),.20)) J(cama(p,K0,0))
 if(a0.x>.02) for(int i=0;i<3;i++){ float f=fract(t*1.6+float(i)/3.); vec3 q=p-a2.xyz-normalize(vec3(.75,.08,.65))*(.2+1.7*f); q.xz=R(-.72)*q.xz; float r=.3+1.0*f; J((M=30,L=q,(length(vec2(length(q.yz)-r,q.x))-.09*(1.2-f))*.8)) } TER }"""

def selva(t, abre=0., sac_=0., x=0., lupa=(0, 0, 0), cam=(0, 2.45, 10.2), mir=(0, 2.45, 0), parp=1., p=NEONP, foc=2.45, ojo=None, tex=(), bo=0.):
    ojo = ojo or (.5 * sin(t * 1.1), .1); return D(SELVA if lupa[2] < .02 else LUPA, t, cam, mir, foc, foco=math.dist(cam, (0, 2, .4)), ab=.35, luz=SELVA_L, A=cha(.10, 1.20, -.35, .78, .10, bo, parp, .1, ojo=ojo), pA=pal(p), a0=(abre, sac_, x, 0), a2=(*lupa, 0), tex=tex)

def cuadro(t):
    E = lambda i: T[i] - .06
    if t < E(1): return selva(t, cam=(.45 * sin(t * .8 + .1), 2.45, 10.6 - .25 * t), parp=ss(1.2, 1.35, t) * (1 - ss(1.75, 1.9, t)), tex=[("¿LO VES?", 0, 5.55, 1., .66 * pop(t - 2.12))])
    if t < E(2):
        n = ("3", TRES, 33) if t < DOS else ("2", DOS, 22) if t < UNO else ("1", UNO, 3); d = t - T[1]; P = [(-1.2, 3.4), (1.5, 1.0), (-.3, 4.2), (-.9, 1.4)]; u_ = d * 1.7; i = min(2, int(u_)); k = ss(.25, .8, u_ - i); lx, ly = (mez(P[i][j], P[i + 1][j], k) for j in (0, 1)); sx, sy = sac(t, t - n[1], 9, .06)
        return selva(t, cam=(sx + .3 * sin(t * .8), 2.45 + sy, 9.95), sac_=float(2.9 < t < 3.4), parp=.9 * ss(3.7, 3.8, t) * (1 - ss(4.15, 4.25, t)), lupa=(lx, ly, .62 * pop(d - .05)), tex=[(n[0], 0, 5.35, 1.3, .85 * pop(t - n[1], 14), n[2])])
    if t < NEON - .08:
        d = t - T[2]; e = t - ERROR; k = ss(0, .9, d) * (1 - ss(-.02, .5, e - .45) * .0); sx, sy = sac(t, e, 7, .12); return selva(t, sac_=float(d < .5 or (0 < e < .4)), x=pop(e), cam=(mez(0, -.85, k) + sx, mez(2.45, 3.2, k) + sy, mez(9.9, 7.0, k)), mir=(mez(0, -.75, k), mez(2.45, 3.25, k), 0), foc=2.35, parp=0., tex=[("¿ESTE?", -.75, 4.75, .8, .44 * pop(d - .3) * (e < -.04), 4), ("¡ERROR!", -.75, 4.75, .9, .41 * pop(e), 3)])
    if t < NEON + .75:
        e = t - NEON; k = ss(-.05, .55, e); return selva(t, abre=k * 1.1, parp=k, cam=(0, 2.45, 9.9 - .7 * k), p=NEONX if e > .25 else NEONP, ojo=(.3, .1), bo=.4 * k)
    if t < E(3):
        d = t - NEON - .75; sx, sy = sac(t, d, 6, .12); return D(LETRERO, t, (.5 * sin(d) + sx, 2.4 + sy, 10.0 - .3 * d), (0, 2.75, 0), 2.45, foco=9.2, ab=.35, luz=OSCURO, A=cha(-.05, 1.12, -.2, .74, .16, .30 + .25 * abs(sin(t * 8)), 1., .3 + .2 * sin(t * 6), ojo=(.9 * sin(t * 4), .2)), pA=pal(NEONX), tex=[("ACÁ ESTOY", 0, 5.55, .6, .62 * pop(d - .1), 58)])
    if t < E(4):
        d = t - T[3]; return D(PIBE, t, (.3 * sin(d * 1.3), 2.6, 10.0 - .4 * d), (0, 2.7, 0), 2.45, foco=8.6, ab=.4, luz=SOL, pared=VIOL, A=cha(.25, 2.62 + .05 * abs(sin(t * 6)), .25, .60, .35, 0., .8, 0., ojo=(.6 * sin(t * 3), -.9)), pA=pal(VERDE), a0=(-.5 if d < .5 else .25 + .2 * sin(t * 14), .5, .1, .95), a3=(0, 2.4, t * .1, 0), tex=[("¿Y EL CAMUFLAJE?", 0, 5.35, .9, .48 * pop(d - .55), 22)])
    if t < E(5):
        d = t - T[4]; c = t - CUAD; e = t - NIAHI; ya = .25 + (.35 * sin((t - NIAHI) * 16) * exp(e, 3)); k = ss(0, .3, c) * (1 - ss(-.05, .05, e)); y = max(0., 3.4 * (1 - (d / .35) ** 2)) if d < .35 else 0.; sx, sy = sac(t, max(d - .35, 0) if e < 0 else e, 7, .10)
        return D(AJEDREZ, t, (.4 - .3 * d + sx, 4.0 + sy, 9.8 - .25 * d), (0, 1.9, 0), 2.4, foco=9., ab=.4, luz=SOL, pared=ROSA, A=cha(.05, y, .3, .80, ya, 0. if e < 0 else .5, 1. if e < 0 else .62, .55 * k, ojo=(.2, -.6) if c < 0 else (.8 * sin(t * 9), .5) if e < 0 else (.1, .1)), pA=pal(VERDE, cuadros=k), a0=(sin(t * 5), 0, 0, 0), tex=[("¿A CUADRITOS?", 0, 4.75, .2, .56 * pop(c) * (e < -.04), 4), ("¡NI AHÍ!", 0, 4.75, .2, .62 * pop(e), 3)])
    if t < E(6):
        d = t - T[5]; e = t - QUIETO; b = t - 19.05; mv = 1 - ss(-.15, .1, e); cae = ss(0, .55, b); r = t - RAMA; ck = 1 - .95 * (abs(r - .22) < .05)
        return D(QUIETA, t, (-.5 + .25 * d, 2.3, 10.2 - .32 * d), (0, 2.6, 0), 2.45, foco=9.4, ab=.4, luz=SOL, A=cha(-.05 + .10 * sin(t * 7) * mv, 1.12, -.3, .80, .05, 0., ck * (.75 if e > 0 else 1.), 0., ojo=(.7 * sin(t * 4), .1) if e < 0 else (.15, 0) if r < 0 else (-.25, 1.1), paso=t * 7 * (mv > .5)), pA=pal(LIMA, RAMITA, ss(.7, 1.9, d)), a0=(ss(0, .1, b), 2.6 * (1 - cae) + .05 * abs(sin(t * 8)) * (cae >= 1), .15 + 1.1 * abs(sin(t * 24)) * (cae < 1), 0), tex=[("CASI NADA", 0, 5.4, .3, .64 * pop(d - .8) * (e < -.04), 4), ("MODO RAMA", 0, 5.4, .3, .64 * pop(e))])
    if t < E(7):
        d = t - T[6]; e = t - PELEA
        if e < 0: return D(PIBE.replace("J(persona(p,vec3(0,1.55,0),.95,.05*sin(t*3.),0,vec4(a0.x,a0.y,a0.z,a0.w),1.))", "J(rama(p,vec3(-4.,.75,-.5),vec3(4.,.75,-.5),.2))"), t, (0, 2.5, 9.6 - .9 * d), (.25, 2.55, 0), 2.45, foco=7.8, ab=.4, luz=SOL, pared=VERD, A=cha(-.55, .80, -.6, 1.12, .75, 0., 1., 0., ojo=(.55 * sin(t * 5), .5), ojo2=(-.9 * sin(t * 3.1), -.5)), pA=pal(LIMA), a3=(0, 2.4, t * .1, 0), tex=[("¿PARA QUÉ?", 0, 5.4, .4, .62 * pop(d - .25), 4)])
        sx, sy = sac(t, e, 6, .13); b = .10 * abs(sin(t * 11)); return D(RING, t, (sx, 2.4 + sy, 10.2 - .4 * e), (0, 2.6, 0), 2.45, foco=9.3, ab=.4, luz=SOL, pared=ROSA, A=cha(-1.72, .12 + b, 0, .66, .72, .2, .62, .3, ojo=(.7, 0), guantes=1.), B=cha(1.72, .12 + .10 - b, 0, .66, pi - .72, .2, .62, .3, ojo=(.7, 0), guantes=1.), pA=pal(LIMA), pB=pal(VERDE), a0=(pop(e) * .8, 0, 0, 0), a3=(0, 2.4, t * .3, 0), tex=[("¡PARA PELEAR!", 0, 5.35, .4, .56 * pop(e), 22)])
    if t < E(9):       # el duelo: primero uno, después el otro
        d = t - T[7]; wa = ss(AMA, AMA + .75, t); wb = ss(MASAMA - .1, MASAMA + .45, t); x = 3.0 - 1.30 * ss(0, .9, d); an = 1 - ss(.8, .95, d); e2 = t - T[8]; foA = ss(AMA - .25, AMA + .1, t) * (1 - ss(-.1, .15, e2)); foB = ss(-.1, .15, e2); cx = -.55 * foA + .55 * foB; z = max(foA, foB); im = max(0, t - MASAMA) if foB else max(0, t - 25.02); sx, sy = sac(t, im, 6, .08)
        return D(DUELO, t, (cx + sx, 2.45 + sy, 10.2 - 1.2 * z), (cx, 2.45, 0), 2.45, foco=9.4 - 1.1 * z, ab=.35, luz=SELVA_L, A=cha(-x, 1.20, -.1, .68, .72, .5 * wa * abs(sin(t * 7)), .7, .8 * wa, ojo=(.8, 0), paso=d * 12 * (an > 0)), B=cha(x, 1.20, -.1, .68, pi - .72, (.5 * wb * abs(sin(t * 8)) + .25 * wa * (1 - wb)), .7 if wb or not wa else 1., 1.0 * wb, ojo=(.8, 0), paso=d * 12 * (an > 0) + .3 * (an > 0)), pA=pal(LIMA, AMARI, wa), pB=pal(VERDE, AMARI2, wb), a0=(1., 0, 0, 0),
                 tex=[("¡AMARILLO!", cx, 4.95, .3, .60 * pop(t - 25.0) * (t < E(8) + .3), 22), ("¡MÁS!", cx, 4.95, .3, .70 * pop(t - MASAMA), 30)])
    if t < E(10):
        d = t - T[9]; e = t - LUCES; f = lambda q: .5 + .5 * sin(t * 9 + q); g = float(e > 0); pa = lambda P, q: pal((P[0], P[1], .12 + (.5 * f(q) if g else .2))); s = .05 * sin(t * 10)
        return D(LUCESE, t, (.6 * sin(d * .8 - .6), 2.4, 10.4 - .25 * d), (0, 2.55, 0), 2.45, foco=9.6, ab=.35, luz=OSCURO, A=cha(-1.72 + s, 1.18, -.1, .67, .72, .3 * f(0), .7, .6 + .4 * f(0), ojo=(.8, 0)), B=cha(1.72 - s, 1.18, -.1, .67, pi - .72, .3 * f(3), .7, .6 + .4 * f(3), ojo=(.8, 0)), pA=pa(AMARI, 0), pB=pa(AMARI2, 3), tex=[("GOLPES: 0", 0, 5.4, .3, .62 * pop(d - .1) * (e < -.04), 4), ("¡PELEA DE LUCES!", 0, 5.4, .3, .50 * pop(e), 22)])
    if t < E(11):
        d = t - T[10]; e = t - RAPIDO; ka = ss(.0, .85, e); kb = .36 * ss(.0, 1.6, e); c = pop(e - .95); return D(BARRAS, t, (.2 * sin(d), 2.5, 10.2 - .2 * d), (0, 2.75, 0), 2.45, foco=9.4, ab=.4, luz=SOL, pared=AZUL, A=cha(-1.72, .80 + .12 * abs(sin(t * 10)) * (c > .5), 0, .66, .72, .6 * (c > .5), .8, .9 * ka, ojo=(.6, 0) if c < .5 else (0, .2)), B=cha(1.72, .80, 0, .66, pi - .72, .0, .75 if c < .5 else 1., .5 * kb, ojo=(.8, .1)), pA=pal(LIMA, AMARI2, ka), pB=pal(VERDE, AMARI, kb), a0=(.03 + .97 * ka, .03 + .97 * kb, .62 * c, 0), a2=(-1.10, 2.88 + .12 * abs(sin(t * 10)) * (c > .5), .60, 0), a3=(0, 2.4, t * .1, 0), tex=[("¿QUIÉN GANA?", 0, 5.4, .3, .58 * pop(d - .1) * (e < -.04), 4), ("EL MÁS RÁPIDO", 0, 5.4, .3, .54 * pop(e))])
    if t < E(12):
        d = t - T[11]; m = t - MARRON; p = t - PERDON; g = ss(36.0, 36.45, t); w = ss(.45, 1.6, d); xi = 1.2 + 1.7 * ss(MEIBA - .1, E(12) + .35, t); s = 1. if m < .1 else 1 - .10 * ss(.1, .4, m); ya = pi - .5 + g * (pi + .2 - pi + .3) - g * (pi - .5) * 1.0 - 0.
        return D(APAGA, t, (.3 - .1 * d, 2.35, 9.6), (.25, 2.4, 0), 2.45, foco=8.8, ab=.35, luz=SELVA_L, A=cha(-2.95, 1.18, -.2, .80, .4, .35 * abs(sin(t * 8)) * (m < 0), .7, .9, ojo=(.8, 0)), B=cha(xi, 1.18, .0, .86 * s, ya, .12 * (p > 0) * abs(sin(t * 12)), mez(1., .60, ss(0, .4, m)), .5 * (1 - w), ojo=(.7, .1) if m < 0 else (.3, -.8) if p < 0 else (.1, .3), paso=t * 12 * (t > MEIBA - .1)), pA=pal(AMARI2), pB=pal(AMARI, MARR, w), a0=(ss(.1, .3, p) * (t < 36.05), 0, 0, 0), a2=(.15, 3.35, .9, 0),
                 tex=[("MARRÓN", 0, 5.2, .2, .58 * pop(m) * (t < 35.8), 53), ("PERDÓN...", 0, 5.2, .2, .62 * pop(t - 35.84) * (t < MEIBA - .04), 4), ("YA ME IBA", 0, 5.2, .2, .62 * pop(t - MEIBA), 4)])
    if t < E(13):
        d = t - T[12]; e = t - PINTURA; b = sin(t * 9); sx, sy = sac(t, e, 7, .12); return D(PINTA, t, (sx, 2.5 + sy, 10. - .3 * d), (0, 2.65, 0), 2.45, foco=9.2 if e < 0 else 7.8, ab=.35, luz=SOL, pared=VERD, A=cha(-.1, .78, 0, .80, .2, 0., 1. if e < 0 else .6, .2, ojo=(-.3 + .3 * b, .9)), pA=pal(VERDE, AMARI, .42 + .12 * ss(0, 1., d)), a0=(pop(e), 0, 0, 0), a2=(-.15 + .45 * b, 2.35 + .12 * abs(b), .55, -.35 + .15 * b), a3=(0, 2.4, t * .1, 0), tex=[("¿CÓMO LO HACE?", 0, 5.45, .3, .52 * pop(d - .05) * (e < -.04), 4), ("NO ES PINTURA", 0, 5.45, .3, .54 * pop(e), 3)])
    if t < E(14):
        d = t - T[13]; e = t - SEPARA; k = ss(0, .75, e); c = ss(.45, 1.05, e)
        if d < .75: z = ss(0, .75, d); return D(PINTA.replace("vec3 q=p-a2.xyz;", "vec3 q=p-vec3(0,40,0);").replace("vec3 q=p-vec3(1.35,.72,1.5);", "vec3 q=p-vec3(0,40,0);"), t, (-.15 * z, 2.5 - .7 * z, 9.4 - 7.3 * z), (-.15 * z, 2.65 - .85 * z, 0), 2.45, foco=9. - 7.2 * z, ab=.35, luz=SOL, pared=VERD, A=cha(-.1, .78, 0, .80, .2 * (1 - z), 0., 1., .2, ojo=(.2, -.4)), pA=pal(VERDE), a3=(0, 2.4, t * .1, 0))
        az, am = np.array((.05, .42, 1.)), np.array((1., .70, .04)); ve = np.array((.10, .75, .35)); q = az * (1 - 2 * c) + ve * 2 * c if c < .5 else ve * (2 - 2 * c) + am * (2 * c - 1); f = np.array((.03, .30, .12)) * (1 - c) + np.array((.42, .13, .03)) * c; r = ss(.85, 1.2, d)
        return D(CRIST, t, (.8 * sin(d * .7 - 1.2), 2.4, 9.8 - .25 * d), (0, 2.45, 0), 2.45, foco=9.4, ab=.35, luz=SOL, a0=(mez(.50, .86, k) + .03 * sin(max(0, e) * 14) * exp(e, 3), ss(1.15, 1.5, d), r, 0), a1=(*q, .28 + .1 * r), a2=(*f, 0), tex=[("CRISTALITOS", 0, 5.3, .4, .56 * pop(d - .85) * (e < -.04), 4), ("SEPARADOS", 0, 5.3, .4, .58 * pop(e + .02) * (t < CAMBIA - .04), 4), ("¡OTRO COLOR!", 0, 5.3, .4, .56 * pop(t - CAMBIA), 22)])
    if t < E(15):
        d = t - T[14]; e = t - GRITA; k = ss(-.1, .12, e); sx, sy = sac(t, e, 3, .16); n = ss(43.95, 44.3, t)
        return D(GRITO, t, (sx, 2.4 + sy, 9.8 - .5 * d - .8 * k), (.05, 2.6, 0), 2.45, foco=7.8 - .8 * k, ab=.35, luz=SOL, pared=VIOL if e < 0 else ROSA, A=cha(-1.35, .82, -.6, .92, .72, mez(.05, 1.0 + .12 * sin(t * 40), k), mez(.8, 1., k), .3 + .6 * k, ojo=(.8 * sin(t * 4) * (1 - k), .1), ojo2=(-.6 * sin(t * 3) * (1 - k), .1)), pA=pal(VERDE, NEONX, ss(.6, 1.5, d)), a0=(k, 0, 0, 0), a2=(.35, 2.05, .8, 0), a3=(0, 2.4, t * (.1 if e < 0 else .8), 0), tex=[("¿ESCONDERSE?", 0, 5.4, .4, .56 * pop(d - .6) * (e < -.04), 4), ("¡¡EEEH!!", 0, 4.75, .4, .52 * pop(e), 22)])
    d = t - T[15]; k = 1 - ss(.15, .85, d); t0 = t - FIN     # las hojas se cierran y queda la imagen del comienzo
    return selva(t0 if k < 1 else t0, abre=1.1 * k, parp=k, p=NEONX if k > .6 else NEONP, cam=(.45 * sin(t0 * .8 + .1), 2.45, 10.6 - .25 * t0 - .5 * k), bo=.3 * k, ojo=None if k < .5 else (.1, .1))

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt, nota = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt, R.nota
    hojas = lambda t, g=.5: [pon(p, soplo(.35, 1500, 7000, .4), t + .09 * i, g * .5, .4 * (-1) ** i) for i in range(3)]
    zum = lambda t, d=.6, g=.25, f=300: (pon(p, desliza(f, f * 4, d), t, g), [pon(p, campana(nota(76 + 3 * i), .5), t + d * i / 5, .09) for i in range(5)])
    def neon(d): x = tt(d); return (np.sign(np.sin(2 * np.pi * 100 * x)) * .4 + np.sin(2 * np.pi * 200 * x)) * np.minimum(1, x / .02) * np.minimum(1, (d - x) / .1)
    [pon(p, desliza(nota(88 + a), nota(91 + a), .10), .3 + .42 * i, .06, .5 * (-1) ** i) for i, a in enumerate((0, 3, 0, 5))]; hojas(.05, .3); pon(p, plop(520, .2), 2.12, .5)
    for i, q in enumerate((TRES, DOS, UNO)): pon(p, campana(nota(72 + 4 * i), .6), q, .3); pon(p, tic(True), q, .4)
    hojas(T[2] + .1, .4); pon(p, plop(420, .2), T[2] + .3, .4); R.golpe(p, ERROR, .7); pon(p, desliza(300, 110, .5), ERROR + .05, .3); hojas(NEON - .05, 1.); zum(NEON + .15, .5); a = NEON + .75; pon(p, neon(T[3] - a - .1), a, .07); R.tada(p, a + .05, (72, 76, 79, 84), .16)
    pon(p, boing(230, .5), T[3] + .1, .3); pon(p, plop(300, .25), T[3] + .55, .45); pon(p, desliza(1200, 300, .3), T[4], .15); pon(p, bum(.4, 130, 50), T[4] + .35, .8); zum(CUAD, .3, .15, 400); R.golpe(p, NIAHI, .6); pon(p, vocecita(330, .4, r, .8), NIAHI + .1, .3)
    R.pasos(p, T[5] + .1, 9, .2, .2); pon(p, bum(.3, 120, 60), QUIETO, .6); [pon(p, soplo(.12, 700, 3000, .3), 19.05 + .1 * i, .35) for i in range(5)]; [pon(p, desliza(2200 + 300 * (i % 2), 3000, .09), 19.62 + .11 * i, .10) for i in range(4)]
    pon(p, boing(300, .5), T[6] + .2, .3); [pon(p, campana(1050, 1.1), PELEA - .02 + .2 * i, .35) for i in range(3)]; pon(p, bum(.8, 110, 35), PELEA, .9)
    R.pasos(p, T[7], 6, .15, .3); zum(AMA, .7, .28, 260); pon(p, bum(.6, 120, 40), 25.0, .7); zum(MASAMA - .1, .5, .34, 380); R.golpe(p, MASAMA + .05, .6)
    [pon(p, bum(.22, 140, 50), LUCES + .25 * i, .7) for i in range(5)]; [pon(p, campana(nota(m), .25), LUCES + .125 * i, .12, .5 * (-1) ** i) for i, m in enumerate((72, 79, 76, 84, 72, 79, 76, 84, 88))]; pon(p, plop(260, .3), T[9] + .1, .5)
    pon(p, desliza(220, 1400, .85), RAPIDO, .22); R.tada(p, RAPIDO + .95, (72, 76, 79, 84), .2); pon(p, desliza(700, 70, 1.3), T[11] + .45, .28); pon(p, bum(.5, 90, 35), MARRON, .7); pon(p, vocecita(480, .35, r, .75), PERDON - .02, .2); pon(p, vocecita(420, .4, r, .7), 36.05, .16); R.pasos(p, MEIBA, 5, .13, .3)
    [pon(p, soplo(.16, 600, 2400, .4), T[12] + .05 + .17 * i, .35) for i in range(5)]; R.golpe(p, PINTURA, .7); pon(p, soplo(.75, 300, 5000, .5), T[13], .6); [pon(p, campana(1500 + 240 * i, .5), T[13] + .8 + .07 * i, .11) for i in range(6)]
    pon(p, desliza(300, 900, .7), SEPARA, .22); [pon(p, campana(nota(84 + 2 * i), .5), SEPARA + .08 * i, .10) for i in range(8)]; R.tada(p, CAMBIA, (76, 79, 84), .18); zum(T[14] + .6, .8, .2); [pon(p, vocecita(f, .8, r, 1.25), GRITA, .35) for f in (520, 640)]; R.golpe(p, GRITA, .8); hojas(T[15] + .15, .9); pon(p, plop(600, .15), T[15] + .9, .35)

if __name__ == "__main__": correr("camaleon", cuadro, FIN, VEL, VOZ, efectos, calla=[(TRES, UNO + .4), (ERROR - .3, ERROR + .3), (QUIETO, 19.05), (MARRON, MEIBA), (GRITA - .3, GRITA + .5)])
