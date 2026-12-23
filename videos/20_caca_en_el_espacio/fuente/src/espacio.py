"""Video 20: cómo se hace caca en el espacio. Piezas en espacio_glsl.py; uso general en ../LEEME.md de la base."""
from plm import *
from espacio_glsl import BASE
VEL = 1.15; VOZ, T, F, FIN = motor.encadena("espacio", VEL, .12)
def g(i, r): return T[i] + (r - VOZ[i][1]) / VEL                 # segundo de la grabación -> segundo del video
# anclas (número de palabra, segundo de la grabación) donde la voz retoma tras una pausa: subtítulos clavados
ANC = {0: [(6, 2.22)], 1: [(2, 4.98)], 2: [(2, 7.60), (4, 8.48), (7, 9.52), (8, 10.54)], 3: [(9, 16.08)], 4: [(2, 19.06), (6, 20.96), (10, 22.74)], 5: [(1, 25.14), (2, 26.18)], 6: [(2, 29.0), (4, 29.72)], 7: [(2, 32.60), (6, 34.0)], 9: [(3, 41.06)], 10: [(2, 44.04)], 11: [(2, 47.98)], 12: [(2, 51.16)], 14: [(2, 58.88), (4, 59.76), (9, 61.12)], 16: [(6, 69.12)]}
PA = dict(q=g(0, 2.22), adonde=g(1, 4.98), flota=g(2, 9.52), lado=g(2, 10.54), queda=g(2, 8.48), bolsa=g(3, 14.3), pega=g(3, 16.08), desi=g(4, 19.06), amasa=g(4, 20.96), mano=g(4, 22.74), am2=g(5, 25.14), serio=g(5, 26.18), escapa=g(6, 29.72), a69=g(7, 32.6), avisa=g(7, 34.0), hay=g(8, 37.4), mia=g(9, 41.06), nunca=g(10, 44.04), aspira=g(11, 47.98), diez=g(12, 51.9), pract=g(13, 55.45), nave=g(14, 59.76), quema=g(14, 61.12), porque=g(16, 69.0))

def esc(s): return BASE + "float escena(vec3 p){ float d=9e3; int m=0; vec3 l;" + s + " return d; }"
IN, OUT = " m=M;l=L; ", " M=m;L=l; "
CAB = "d=cabina(p,vec3(-1.05,3.9,-3.45));"
LAPIZ = "{ vec3 q=p-vec3(1.75+.1*sin(t),3.6+.2*sin(t*1.3),-.9); q.xy=R(t*.9)*q.xy; q.xz=R(t*.6)*q.xz; float d2=9.; u(d2,cap(q,vec3(0,-.35,0),vec3(0,.3,0),.07),22,p); u(d2,cap2(q,vec3(0,.3,0),vec3(0,.46,0),.07,.015),21,p); u(d2,esf(q-vec3(0,-.38,0),.085),19,p); J(d2) }"
MEDIA = "{ vec3 q=p-vec3(-1.95,2.1+.2*sin(t*1.1),-1.1); q.xy=R(.5*sin(t*.8)+.4)*q.xy; float d2=9.; u(d2,smin(cap(q,vec3(0,.45,0),vec3(0,-.1,0),.17),cap(q,vec3(0,-.12,0),vec3(.32,-.22,.05),.17),.08),35,p); u(d2,cil(q-vec3(0,.50,0),.21,.08,.05),4,p); J(d2) }"
BOLSA = """ { vec3 q=p-b0.xyz; float S=b0.w; if(S>.02){ q=transpose(MZ(b2.x))*q/S; float B=length(q)-1.9; if(B>.6) {d=min(d,B*S);} else { float d2=9.; vec3 k=q; k.x*=1.+b1.w*.35*sin(q.y*5.+t*9.); k.y+=.06*sin(q.x*6.+q.z*3.); float bo=smin(eli(k-vec3(0,-.55,0),vec3(.95+b1.w*.25,.95-b1.w*.25,.62)),cil(k-vec3(0,.45,0),.48,.45,.1),.45); bo-=.035*sin(k.y*9.+k.x*5.)*sin(k.x*8.); u(d2,bo*.75,60,q); u(d2,tor(q*vec3(1,1,.9)-vec3(0,.90,0),.56,.15),30,q); d2*=S; J(d2) } } } """
S_FLOTA = esc(CAB + IN + LAPIZ + MEDIA + "US KA if(b0.w>.02) J(vater((p-b0.xyz)/b0.w,.42)*b0.w)" + OUT)
S_CARAS = esc(CAB + IN + LAPIZ + "US KA" + OUT)
MZG = "\nmat3 MZ(float a){ float c=cos(a),s=sin(a); return mat3(c,s,0,-s,c,0,0,0,1); }\n"
S_BOLSA = BASE + MZG + esc(CAB + IN + LAPIZ + "US KA" + BOLSA + OUT)[len(BASE):]
S_MANOS = BASE + MZG + RAYOS + esc("u(d,rayos(p,-3.4),p.x>90.?1:(fract(atan(p.x-a3.x,p.y-a3.y)*12./6.28318+a3.z)-.5>-.25&&fract(atan(p.x-a3.x,p.y-a3.y)*12./6.28318+a3.z)-.5<.25)?2:35,p);" + IN + BOLSA + "J(mano(vec3(abs(p.x),p.yz)))  if(b3.x>.02){ vec3 q=(p-vec3(1.55,4.0+b3.y,.3))/b3.x; q.xy=R(-2.2)*q.xy; float d2=9.; u(d2,cil(q-vec3(0,-.5,0),.48,.75,.18),33,q); u(d2,cil(q-vec3(0,-.5,0),.50,.32,.05),4,q); u(d2,cap2(q,vec3(0,.2,0),vec3(0,.62,0),.36,.16),33,q); u(d2,cil(q-vec3(0,.72,0),.20,.12,.04),3,q); d2*=b3.x; J(d2) for(int i=0;i<5;i++){ float f=fract(t*1.6+float(i)*.2); float d3=9.; u(d3,esf(p-vec3(1.05-.9*f+.15*sin(float(i)*3.),3.6-1.5*f,.4),.13*(1.-.4*f)),33,p); J(d3)} }" + OUT)[len(BASE):]
S_CARA = BASE + RAYOS + esc("float gj=fract(atan(p.x-a3.x,p.y-a3.y)*12./6.28318+a3.z); u(d,rayos(p,-2.8),gj>.25&&gj<.75?27:19,p);" + IN + "US" + OUT)[len(BASE):]
S_APOLO = esc("""d=espacio(p); m=M;l=L; J(luna(p,vec3(-2.6,-1.9,-4.2),4.4)) J(bola(p,vec3(2.0,5.6,-9.),1.0))
 { vec3 q=p-b0.xyz; q.xy=R(b0.w)*q.xy; q.yz=R(.25)*q.yz; q.xz=R(b1.x)*q.xz; q/=b1.y; float B=length(q)-2.6; if(B>.6) d=min(d,B*b1.y); else { float d2=9.; u(d2,cil(q-vec3(0,-.55,0),.80,1.05,.08),10,q); u(d2,cil(q-vec3(0,-.95,0),.83,.12,.03),30,q); vec3 k=vec3(abs(q.x),q.y,abs(q.z)); u(d2,cil(k-vec3(.0,.2,.0),.83,.07,.03),35,q); float co=max(length(q.xz)-mix(.82,.24,clamp((q.y-.55)/1.05,0.,1.)),abs(q.y-1.07)-.53); u(d2,co*.72-.04,50,q); u(d2,cil(q-vec3(0,1.72,0),.17,.12,.04),3,q); u(d2,torz(q-vec3(0,1.02,.66),.19,.07),30,q); u(d2,eli(q-vec3(0,1.02,.60),vec3(.19,.19,.10)),35,q); float to=abs(length(q.xz)-mix(.28,.55,clamp((-1.6-q.y)/.6,0.,1.)))-.05; u(d2,max(to,abs(q.y+1.9)-.3)*.7,9,q); for(int i=0;i<4;i++) u(d2,caja(q-vec3(-.45+.3*float(i),-.35,.74),vec3(.06,.35,.06),.04),i%2==0?3:4,q); d2*=b1.y; J(d2) } }""" + OUT)
