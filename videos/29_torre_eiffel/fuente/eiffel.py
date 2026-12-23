"""Video 29: el hombre que vendió la Torre Eiffel. Uso y orden de trabajo: LEEME.md."""
from plm import *
VEL = 1.3
VOZ, T, F, FIN = motor.encadena("eiffel", VEL, .12, cola=.12)
LIBM = open(AQ + "/eiffel.glsl").read()
S = lambda cuerpo: LIBM + "float escena(vec3 p){ INI " + cuerpo + " FINN }"
RAY = "u(d,rayos(p,-3.4),50,p); u(d,p.y+.04*vn(p*2.),%d,p); YA "
CALLE = "d=paris(p); YA "; SALA = "d=sala(p,-3.); YA "

# ---------------------------------------------------------------- decorados
HOOK = S(RAY % 27 + "LUS J(torre(p)) J(etiqueta(p,tp_+vec3(-.10,1.68,1.25),a0.x,a0.y)) J(contrato(p)) J(pluma(p,a1.xyz,a1.w,a0.z)) if(a0.w>0.) J(lluvia(p,.5,.2))")
ELEGI = S(RAY % 2 + "LUS J(contrato(p)) for(int i=0;i<2;i++){ float x=9.; vec3 q=p-vec3(i==0?-.93:.93,1.45,1.35); u(x,cilz(q,.74,.12,.08),4,q); u(x,torz(q-vec3(0,0,.05),.74,.10),i==0?33:32,q); J(x)} J(pluma(p,a1.xyz,a1.w,a0.z))")
CAE = S(RAY % 27 + "LUS OTRO(7) J(torre(p)) J(contrato(p)) if(a0.x>0.) J(lluvia(p,.6,1.)) if(a0.y>0.) for(int i=0;i<12;i++){ float f=float(i); float x=9.; vec3 q=p-vec3(-2.3+4.6*fract(f*.618),6.4-6.2*fract(t*.55+f*.37),.6*sin(f*4.)); if(length(q)>.5) x=length(q)-.3; else { q.xy=R(t*4.+f)*q.xy; q.yz=R(t*3.+f*2.)*q.yz; int c=i%4; u(x,caja(q,vec3(.13,.09,.03),.02),c==0?30:c==1?2:c==2?4:33,q);} J(x)}")
PARIS = S(CALLE + "J(torre(p)) for(int i=0;i<6;i++){ float f=float(i); float k=fract(t*.8+f*.31); vec3 q=p-tp_-vec3((f-2.5)*.35*(1.+1.6*k),2.8-3.*k*k+.8*k,1.2); float x=9.; if(length(q)>.5) x=length(q)-.3; else { q.xy=R(t*8.+f)*q.xy; u(x,cap(q,vec3(0,-.13,0),vec3(0,.1,0),.05),10,q); u(x,cil(q-vec3(0,.13,0),.13,.05,.02),10,q);} J(x)}")
DIARIO = S(CALLE + "LUS J(diario(p,a1.xyz,a1.w,1.12)) if(a0.x>.03){ float x=9.; vec3 q=(p-vec3(1.32,4.05,.6))/a0.x; if(length(q)>1.) x=length(q)-.8; else { u(x,smin(esf(q,.42),cil(q-vec3(0,-.42,0),.17,.14,.03),.12),70,q); u(x,cil(q-vec3(0,-.62,0),.18,.12,.04),10,q); for(int i=0;i<7;i++){ float f=(float(i)-3.)*.55; vec3 r=vec3(sin(f),cos(f),0); u(x,cap(q,r*.62,r*.82,.05),30,q);} } J(x*a0.x)}")
DISFRAZ = S(SALA + "LUS if(a0.x>.02){ float x=9.; vec3 q=p-vec3(0,.85,1.5); u(x,caja(q,vec3(1.9,.85,.25),.1),15,q); u(x,caja(q-vec3(0,.42,.22),vec3(1.35,.27,.06),.03),73,q); J(x)}")
LUJO = "d=sala(p,-3.6); { vec3 q=vec3(abs(p.x)-2.35,p.y,p.z+2.9); float x=cil(q-vec3(0,3.,0),.34+.03*sin(atan(q.x,q.z)*10.),3.,.05)*.8; u(d,x,4,p); u(d,cil(q-vec3(0,.2,0),.48,.2,.05),73,p); vec3 k=p-vec3(0,5.35,-1.2); k.xy=R(.06*sin(t*2.))*k.xy; if(length(k)<1.9){ u(d,tor(k,1.15,.07),73,k); u(d,cap(k,vec3(0,0,0),vec3(0,1.6,0),.05),73,k); for(int i=0;i<6;i++){ float f=float(i)*1.047; vec3 c=vec3(1.15*cos(f),.0,1.15*sin(f)); u(d,cap(k-c,vec3(0,.05,0),vec3(0,.28,0),.07),4,k); u(d,eli(k-c-vec3(0,.45,0),vec3(.07,.13,.07)),70,k); u(d,cap(k,c,vec3(0,.7,0),.03),73,k);} } else d=min(d,length(k)-1.6); } YA "
HOTEL = S(LUJO + "J(gente(p,gp,ge,3,ga,gz,gr)) OTRO(6) TERC(7) for(int i=0;i<2;i++){ vec3 c=i==0?a1.xyz:a2.xyz; float x=9.; vec3 q=p-c; if(length(q)>1.) x=length(q)-.7; else { q.xy=R(i==0?.3:-.3)*q.xy; u(x,cap(q,vec3(0,-.45,0),vec3(0,.35,0),.09),10,q); u(x,max(torz(q-vec3(0,.52,0),.17,.09),-caja(q-vec3(0,.72,0),vec3(.09,.2,.3),.02)),10,q);} J(x)}")
SHHH = S(SALA + "LUS")
DESARMA = S(CALLE + "J(torre(p)) for(int i=0;i<2;i++){ float g=float(i)*2.-1.; float x=9.; vec3 q=p-tp_-vec3(g*1.75,2.3+.5*sin(t*8.+g),1.); if(length(q)>1.3) x=length(q)-1.1; else { q.x*=g; q.xy=R(.5+.4*sin(t*8.+g))*q.xy; u(x,cap(q,vec3(.75,-.6,0),vec3(-.1,.15,0),.11),32,q); vec3 k=q-vec3(-.25,.27,0); k.xy=R(.86)*k.xy; u(x,max(torz(k,.24,.12),-caja(k-vec3(0,.3,0),vec3(.13,.25,.4),.02)),10,q);} J(x)}")
ELIGE = S(LUJO + "J(gente(p,gp,ge,11,ga,gz,gr)) OTRO(9) TERC(7) { float x=9.; vec3 q=p-vec3(a0.x,.04,.35); u(x,cil(q,.95,.05,.03),70,q); J(x) } for(int i=0;i<3;i++){ float f=float(i); float k=fract(t*1.3+f*.33); vec3 q=p-hp-vec3((f-1.)*.75,.75-.9*k,.75); float x=9.; u(x,smin(esf(q,.09),cap2(q,vec3(0),vec3(0,.2,0),.07,.01),.05),8,q); J(x*.9)} if(a0.y>.02){ vec3 q=(p-gp-vec3(0,-1.2,1.3))/a0.y; float x=9.; q.xy=R(.785)*q.xy; u(x,min(caja(q,vec3(1.25,.17,.12),.08),caja(q,vec3(.17,1.25,.12),.08)),32,q); J(x*a0.y)}")
PEZ = S("u(d,p.z+3.,a0.y>.5?35:50,p); if(a0.y<.5) u(d,rayos(p,-3.),50,p); u(d,p.y+.12*sin(p.x*2.)-.05,a0.y>.5?22:2,p); YA if(a0.x>.5) OTRO(9) J(pez(p,a1.xyz,a2.x,a1.w,a2.y)) if(a0.y>.5) for(int i=0;i<7;i++){ float f=float(i); float x=torz(p-vec3(-2.+4.*fract(f*.618),6.*fract(t*.35+f*.37),-.8+.5*sin(f*3.)),.13+.05*sin(f*5.),.035); if(x<b_max()){} float y=9.; u(y,x,4,p); J(y)} if(a2.z<8.){ float x=9.; vec3 q=p-vec3(a2.w,a2.z,a1.z+.5); u(x,cap(q,vec3(0,.45,0),vec3(0,7.,0),.03),4,q); u(x,cap(q,vec3(0,.45,0),vec3(0,-.10,0),.06),10,q); vec3 k=q-vec3(-.24,-.10,0); u(x,max(torz(k,.24,.06),k.y),10,q); u(x,cap2(q,vec3(-.48,-.1,0),vec3(-.40,.14,0),.06,.02),10,q); vec3 b=q-vec3(-.1,.05,.1); b.xy=R(.2+.1*sin(t*9.))*b.xy; if(a0.z>.5) u(x,billete(b*.8)/.8,86,b); J(x)}").replace("if(x<b_max()){} ", "")
MESA = S(LUJO + "LUS OTRO(9) { float x=9.; u(x,caja(p-vec3(0,.62,.75),vec3(3.,.14,.75),.08),15,p); J(x) } J(valija(p)) if(a0.x>.02){ vec3 q=(p-a1.xyz)/a0.x; float x=9.; u(x,torz(q,.36,.08),30,q); u(x,cilz(q,.33,.02,.01),8,q); u(x,cap(q,vec3(.27,-.27,0),vec3(.62,-.62,0),.09),9,q); J(x*a0.x)}")
HUYE = S("u(d,p.y+.05*vn(p*2.+vec3(t*5.,0,0)),33,p); u(d,caja(p-vec3(0,.02,.4),vec3(30,.06,1.0),.03),36,p); u(d,p.z+9.,82,p); for(int i=0;i<4;i++){ float f=float(i); float x0=mod(f*2.9-t*1.6,11.6)-5.8; vec3 q=p-vec3(x0,-.3,-6.); float h=3.6+.7*sin(f*3.); u(d,(max(length(q.xz)*.85+q.y*.55-h*.55,-q.y))*.7,88,p);} for(int i=0;i<4;i++){ float f=float(i); float x0=mod(f*2.3-t*6.,9.2)-4.6; vec3 q=p-vec3(x0,0,-1.9); if(length(q.xz)>1.3){ d=min(d,length(q.xz)-1.); continue; } u(d,cap(q,vec3(0),vec3(0,.7,0),.12),9,q); u(d,max(length(q.xz)*.9+(q.y-2.3)*.38,-(q.y-.6))*.85,14,q);} YA LUS J(valija(p)) for(int i=0;i<5;i++){ float f=float(i); float k=fract(t*1.1+f*.2); vec3 q=p-wp-vec3(-.3-2.6*k,.5+.8*sin(k*3.1+f),.2*sin(f*4.)); q.xy=R(t*6.+f)*q.xy; q.yz=R(t*4.+f)*q.yz; float x=9.; u(x,billete(q),86,q); J(x)}")
VERGU = S(CALLE + "OTRO(9) TERC(10) if(a0.x<1.){ float x=9.; vec3 q=p-hp-vec3(0,.12+3.2*a0.x,.05); q/=he.x; if(length(q)>2.3) x=length(q)-1.9; else { vec3 k=q; float c=caja(k,vec3(1.09+.03*sin(k.y*9.),1.30,1.10),.10); for(int i=0;i<2;i++){ vec3 e=q-vec3(i==0?-.36:.36,.17,1.1); c=max(c,-cilz(e,.25,.5,.02)); } c=max(c,-caja(k-vec3(0,-.3,0),vec3(1.06,1.45,1.02),.08)); u(x,c*.85,17,q); } J(x*he.x)} { float x=9.; vec3 q=p-a1.xyz; u(x,caja(q,vec3(.24,.32,.05),.03),4,q); u(x,caja(q-vec3(0,.3,.02),vec3(.25,.05,.06),.02),3,q); J(x)}")
PIENSA = S(RAY % 3 + "LUS J(diario(p,a1.xyz,a1.w,.75))")
CORRE = S(CALLE.replace("paris(p)", "paris(p-vec3(a0.x,0,0))") + "LUS OTRO(10) if(a0.y>.5){ float x=9.; vec3 q=(p-a1.xyz)/.95; q.xy=R(.25*sin(t*20.))*q.xy; vec3 k=vec3(abs(q.x),q.yz); u(x,smin(cap2(k,vec3(.04,0,0),vec3(.42,-.04,0),.11,.09),cap2(k,vec3(.42,-.04,0),vec3(.66,.22,0),.09,.03),.06),5,q); J(x*.95)} J(valija(p))")
VUELVE = S(RAY % 30 + "LUS OTRO(6) J(torre(p)) J(etiqueta(p,tp_+vec3(-.10,1.68,1.25),a0.x,a0.y)) if(a0.z>.02){ float x=9.; vec3 q=p-vec3(1.55,1.3,1.3); u(x,caja(q,vec3(.42,.28,.3),.1),32,q); J(x)}")
CELDA = S("u(d,p.y+.03*vn(p*2.),69,p); u(d,p.z+2.6-.08*vn(p*1.5),69,p); { vec3 q=p-vec3(-1.2,4.35,-2.5); u(d,caja(q,vec3(.6,.5,.12),.05),82,p); for(int i=0;i<3;i++) u(d,cap(q-vec3((float(i)-1.)*.32,0,.12),vec3(0,-.5,0),vec3(0,.5,0),.05),10,q); } YA LUS { float x=9.; vec3 q=p-vec3(0,a0.x,1.35); float k=q.x-.78*clamp(floor(q.x/.78+.5),-4.,4.); u(x,length(vec2(k,q.z))-.10,10,q); u(x,caja(q-vec3(0,5.2,0),vec3(4.,.14,.16),.05),10,q); u(x,caja(q-vec3(0,.55,0),vec3(4.,.12,.15),.05),10,q); x=max(x,-q.y-.02); J(x) } J(etiqueta(p,vec3(.78,a0.x+2.55,1.55),a0.z,a0.y))")
TRUCO = S(RAY % 27 + "J(contrato(p)) if(a0.x>.02){ vec3 q=(p-vec3(-.02,2.45,1.7))/a0.x; float x=9.; u(x,cilz(q,1.12,.14,.06),4,q); u(x,torz(q,1.15,.17),30,q); u(x,cap(q,vec3(0,1.2,0),vec3(0,1.5,0),.16),10,q); for(int i=0;i<2;i++){ vec3 k=q-vec3(i==0?-.75:.75,1.12,0); u(x,eli(k,vec3(.34,.28,.2)),32,q);} float an=t*9.; u(x,cap(q,vec3(0,0,.20),vec3(.85*sin(an),.85*cos(an),.20),.06),32,q); u(x,cap(q,vec3(0,0,.20),vec3(.5*sin(an*.2),.5*cos(an*.2),.20),.08),5,q); for(int i=0;i<8;i++){ float f=float(i)*.785; u(x,esf(q-vec3(.92*sin(f),.92*cos(f),.16),.07),5,q);} J(x*a0.x)} if(a0.y>.02){ vec3 q=(p-vec3(0,2.3,2.))/(a0.y*.84); float x=9.; u(x,torz(q,1.75,.20),32,q); q.xy=R(.785)*q.xy; u(x,caja(q,vec3(1.72,.19,.12),.08),32,q); J(x*a0.y*.84)} J(pluma(p,a1.xyz,a1.w,a0.z))")