S_SERV = esc(CAB + IN + LAPIZ + "US KA { vec3 q=p-b0.xyz; if(b0.w>.02){ q/=b0.w; q.z+=.12*sin(q.x*5.+t*12.); q.y+=.08*sin(q.x*4.+t*9.); float d2=9.; u(d2,caja(q,vec3(.55,.60,.03),.03)*.6,4,p); u(d2,caja(q-vec3(0,-.42,.0),vec3(.55,.045,.05),.03)*.6,19,p); d2*=b0.w; J(d2) } }" + OUT)
S_TRES = esc(CAB + IN + """J(astro(p,vec3(-1.42+b1.x,3.05+.06*sin(t*3.),-.5),.62,mat3(1),vec4(b2.x,.1,b0.x,b0.y),vec3(1.15,-1.75,1.0),vec3(-1.30,-.95,.6),1,0.)) J(astro(p,vec3(b1.y,4.05+.06*sin(t*3.+2.),-1.2),.62,mat3(1),vec4(b2.y,.0,b0.z,-.6),vec3(1.45,-.75,.4),vec3(-1.45,-.75,.4),0,0.)) J(astro(p,vec3(1.42+b1.z,3.05+.06*sin(t*3.+4.),-.5),.62,mat3(1),vec4(b2.z,.6,b0.w,b0.y),vec3(1.30,-.95,.6),vec3(-1.15,-1.75,1.0),2,0.)) KA""" + OUT)
S_GRABA = BASE + RAYOS + esc("""float gj=fract(atan(p.x-a3.x,p.y-a3.y)*12./6.28318+a3.z); u(d,rayos(p,-3.),gj>.25&&gj<.75?1:27,p); u(d,p.y+.02*vn(p*3.),2,p); m=M;l=L;
 { vec3 q=p-vec3(0,1.55,-.3); q.yz=R(-.12)*q.yz; float B=caja(q,vec3(2.1,1.5,.7),.2); if(B>.6) d=min(d,B); else { float d2=9.; u(d2,caja(q,vec3(2.0,1.35,.5),.22),50,q); u(d2,caja(q-vec3(0,.35,.45),vec3(1.8,.86,.10),.08),35,q); u(d2,caja(q-vec3(0,-.95,.46),vec3(1.8,.24,.08),.06),66,q); for(int i=0;i<2;i++){ vec3 k=q-vec3(i==0?-.92:.92,.38,.62); k.xy=R(b1.x)*k.xy; float r=length(k.xy); u(d2,cilz(k,.42,.09,.03),9,q); u(d2,torz(k,.70,.09),10,q); float an=mod(atan(k.y,k.x)+1.0472,2.0944)-1.0472; u(d2,cap(vec3(r*cos(an),r*sin(an),k.z-.08),vec3(.05,0,0),vec3(.68,0,0),.075),4,q); u(d2,esf(k-vec3(0,0,.1),.16),3,q);} for(int i=0;i<4;i++) u(d2,caja(q-vec3(-1.35+.5*float(i),-.95,.56),vec3(.17,.13,.09),.05),i==0?3:4,q); if(b1.y>.5) u(d2,esf(q-vec3(1.35,-.95,.58),.17),61,vec3(1)); else u(d2,esf(q-vec3(1.35,-.95,.58),.17),6,q); J(d2) } }
 KA if(b1.z>.02){ vec3 q=transpose(kr)*(p-kp.xyz)/kp.w; vec3 s=vec3(abs(q.x),q.yz); float d2=9.; float an=smin(eli(s-vec3(.33,.10,.80+(1.-b1.z)*1.5),vec3(.46,.33,.20)),cap(q,vec3(-.8,.16,.55+(1.-b1.z)*1.5),vec3(.8,.16,.55+(1.-b1.z)*1.5),.13),.1); an=smax(an,-eli(s-vec3(.31,.10,1.05),vec3(.20,.17,.6)),.03); if(length(q)<2.) u(d2,an*.8*kp.w,66,q); J(d2) }""" + OUT)[len(BASE):]
S_WC = esc(CAB + IN + "J(vater(p-b0.xyz,.42)) KA { for(int i=0;i<7;i++){ float f=fract(t*1.3+float(i)/7.); float a=float(i)*2.4+t*5.; float r=1.7*(1.-f)+.15; float d2=9.; u(d2,esf(p-b0.xyz-vec3(cos(a)*r,1.5+2.6*(1.-f),sin(a)*r),.09*b1.x*f+.02),i%2==0?4:35,p); J(d2)} }" + LAPIZ + OUT)
S_AGUJ = BASE + RAYOS + esc("""float gj=fract(atan(p.x-a3.x,p.y-a3.y)*12./6.28318+a3.z); u(d,rayos(p,-3.4),gj>.25&&gj<.75?7:22,p); m=M;l=L;
 { vec3 q=p-vec3(0,2.05,-.4); float b=length(q)-2.4; if(b>.6) d=min(d,b); else { q.yz=R(1.18)*q.yz; float d2=9.; q.y+=1.4; float r=length(q.xz); u(d2,max(cil(q-vec3(0,1.2,0),1.95,.30,.20),-cil(q-vec3(0,1.5,0),b0.x,.9,.03)),2,q); u(d2,max(tor(q*vec3(1,.75,1)-vec3(0,1.12,0),(b0.x+1.75)*.5,(1.65-b0.x)*.5)*.75,-cil(q-vec3(0,1.5,0),b0.x,.9,.03)),4,q); u(d2,cil(q-vec3(0,.72,0),b0.x+.3,.05,.01),65,q); J(d2) } }
 if(b0.y>.02){ vec3 q=p-vec3(0,1.92,1.75); float d2=9.; u(d2,caja(q,vec3(.62*b0.y,.17,.05),.03),68,q); vec3 s=vec3(abs(q.x),q.yz); u(d2,caja(s-vec3(.62*b0.y,.12,.02),vec3(.05,.38,.06),.03),3,q); J(d2)} KA if(b0.z>.5) for(int i=0;i<2;i++){ float f=float(i); vec3 q=p-kp.xyz-vec3(i==0?-.95:.98,.75-1.5*fract(t*1.2+f*.4),.5); float d2=9.; u(d2,smin(esf(q,.13),cap2(q,vec3(0),vec3(0,.27,0),.09,.02),.05),8,q); J(d2)}""" + OUT)[len(BASE):]