# ---------------------------------------------------------------- dibujos impresos
def _atlas(f):
    su = skia.Surface(1024, 640); c = su.getCanvas(); f(c); return su.toarray(colorType=skia.kRGBA_8888_ColorType)
def _tx(c, s, cx, y, tam, col=0xFF101B2B, ancho=None):
    f = skia.Font(P.FU, tam); w = f.measureText(s)
    if ancho and w > ancho: f.setSize(tam * ancho / w); w = f.measureText(s)
    c.drawString(s, cx - w / 2, y, f, skia.Paint(Color=col, AntiAlias=True))
def _torrecita(c, x, y, h, col):
    p = skia.Path(); p.moveTo(x, y - h); p.quadTo(x + h * .06, y - h * .35, x + h * .28, y); p.lineTo(x + h * .15, y); p.quadTo(x, y - h * .3, x - h * .15, y); p.lineTo(x - h * .28, y); p.quadTo(x - h * .06, y - h * .35, x, y - h); c.drawPath(p, skia.Paint(Color=col, AntiAlias=True))
def _contrato(c, sello=False, tag="¡OFERTA!"):
    c.clear(0xFFF6EFDD); pa = lambda col: skia.Paint(Color=col, AntiAlias=True)
    _tx(c, "CONTRATO", 224, 92, 66, ancho=390); _torrecita(c, 224, 290, 170, 0xFFC9601A)
    for i, w in enumerate((360, 330, 350, 240)): c.drawRoundRect(skia.Rect.MakeXYWH(44, 330 + i * 38, w, 14), 7, 7, pa(0xFF9AA0AA))
    _tx(c, "FIRMÁ ACÁ", 224, 596, 38, 0xFFC5202A); c.drawRect(skia.Rect.MakeXYWH(50, 540, 348, 7), pa(0xFF101B2B))
    c.drawRect(skia.Rect.MakeXYWH(512, 0, 512, 256), pa(0xFFD8202C)); c.drawRoundRect(skia.Rect.MakeXYWH(530, 16, 476, 224), 24, 24, pa(0xFFFFD24A)); _tx(c, tag, 768, 162, 120, 0xFFB3121E, 430)
CONT, CONT2, CONT3 = [_atlas(lambda c, g=g: _contrato(c, tag=g)) for g in ("¡OFERTA!", "¡OTRA VEZ!", "SE VENDE")]
def _diario(c, tit, sub):
    c.clear(0xFFEDE6D3); _tx(c, "LE JOURNAL", 512, 88, 80, ancho=900); c.drawRect(skia.Rect.MakeXYWH(30, 108, 964, 8), skia.Paint(Color=0xFF101B2B)); _tx(c, tit, 512, 222, 108, 0xFFB3121E, 940); _tx(c, sub, 512, 306, 70, ancho=940); c.drawRect(skia.Rect.MakeXYWH(352, 340, 320, 280), skia.Paint(Color=0xFFBFD6DC)); _torrecita(c, 512, 612, 250, 0xFF7A3A12)
    for k in (40, 704):
        for i in range(7): c.drawRoundRect(skia.Rect.MakeXYWH(k, 350 + i * 38, 280 - 50 * (i % 3 == 2), 14), 7, 7, skia.Paint(Color=0xFF9A958A, AntiAlias=True))
DIA1 = _atlas(lambda c: _diario(c, "¡LA TORRE", "CUESTA UNA FORTUNA!")); DIA2 = _atlas(lambda c: _diario(c, "HOY: NADA", "TODO TRANQUILO"))

# ---------------------------------------------------------------- dirección
ABA = lambda s: (s * 1.05, -2.45, .35)          # brazo caído
def per(q, x=0, y=2.6, z=0, e=1., gi=0., paso=0., boca=.5, enojo=0., mx=0., my=0., mi=ABA(-1), md=ABA(1)):
    n = dict(g=("gp", "ge", "ga", "gz", "gr"), h=("hp", "he", "ha", "hl_", "hr_"), k=("kp", "ke", "ka", "kl_", "kr_"))[q]; return dict(zip(n, ((x, y, z), (e, gi, paso, 0), (boca, enojo, mx, my), mi, md)))
def lerp(a, b, k): return tuple(mez(x, y, k) for x, y in zip(a, b))
FDO = lambda a, b: dict(f1=a, f2=b)
VERDE, MORA, FUEGO, CIELO, ORO, ROJO = FDO((.04, .42, .40), (.10, .62, .50)), FDO((.20, .10, .52), (.45, .16, .62)), FDO((.80, .16, .10), (.95, .45, .08)), FDO((.05, .30, .66), (.16, .52, .86)), FDO((.80, .30, .04), (.96, .58, .08)), FDO((.55, .04, .12), (.80, .12, .20))
CAM = lambda x=0., z=10.3, y=2.1: (x, y, z)
BASE = dict(a0=(0, 0, 0, 0), a1=(0, 0, 0, 0), a2=(0, 0, 9, 0), a3=(0, 2.4, 0, 0), lf=(0, 0, 0, 0), verde=0., cana=0., vp=(0, 0, 0), vr=(0, 0, 0, 0), wp=(0, 0, 0), wr_=(0, 0, 0, 0), tp_=(0, 0, 0), te=(0, 0, 0, 0), tg=(0, 0, 0, 0), f1=(.2, .1, .5), f2=(.4, .1, .6))
_dib = dibuja
def dibuja(gl, t, cam, mir, foc=2.45, piz=CONT, tex=(), **k):          # ningún cartel pasa del 92 % del ancho
    tex = [(*q[:4], q[4] if len(q[0]) < 4 else min(q[4], .175 * (math.dist(cam, mir) - q[3]) / foc), *q[5:]) for q in tex]; return _dib(gl, t, cam, mir, foc, piz=piz, tex=tex, **{**BASE, "a3": (0, 2.4, t * .12, 0), **k})