S_PRACT = esc(CAB + "{ vec3 q=p-vec3(0,3.95,-.9); u(d,caja(q,vec3(2.2,1.45,.25),.16),b1.x>.5?33:30,q); u(d,caja(q-vec3(0,0,.22),vec3(2.0,1.25,.06),.03),62,q); u(d,cap(q,vec3(-.5,1.4,0),vec3(-1.0,2.1,0),.06),10,q); u(d,cap(q,vec3(.5,1.4,0),vec3(1.0,2.1,0),.06),10,q); }" + IN + "J(vater((p-vec3(b0.x,-.75,.45))/.72,.42)*.72) US" + OUT)
NAVE = """ { vec3 q=p-b0.xyz; q.xy=R(b0.w)*q.xy; q/=b1.y; float B=length(q*vec3(.62,1,1))-2.; if(B>.6) d=min(d,B*b1.y); else { float d2=9.; float r=length(q.yz); u(d2,cil(q.yxz,1.05,1.25,.22),10,q); u(d2,cil(q.yxz-vec3(0,1.30,0),.62,.28,.10),50,q); u(d2,cil(q.yxz-vec3(0,-1.42,0),.72,.22,.06),9,q); for(int i=0;i<2;i++) u(d2,cil(q.yxz-vec3(0,i==0?-.95:.95,0),1.10,.10,.04),30,q); vec3 s=vec3(q.x,abs(q.y),q.z); u(d2,cap(s,vec3(0,1.,-.2),vec3(0,1.6,-.2),.08),4,q); u(d2,caja(s-vec3(0,2.15,-.2),vec3(.62,.62,.06),.04),63,q); u(d2,torz(q-vec3(0,0,.98),.70,.14),30,q); u(d2,cilz(q-vec3(0,0,1.0),.66,.06,.02),65,q); d2*=b1.y; J(d2) } } """
FUEGO = """ if(b2.w>.02){ vec2 dr=normalize(b2.xy); for(int i=0;i<22;i++){ float f=float(i); float k=fract(t*2.1+f/22.); vec2 pe=vec2(-dr.y,dr.x); vec3 c=b3.xyz+vec3(dr*(.3+b2.z*k)+pe*sin(f*2.4)*(.9-.7*k)*b2.w,.25*cos(f*3.7)-.3); float d2=9.; u(d2,esf(p-c,.50*b2.w*(1.-k)*(.7+.3*sin(f*5.)+.1))*.9,61,vec3(k*1.1+.15*sin(f*7.))); J(d2)} } """
S_NAVE = esc("d=espacio(p);" + IN + "J(bola(p,vec3(1.,-7.6+b1.z,-3.5),7.2)) " + NAVE + " KA " + FUEGO + OUT)
S_NOCHE = esc("""u(d,p.z+10.,64,p); { vec2 i=floor(p.xy/1.3+.5); vec2 q=p.xy-i*1.3+vec2(h1(vec3(i,2.)),h1(vec3(i,3.)))*.7-.35; float h=h1(vec3(i,1.)); if(h>.4&&p.y>2.) u(d,(length(vec3(q,p.z+9.3))-.04-.11*(h-.4)*(1.+.4*sin(t*5.+h*40.)))*.8,57,p); }
 u(d,(p.y+.15-.25*sin(p.x*.8+1.)-.5*smoothstep(-2.,-6.,p.z)*(1.+sin(p.x*.6))+.05*vn(p*7.))*.8,67,p); for(int i=0;i<4;i++){ vec3 q=p-vec3(-3.6+2.4*float(i)+(i>1?.6:0.),.7,-5.5+.5*float(i%2)); u(d,cap(q,vec3(0,-.5,0),vec3(0,.4,0),.15),9,q); for(int j=0;j<3;j++) u(d,eli(q-vec3(0,.7+.55*float(j),0),vec3(.85-.22*float(j),.42,.8-.2*float(j))),14,q); }
 { vec3 q=p-vec3(-2.0,5.45,-8.); u(d,max(esf(q,.75),-esf(q-vec3(.38,.18,.35),.72)),57,q); } m=M;l=L;
 { vec3 q=p; q.xz=-(q.xz-vec2(-.95,.3)); q.yz=R(a2.x)*(q.yz-vec2(1.95,0.)); J(persona(q,vec3(0),.62,.08,0,vec4(.8,0,0,1),1.)) q=p; q.xz=-(q.xz-vec2(1.0,.3)); q.yz=R(a2.x)*(q.yz-vec2(2.05,0.)); J(persona(q,vec3(0),.66,-.08,1,vec4(.8,0,0,1),1.)) }
 KA""" + FUEGO + OUT)
S_DESEO = esc("u(d,p.z+6.,64,p); { vec2 i=floor(p.xy/1.1+.5); vec2 q=p.xy-i*1.1; float h=h1(vec3(i,1.)); if(h>.5) u(d,(length(vec3(q,p.z+5.5))-.05-.08*(h-.5))*.8,57,p); }" + IN + "J(persona(p,vec3(0,2.1,0),1.15,b1.x,0,a1,1.)) KA" + FUEGO + OUT)
S_FIN = esc("d=espacio(p);" + IN + "KA" + FUEGO + OUT)