tor_ = lambda x, y, z, e, gi=0., boca=.3, miedo=0., mx=0., des=0.: dict(tp_=(x, y, z), te=(gi, 0, e, 0), tg=(boca, miedo, mx, des))
hoja = lambda x, y, z, e, gi=0.: dict(vp=(x, y, z), vr=(gi, 0, e, 0))
vali = lambda x, y, z, e, gi=0.: dict(wp=(x, y, z), wr_=(gi, 0, e, 0))
C = lambda s, d, x=0, y=5.15, z=.4, e=.74, m=22, hasta=99: (s, x, y, z, e * pop(d) * (d < hasta), m)      # cartel: aparece en d=0

def gancho(t, d):                                  # d: segundos desde el arranque; negativo en el cierre del bucle
    k = ss(1.80, 2.12, d); z = ss(-.9, 1.3, d); sx, sy = sac(t, d - 2.1, 7, .05); b = abs(sin(t * 6)); s = ss(-1.5, -.2, d)
    X, Y, E = -.92, 2.95, .84; ca = (X - .72 * E, Y - 1.45 * E, 1.15); w = lerp(ca, (.05, 2.05, 3.1), k)
    return dibuja(HOOK, t, (mez(-.30, .05, z) + sx, 2.4 + sy, mez(7.0, 10.0, z)), (mez(-.10, .05, z), 2.45, 0), 2.45, foco=mez(6.6, 9.2, z) - 2.6 * k, ab=.55, **VERDE, tex=[C("¡BARATITA!", d - 1.5, y=5.3, hasta=.55), C("¿FIRMÁS?", d - 2.07, y=5.05, z=1., m=32)],
        **per("g", X, Y + .05 * b, 0, E, .05 * sin(t * 5) - .10 * k, boca=.35 + .45 * abs(sin(t * 10)), enojo=-.35, mx=.7 - .7 * k, my=.1, mi=lerp((-.80, -1.70, 1.0), (-.95, -1.25, 1.6), k), md=lerp((1.35, -.75 + .14 * sin(t * 9), .75), (1.45, -.55, 1.3), k)), lf=(0, 0, 0, .16 * max(0, sin(t * 5)) * (1 - k)),
        **tor_(1.18, .05, -.9, .74, .03 * sin(t * 4), boca=-.35, miedo=.9, mx=-1 if d < 1.8 else .0), a0=(.18 * sin(t * 5), .95, .95 * k, 0), a1=(1.05, 1.15 + .12 * sin(t * 9), 3.4, -.5 + .1 * sin(t * 9)), **hoja(*w, mez(.46, .80, k), -.10 + .06 * sin(t * 6)))