EXT = dict(up=(0, -50, 0), ue=0., ur=np.eye(3), uf=(0, 0, 0, 0), ua1=(1.3, -2.6, .4), ua2=(-1.3, -2.6, .4), ul=0., gv=0., kp=(0, 0, 0, 0), kf=(0, 0, 0, 1), kr=np.eye(3), hesc=0., hpos=(0, -50, 0), hrot=np.eye(3), habre=.2, **{k: (0, 0, 0, 0) for k in "a0 a1 a2 a3 b0 b1 b2 b3".split()})
CIEL = ((.10, .42, .52), (.16, .60, .62)); MORA = ((.30, .20, .58), (.42, .30, .74)); NARA = ((.80, .30, .10), (.92, .46, .16)); VERDE = ((.06, .42, .34), (.12, .56, .40)); ROJO = ((.62, .10, .16), (.80, .20, .20)); AZU = ((.10, .20, .52), (.16, .32, .70))
INT = dict(kl=norm((.55, .75, .75)), kc=(1.65, 1.32, 1.0), fc=(.22, .26, .44), rl=norm((-.8, .45, -.4)), rc=(1.0, 1.2, 1.6))
VAC = dict(kl=norm((.7, .6, .6)), kc=(1.9, 1.6, 1.25), fc=(.16, .14, .34), rl=norm((-.8, .2, -.5)), rc=(.7, .9, 2.0))
def D(gl, t, cam, mir=(0, 2.1, 0), foc=2.5, **k): return dibuja(gl, t, cam, mir, foc, **{**dict(foco=math.dist(cam, mir) - .3, ab=.7), **EXT, **k})
def K(x, y, z, e): return (x, y, z, e)
def ast(x, y, z=0., e=.66, r=None, cara=(0, 0, 0, 0), m1=(1.3, -2.6, .4), m2=(-1.3, -2.6, .4), sent=0.): return dict(up=(x, y, z), ue=e, ur=np.eye(3) if r is None else r, uf=cara, ua1=m1, ua2=m2, ul=sent)
_z = np.array(norm((-.92, .22, .20))); _y = np.array([.25, .75, .6]); _y = _y - _z * (_y @ _z); _y /= np.linalg.norm(_y); HR = np.stack([np.cross(_y, _z), _y, _z], 1)
def parpa(t): return .05 if t % 1.9 < .11 else 1.
S5 = lambda f, a=.06: a * sin(f)

def tele(d, ok, t):
    su = skia.Surface(1024, 640); c = su.getCanvas(); c.clear(0xFF0B3B34 if not ok else 0xFF0E5A2C); w = lambda col, gr: skia.Paint(Color=col, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=gr, StrokeCap=skia.Paint.kRound_Cap); f = lambda col: skia.Paint(Color=col, AntiAlias=True)
    for i in range(0, 1024, 64): c.drawLine(i, 0, i, 640, w(0x2242D6D0, 3)); c.drawLine(0, i, 1024, i, w(0x2242D6D0, 3))
    a = 0 if ok else (1 - ss(.0, 1.25, d)); x = 512 + 250 * a * sin(t * 5.2); y = 330 + 90 * a * cos(t * 7); c.save(); c.translate(x, y)
    for s in (-1, 1): c.drawOval(skia.Rect(s * 88 - 125, -120, s * 88 + 125, 130), f(0xFFF3F0E8)); c.drawOval(skia.Rect(s * 88 - 125, -120, s * 88 + 125, 130), w(0xFFB9B4A6, 9))
    c.drawRect(skia.Rect(-14, -96, 14, 100), f(0xFFF3F0E8)); c.drawLine(0, -84, 0, 112, w(0xFF8F8A7E, 11)); r = skia.Rect(68, -50, 138, 10); c.drawRoundRect(r, 12, 12, f(0xFFF4A940)); c.drawRoundRect(r, 12, 12, w(0xFF9A5A10, 6)); c.restore()
    col = 0xFF3DFF7A if ok else 0xFFFF5A4A
    for q in (90, 190): c.drawCircle(512, 330, q, w(col, 12))
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): c.drawLine(512 + dx * 60, 330 + dy * 60, 512 + dx * 250, 330 + dy * 250, w(col, 12))
    fo = skia.Font(P.FU, 50); c.drawString("CÁMARA 1", 90, 66, fo, f(0xFFF3F0E8))
    if int(t * 4) % 2: c.drawCircle(56, 48, 19, f(0xFFFF3B30))
    return su.toarray(colorType=skia.kRGBA_8888_ColorType)[::-1].copy()

def cuadro(t):
    E = lambda i: T[i] - .06
    if t < E(1):                                                   # no cae
        d = t; k = ss(.15, 1.5, d); q = PA["q"]; no = pop(t - q)
        return D(S_FLOTA, t, (.25 * (1 - k), 3.0 - .75 * k, 3.4 + 7.0 * k), (.25 * (1 - k), 2.95 - .75 * k, .6 * (1 - k)), 2.45, luz=INT, pared=CIEL, tex=[("NO CAE", 0, 5.25, .3, .74 * no)],
            kp=K(.25 + 1.0 * k + S5(t * 2), 2.95 + .25 * sin(t * 2.2) * k, 1.0, .62), kr=rz(.12 * sin(t * 3)) @ ry(-.25 * k), kf=(-.7 * k, .2 * k, .75 if t < q else .2, parpa(t + .9)), b0=(-.80, -.05, -.7, .80),
            **ast(-.80, 3.95 + S5(t * 2.6), -.55, .60, rz(S5(t * 2, .05)), (-.8 if t < q else .9, 0, .9, -.5 - .3 * k), (.95, -2.4, 1.1), (-.95, -2.4, 1.1), 1.))
    if t < E(2):                                                   # ¿adónde va?
        d = t - T[1]; a = -.6 + d * 4.2; x, z = 1.65 * sin(a), 1.0 * cos(a) - .2; an = pop(t - PA["adonde"])
        return D(S_FLOTA, t, (.3 - .4 * d, 2.3, 9.9 - .8 * d), (0, 2.45, 0), 2.45, luz=INT, pared=CIEL, tex=[("¿ADÓNDE VA?", 0, 5.35, .3, .74 * an)],
            kp=K(x, 3.15 + .35 * sin(a * 1.5), z, .50), kr=rz(d * 3.6), kf=(.5, 0, .9, 1.), **ast(0, 3.1, -.35, .72, ry(.45 * sin(a)), (.55, 0, sin(a), .25), (1.35, -1.2, .8), (-1.35, -1.2, .8), .4))
    if t < E(3):                                                   # problema 1
        d = t - T[2]; la = PA["lado"]
        if t < PA["flota"] - .05:
            p = pop(t - PA["queda"]); s = ss(PA["queda"] + .35, PA["queda"] + .75, t); x = mez(-.55, 1.15, ss(.1, .5, d)) - .0 * s
            return D(S_CARAS, t, (.5 - .3 * d, 2.2, 10.1 - .25 * d), (0, 2.35, 0), 2.45, luz=INT, pared=MORA, tex=[("PROBLEMA 1", 0, 5.3, .3, .62 * pop(d) * (p < .02)), ("SE QUEDA AHÍ", 0, 5.3, .3, .64 * p, 4)],
                kp=K(1.15 + S5(t * 3) + 1.5 * sin(pi * min(1, max(0, (d - .75) / .75))), 2.75 + .12 * sin(t * 2.5), .7, .64), kr=rz(.1 * sin(t * 4)), kf=(-.8, .1, .2, parpa(t)), **ast(-.95, 3.25, -.1, .72, rz(.06 * sin(t * 2)) @ ry(.25), (-.6, .1, .95, -.2), (1.45 + .75 * sin(pi * min(1, max(0, (d - .65) / .5))), -1.0, .9), (-1.3, -2.3, .5), .2))
        if t < la - .05:
            e = t - PA["flota"]; return D(S_CARAS, t, (0, 2.1, 9.4), (0, 2.35, 0), 2.45, luz=INT, pared=NARA, tex=[("FLOTANDO", 0, 5.25, .3, .76 * pop(e + .05))],
                kp=K(-1.6 + 3.6 * ss(0, .9, e), 2.5 + 1.1 * sin(e * 4.5), 1.0, .72), kr=rz(-e * 7), kf=(0, .3, 1., 1.), **ast(0, 2.9, -.6, .70, None, (.7, 0, -1 + 2 * ss(0, .9, e), .3), (1.5, -.9, .4), (-1.5, -.9, .4), .5))
        e = t - la; k = ss(0, .2, e); return D(S_CARAS, t, (0, 2.45, 7.2 - 1.6 * e), (.05, 2.45, 0), 2.35, luz=INT, pared=ROJO, kp=K(1.55 - .62 * k, 2.30, .75, .78), kr=rz(.16 * k) , kf=(-1, .15, .2, parpa(t + .35)),
                tex=[("HOLA", .66, 4.15, .5, .28 * pop(e - .3), 4)], **ast(-.80, 2.6, 0, .98, rz(-.06 * k), (-1., 0, .95 if e > .35 else 0, 0), (1.2, -2.6, .3), (-1.2, -2.6, .3)))
    if t < E(4):                                                   # la bolsa
        d = t - T[3]; pg = PA["pega"] + .62; bo = PA["bolsa"]
        if t < PA["pega"] - .1:
            s = pop(t - bo + .25); return D(S_BOLSA, t, (-.4 + .35 * d, 2.2, 10.2 - .3 * d), (0, 2.3, 0), 2.45, luz=TARDE, pared=NARA, tex=[("AÑOS 60", 0, 5.3, .3, .74 * pop(d) * (s < .02), 4), ("LA SOLUCIÓN", 0, 5.3, .3, .72 * s)],
                b0=(.95, 2.75 + .1 * sin(t * 5), .9, .92 * s), b1=(0, 9, .1, .15), b2=(.12 * sin(t * 5), 0, 0, 0), kp=K(-1.6, 1.0 + .1 * sin(t * 3), 1.2, .42), kf=(.8, .8, .2, 1.), kr=rz(.1 * sin(t * 5)), **ast(-.75, 3.55, -.2, .72, rz(.05 * sin(t * 3)), (.7 if s > .02 else .2, 0, .9, -.5 if s > .02 else 0.), (1.55, -.75, .9), (-1.3, -2.2, .5), .2))
        e = t - pg; k = ss(-.35, 0, e); gx = mez(2.6, .02, k); sx, sy = sac(t, e, 7, .09); giro = -1.15
        return D(S_BOLSA, t, (.1 + sx, 1.9 + sy, 9.3), (.0, 2.05, 0), 2.45, luz=TARDE, pared=NARA, tex=[("¡PLOP!", 0, 5.1, .3, .66 * pop(e))], b0=(mez(3.0, .60, k), 1.36, .1, .74 * (1 + .25 * exp(e, 9) * sin(e * 40))), b1=(0, 9, .1, .3 * exp(e, 4)), b2=(pi / 2 - .1, 0, 0, 0),
            **ast(-.55, 3.45 + .25 * exp(e, 5) * (e > 0), 0, .74, rz(-.12) @ ry(giro), (-.7 if e < 0 else 1., 0, .8, 0 if e < 0 else .5), (.5, -2.0, 1.5), (-.5, -1.6, 1.6), .35))
    if t < E(5):                                                   # desinfectante y amasar
        d = t - T[4]; am = PA["amasa"]; mn = PA["mano"]
        if t < am - .05:
            s = pop(t - PA["desi"]); return D(S_MANOS, t, (.2 - .1 * d, 2.3, 10.2 - .2 * d), (0, 2.4, 0), 2.45, luz=DIA, a3=(0, 2.2, d * .25, 0), tex=[("PROBLEMA 2", 0, 5.4, .3, .74 * pop(d))], b0=(-.45, 2.0, .3, 1.25), b1=(0, -.6, .55 + .05 * sin(t * 6), .12), b2=(.08 * sin(t * 4), 0, 0, 0), b3=(.95 * s, .18 * abs(sin(t * 10)), 0, 0))
        e = t - am; q = .5 + .5 * sin(e * 11); cl = t > mn - .05; ce = mez(0, 1, pop(t - mn, 12)) if cl else 0
        return D(S_MANOS, t, (.0, 2.3, 9.8 - 1.6 * min(1, ce)), (0, 2.05, 0), 2.45, luz=DIA, a3=(0, 2.0, -d * .3, 0), tex=[("AMASAR", 0, 4.95, .3, .62 * pop(e) * (not cl), 4), ("¡CON LA MANO!", 0, 4.35, .3, .60 * pop(t - mn))], gv=1.,
            b0=(0, 2.35, .3, 1.40), b1=(.25 * sin(e * 11), -.55 + .15 * cos(e * 11), .60, q), b2=(.1 * sin(e * 5.5), 0, 0, 0), hpos=(1.55 - .34 * q, 1.45 + .15 * sin(e * 11 + 1), .95), hrot=HR, hesc=.55, habre=.05 + .15 * (1 - q))
    if t < E(6):                                                   # sí, amasarla, en serio
        d = t - T[5]; n = 0 if t < PA["am2"] - .05 else 1 if t < PA["serio"] - .05 else 2; z = (8.6, 6.4, 4.9)[n]; c = [(-.25, 0, 0, -.1), (-.6, .3, 0, 0), (-1., .7, 0, .1)][n]
        return D(S_CARA, t, (0, 2.3, z - .25 * (d % 1)), (0, 2.35 if n < 2 else 2.2, 0), 2.35, luz=TARDE, a3=(0, 2.2, d * .2 * (1 + n), 0), tex=[("SÍ", 0, 4.6, .3, .72 * pop(d) * (n == 0), 4), ("EN SERIO", 0, 3.55, .9, .28 * pop(t - PA["serio"]))], **ast(0, 2.15, 0, 1.05, rz(.05 * sin(t * 2)), c, (1.2, -2.6, .3), (-1.2, -2.6, .3)))
    if t < E(7):                                                   # se escapa
        d = t - T[6]; es = PA["escapa"] - .05; e = t - es
        if e < 0: return D(S_BOLSA, t, (.2, 2.2, 9.8 - .5 * d), (0, 2.3, 0), 2.45, luz=INT, pared=VERDE, tex=[("PROBLEMA 3", 0, 5.3, .3, .62 * pop(d))], b0=(.75, 2.25, .8, .95), b1=(.12 * sin(t * 26), -.4 + .1 * cos(t * 21), .55, .5 + .5 * sin(t * 23)), b2=(.13 * sin(t * 19), 0, 0, 0), **ast(-.75, 3.5, -.2, .72, None, (-.6, 0, .9, -.6), (1.7, -1.0, .7), (.9, -1.7, 1.1), .3))
        k = min(1, e / 1.0); sx, sy = sac(t, e, 7, .1); return D(S_BOLSA, t, (sx, 2.2 + sy, 9.8), (0, 2.45, 0), 2.45, luz=INT, pared=VERDE, tex=[("¡SE ESCAPA!", 0, 5.35, -.2, .74 * pop(e))], b0=(1.15, 1.35, .3, .82), b1=(0, 9, .1, .5 * exp(e, 3)), b2=(.25, 0, 0, 0),
            kp=K(.95 - 1.5 * sin(k * 2.6), 2.2 + 1.9 * k, .5 + 2.0 * k, .25 + .55 * ss(0, .3, e)), kr=rz(.5 * sin(e * 9)), kf=(-.4 + .8 * sin(e * 6), .3, 1., 1. if e < .55 or e > .8 else .1), **ast(-.85, 3.0, -.6, .68, rz(.1), (1., 0, .4, .6), (1.4, -.3 + .2 * sin(t * 18), .9), (-1.4, -.3 - .2 * sin(t * 18), .9), .3))
    if t < E(8):                                                   # Apolo 10
        d = t - T[7]; s = t > PA["a69"] - .05; av = t > PA["avisa"] - .05; e = t - PA["avisa"]; sx = .05 * sin(t * 50) * exp(e, 1.2) if av else 0
        k = ss(PA["avisa"] - .2, PA["avisa"] + .9, t); return D(S_APOLO, t, (.6 - .3 * d, 2.2, 10.2 - .3 * d - 1.6 * k), (0, 2.3 + .5 * k, 0), 2.45 + .3 * k, luz=VAC, tex=[("APOLO 10", 0, 5.25, .3, .74 * pop(d) * (not s), 4), ("AÑO 1969", 0, 5.25, .3, .74 * pop(t - PA["a69"]) * (not av)), ("¡ATENCIÓN!", 0, 5.0, .3, .56 * pop(e), 3)], b0=(-1.5 + .62 * d + sx, 2.3 + .15 * d, .4, .75 - .08 * d), b1=(.3 * d, .92, 0, 0))
    if t < E(9):                                                   # la servilleta
        d = t - T[8]; ha = PA["hay"]
        if t < ha - .05: return D(S_SERV, t, (sac(t, d, 4, .1)[0], 2.3, 8.0 - .7 * d), (0, 2.45, 0), 2.4, luz=INT, pared=ROJO, tex=[("¡SERVILLETA!", 0, 4.72, .3, .50 * pop(d))], b0=(1.55, 3.0 + .3 * sin(t * 17), 1.0, .0), **ast(0, 2.75, 0, .92, rz(.06 * sin(t * 15)), (1., .1, .9 * sin(t * 9), .3), (1.55, -.35 + .25 * sin(t * 18), .8), (-1.55, -.35 - .25 * sin(t * 18), .8)))
        e = t - ha; x = .75 - 1.75 * min(1.1, e / 1.35); return D(S_SERV, t, (0, 2.3, 9.4), (0, 2.45, 0), 2.45, luz=INT, pared=ROJO, tex=[("¡CACA A LA VISTA!", 0, 5.3, .3, .64 * pop(e))], kp=K(x, 2.7 + .3 * sin(e * 6), 1.5, .72), kr=rz(.25 * sin(e * 5)), kf=(-.8, .1, .3, parpa(t)), b0=(x + 1.75 - .1 * sin(e * 14), 3.15 + .55 * sin(e * 14), 1.3, .95),
            **ast(x + 1.55, 3.2, -.2, .70, rz(.35) @ ry(-.5), (1., .8, -.9, -.1), (1.2, -.9, 1.1), (-.5 - .2 * sin(e * 14), -.3 + .5 * sin(e * 14), 1.5), .5))
    if t < E(10):                                                  # mía no es
        d = t - T[9]; e = t - PA["mia"]; n = -1 if e < -.05 else min(2, int((e + .05) / .30)); o = [.9 if n == i else -.7 for i in range(3)]; j = [.12 * sin(t * 22) if n == i else 0 for i in range(3)]
        return D(S_TRES, t, (0, 2.2, 10.0 - .5 * d), (0, 2.5, 0), 2.45, luz=INT, pared=AZU, tex=[("MÍA NO ES", 0, 5.4, .5, .62 * pop(e + .05))], b0=(.9 if d < .6 else -.9 * sin(t * 6), -.5 if n < 0 else 0, sin(t * 5), -.9 if d < .6 else .9 * sin(t * 6)), b1=(j[0], j[1], j[2], 0), b2=(*o, 0), kp=K(0, 1.35 + S5(t * 3, .08), 1.2, .58), kf=(sin(t * 5), .5, .2, parpa(t)), kr=rz(.08 * sin(t * 4)))
    if t < E(11):                                                  # quedó grabado
        d = t - T[10]; nu = PA["nunca"]; an = ss(0, .18, t - nu + .05); no = t > nu - .05
        return D(S_GRABA, t, (.35 - .2 * d, 2.3, 10.0 - .5 * d - .9 * an), (0, 2.45 + .3 * an, 0), 2.45, luz=NOCHE, a3=(0, 2.6, d * .2, 0), tex=[("QUEDÓ GRABADO", 0, 5.35, .3, .76 * pop(d) * (not no), 4), ("¿DE QUIÉN ERA?", 0, 5.35, .3, .64 * pop(t - nu))], b1=(-t * 4, float(int(t * 4) % 2), an if no else 0, 0), kp=K(.05, 3.62 + .06 * abs(sin(t * 8)), -.2, .72), kr=rz(.1 * sin(t * 8)), kf=(sin(t * 4) if no else 0, 0, .2 if no else .8, 1.))
    if t < E(12):                                                  # el inodoro que aspira
        d = t - T[11]; e = t - PA["aspira"] - .45; k = ss(0, .75, e); sh = .03 * sin(t * 60) * (e > -.3); y = mez(3.85 + .08 * sin(t * 4), .95, k ** 1.5)
        return D(S_WC, t, (.3 - .2 * d + sh, 2.7, 9.7 - .4 * d), (0, 2.35, 0), 2.45, luz=INT, pared=CIEL, tex=[("NUEVA SOLUCIÓN", 0, 5.4, .1, .76 * pop(d) * (e < -.35)), ("¡FIUUUM!", 0, 5.4, .1, .76 * pop(e + .35), 4)], b0=(0 + sh, -.05, .2, 0), b1=(1. if e > -.4 else 0., 0, 0, 0), kp=K(.0 + .35 * (1 - k) * sin(t * 9) * (e > -.3), y, .2, .80 * (1 - .75 * k) * (e < .8)), kr=ry(k * 9) @ rz(.3 * k), kf=(0, -.8 if e < 0 else .8, .2 if e < -.35 else 1., 1.))
    if t < E(13):                                                  # diez centímetros
        d = t - T[12]; z = PA["diez"]; e = t - z; r = mez(1.15, .50, ss(z - .35, z + .05, t)); s = pop(e - .15)
        by = 4.35 - .2 * abs(sin(t * 3)); return D(S_AGUJ, t, (.2 - .1 * d, 2.25, 9.9 - .3 * d), (0, 2.35, 0), 2.45, luz=DIA, a3=(0, 2.0, d * .2, 0), tex=[("PROBLEMA 4", 0, 5.55, .3, .72 * pop(d) * (e < .1), 1), ("10 CM", 0, 5.5, .3, .62 * pop(e - .15), 3)], b0=(r, s, float(e > .3), 0), kp=K(.05 * sin(t * 30) * (e > .3), by - .35 * ss(z, z + .5, t), .9, .78), kf=(0, -1, .3 if e < .1 else -1., 1.), kr=rz(.05 * sin(t * 7)))
    if t < E(14):                                                  # la práctica
        d = t - T[13]; pr = PA["pract"]; ce = F[13] - .62; ok = t > ce; e = t - ce
        return D(S_PRACT, t, (.3 - .12 * d, 2.3, 10.0 - .3 * d), (0, 2.35, 0), 2.45, luz=INT, pared=MORA, piz=tele(max(0, t - pr), ok, t), tex=[("¡APUNTÁ!", 0, 1.25, 2.2, .0), ("PRÁCTICA", 0, 5.75, -.2, .66 * pop(t - pr) * (not ok), 4), ("¡CENTRO!", 0, 5.75, -.2, .60 * pop(e), 33)], b0=(-.0, 0, 0, 0), b1=(float(ok), 0, 0, 0),
            **ast(.25 * sin(t * 5.2) * (1 - ss(pr, pr + 1.25, t)), 2.05 + (.35 * abs(sin(e * 9)) * exp(e, 2) if ok else 0), .75, .47, rz(.12 * sin(t * 5.2) * (not ok)), (-.7 if not ok else 1., .5 * (not ok), .9 * sin(t * 5.2) if not ok else 0, .9), (1.3, -2.1 if not ok else .5, .9), (-1.3, -2.1 if not ok else .5, .9), 1.))
    if t < E(15):                                                  # la nave de basura
        d = t - T[14]; na = PA["nave"]; qu = PA["quema"]
        if t < na - .05: return D(S_FIN, t, (0, 2.3, 8.8 - .5 * d), (0, 2.4, 0), 2.45, luz=VAC, tex=[("¿Y HOY?", 0, 4.95, .3, .62 * pop(d))], kp=K(0, 2.35 + .1 * sin(t * 4), 0, 1.0), kr=rz(.15 * sin(t * 5)), kf=(sin(t * 7), .3, .1, parpa(t)))
        if t < qu - .05: e = t - na; x = -.9 + .75 * e; y = 2.7 + .1 * sin(t * 3); return D(S_NAVE, t, (.2, 2.3, 10.0 - .3 * e), (0, 2.4, 0), 2.45, luz=VAC, tex=[("NAVE BASURERO", 0, 5.45, .3, .76 * pop(e))], b0=(x, y, 0, .08), b1=(0, .92, 0, 0), kp=K(x, y, 1.0, .44), kf=(.6, 0, .8, 1.), kr=rz(.2 * sin(t * 8)))
        e = t - qu; k = min(1, e / 1.5); sx, sy = .05 * sin(t * 57), .05 * cos(t * 49); x, y = mez(-1.3, .55, k) + sx, mez(4.1, 1.55, k) + sy; return D(S_NAVE, t, (.2 + sx, 2.4, 9.8), (0, 2.4, 0), 2.45, luz=TARDE, tex=[("¡SE QUEMA!", 0, 5.5, .3, .74 * pop(e), 3)], b0=(x, y, 0, .75), b1=(0, .72, 1.6 * k, 0), kp=K(x, y, .85, .36), kf=(0, -.5, 1., 1.), kr=rz(.3 * sin(t * 20)), b2=(-.62, .78, 2.6, 1.1 * ss(0, .3, e)), b3=(x, y, -.1, 0))
    if t < E(16):                                                  # la estrella fugaz
        d = t - T[15]; k = min(1.2, max(0, d - .15) / 1.7); x, y = mez(3.2, -1.7, k), mez(5.6, 3.6, k); return D(S_NOCHE, t, (-.2 + .2 * d, 1.9, 10.2 - .4 * d), (0, 2.35, 0), 2.45, luz=NOCHE, tex=[("¡QUÉ LINDA!", 0, 5.55, -1., .70 * pop(d - 1.15))], a2=(-.32, 0, 0, 0), kp=K(x, y, -3., .30), kf=(-.5, 0, .9, 1.), kr=rz(.2), b2=(.93, .37, 2.9, .55), b3=(x + .1, y + .05, -3.2, 0))
    d = t - T[16]; po = PA["porque"] - .12
    if t < po: s = ss(1.0, 1.15, d); return D(S_DESEO, t, (0, 2.3, 8.0 - 1.0 * d), (0, 2.45, 0), 2.35, luz=NOCHE, tex=[("¡NO PIDAS NADA!", 0, 4.75, .0, .50 * pop(d - .05))], a1=(.2 + .3 * s if d < .85 else -1., .1, 0 if d < .5 else .9 * (d < .9), .9), b1=(.05 * sin(t * 6), 0, 0, 0), kp=K(2.2 - 1.1 * d, 4.05 - .35 * d, .4, .42), kf=(-.8, -.4, .9, 1.), b2=(.9, .42, 1.8, .6), b3=(2.3 - 1.1 * d, 4.1 - .35 * d, .1, 0))
    e = t - po; k = min(1, e / (FIN - po)); z = mez(-7., 1.0, k ** .75); return D(S_FIN, t, (.25, 3.0, 3.4), (.25, 2.95, .6), 2.45, luz=VAC, foco=max(1.8, 3.2 - z), kp=K(.25 + .8 * (1 - k), 2.95 + .9 * (1 - k), z, .62), kf=(0, 0, .75, 1.), kr=rz(.6 * (1 - k)), b2=(.6, .8, 2.4, .8), b3=(.25 + .8 * (1 - k), 3.0 + .9 * (1 - k), z - .7, 0))

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt, S = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt, R.S; A = PA
    cart = lambda t, a=.35: pon(p, plop(360, .16), t, a)
    prob = lambda t: (pon(p, bum(.5, 130, 45), t, .7), pon(p, campana(R.nota(64), .7), t, .16), pon(p, campana(R.nota(61), .9), t + .12, .16))
    pon(p, R.prrt(.45, 90, 160, 3), .02, .32); pon(p, desliza(300, 900, .5, .7), .55, .10); pon(p, boing(220, .5), A["q"], .4); cart(A["adonde"]); pon(p, soplo(1.2, 500, 2200, .5), T[1], .3); pon(p, vocecita(560, .35, r, 1.5), T[1] + .9, .22)
    for i in (2, 4, 6, 12): prob(T[i])
    cart(A["queda"]); pon(p, vocecita(620, .25, r, 1.3), A["queda"] + .7, .22); pon(p, desliza(300, 1300, .8), A["flota"], .14); pon(p, boing(300, .4), A["lado"] + .1, .4); pon(p, vocecita(700, .3, r, 1.4), A["lado"] + .35, .25)
    cart(T[3]); R.tada(p, A["bolsa"] - .2, (72, 76, 79), .13); pon(p, soplo(.4, 500, 4000, .6), A["pega"] + .25, .6); pon(p, R.splat(300), A["pega"] + .62, 1.); pon(p, boing(170, .6), A["pega"] + .64, .5); pon(p, vocecita(300, .3, r, 1.6), A["pega"] + .72, .3)
    R.glu(p, A["desi"], 14, r, .22); cart(A["desi"])
    for i in range(9): pon(p, R.splat(r.uniform(180, 330)), A["amasa"] + .285 * i, .42, .4 * (-1) ** i)
    pon(p, bum(.5, 120, 45), A["mano"], .8); [pon(p, bum(.6, 100, 40), x, .9) for x in (T[5], A["am2"], A["serio"])]; pon(p, boing(140, .5), A["serio"] + .3, .3)
    [pon(p, plop(r.uniform(200, 500), .1), T[6] + .35 + .1 * i, .22) for i in range(9)]; pon(p, R.splat(420), A["escapa"] - .05, .9); pon(p, desliza(250, 1500, .8), A["escapa"], .22); pon(p, vocecita(760, .5, r, 1.5), A["escapa"] + .3, .26)
    pon(p, soplo(2.6, 90, 500, .5), T[7], .5); pon(p, campana(1320, .5), T[7], .15); [pon(p, campana(980, .12), A["a69"] + .1 + .16 * i, .12) for i in range(4)]; pon(p, R.sirena(.75), A["avisa"] + .05, .10)
    R.golpe(p, T[8], .5); [pon(p, desliza(500, 900, .1), T[8] + .18 * i, .10) for i in range(6)]; pon(p, vocecita(720, .4, r, 1.4), A["hay"] + .1, .24); [pon(p, soplo(.16, 700, 3000, .5), A["hay"] + .2 + .22 * i, .4) for i in range(5)]
    cart(T[9]); [pon(p, vocecita(f, .22, r, .8), A["mia"] + .30 * i, .26, x) for i, (f, x) in enumerate(((240, -.5), (330, 0), (190, .5)))]
    pon(p, tic(True), T[10], .6); t = tt(1.1); pon(p, S.fil(S.ruido(1.1), [1500, 6000], "band") * (.6 + .4 * np.sin(2 * np.pi * 9 * t)), T[10], .10); R.tada(p, A["nunca"], (57, 60, 63), .16); pon(p, bum(.5, 110, 45), A["nunca"], .6)
    R.tada(p, T[11], (72, 76, 79, 84), .13); pon(p, soplo(1.5, 300, 5000, .75), A["aspira"] - .05, .95); pon(p, vocecita(820, .6, r, .5), A["aspira"] + .45, .3); pon(p, plop(260, .22), A["aspira"] + 1.15, .9)
    pon(p, desliza(900, 260, .35), A["diez"] - .3, .22); pon(p, tic(True), A["diez"] + .1, .6); cart(A["diez"] + .15, .5); pon(p, vocecita(620, .4, r, .7), A["diez"] + .5, .25)
    [pon(p, campana(1180, .08), T[13] + .22 * i, .10) for i in range(9)]; cart(A["pract"]); [pon(p, campana(1480, .3), F[13] - .62 + .08 * i, .2) for i in range(3)]; R.tada(p, F[13] - .55, (76, 79, 84), .18)
    cart(T[14]); pon(p, soplo(1.2, 80, 400, .5), A["nave"], .6); R.tada(p, A["nave"], (60, 64, 67), .12); pon(p, S.trueno(1.7, .8, 5), A["quema"], .55); pon(p, soplo(1.6, 200, 2600, .6), A["quema"], .8); pon(p, vocecita(800, .8, r, .6), A["quema"] + .3, .24)
    [pon(p, campana(R.nota(m), .9), T[15] + .15 + .11 * i, .12, r.uniform(-.6, .6)) for i, m in enumerate((84, 88, 91, 96, 91, 88, 96, 100, 96, 91))]; pon(p, desliza(1800, 600, 1.4), T[15] + .2, .05); pon(p, vocecita(380, .5, r, 1.4), T[15] + 1.2, .2)
    pon(p, bum(.5, 120, 45), T[16], .6); pon(p, R.crac(), T[16] + .02, .25); pon(p, soplo(FIN - A["porque"] + .1, 200, 4000, .95), A["porque"] - .1, .8); pon(p, vocecita(700, .4, r, 1.6), A["porque"] + .05, .2)