def cuadro(t):
    E = lambda i: T[i] - .06
    if t < E(1): return gancho(t, t)
    if t < E(2):
        d = t - T[1]; n = 0 if d < .5 else 1 if d < 1.07 else 2 if d < 1.57 else 3; c = d - (0, .5, 1.07, 1.57)[n]; sx, sy = sac(t, c, 8, .07); f = sin(t * (5 + 3 * n)); x = .95 * f
        return dibuja(ELEGI, t, CAM(sx, 9.6 - .35 * d, 2.3 + sy), (0, 2.45, 0), 2.4, foco=8.3, ab=.5, **CIELO, tex=[("SÍ", -.93, 1.45, 1.6, .42, 33), ("NO", .93, 1.45, 1.6, .42, 32), ("ELEGÍ" if n == 0 else str(4 - n), 0, 2.95, 1.3, (.60 if n == 0 else .95) * pop(c), 22 if n < 3 else 32)],
            **per("g", 0, 4.35 + .10 * abs(sin(t * 7)), -.4, .72, .06 * sin(t * 7), boca=.6, enojo=-.5, mx=f, my=-.9, mi=(-1.75, -.85, 1.3), md=(1.75, -.85, 1.3)), **hoja(0, 1.95, .35, 1.62), a0=(0, 0, .9, 0), a1=(x, 1.75 + .25 * abs(cos(t * (5 + 3 * n))), 2.0, -.45))
    if t < E(3):
        d = t - T[2]; v = d - 1.70; h = pop(v); ca = ss(0, .42, v) ** 2; sx, sy = sac(t, v - .40, 6, .16); q = v < 0
        return dibuja(CAE, t, CAM(sx, 10.4 - .35 * d, 2.1 + sy), (0, 2.45, 0), foco=9.3, ab=.6, **(MORA if q else ROJO), tex=[C("¡FELICITACIONES!", d - .62, hasta=1.05), C("¡ESTAFADO!", v, m=32, hasta=.42), C("VICTOR LUSTIG", v - .44)],
            **per("g", -1.05 if q else mez(-1.05, -.85, h), 3.05 + .16 * abs(sin(t * 11)) * (not q), .3, .78, .05 * sin(t * 5) - .08 * h, boca=.5 if q else 1., enojo=-.3 if q else .7, mx=.8, my=0, mi=ABA(-1) if q else (-.62, -2.35, .75), md=(1.35, -1.1 + .2 * sin(t * 14), .8) if q else (.55, -2.35, .75)),
            **per("h", 1.15, 2.55 + .22 * abs(sin(t * 10)) * q, .4, .62, .08 * sin(t * 10) * q, boca=1. if q else -1., enojo=-.5 if q else -1, mx=0 if q else -.9, my=0 if q else .3, mi=(-1.2, .25, .5) if q else (-.9, -1.9, .8), md=(1.2, .25, .5) if q else (.9, -1.9, .8)),
            **tor_(.35, .05, -1.9, .82, .04 * sin(t * 6) * q - 1.45 * ca + .10 * exp(v - .42, 6) * abs(sin(v * 18)) * (v > .42), boca=.6 if q else -.9, miedo=0. if q else 1.), a0=(0 if q else 1, 1 if q else 0, 0, 0), **hoja(1.15, 1.35, 1.25, 0 if q else .42, .1 * sin(t * 20)))
    if t < E(4):
        d = t - T[3]; v = d - 1.66
        if v < 0: return dibuja(PARIS, t, CAM(-.8 + .5 * d, 9.2 + .5 * d, 1.9), (0, 2.75, -.5), foco=9.8, ab=.6, luz=TARDE, tex=[C("PARÍS, 1925", d, y=5.55, z=.8, m=4)], **tor_(0, .05, -1.0, .80, .03 * sin(t * 5) + .10 * exp((t * 1.3) % 1, 5), boca=-.4, miedo=.8, mx=sin(t * 3)))
        c = d - 3.70; o = ss(-.3, .1, v); u = ss(.75, 1.75, v); return dibuja(DIARIO, t, (mez(-.5 + .5 * v, .15, u), mez(1.9, 2.1, u), mez(6.6 - .5 * v, 9.6, u)), (mez(-.2 + .2 * v, .02, u), mez(1.75, 2.45, u), 0), foco=mez(5.3 - .5 * v, 8.4, u), ab=.6, piz=DIA1, tex=[C("¡CARÍSIMO!", c, y=5.3, z=.3, m=32)], a0=(max(0, pop(d - 3.3)), 0, 0, 0), a1=(0, mez(.4, 1.40, o), 1.15, .03 * sin(t * 7)),
            **per("g", 0, 3.0 + .12 * max(0, pop(c)), 0, .92, .03 * sin(t * 6), boca=.2 if c < 0 else .9, enojo=.3 if c < 0 else -.8, mx=.9 * sin(t * 9) * (c < -.4), my=-.9 if c < -.4 else .5, mi=(-1.55, -1.75, 1.0), md=(1.55, -1.75, 1.0)), lf=(0, 0, 0, .25 * max(0, pop(c))))
    if t < E(5):
        d = t - T[4]; v = d - 1.28
        if v < 0:
            b = pop(d - .45); return dibuja(DISFRAZ, t, CAM(-.3 + .3 * d, 9.7 - .6 * d), (0, 2.45, 0), foco=9., ab=.7, pared=AZUL, tex=[C("DIRECTOR", .3 + d, y=1.27, z=1.85, e=.38, m=5), C("¡PUF!", d, m=4, hasta=.45), C("¡JEFE TRUCHO!", d - .47)], a0=(1, 0, 0, 0), lf=(max(0, b), 0, 0, .2 * max(0, sin(t * 10))),
                **per("g", 0, 3.35 + .10 * abs(sin(t * 9)), 0, .88, .04 * sin(t * 9), boca=.5, enojo=.5 * b, mx=.4 * sin(t * 4), my=.4, mi=lerp(ABA(-1), (-.55, -2.3, .75), b), md=lerp(ABA(1), (1.35, -.35, .75), b)))
        e = [ss(.12 * i, .12 * i + .4, v) for i in range(3)]; y = [.14 * abs(sin(t * 10 + i)) for i in range(3)]; H = v - 1.02
        return dibuja(HOTEL, t, CAM(.3 - .25 * v, 10.4 - .4 * v, 2.2), (0, 2.65, 0), foco=9.7, ab=.6, pared=ROSA, tex=[C("CHATARREROS", v, y=5.35, z=1., m=4, hasta=.98), C("HOTEL DE LUJO", H, y=5.35, z=1.)],
            **per("g", mez(-4.5, -1.42, e[0]), 2.95 + y[0], 0, .66, .06 * sin(t * 10), t * 14 * (e[0] < 1), boca=.6, mx=.6, md=(1.05, -1.2, .8)), **per("h", mez(4.5, 1.42, e[1]), 2.95 + y[1], 0, .66, -.06 * sin(t * 10), t * 14 * (e[1] < 1), boca=.6, mx=-.6, mi=(-1.05, -1.2, .8)), **per("k", 0, mez(7.5, 2.6, e[2]) + y[2], .7, .58, .05 * sin(t * 9), boca=.9, my=.7, mi=(-1.2, -.3, .5), md=(1.2, -.3, .5)),
            a1=(mez(-4.5, -1.42, e[0]) + .72, 2.95 + y[0] - .55, .75, 0), a2=(mez(4.5, 1.42, e[1]) - .72, 2.95 + y[1] - .55, .75, 0))
    if t < E(6):
        d = t - T[5]; v = d - 1.10; w = d - 2.06
        if v < 0: return dibuja(SHHH, t, (.1 * sin(t * 2), 2.5, 8.2 - 1.3 * d), (0, 2.55, 0), foco=7.0 - 1.2 * d, ab=.8, pared=VIOL, luz=NOCHE, tex=[C("SHHHHH...", d, y=4.72, z=.8, e=.56, m=4)], lf=(1, 0, 0, 0), **per("g", 0, 2.75, 0, .98, .05 * sin(t * 4), boca=.06, enojo=.3, mx=sin(t * 7), my=0, mi=ABA(-1), md=(.16, -.92, 1.22)))
        if w < 0: return dibuja(DESARMA, t, CAM(.4 - .4 * v, 10.6), (0, 2.75, 0), foco=10.4, ab=.6, tex=[C("¡A DESARMARLA!", v, y=5.85, z=1., m=32)], **tor_(0, .05, -.6, .66, 0, boca=.9, miedo=1., mx=sin(t * 14), des=.75 * max(0, pop(v - .10))))
        j = lambda i: .30 * abs(sin(t * 9 + i * 1.1)); up = lambda s, i: (s * 1.1, .55 + .3 * sin(t * 14 + i), .4)
        return dibuja(HOTEL, t, CAM(-.2 + .2 * w, 10.2 - .6 * w, 2.2), (0, 2.65, 0), foco=9.5, ab=.6, pared=ROSA, tex=[C("¡YO! ¡YO!", w, y=5.35, z=1.)], **per("g", -1.42, 2.9 + j(0), 0, .66, .1 * sin(t * 9), boca=1., enojo=-.3, mx=.5, mi=up(-1, 0), md=(.9, -1.6, .8)), **per("h", 1.42, 2.9 + j(1), 0, .66, -.1 * sin(t * 9), boca=1., enojo=-.3, mx=-.5, md=up(1, 1), mi=(-.9, -1.6, .8)), **per("k", 0, 2.45 + j(2), .7, .58, boca=1., mi=up(-1, 2), md=up(1, 3)), a1=(-.83, 2.9 + j(0) - .8, .75, 0), a2=(.83, 2.9 + j(1) - .8, .75, 0))
    if t < E(7):
        d = t - T[6]; a = d - 1.02; n = d - 1.88; g = d - 2.10; R0, P0, K0 = -1.28, 1.35, .05; x = mez(1.4 * sin(t * 5), R0, ss(0, .2, a)); x = mez(x, P0, ss(0, .25, g)); z = ss(.1, .5, g)
        return dibuja(ELIGE, t, (mez(0, .9, z), mez(2.2, 2.5, z), mez(10.3, 7.6, z)), (mez(0, 1.0, z), mez(2.65, 2.75, z), 0), foco=mez(9.7, 7.0, z), ab=.6, pared=AZUL, luz=NOCHE, tex=[C("¿A QUIÉN?", d, y=5.4, z=1., m=4, hasta=.98), C("¿AL MÁS RICO?", a, y=5.4, z=1., hasta=.84), ("NO.", 0, 5.4, 1., .74 * pop(n) * (g < .1), 32) if g < .1 else ("¡A ÉL!", 1.0, 4.72, 1., .48 * pop(g - .1), 33)], a0=(x, max(0, pop(n, 14)), 0, 0),
            **per("g", R0, 2.95, 0, .66, .04 * sin(t * 5), boca=.8 if n < 0 else -.8, enojo=.3 if n < 0 else -1, my=.2, mi=(-.6, -2.4, .75), md=(.6, -2.4, .75)), **per("h", P0, 2.80, 0, .62, .035 * sin(t * 45), boca=-1., enojo=-1., mx=.9 * sin(t * 13), my=-.1, mi=(-.30, -1.45, .85), md=(.30, -1.45, .85)), **per("k", K0, 2.6, -.9, .56, 0, boca=.4, mx=sin(t * 4)))
    if t < E(8):
        d = t - T[7]; v = d - 1.95; w = d - 2.62
        if v < 0: s = pop(d); return dibuja(PEZ, t, CAM(0, 9.4 - .5 * d, 2.3), (0, 2.5, 0), foco=8.4, ab=.6, **ORO, tex=[C("POISSON", d - .35, m=4, hasta=.5) if d < .85 else C("¿EN FRANCÉS?", d - .85)], a0=(1, 0, 0, 0), **per("h", 0, 2.85 + .05 * abs(sin(t * 8)), .2, .95, .03 * sin(t * 30) if d < .85 else .10 * sin(t * 5), boca=-.7 if d < .85 else .2, enojo=-.8, mx=.6 * sin(t * 6), my=.3, mi=(-.35, -1.7, .85), md=(.35, -1.7, .85)))
        u = ss(.42, .85, w) ** 2 * 5; by = 2.55 + .15 * sin(t * 5) * (w < 0); hy = mez(6.5, by - .10, ss(-.35, .02, w)) + u; sx, sy = sac(t, w, 7, .08); e = pop(v)
        return dibuja(PEZ, t, CAM(sx, 9.2, 2.3 + sy), (0, 2.5, 0), foco=8.4, ab=.6, tex=[C("¡PESCADO!", v, m=4, hasta=.66), C("¡PICÓ!", w, y=4.75, z=1.5)], a0=(0, 1, 1 if w < 0 else 0, 0), a1=(-.08, by + u, .3, (.10 * sin(t * 8) if w < 0 else .55 + .25 * sin(t * 30))), a2=(1.15 * max(.03, e), 1. if -.35 < w < 0 else .35, hy, mez(.85, .62, ss(-.05, .05, w))))
    if t < E(9):
        d = t - T[8]; c = d - 1.28; m = d - 2.24; q = pop(m); sx, sy = sac(t, m, 7, .07); L = lambda k: ss(0, .3, k); gx = -1.10 + .28 * L(c) * (m < 0)
        return dibuja(MESA, t, CAM(.25 - .1 * d + sx, 10. - .4 * d, 2.2 + sy), (0, 2.6, 0), foco=9.3, ab=.6, pared=VERD, tex=[C("¿MMM...?", d - .3, y=5.4, z=1., m=4, hasta=.95), C("PSST...", c, y=5.4, z=1., hasta=.93), C("¡QUIERO COIMA!", m, y=5.4, z=1., m=32)], a0=(max(0, pop(d - .5)) * (c < .2), 0, 0, 0), a1=(.62, 3.12, 1.25, 0), lf=(1, 0, 0, 0),
            **per("g", gx, 3.10, 0, .78, -.16 * L(c) * (m < 0), boca=.1 if c < 0 else .35 + .3 * abs(sin(t * 12)) if m < 0 else .8, enojo=0 if m < 0 else .4, mx=.9, my=0 if c > 0 else .5, md=lerp((.75, -2.3, .8), (1.35, -1.55 + .10 * sin(t * 18), 1.1), max(0, q))), **per("h", 1.12, 2.85 + .15 * max(0, q), 0, .74, .05 * sin(t * 4) + .06 * (m > 0) * sin(t * 30), boca=-.6 if m < 0 else 1., enojo=.9 if m < 0 else -1., mx=-.9, my=.1, mi=(-1.0, -1.2, 1.2) if c < .2 else (-.8, -2.2, .8)))
    if t < E(10):
        d = t - T[9]; c = d - .55; w = d - 1.62; k = ss(.05, .5, w); q = w > 0; X = mez(1.0, -.35, k)
        return dibuja(MESA, t, CAM(-.2 + .1 * d, 9.7 - .3 * d, 2.2), (0, 2.6, 0), foco=9.1, ab=.6, pared=VERD if not q else AMAR, tex=[C("¡CLARO!", d, y=5.4, z=1., m=33, hasta=.5), C("ES CORRUPTO...", c, y=5.4, z=1., m=32, hasta=1.03), C("¡ES DE VERDAD!", w, y=5.4, z=1., m=33)], lf=(1, 0, 0, .3 * max(0, pop(w - .5)) * abs(sin(t * 8))),
            **per("g", -1.10, 3.10 + .1 * abs(sin(t * 9)) * q, 0, .78, .04 * sin(t * 5), boca=.15 if not q else .95, enojo=.3 if not q else -.4, mx=.9, my=-.5 * q, md=(1.15, -1.75, 1.1), mi=(-.9, -2.3, .7)), **per("h", 1.12, 2.85 + .2 * abs(sin(t * 10)), 0, .74, .08 * sin(t * 10), boca=.9, enojo=-.7, mx=-.9 if q else .2, my=.5 * (not q), mi=(mez(-.5, -1.5, k), -1.75, 1.15) if q else (-.5, -1.1, 1.1), md=(1.3, -.1, .5) if not q else (.9, -2.2, .7)), **vali(X + .1, 1.45 + .35 * sin(pi * k), 1.25, .74 * max(0, pop(w + .3)), .1 * sin(t * 8)))
    if t < E(11):
        d = t - T[10]; v = d - 1.12; f = t * 19; x = mez(-2.6, .25, ss(0, .4, d)) + .15 * sin(t * 3); b = .22 * abs(sin(f))
        return dibuja(HUYE, t, CAM(.2, 10.2 - .3 * d, 2.0), (0, 2.4, 0), foco=9.3, ab=.6, tex=[C("¡CHAU!", d - .1, m=4, hasta=.98), C("AUSTRIA", v)], lf=(0, 0, 0, .15 + .2 * abs(cos(f))),
            **per("g", x, 3.0 + b, .3, .86, -.20, f, boca=1., enojo=-.5, mx=.8 if (t * 1.2) % 1 < .6 else -.9, mi=(-1.25, -1.4 + .5 * sin(f), .7), md=(1.25, -1.9, .8)), **vali(x + 1.30, 1.05 + b, 1.0, .72, .15 * sin(f)))
    if t < E(12):
        d = t - T[11]; v = d - 1.10; w = d - 1.72; k = ss(0, .22, w); r = ss(.35, 1.1, d); sx, sy = sac(t, w - .2, 7, .06); X, Y, E_ = -.86, 3.55 - .30 * r, .82
        no = .14 * sin(t * 18) * (w > .3); return dibuja(VERGU, t, CAM(-.25 + .15 * d + sx, 10. - .5 * d, 2.1 + sy), (.05, 2.5, 0), foco=9.2, ab=.6, tex=[C("¿Y POISSON?", d, m=4, hasta=.55), C("¡QUÉ PAPELÓN!", d - .6, m=32, hasta=1.1), C("NADA, NADA...", w)], a0=(1 - k if w > 0 else 1.05, 0, 0, 0), a1=(mez(4.2, 1.32, ss(.35, .8, d)) - .52, 2.02, 1.0, 0), verde=.95 * r,
            **per("h", X, Y, .3, E_, no, boca=-1., enojo=-1., mx=.7 * sin(t * 7), my=-.6 if w < 0 else 0, mi=lerp((-.40, -1.55, .85), (-1.30, -.55, .6), k), md=lerp((.40, -1.55, .85), (1.30, -.55, .6), k)), **per("k", mez(4.2, 1.32, ss(.35, .8, d)), 3.15 + .08 * abs(sin(t * 6)), 0, .76, -.06, t * 14 * (d < .8), boca=.1, enojo=.2, mx=-.9, my=-.2, mi=(-.72, -1.85, 1.0), md=(.55, -1.7 + .06 * sin(t * 25), .95)))
    if t < E(13):
        d = t - T[12]; v = d - .95; z = ss(0, 1.7, d); r = .10 * sin(t * 16) * (v > 0); o = ss(-.15, .15, v)
        return dibuja(PIENSA, t, (.25 - .25 * z, 2.5, mez(9.6, 6.9, z)), (0, mez(2.5, 2.9, z), 0), foco=mez(8.8, 6.0, z), ab=.7, luz=NOCHE, piz=DIA2, **ROJO, tex=[C("¿NADIE SE ENTERÓ?", v, y=4.95, z=.2, m=4)], a1=(0, mez(1.75, -1.5, o), 1.15, .03 * sin(t * 7)), **per("g", 0, 3.0, 0, .92, .04 * sin(t * 4), boca=.1 if v < 0 else .75, enojo=mez(0, .9, o), mx=.8 * sin(t * 6) * (1 - o), my=-.8 * (1 - o), mi=lerp((-1.05, -1.4, .95), (-.16 + r, -1.35, 1.1), o), md=lerp((1.05, -1.4, .95), (.16 - r, -1.35, 1.1), o)))
    if t < E(14):
        d = t - T[13]; c = d - .92; w = d - 2.42; q = d - 3.16
        if c < 0 or w < 0:
            p_ = c > .5; s = abs(sin(t * 16)) if p_ else 0; luz = DIA if not p_ else dict(DIA, kc=(2.0, .55, .55) if sin(t * 22) > 0 else (.55, .75, 2.1)); h = pop(c - .5)
            return dibuja(VUELVE, t, CAM(.2 - .1 * d, 10.2 - .3 * d, 2.2), (0, 2.6, 0), foco=9.4, ab=.6, luz=luz, piz=CONT2, **(ORO if not p_ else MORA), tex=[C("¡OTRA VEZ!", d, y=5.4, z=1., m=4, hasta=1.0), C("¿HOLA, POLICÍA?", c - .15, y=5.4, z=1., m=4)],
                **per("g", -1.2, 3.0 + .08 * abs(sin(t * 8)), .2, .76, .05 * sin(t * 5), boca=.8 if not p_ else -.9, enojo=-.4 if not p_ else -1, mx=.9, md=(1.35, -.8, .8) if not p_ else (.6, -.9, .9), mi=ABA(-1) if not p_ else (-.6, -.9, .9)), **per("h", 1.30, 2.75, .6, .66, .04 * sin(t * 6), boca=.4 if c < 0 else .35 + .5 * abs(sin(t * 13)), enojo=-.3 if c < 0 else .9, mx=-.9 if c < 0 else .3, my=0, md=lerp(ABA(1), (1.05, -.25, .55), pop(c)) if c > 0 else ABA(1), mi=(-.55, -2.2, .8)), **tor_(.12, .05, -1.5, .70, .03 * sin(t * 5), boca=-.6, miedo=1., mx=sin(t * 5)), a0=(.2 * sin(t * 6), .85, 0, 0))
        f = t * 20; s = ss(-.02, .10, q); gx = mez(.55, .95, ss(-.7, 0, w - .7)) + 2.6 * ss(.08, .65, q); px = mez(-3.2, -1.18, ss(0, .45, w)) + .5 * ss(.2, .6, q); b = .2 * abs(sin(f)); sx, sy = sac(t, q, 7, .08); a = q > 0
        return dibuja(CORRE, t, CAM(sx, 10.2 - .3 * w, 2.1 + sy), (0, 2.5, 0), foco=9.4, ab=.6, tex=[C("¡ALTO!", w, m=32, hasta=.72), C("¡POR UN PELO!", q)], a0=(-((t * 3.) % 2.35), 1 if a else 0, 0, 0), a1=(px + 1.45 * .8 + .12, 3.0 + .42, 1.05, 0), lf=(0, 1 if a else 0, 0, .25 * abs(sin(f))),
            **per("g", gx, 3.0 + b, .1, .78, -.2, f, boca=1., enojo=-1. if not a else -.4, mx=-.9, mi=(-1.25, -1.4 + .5 * sin(f), .7), md=(1.2, -1.9, .8)), **vali(gx + 1.12, 1.15 + b, .9, .6, .15 * sin(f)), **per("h", px, 3.0 + .2 * abs(cos(f)) * (not a), .3, .80, -.12 * (not a), f * (not a), boca=.9 if not a else -.8, enojo=1. if not a else -.9, mx=.9, my=.3 * a, md=(1.45, -.6 + .3 * sin(f) * (not a), .8) if not a else (1.45, .15, .75), mi=(-1.1, -1.6, .6)))
    if t < E(15):
        d = t - T[14]; v = d - .92; k = ss(-.16, .0, v); y = mez(7., 0, k ** 2) + .12 * exp(v, 7) * abs(sin(v * 20)) * (v > 0); sx, sy = sac(t, v, 6, .16); h = pop(v - .30)
        return dibuja(CELDA, t, CAM(.25 - .15 * d + sx, 10.2 - .5 * d, 2.1 + sy), (0, 2.55, 0), foco=8.8, ab=.6, luz=NOCHE, piz=CONT3, tex=[C("AÑOS DESPUÉS", d, y=5.4, z=.3, hasta=.80), C("ALCATRAZ", v, y=4.72, z=1.75, e=.56)], a0=(y, max(0, h) * .95, .15 * sin(t * 7), 0), lf=(0, 0, 1, 0), **per("g", -.12, 2.85, 0, .90, .03 * sin(t * 5), boca=-.8 if v < .3 else .7, enojo=-.8 if v < .3 else -.3, mx=.6 * (v > .3), my=.2, mi=lerp(ABA(-1), (-.74, -1.35, 1.40), k), md=lerp(ABA(1), (.99, -1.35, 1.40), k)))
    d = t - T[15]; w = d - 1.62; n = d - 2.98
    if t < T[15] + 3.62:
        s = pop(d - .75) if w < 0 else pop(w); x_ = pop(n, 13); sx, sy = sac(t, n, 7, .10); nn = n > 0
        if d < .72 or w < 0: return dibuja(PIENSA, t, (.1 * sin(t * 2), 2.6, 7.8 - .5 * d), (0, 2.7, 0), foco=6.8 - .5 * d, ab=.7, luz=NOCHE, **MORA, tex=[C("¿EL TRUCO?", d, y=4.98, z=.2, e=.60, m=4, hasta=.68), C("1. SECRETO", d - .72, y=4.98, z=.2, e=.60)], a1=(0, -4, 0, 0), **per("g", 0, 2.95, 0, .90, .06 * sin(t * 4), boca=.4 if d < .7 else .07, enojo=.4, mx=sin(t * 6), md=(.16, -.92, 1.22) if d > .7 else (1.3, -.6, .8), mi=ABA(-1)))
        return dibuja(TRUCO, t, CAM(sx, 9.8 - .2 * w, 2.3 + sy), (0, 2.5, 0), foco=8.4, ab=.5, **(FUEGO if not nn else ROJO), tex=[C("2. APURO", w, y=5.25, z=.8, hasta=1.36), C("¡NO FIRMES!", n, y=5.25, z=.8, m=4)], a0=(max(0, s) * (1 + .05 * sin(t * 25)) * (not nn), max(0, x_) if nn else 0, .95 * nn, 0), a1=(.55, .72 + 1.5 * ss(.1, .4, n), 2.6, -.5 - 2. * ss(.1, .5, n)), **hoja(0, 2.35, .1, 1.45, .03 * sin(t * 20)))
    return gancho(t, t - FIN)

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt, nota = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt, R.nota
    voz = lambda f, d, t, g=.25, sube=1.2, pan=0.: pon(p, vocecita(f, d, r, sube), t, g, pan)
    globo = lambda t, f=420, g=.45: pon(p, plop(f, .15), t, g)                                  # aparece un cartel
    fiu = lambda t, d=.3, g=.5: pon(p, soplo(d, 500, 4000, .6), t, g)
    caja_ = lambda t, g=.3: [pon(p, campana(q, .6), t + .07 * i, g) for i, q in enumerate((1980, 2640))]          # caja registradora
    def risa(t, n, f, pan=0.): [voz(f * (1 - .03 * i), .11, t + .15 * i, .28, 1.25, pan) for i in range(n)]
    caja_(.05, .2); globo(1.5, 380); caja_(1.55); fiu(1.8, .3); globo(2.07, 560, .6)
    a = T[1]; globo(a); [(pon(p, campana(q, .5), a + s, .4), pon(p, bum(.3, 130, 55), a + s, .7)) for s, q in ((.5, 520), (1.07, 520), (1.57, 780))]; [pon(p, tic(i % 2), a + .25 * i, .2) for i in range(8)]
    a = T[2]; R.tada(p, a + .62); globo(a + .62); fiu(a + 1.7, .4); pon(p, desliza(900, 160, .45), a + 1.68, .25); R.golpe(p, a + 2.12, .9); risa(a + 2.2, 5, 240, -.4)
    a = T[3]; globo(a); [pon(p, campana(1500 + 300 * i, .2), a + .25 + .3 * i, .12, .5 * (-1) ** i) for i in range(5)]; fiu(a + 1.66, .3, .4); pon(p, campana(1320, .9), a + 3.3, .3); globo(a + 3.7, 300, .6); caja_(a + 3.72)
    a = T[4]; pon(p, soplo(.3, 900, 3000, .3), a, .4); globo(a + .47, 520); R.tada(p, a + .47, (67, 71, 74), .13); R.pasos(p, a + 1.3, 6, .08, .35); globo(a + 1.28); pon(p, campana(2100, 1.), a + 2.3, .2); globo(a + 2.3, 480)
    a = T[5]; pon(p, soplo(.8, 3000, 6000, .4), a, .3); globo(a + 1.1); [pon(p, campana(330 + 40 * (i % 3), .25), a + 1.15 + .14 * i, .22, .6 * (-1) ** i) for i in range(6)]; voz(880, .5, a + 1.2, .2, 1.5); [voz(q, .16, a + 2.06 + .13 * i, .24, 1.4, i % 3 - 1) for i, q in enumerate((420, 640, 520, 700, 460, 610))]
    a = T[6]; globo(a); [pon(p, tic(i % 2), a + .12 * i, .22) for i in range(8)]; globo(a + 1.02); pon(p, bum(.5, 130, 45), a + 1.88, .9); pon(p, boing(110, .4), a + 1.88, .35); fiu(a + 2.1); [pon(p, tic(1), a + 2.4 + .06 * i, .2) for i in range(11)]
    a = T[7]; globo(a + .35); globo(a + .85, 500); R.glu(p, a + 1.95, 9, r, .3); globo(a + 1.95, 300, .6); pon(p, desliza(1400, 500, .3), a + 2.28, .2); pon(p, boing(300, .5), a + 2.62, .5); pon(p, desliza(300, 1500, .4), a + 3.0, .22)
    a = T[8]; globo(a + .3, 300); voz(210, .4, a + .3, .22, .8, .4); globo(a + 1.28); [pon(p, soplo(.12, 3000, 6000, .4), a + 1.35 + .16 * i, .22, -.4) for i in range(5)]; globo(a + 2.24, 560, .6); caja_(a + 2.3); voz(700, .35, a + 2.4, .25, 1.6, .5)
    a = T[9]; R.tada(p, a, (72, 76, 79), .12); globo(a + .55, 300); globo(a + 1.62, 520); R.tada(p, a + 1.62, (67, 72, 76), .16); fiu(a + 1.65, .35, .4); caja_(a + 2.1)
    a = T[10]; R.pasos(p, a, 13, .155, .45); globo(a + .1); fiu(a, .5); globo(a + 1.12, 480); [pon(p, campana(nota(m), .5), a + 1.12 + .12 * i, .14) for i, m in enumerate((76, 72, 67, 72))]
    a = T[11]; globo(a); pon(p, desliza(600, 180, .7), a + .6, .22); globo(a + .6, 300); R.pasos(p, a + .35, 4, .12, .3); pon(p, soplo(.25, 1500, 5000, .7), a + 1.72, .5); globo(a + 1.75, 260, .6); [pon(p, soplo(.09, 2500, 6000, .4), a + 2.05 + .17 * i, .2) for i in range(3)]
    a = T[12]; pon(p, soplo(.25, 2000, 5000, .5), a + .75, .3); globo(a + .95); pon(p, desliza(110, 220, .8), a + .95, .25); risa(a + 1.1, 5, 210)
    a = T[13]; globo(a, 520); caja_(a + .05); globo(a + 1.07, 300); s = R.sirena(2.0); pon(p, s, a + 1.42, .085); R.pasos(p, a + 2.42, 10, .15, .42); globo(a + 2.42); voz(260, .3, a + 2.45, .3, .9, -.5); pon(p, plop(900, .1), a + 3.16, .6); globo(a + 3.2, 500); voz(820, .25, a + 3.2, .25, 1.4, .5)
    a = T[14]; globo(a); fiu(a + .72, .25, .4); R.golpe(p, a + .92, 1.); pon(p, campana(185, 1.4), a + .92, .4); globo(a + 1.22, 520); caja_(a + 1.25, .22)
    a = T[15]; globo(a); globo(a + .72); pon(p, soplo(.6, 3000, 6000, .4), a + .75, .25); globo(a + 1.62, 520); [pon(p, tic(i % 2), a + 1.62 + .1 * i, .35) for i in range(13)]; [pon(p, campana(1900, .15), a + 1.62 + .08 * i, .10) for i in range(16)]; R.golpe(p, a + 2.98, .8); globo(a + 2.98, 280, .6); fiu(a + 3.6, .35, .35)

if __name__ == "__main__":
    import functools
    mus = lambda fin, calla: __import__("ruiditos").musiquita(fin, calla, bpm=126, acordes=((45, 60, 64, 69), (50, 62, 65, 69), (40, 59, 64, 68), (45, 60, 64, 69)), swing=.22)
    correr("eiffel", cuadro, FIN, VEL, VOZ, efectos, mus)