def musica(fin, calla):
    import ruiditos as R; return R.musiquita(fin, calla, bpm=138, acordes=((45, 60, 64, 69), (41, 60, 65, 69), (48, 64, 67, 72), (43, 59, 62, 67)), mel=(0, 1, 2, 3, 2, 1, 2, 1), swing=.12)

def subtitulos():
    out = []
    for i, (s, a, b, t0) in enumerate(VOZ):
        w = s.split(); pts = [(0, a)] + ANC.get(i, []) + [(len(w), b)]; tm = []
        for (k0, r0), (k1, r1) in zip(pts, pts[1:]):
            l = [len(x) + 1 + 6 * any(c.isdigit() for c in x) for x in w[k0:k1]]; c = 0
            for x in l: tm.append((g(i, r0 + (r1 - r0) * c / sum(l)), g(i, r0 + (r1 - r0) * (c + x) / sum(l)))); c += x
        q = []
        for x, (u, v) in zip(w, tm):
            if q and (len(" ".join(z[0] for z in q) + " " + x) > 29 or q[-1][0].endswith(("...", ".", "?", "!", ":"))): out.append(q); q = []
            q.append((x, u, v))
        out.append(q)
    json.dump(out, open(f"{B}/espacio_tiempos.json", "w"), ensure_ascii=False)

if __name__ == "__main__":
    if MODO == "voz": correr("espacio", cuadro, FIN, VEL, VOZ, efectos); subtitulos(); print(PA)
    else: correr("espacio", cuadro, FIN, VEL, VOZ, efectos, musica, calla=[(T[5], F[5]), (PA["avisa"], T[8])])
