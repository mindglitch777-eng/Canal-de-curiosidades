"""Video 19: el pozo más profundo del mundo, en plastilina. Personajes: el taladro con cara y el perforador (persona tipo 2, en arcilla.glsl).
python pozo.py voz | prueba hoja.jpg t... | sonido | cuadros 0 9999 | arma salida.mp4"""
from plm import *
VEL = 1.15; VOZ, T, F, FIN = motor.encadena("pozo", VEL, .12)

# ---------- piezas comunes ----------
COM = """
uniform vec4 tap,tae,tag,obp,obe,ca,b0,b1,b2; uniform float obg;
vec3 paleta(float k,float hot){ float i=mod(k*5.,7.); vec3 c=i<1.?vec3(.60,.25,.09):i<2.?vec3(.05,.42,.46):i<3.?vec3(.90,.47,.10):i<4.?vec3(.32,.13,.46):i<5.?vec3(.84,.22,.24):i<6.?vec3(.88,.66,.38):vec3(.12,.20,.46); vec3 h=mod(k,2.)<1.?vec3(1.,.22,.10):vec3(.98,.42,.16); return mix(c,h,hot); }
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m==50){ c=paleta(l.z,b2.x)*(.88+.24*vn(l*3.)); EM=.38*b2.x; return true; }
 if(m==51){ c=vec3(.60,.73,.92); br=.5; return true; }
 if(m==52){ c=mix(vec3(.98,.62,.36),vec3(.10,.44,.74),smoothstep(0.,8.,l.y)); EM=.5; hu=.6; return true; }
 if(m==53){ c=vec3(.015,.012,.03); br=.1; return true; }
 if(m==54){ c=mix(vec3(.98,.62,.10),vec3(.96,.40,.05),smoothstep(.45,.75,vn(l*4.))); br=.9; return true; }
 if(m==55){ c=mix(vec3(.50,.17,.05),vec3(.80,.33,.08),smoothstep(.3,.7,vn(l*5.)))*(.8+.4*vn(l*17.)); br=.5; return true; }
 if(m==56){ vec2 k=l.xy/vec2(4.,2.5)+.5; vec4 x=texture(PZ,k); c=mix(vec3(.05,.08,.19),x.rgb*1.05,x.a); EM=.55*x.a; hu=.3; return true; }
 if(m==57){ float s=l.y+.22*abs(fract(atan(l.x,l.z)*1.6)-.5)*2.; c=mix(vec3(.30,.32,.52),vec3(.95,.96,1.),smoothstep(1.02,1.08,s)); return true; }
 if(m==58){ float n=vn(l*1.7+3.)*.7+vn(l*4.)*.3; c=mix(vec3(.03,.30,.72),vec3(.14,.58,.16),smoothstep(.50,.54,n)); if(abs(l.y)>1.72) c=vec3(.93,.95,1.); return true; }
 if(m==59){ float r=length(l); c=r<.55?vec3(1.,.93,.62):r<1.12?vec3(1.,.66,.06):r<1.90?vec3(.90,.25,.06):vec3(.40,.16,.07); EM=r<.55?.65:r<1.12?.40:.12; return true; }
 if(m==60){ c=mix(vec3(.34,.38,.48),vec3(1.,.66,.08),smoothstep(-.1,.4,l.x)); br=1.3; c=mix(c,vec3(1.,.20,.05),b2.y*smoothstep(-.6,-2.,l.y)); EM=.4*b2.y*smoothstep(-.6,-2.,l.y); return true; }
 if(m==61){ c=mix(vec3(.80,.03,.05),vec3(.95,.35,.06),smoothstep(.55,.85,vn(l*vec3(3.,.7,3.)))); br=1.1; hu=.5; return true; }
 if(m==62){ c=vec3(.98,.88,.60); return true; }
 if(m==63){ c=vec3(1.,.92,.55); EM=.8; return true; }
 if(m==64){ c=vec3(1.,.40,.06); EM=.6; return true; }
 if(m==65){ vec2 q=p.xy-a3.xy; float s=abs(fract(atan(q.x,q.y)*12./6.28318+a3.z)-.5); float k=smoothstep(.24,.26,s); c=a3.w<.5?mix(vec3(.22,.12,.52),vec3(.80,.18,.36),k):a3.w<1.5?mix(vec3(.55,.04,.10),vec3(.12,.05,.26),k):a3.w<2.5?mix(vec3(.04,.45,.48),vec3(.10,.16,.46),k):mix(vec3(.95,.55,.08),vec3(.88,.24,.20),k); return true; }
 if(m==66){ c=paleta(floor(l.z*.8),0.)*mix(1.,.10,smoothstep(1.,15.,b0.y-p.z)); return true; }
 if(m==67){ c=vec3(.92,.05,.06); br=1.2; EM=.25; return true; }
 if(m==68){ c=vec3(.36,.16,.07); br=1.4; return true; }
 return false; }
// ojos saltones; pu: hacia dónde miran
void ojos(inout float d,vec3 q,float s,float r,vec2 mi,vec3 l){ u(d,eli(q,vec3(r,r*1.1,r*.6)),4,l); vec3 k=q-vec3(mi.x*.42*r*s,mi.y*.42*r,r*.52); u(d,eli(k,vec3(r*.38,r*.42,r*.18)),5,l); u(d,esf(k-vec3(-.12*r*s,.15*r,r*.15),r*.10),4,l); }
// tap: x y z escala | tae: boca enojo mirax miray | tag: giro de la mecha, derretido, brazos arriba, inclinación
float taladro(vec3 p){ float e=tap.w; if(e<.02) return 1e3; p-=tap.xyz; float B=length(p-vec3(0,-.35,0)*e)-(2.6+.9*tag.y)*e; if(B>.6) return B; p.xy=R(-tag.w)*p.xy; p/=e; float ba=max(0.,-p.y-.35); p.x-=tag.y*.62*ba*ba; p.y+=tag.y*.10*sin(p.x*5.+t*4.); p.x*=1.-.16*tag.y*smoothstep(.9,-.6,p.y);
 float d=9.; vec3 l=p; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz);
 float cu=cil(p-vec3(0,.25,0),.95,.85,.34); u(d,cu,3,l); u(d,smax(cu-.05,abs(p.y+.40)-.09,.05),4,l);
 vec3 h=p-vec3(0,1.0,0); u(d,smax(eli(h,vec3(1.08,.74,1.08)),-h.y,.05),30,h); u(d,eli(h-vec3(0,.02,.18),vec3(1.24,.09,1.30)),30,h); u(d,cap(h,vec3(0,.68,-.4),vec3(0,.66,.42),.11),30,h); u(d,cilz(h-vec3(0,.36,1.02),.22,.10,.05),10,h); u(d,esf(h-vec3(0,.36,1.08),.15),63,h);
 float k=clamp((-p.y-.55)/1.85,0.,1.),f=2.*atan(p.z,p.x)+p.y*8.+tag.x; float r=mix(.70,.05,k)+.15*(1.-.6*k)*smoothstep(-.2,.9,sin(f)); u(d,max(length(p.xz)-r,max(p.y+.5,-p.y-2.42))*.55,60,vec3(sin(f),p.y,0.));
 ojos(d,q-vec3(.36,.40,.86),s,.33,tae.zw,l);
 vec3 c=q-vec3(.36,.80,1.0); c.xy=R(-.5*tae.y+.1)*c.xy; u(d,cap2(c,vec3(-.22,0,0),vec3(.24,0,0),.08,.055),5,l); u(d,eli(q-vec3(.68,-.02,.72),vec3(.15,.11,.10)),29,l);
 if(tae.x>=0.){ vec3 b=p-vec3(0,-.16,.92); u(d,eli(b,vec3(.17+.12*tae.x,.04+.20*tae.x,.10)),5,l); if(tae.x>.3) u(d,eli(b-vec3(0,-.10*tae.x-.01,.05),vec3(.14,.07,.07)),29,l); } else { vec3 b=p-vec3(0,-.16,.96); b.y+=.9*b.x*b.x*(-tae.x)-.03+.04*sin(b.x*22.); u(d,cap(b,vec3(-.26,0,0),vec3(.26,0,0),.05)*.7,5,l); }
 vec3 a=vec3(.90,.10,0.),m=mix(vec3(1.42,-.55,.35),vec3(1.50,1.25,.30),tag.z),co=mix(vec3(1.45,-.05,.05),vec3(1.62,.40,.10),tag.z); u(d,smin(cap(q,a,co,.13),cap(q,co,m,.12),.08),3,l); u(d,esf(q-m,.25),4,l); u(d,cap(q,m,m+vec3(-.20,.18*(2.*tag.z-1.),.12),.10),4,l);
 return d*e*.92; }
float obrero(vec3 p){ return obp.w<.02?1e3:persona(p,obp.xyz,obp.w,obg,2,obe,1.); }
float cartel(vec3 p){ if(ca.w<.02) return 1e3; float d=9.; vec3 q=(p-ca.xyz)/ca.w; float B=caja(q,vec3(2.2,.75,.3),.1); if(B>.4) return B*ca.w; u(d,caja(q,vec3(2.08,.64,.12),.12),30,q); u(d,caja(q-vec3(0,0,.08),vec3(1.94,.50,.08),.04),56,q); vec3 k=vec3(abs(q.x)-1.98,abs(q.y)-.54,q.z-.14); u(d,esf(k,.06),10,q); return d*ca.w; }
// bichito fósil de plancton
float bicho(vec3 p,vec3 c,float e,float n,int mat,vec2 mi){ p-=c; float B=length(p)-1.55*e; if(e<.02||B>.4) return e<.02?1e3:B; p/=e; p.xy=R(.18*sin(t*7.+n*2.))*p.xy; vec3 l=p; float d=9.; float a=atan(p.x,p.y)+t*.6*(n-5.5),w=6.28318/n; a=mod(a+w*.5,w)-w*.5; float r=length(p.xy); vec3 q=vec3(r*sin(a),r*cos(a),p.z); u(d,smin(eli(p,vec3(.72,.72,.55)),cap2(q,vec3(0,.6,0),vec3(0,1.15,0),.17,.07),.12),mat,l); u(d,esf(q-vec3(0,1.2,0),.13),4,l); ojos(d,vec3(abs(p.x)-.26,p.y-.12,p.z-.48),sign(p.x),.25,mi,l); u(d,eli(p-vec3(0,-.28,.50),vec3(.14,.09,.08)),5,l); return d*e*.9; }
// pared de capas: sc = cuánto bajó la vista; punta = hasta dónde llega el pozo; r = radio
float pared(vec3 p,float sc,float punta,float r){ vec3 w=vec3(p.x,p.y-sc,p.z); float y=w.y/1.5+.13*sin(w.x*1.3+w.y*.2)+.05*sin(w.x*3.1+2.)+b2.x*.12*sin(w.x*2.+t*3.)*sin(w.y+t*2.); float k=floor(y),f=fract(y)*2.-1.; float z=.24*h1(vec3(k,1.,2.))+.20*sqrt(max(0.,1.-f*f*f*f));
 float d=(p.z-z+.2)*.62; vec2 g=w.xy*.75,i=floor(g); float ra=h1(vec3(i,3.)); int mt=50; vec3 lt=vec3(w.xy,k); if(ra>.42){ vec2 o=(fract(g)-.5-.35*(vec2(h1(vec3(i,5.)),h1(vec3(i,8.)))-.5))/.75; float s=.16+.22*fract(ra*7.); float pi_=eli(vec3(o,p.z-.12),vec3(s*1.3,s,.26)); if(pi_<d){ d=pi_; lt.z=k+2.+floor(ra*9.);} }
 float ho=max(length(p.xz-vec2(0,.05))-r,punta-p.y); d=smax(d,-ho,.12); u(d,d-1e-4,ho<.10&&p.z<.1?53:mt,lt); return d; }
"""
BASE = dict(tap=(0, 0, 0, 0), tae=(0, 0, 0, 0), tag=(0, 0, 0, 0), obp=(0, 0, 0, 0), obe=(0, 0, 0, 0), obg=0., ca=(0, 0, 0, 0), a0=(0, 0, 0, 0), a1=(0, 0, 0, 0), a2=(0, 0, 0, 0), a3=(0, 0, 0, 0), b0=(0, 0, 0, 0), b1=(0, 0, 0, 0), b2=(0, 0, 0, 0))
def D(gl, t, cam, mir, foc=2.45, **k): return dibuja(COM + gl, t, cam, mir, foc, **{**BASE, **k})
FINJ = " M=m;L=l; return d; }"
JJ = " J(taladro(p)) J(obrero(p)) J(cartel(p))"

# ---------- escenas ----------
# superficie nevada: a0 = z de la torre, radio del pozo, inclinación de la torre, barro | a1 = pizza x y z escala | a2 = giro de la pizza | b0 = tapa x y z escala | b1 = giro de la tapa, copa
def suelo(torre=1, pers=1, pizza=0, tapa=0, barro=0): return """
float escena(vec3 p){ float d=9e3; int m; vec3 l; u(d,p.z+11.,52,p); float ho=length(p.xz)-a0.y; float g=p.y+.16*sin(p.x*.8+1.)*sin(p.z*.7)*smoothstep(1.2,3.,length(p.xz))+.03*vn(p*3.); g=smax(g,-ho,.10); u(d,g*.9,ho<.06&&p.y<-.10?53:51,p); u(d,tor(p-vec3(0,.05,0),a0.y+.12,.12),10,p);
 u(d,eli(p-vec3(-4.2,0,-9.),vec3(4.,2.7,1.5)),51,p); u(d,eli(p-vec3(4.4,0,-9.3),vec3(4.6,3.5,1.5)),51,p);
 for(int i=0;i<5;i++){ float f=float(i); vec3 c=p-vec3(i<3?-3.7+1.05*f:2.6+1.3*(f-3.),0,-5.4-.7*mod(f,2.)); if(length(c.xz)>1.1) { d=min(d,length(c.xz)-1.0); continue; } float h=mod(c.y-.35,.62)/.62; float n=floor((c.y-.35)/.62); float r=(.78-.17*n)*(1.-.62*h); u(d,max(length(c.xz)-r,max(c.y-2.9,.35-c.y))*.55,mod(n,2.)<1.?14:33,c); u(d,cap(c,vec3(0),vec3(0,.6,0),.12),9,c); u(d,esf(c-vec3(0,2.9,0),.13),4,c); }
 for(int i=0;i<9;i++){ float f=float(i); vec3 c=vec3(sin(f*2.4+t*.7)*.3+mod(f*1.7,5.)-2.5,mod(f*.83-t*1.3,6.4),1.4-mod(f*1.3,4.)); u(d,esf(p-c,.055),4,p); }
 m=M;l=L;""" + (""" { float d2=9.; vec3 q=p-vec3(0,0,a0.x); q.xy=R(a0.z)*q.xy; float B=caja(q-vec3(0,3.2,0),vec3(1.5,3.4,1.5),.1); if(B>.5) d=min(d,B); else { vec3 s=vec3(abs(q.x),q.y,abs(q.z)); if(s.z>s.x) s=s.zyx; float w=mix(1.25,.32,clamp(q.y/5.6,0.,1.)); u(d2,cap(vec3(s.x,s.y,s.z),vec3(1.25,0,1.25),vec3(.32,5.6,.32),.11),3,q); float yy=mod(q.y+.05,1.1)-.55; float v=clamp((q.y+.05)/1.1,0.,5.); u(d2,max(length(vec2(s.x-w,yy))-.07,max(s.z-w,q.y-5.6)),4,q); float al=(mod(floor(v),2.)*2.-1.)*yy*1.6*w; u(d2,max(length(vec2(s.x-w,(s.z-al)*.72))-.055,max(s.z-w,q.y-5.6))*.8,30,q); u(d2,caja(q-vec3(0,5.75,0),vec3(.5,.16,.5),.08),30,q); u(d2,cap(q,vec3(0,5.8,0),vec3(0,6.7,0),.05),10,q); u(d2,caja(q-vec3(.42,6.45+.05*sin(q.x*9.-t*9.),.0),vec3(.42,.24,.04),.03),3,q); J(d2) } }""" if torre else "") + (JJ if pers else "") + (""" { float d2=9.; vec3 q=p-a1.xyz; if(length(q)>2.0*a1.w+.3) d=min(d,length(q)-1.7*a1.w); else { q/=a1.w; q.yz=R(a2.y)*q.yz; q.xz=R(a2.x)*q.xz; u(d2,cil(q,1.38,.09,.06),21,q); u(d2,tor(q-vec3(0,.06,0),1.36,.17),21,q); u(d2,cil(q-vec3(0,.10,0),1.26,.06,.05)-.03*vn(q*5.),54,q); for(int i=0;i<7;i++){ float f=float(i); vec3 c=vec3(cos(f*1.05)*.82,.17,sin(f*1.05)*.82)*(i==6?vec3(0,1,0):vec3(1)); u(d2,cil(q-c,.23,.05,.04),3,q); vec3 o=vec3(cos(f*1.05+.5)*.62,.19,sin(f*1.05+.5)*.62); if(i<6) u(d2,tor(q-o,.08,.045),i%2==0?33:5,q);} d2*=a1.w; J(d2) } }""" if pizza else "") + (""" if(b0.w>.02){ float d2=9.; vec3 q=(p-b0.xyz); if(length(q)>1.9*b0.w+.4) d=min(d,length(q)-1.7*b0.w); else { q/=b0.w; q.xy=R(b1.x)*q.xy; u(d2,cil(q-vec3(0,.10,0),1.02,.13,.07),55,q); u(d2,cil(q-vec3(0,.26,0),.62,.08,.05),55,q+3.); float a=atan(q.x,q.z),w=6.28318/10.; a=mod(a+w*.5,w)-w*.5; float r=length(q.xz); u(d2,cil(vec3(r*sin(a),q.y-.29,r*cos(a)-.82),.10,.09,.03),10,q); ojos(d2,vec3(abs(q.x)-.20,q.y-.52,q.z-.18),sign(q.x),.19*b1.y+.001,vec2(b1.z,b1.w),q); d2*=b0.w; J(d2) } }""" if tapa else "") + (""" { float d2=9.; vec3 q=p; float h=a0.w; if(length(p-vec3(0,1.4,0))>3.4) d=min(d,length(p-vec3(0,1.4,0))-3.1); else { float c=cap2(q,vec3(0,-.5,0),vec3(.12*sin(t*9.),max(.05,h),0),.42+.07*sin(p.y*7.-t*16.),.55); c=smin(c,eli(q,vec3(1.75*min(1.,h),.24,1.4*min(1.,h))),.3); for(int i=0;i<9;i++){ float f=float(i),k=fract(t*.95+f*.37); vec3 o=vec3(sin(f*2.4)*1.5*k,h*.8+(2.6*k-3.4*k*k)*1.1,.3+cos(f*2.4)*.8*k); float r=(.20+.14*fract(f*.61))*(1.-.5*k)*min(1.,h); c=smin(c,esf(q-o,r),.16);} u(d2,c*.8,68,p); for(int i=0;i<4;i++){ float f=float(i),k=fract(t*1.6+f*.27); u(d2,esf(q-vec3(.42*sin(f*2.1),h*.75+.3*k,.40),.24*k*min(1.,h)),21,p);} J(d2) } }""" if barro else "") + FINJ
# corte de la Tierra: a0 = bajada, punta del pozo, radio, bichos | a1 = caño roto (y de abajo, y de arriba, visible, giro)
CORTE = """
float escena(vec3 p){ float d=9e3; int m; vec3 l; pared2 m=M;l=L;
 if(a1.z>.5){ float d2=9.; vec3 q=p-vec3(0,a1.x,.15); q.xy=R(a1.w)*q.xy; q.y+=a1.x; float h=a1.y; u(d2,cil(q-vec3(0,(a1.x+h)*.5,0),.24,(h-a1.x)*.5,.04),10,q); float yy=mod(q.y+t*0.,1.4)-.7; u(d2,max(cil(vec3(q.x,yy,q.z),.33,.14,.05),max(q.y-h,a1.x-q.y)),30,q); J(d2) }
 if(a0.w>.02){ J(bicho(p,vec3(-1.45,3.75,.75),.66*a0.w,7.,19,vec2(.7,-.4))) J(bicho(p,vec3(1.50,2.55,.75),.60*a0.w,5.,33,vec2(-.7,.2))) J(bicho(p,vec3(-1.40,1.30,.75),.52*a0.w,6.,22,vec2(.7,.4))) }
""".replace("pared2", "u(d,pared(p,a0.x,a0.y,a0.z),M,L);") + JJ + FINJ
# túnel: b0 = z de los ojos, z de la cámara, abiertos
TUNEL = """
float escena(vec3 p){ float d=9e3; int m; vec3 l; float a=atan(p.y,p.x); float w=p.z*.8; u(d,(1.75+.10*sin(a*3.+floor(w)*2.)-.16*sqrt(max(0.,1.-pow(fract(w)*2.-1.,4.)))-length(p.xy))*.6,66,p); u(d,p.z-b0.x+1.2,53,p); m=M;l=L; if(b0.z>.02){ vec3 q=p-vec3(0,.1,b0.x); float d2=9.; vec3 e=vec3(abs(q.x)-.62,q.y,q.z); u(d2,eli(e,vec3(.55,.60*b0.z,.3)),63,q); u(d2,eli(e-vec3(.12*sin(t*5.)*sign(q.x),0,.27),vec3(.20,.24*b0.z,.10)),5,q); J(d2*.8) } """ + FINJ
# primer plano con rayos de fondo: a1.x papelitos, a1.y gotas
RAYO = RAYOS + """
float escena(vec3 p){ float d=9e3; int m; vec3 l; u(d,rayos(p,-2.8),65,p); m=M;l=L;""" + JJ + """
 if(a1.x>.5) for(int i=0;i<16;i++){ float f=float(i); vec3 c=p-vec3(mod(f*1.37,5.)-2.5+.2*sin(t*3.+f),6.2-mod(f*.77+t*2.6,6.6),1.6-1.6*fract(f*.41)); if(length(c)>.5){ d=min(d,length(c)-.3); continue; } c.xy=R(t*4.+f)*c.xy; c.yz=R(t*3.+f*2.)*c.yz; float d2=9.; u(d2,caja(c,vec3(.13,.09,.03),.025),i%4==0?22:i%4==1?2:i%4==2?19:33,c); J(d2) }
 if(a1.y>.02) for(int i=0;i<2;i++){ float f=float(i); vec3 q=p-vec3(i==0?-1.35:1.35,a1.z-2.*fract(t*1.1+f*.4),1.); float d2=9.; u(d2,smin(esf(q,.15),cap2(q,vec3(0),vec3(0,.3,0),.10,.02),.05),8,q); J(d2) } """ + FINJ
# termómetro: a0 = altura del líquido 0..1, tamaño, susto
TERMO = RAYOS + """
float escena(vec3 p){ float d=9e3; int m; vec3 l; u(d,rayos(p,-2.4),65,p); m=M;l=L; vec3 q=(p-vec3(-.15,2.35,0))/a0.y; q.x+=.02*sin(t*60.)*a0.z; float d2=9.; if(length(q)<3.6){ u(d2,smin(cap(q,vec3(0,-1.4,-.1),vec3(0,2.0,-.1),.52),esf(q-vec3(0,-1.35,-.1),.98),.2),4,q); float h=mix(-1.2,2.0,a0.x); u(d2,smin(cap(q,vec3(0,-1.3,.34),vec3(0,h,.34),.20),esf(q-vec3(0,-1.35,.18),.82),.15),67,q); for(int i=0;i<7;i++){ float y=-.15+.36*float(i); u(d2,cap(q,vec3(.30,y,.36),vec3(.46,y,.34),.04),5,q);} 
 vec3 e=q-vec3(0,-1.22,.92); ojos(d2,vec3(abs(e.x)-.30,e.yz),sign(e.x),.27,vec2(0,.9*a0.z),q); u(d2,eli(q-vec3(0,-1.72,.92),vec3(.13+.10*a0.z,.05+.14*a0.z,.10)),5,q);
 u(d2,cap2(q,vec3(.62,.93,.2),vec3(1.0,.93,.2),.05,.14),33,q); u(d2,cap2(q,vec3(.62,2.0,.2),vec3(1.0,2.0,.2),.05,.14),32,q);
 if(a0.x>.95) for(int i=0;i<8;i++){ float f=float(i),k=fract(t*1.7+f*.13); vec3 o=vec3(sin(f*2.4)*1.5*k,2.4+1.5*k-1.6*k*k,.2+.6*k); u(d2,esf(q-o,.17*(1.-k)),67,q);} J(d2*a0.y) } else d=min(d,(length(q)-3.3)*a0.y); """ + FINJ
# Tierra cortada (a0.x tamaño, a0.y largo de la flecha) y manzana cortada (b0.x tamaño, b0.y gusano)
MUNDO = RAYOS + """
float escena(vec3 p){ float d=9e3; int m; vec3 l; u(d,rayos(p,-4.4),65,p); m=M;l=L;
 if(a0.x>.02){ vec3 q=(p-vec3(0,2.35,0))/a0.x; if(length(q)<3.4){ float d2=9.; q.xz=R(a0.z)*q.xz; float e=esf(q,2.05)-.05*smoothstep(.50,.54,vn(q*1.7+3.)*.7+vn(q*4.)*.3); float co=smax(e,min(min(q.x,q.y),q.z),.05); u(d2,co*.8,min(min(q.x,q.y),q.z)>-.10&&length(q)<2.0?59:58,q); u(d2,esf(q,.55),59,q*.5);
  vec3 k=q; k.xz=R(.22)*k.xz; ojos(d2,vec3(abs(k.x+.10)-.30,k.y+.36,k.z-1.95),sign(k.x+.10),.27,vec2(.3,1.),q); u(d2,eli(k-vec3(-.10,-.84,1.84),vec3(.15,.12,.12)),5,q);
  for(int i=0;i<9;i++){ float f=(float(i)+.5)/9.; if(f>a0.y) break; u(d2,esf(q-vec3(.10,mix(1.95,.62,f),.10),.07),4,q);} J(d2*a0.x) } else d=min(d,(length(q)-3.1)*a0.x); }
 if(b0.x>.02){ vec3 q=(p-vec3(0,2.15,0))/b0.x; if(length(q)<3.6){ float d2=9.; q.xz=R(b0.z)*q.xz; float r=length(q.xz); float e=(length(vec2(r-.72,q.y*(.90+.04*q.y)))-1.34)*.9; float g=min(min(q.x,q.y),q.z); float co=smax(e,g,.04); u(d2,co*.85,g>-.08&&e<-.075?62:61,q); u(d2,cap(q,vec3(0,.7,0),vec3(.12,1.85,-.12),.09),9,q); vec3 h=q-vec3(-.52,1.72,-.2); h.xy=R(.5)*h.xy; u(d2,eli(h,vec3(.55,.13,.27)),33,q); for(int i=0;i<2;i++){ vec3 s=q-vec3(i==0?.05:.42,-.02+.36*float(i),i==0?.42:.05); u(d2,eli(s,vec3(.13,.22,.13)),9,q);} J(d2*b0.x) } else d=min(d,(length(q)-3.3)*b0.x); }
""" + JJ + FINJ
# Everest contra el pozo: a0 = giro de la montaña (0 parada, 1 cabeza abajo), avance del pozo, x de la montaña, mareo
EVER = """
float escena(vec3 p){ float d=9e3; int m; vec3 l; const float S=3.75; u(d,p.z+4.,52,p); int M0=M; vec3 L0=L; float w=pared(p-vec3(1.25,0,0),0.,S-3.15*a0.y,.24); int mw=M; vec3 lw=L; w=smax(w,p.y-S,.06); if(w<d){d=w;M=mw;L=lw;} else {M=M0;L=L0;} u(d,caja(p-vec3(0,S,-1.6),vec3(9.,.13,1.95),.1),51,p); m=M;l=L;
 { float d2=9.; u(d2,torz((p-vec3(1.25,S+.12,.15)).xzy,.34,.08),10,p); float y0=S+.5,y1=S-3.0*a0.y; u(d2,cil(p-vec3(1.25,(y0+y1)*.5,.16),.085,(y0-y1)*.5,.03),30,p); J(d2) }
 { vec3 q=p-vec3(a0.z,S,.62); q.xy=R(3.14159*a0.x)*q.xy; float B=length(q-vec3(0,1.1,0))-1.9; if(B>.5) d=min(d,B); else { float d2=9.; float H=2.27; float an=atan(q.x,q.z); float r=1.12*(1.-q.y/H)+.05+.07*sin(an*5.)*(1.-q.y/H)+.05*vn(q*4.); float e=max(length(q.xz*vec2(1.,1.5))-r,max(-q.y,q.y-H))*.6; u(d2,e,57,q); float s=sign(q.x); ojos(d2,vec3(abs(q.x)-.21,q.y-.86,q.z-.50),s,.20,vec2(cos(t*9.),sin(t*9.))*a0.w+vec2(.8,0)*(1.-a0.w),vec3(q.x,0,0)); u(d2,eli(q-vec3(0,.45,.66),vec3(.13,.09,.08)),5,q); J(d2) } }
""" + JJ + FINJ
# se desvía a los 7 km: a0.x = avance del pozo nuevo
RAMA = """
float escena(vec3 p){ float d=9e3; int m; vec3 l; const float S=5.; u(d,p.z+4.,52,p); vec3 A=vec3(.35,2.65,.05),V=vec3(.62,.55,.05); vec3 N=mix(A,vec3(-1.15,.95,.05),a0.x); int M0=M; vec3 L0=L; float w=pared(p*1.15+vec3(30,0,0),0.,99.,.1)/1.15; int mw=M; vec3 lw=L; float ho=min(cap(p,vec3(.35,6.,.05),A,.27),min(cap(p,A,V,.27),cap(p,A,N,.27))); w=smax(w,-ho,.08); w=smax(w,p.y-S,.06); if(w<d){d=w;M=ho<.09?53:mw;L=lw;} else {M=M0;L=L0;} u(d,caja(p-vec3(0,S,-1.6),vec3(9.,.13,1.95),.1),51,p); m=M;l=L;
 { float d2=9.; u(d2,cap(p,vec3(.35,6.,.12),A+vec3(0,0,.07),.09),30,p); if(a0.x>.02) u(d2,cap(p,A+vec3(0,0,.07),N+vec3(0,0,.07),.09),30,p); u(d2,cap(p,mix(A,V,.35)+vec3(.05,0,.1),V+vec3(0,.05,.1),.10),10,p); vec3 q=p-vec3(1.32,.95,.55); q.xy=R(.785)*q.xy; u(d2,min(caja(q,vec3(.34,.08,.08),.05),caja(q,vec3(.08,.34,.08),.05)),32,p); u(d2,cap(p,vec3(-.35,2.65,.45),vec3(-.95,2.65,.45),.05),4,p); J(d2) }
""" + JJ + FINJ

def num(s, c=0xFFF4A940, tam=190):
    su = skia.Surface(1024, 640); k = su.getCanvas(); k.clear(0); f = skia.Font(P.FU, tam); w = f.measureText(s)
    if w > 930: f.setSize(tam * 930 / w); w = f.measureText(s)
    k.drawString(s, 512 - w / 2, 320 + f.getSize() * .36, f, skia.Paint(Color=c, AntiAlias=True)); return su.toarray(colorType=skia.kRGBA_8888_ColorType)[::-1].copy()
def mil(n): return f"{int(n):,}".replace(",", ".")
metro = lambda n, c=0xFFF4A940: num(f"-{mil(n)} m", c)
HOY = dict(kl=norm((.55, .85, .70)), kc=(1.55, 1.30, 1.02), fc=(.20, .28, .50), rl=norm((-.75, .4, -.5)), rc=(1.6, .8, .5))
CAL = dict(kl=norm((-.35, .55, .8)), kc=(1.8, .95, .62), fc=(.50, .16, .22), rl=norm((.7, -.5, -.3)), rc=(2.6, .8, .2))
LIN = dict(kl=norm((.15, .30, 1.)), kc=(1.5, 1.2, .95), fc=(.16, .18, .36), rl=norm((0, 1, -.4)), rc=(.6, .5, .9))
CABO = ((0, 3.4, 7.6), (0, 1.05, -.2))           # cámara del comienzo y del final: el bucle cierra acá

def cuadro(t):
    E = lambda i: T[i] - .06; al = lambda i, k: T[i] + (F[i] - T[i]) * k      # al: momento dentro de una frase
    giro = -t * 16
    if t < al(0, .56):                            # la pizza tapa el pozo
        c = t - .62; y = mez(5.2, .30, min(1, max(0, t / .62)) ** 2) + .9 * abs(sin(c * 7)) * exp(c, 4.5) * (c > 0); sx, sy = sac(t, c, 8, .10); q = t - 1.45
        return D(suelo(1, 1, 1), t, (sx, 3.4 + sy - .3 * t, 7.6 - .5 * t), CABO[1], foco=7.6, ab=.7, luz=HOY, a0=(-3.6, .50, 0, 0), a1=(0, y, 0, 1.0), a2=(t * 1.2, .12 * sin(t * 25) * exp(c, 3) * (c > 0), 0, 0), obp=(-1.45, 2.05, -1.1, .50), obe=(.7 if c > 0 else .2, 0, .8, -.4 if c > 0 else .9), obg=-.05,
            tex=[("23 CM", .30, 3.05, .2, .42 * pop(t + .12) * (t < 1.35), 4), ("¡MENOS!", .30, 3.05, .2, .40 * pop(q))])
    if t < E(1):                                  # el Everest, cabeza abajo, no llega al fondo
        d = t - al(0, .56); k = ss(.30, .72, d); e = d - .72; sx, sy = sac(t, e, 7, .09)
        return D(EVER, t, (sx, 3.0 + sy, 10.6), (0, 2.65, 0), foco=10., ab=.6, luz=HOY, a0=(k, ss(.75, 1.25, d), -.85, 1. * (k > 0)), tex=[("EVEREST", -.1, 2.35, 1.1, .58 * pop(d + .05) * (e < .02), 4), ("NI LLEGA", 0, 5.3, .3, .72 * pop(e - .35))])
    if t < E(2):                                  # algo mira desde el fondo
        d = t - T[1]; z = -9.5 * ss(-.1, .9, d); ab = (.0 if d < .38 else pop(d - .38, 14)) * (.12 if .72 < d < .80 else 1.)
        return D(TUNEL, t, (.25 * sin(d * 5), .2, 4 + z), (0, .1, -14), 1.5, foco=6.5, ab=.5, luz=LIN, b0=(-12.5, 4 + z, max(0, ab), 0), tex=[("¿QUÉ HAY?", 0, 1.05, z - .2, .36 * pop(d - .02))])
    if t < al(2, .66):                            # 1970: a perforar
        d = t - T[2]; q = t - al(2, .30); baj = ss(.75, 1.6, q); salt = abs(sin(d * 9)) * .25 * (q < 0); sx, sy = sac(t, q - .8, 4, .06)
        return D(suelo(1, 1), t, (.7 - .25 * d + sx, 2.3 + sy, 10.4 - .25 * d), (0, 2.35, 0), foco=9.8, ab=.8, luz=HOY, a0=(-2.4, .62, 0, 0), tap=(.55 * (1 - ss(0, .5, q)), 2.05 + 1.0 * ss(0, .5, q) + salt - 3.6 * baj, .1, .72), tae=(.8, .2 + .5 * (q > .4), -.5 if q < .4 else 0, .1 if q < .4 else -.8), tag=(giro * (q > .3), 0, pop(d - .3) if q < .5 else 1., .10 * sin(d * 12) * (q < 0)),
            obp=(-1.42, 2.62 + .06 * abs(sin(t * 10)), .7, .60), obe=(.5 + .4 * sin(t * 13), .5, .7, .1), obg=.05 * sin(t * 10), tex=[("1970", 0, 5.35, .3, .85 * pop(d) * (q < .35)), ("¡DALE!", 0, 5.35, .3, .80 * pop(q - .4))])
    if t < E(3):                                  # baja a toda velocidad
        d = t - al(2, .66); D0 = E(3) - al(2, .66); k = d / D0; n = 6000 * ss(-.15, 1, k)
        return D(CORTE, t, (.25 * sin(d * 3) + .02 * sin(t * 70), 2.6, 9.6 - .4 * k), (0, 2.75, 0), foco=8.9, ab=.7, luz=HOY, a0=(n / 260, .75, 1.02, 0), a1=(3.9, 9, 1, 0), tap=(.03 * sin(t * 60), 2.75, .35, .82), tae=(.9, .7, 0, -.9), tag=(giro, 0, .15 + .15 * sin(t * 20), 0), ca=(0, 5.12, .9, .86), piz=metro(n))
    if t < E(4):                                  # los fósiles
        d = t - T[3]; b = d - 1.05; mx = .9 * sin(d * 5)
        return D(CORTE, t, (-.35 + .3 * d, 2.5, 9.4 - .35 * d), (0, 2.75, 0), foco=8.7, ab=.7, luz=HOY, a0=(6000 / 260, .75, 1.02, max(0, pop(b))), a1=(3.9, 9, 1, 0), tap=(0, 2.75, .35, .82), tae=(.15 if b < .1 else .9, 0, mx, .2), tag=(giro * .0, 0, .9 * ss(0, .2, b), .05 * sin(t * 8)), ca=(0, 5.12, .9, .86), piz=metro(6000))
    if t < E(5):
        d = t - T[4]; return D(CORTE, t, (.0, 2.9, 7.2 - .9 * d), (0, 2.85, 0), 2.1, foco=5.6, ab=.6, luz=HOY, a0=(6000 / 260, .75, 1.02, 1), a1=(3.9, 9, 1, 0), tap=(0, 2.75 + .12 * abs(sin(t * 13)), .35, .82), tae=(1., -.6, .5 * sin(d * 9), .3), tag=(0, 0, 1., .08 * sin(t * 13)), tex=[("¿Y EL MAR?", 0, 4.62, 1.2, .50 * pop(d - .02))])
    if t < E(6):                                  # el barro burbujea
        d = t - T[5]; h = 2.0 * pop(d - .55, 9) * (d > .55); sx, sy = sac(t, d - .6, 2.5, .07)
        return D(suelo(1, 1, barro=1), t, (-.4 + .3 * d + sx, 2.2 + sy, 10.2 - .25 * d), (0, 2.3, 0), foco=9.5, ab=.8, luz=HOY, a0=(-2.4, .62, 0, max(0, h + .15 * sin(t * 8) * (d > 1))), obp=(-1.5, 2.45 + .35 * abs(sin(d * 9)) * (d > .55), .3, .58), obe=(.2 if d < .6 else 1., -.4 * (d > .6), .8, -.5 if d < .6 else .2), obg=.10 * sin(t * 16) * (d > .6),
            tex=[("¿SIGUEN?", 0, 5.3, .3, .72 * pop(d) * (d < .55), 4), ("¡BLUB BLUB!", 0, 5.3, .3, .74 * pop(d - .62))])
    if t < E(7):                                  # 12 km y crac
        d = t - T[6]; cr = al(6, .84); e = t - cr; n = mez(6400, 12066, ss(0, cr - T[6], d)); ten = ss(.8, cr - T[6], d); sx, sy = sac(t, e, 5, .22); ro = ss(0, .15, e)
        return D(CORTE, t, (.02 * sin(t * 70) * ten + sx, 2.6 + sy, 9.4 - 1.0 * ten), (0, 2.85, 0), foco=8.5 - ten, ab=.7, luz=HOY, a0=(n / 260, .75 - .3 * ro, 1.02, 0), a1=(3.9 + .75 * ro, 9, 1, .16 * ro), tap=(.05 * sin(t * 66) * ten, 2.75 - .35 * ro, .35, .82), tae=(-.8 if e < 0 else 1., 1. if e < 0 else -.8, 0, -.7 if e < 0 else .9), tag=(giro * (e < 0), 0, 1. * ro, .22 * ro), b2=(0, .9 * ten, 0, 0), ca=(0, 5.12, .9, .86 * (e < 0)), piz=metro(n), tex=[("¡CRAC!", 0, 4.95, 1.4, .53 * pop(e, 20), 32)])
    if t < al(7, .60):                            # el caño se cae
        d = t - T[7]; k = d / (al(7, .60) - T[7]); s = 12066 / 260 + 9 * d + 9 * d * d
        return D(CORTE, t, (.3 * sin(d * 4), 2.6, 9.6), (0, 2.75, 0), foco=9., ab=.7, luz=HOY, a0=(s, -9, 1.02, 0), a1=(3.55 + .3 * sin(d * 6), 6.6, 1, .10 * sin(d * 7)), tap=(.12 * sin(d * 11), 2.35 + .25 * sin(d * 5), .35, .80), tae=(1., -1., .2 * sin(t * 20), .8), tag=(t * 3, 0, .85 + .15 * sin(t * 26), .30 * sin(d * 8)), tex=[("¡AAAAAH!", 0, 5.2, .9, (.70 + .03 * sin(t * 40)) * pop(d - .05), 4), ("-5 KM", -1.12, 1.5, 1.2, .32 * pop(d - 1.0), 22)])
    if t < E(8):                                  # el perforador mira el pozo
        d = t - al(7, .60); return D(suelo(1, 1), t, (.6, 2.5, 8.6 - .7 * d), (-.05, 1.75, 0), foco=8., ab=.8, luz=TARDE, a0=(-2.8, .62, .05 * sin(d * 5), 0), obp=(-1.0, 2.62, .2, .60), obe=(-.9, -.7, .55, -.9), obg=-.16, tex=[("CHAU, CAÑO", .05, 4.35, .3, .50 * pop(d - .1), 4)])
    if t < al(8, .27):                            # ¿se rinden? no
        d = t - T[8]; q = t - al(8, .16); si = q > 0; sx, sy = sac(t, q, 7, .12)
        return D(RAYO, t, (sx, 2.5 + sy, 9.4 - (1.9 * ss(0, .12, q))), (0, 2.55, 0), 2.3, foco=8.4 - 1.9 * ss(0, .12, q), ab=.6, luz=NOCHE if not si else TARDE, a1=(0, 0 if si else 1, 2.9, 0), a3=(0, 2.4, d * .4, 1 if si else 0), obp=(0, 2.0, 0, 1.12), obe=(1. if si else -.8, 1. if si else -.8, 0, 0 if si else .5), obg=.04 * sin(t * 50) if si else -.08, tex=[("¿SE RINDEN?", 0, 4.75, .5, .66 * pop(d) * (not si), 4), ("¡NO!", 0, 4.45, .8, .85 * pop(q))])
    if t < E(9):                                  # desvío desde los 7 km
        d = t - al(8, .27); L_ = E(9) - al(8, .27); k = ss(1.15, L_ - .1, d); x, y = mez(.35, -1.15, k), mez(2.65, .95, k)
        return D(RAMA, t, (-.35 * k, 2.9, 10.8 - .8 * k), (-.1 * k, 2.8, 0), foco=10., ab=.5, luz=HOY, a0=(max(.0, k), 0, 0, 0), tap=(x + .02 * sin(t * 60), y + .25 + 2.6 * (1 - ss(.1, .7, d)), .55, .36 * pop(d - .02)), tae=(.9 if k > 0 else .2, .8, -.5, -.6), tag=(giro, 0, .3, -.72 * ss(.7, 1.1, d)), tex=[("7 KM", -1.35, 2.95, .6, .36 * pop(d - .6), 4), ("OTRA VEZ", 0, 5.75, .3, .66 * pop(d - 1.2))])
    if t < E(10):                                 # récord
        d = t - T[9]; q = t - al(9, .30); k = ss(0, al(9, .82) - al(9, .30), q); n = mez(7000, 12262, k); fi = t - al(9, .82); sx, sy = sac(t, fi if fi > 0 else q, 7, .08); s = abs(sin(t * 9))
        return D(RAYO, t, (.3 * sin(d * 1.6) + sx, 2.4 + sy, 10.2 - .15 * d), (0, 2.5, 0), foco=9.8, ab=.6, luz=DIA, a1=(1. if q > 0 else 0., 0, 0, 0), a3=(0, 2.2, d * .35, 2 if q < 0 else 3), tap=(.95, 2.1 + .35 * s, .2, .66), tae=(.9, .05, -.3, .5), tag=(giro * .5, 0, 1., .12 * sin(t * 9)), obp=(-1.0, 2.62 + .3 * (1 - s), .2, .60), obe=(1., -.4, .3, .5), obg=.10 * sin(t * 9 + 1), ca=(0, 4.55, .5, 1.0 * pop(q)), piz=num(mil(n) + " m", 0xFFFFD23D if fi > 0 else 0xFFF4A940), tex=[("5 AÑOS DESPUÉS", 0, 4.6, .5, .74 * pop(d) * (q < 0), 4), ("¡RÉCORD!", 0, 5.75, .5, .74 * pop(q))])
    if t < E(11):                                 # algo anda mal
        d = t - T[10]; return D(RAYO, t, (0, 2.6, 9.0 - 2.2 * d), (0, 2.65, 0), 2.3, foco=7.6 - 2.2 * d, ab=.6, luz=TARDE, a1=(0, 1, 3.6, 0), a3=(0, 2.4, d * .3, 1), tap=(.02 * sin(t * 55), 2.55, .1, 1.10), tae=(-.7, -.8, 1. * (1 if d < .35 else -1), .1), tag=(0, 0, 0, 0), tex=[("EMMM...", 0, 4.75, .6, .55 * pop(d), 4)])
    if t < E(12):                                 # termómetro
        d = t - T[11]; q = t - al(11, .50); h = mez(.0, .665, ss(.05, .55, d)) + .335 * pop(q, 12); sx, sy = sac(t, q - .05, 3, .12)
        return D(TERMO, t, (sx, 2.5 + sy, 10.0 - .7 * ss(0, .2, q)), (.15, 2.55, 0), foco=9.4, ab=.6, luz=DIA if q < 0 else CAL, a0=(min(1.03, h), .92 * pop(d + .12), ss(0, .1, q), 0), a3=(0, 2.4, d * .5, 2 if q < 0 else 1), tex=[("100°", 1.45, 3.2, .5, .46 * pop(d - .3), 33), ("¡180°!", 0, 5.35, .7, .85 * pop(q), 32)])
    if t < E(13):                                 # la roca se ablanda y el taladro se derrite
        d = t - T[12]; q = t - al(12, .62); m = ss(-.25, .75, q); h = ss(0, .7, d)
        return D(CORTE, t, (.4 * sin(d * 1.3), 2.5, 9.6 - .35 * d), (0, 2.65, 0), foco=8.7, ab=.7, luz=CAL, a0=(12262 / 260 + .12 * sin(t * 2), .55, 1.12 + .10 * sin(t * 3) * h, 0), a1=(3.95 - .3 * m, 9, 1, 0), tap=(-.25 * m, 2.75 - .3 * m, .5, .84), tae=(.5 if q < -.2 else -1., -.9 * h, .5 * sin(d * 6) * (1 - m), .3 - 1.1 * m), tag=(giro * (1 - m) * (q < -.2), 1.05 * m, .2 * (1 - m), .10 * m), b2=(h, h, 0, 0),
            ca=(0, 5.12, .9, .86 * (d < .9)), piz=num("180 °C", 0xFFFF6A4A), tex=[("¡BLANDITA!", 0, 5.15, .9, .64 * pop(d - .9) * (q < 0), 4), ("¡CHUEEEECO!", 0, 5.15, .9, (.60 + .02 * sin(t * 25)) * pop(q))])
    if t < al(13, .20):                           # fin
        d = t - T[13]; return D(CORTE, t, (0, 2.5, 7.4), (0, 2.65, 0), foco=6.7, ab=.6, luz=CAL, a0=(12262 / 260, .55, 1.15, 0), a1=(3.65, 9, 1, 0), tap=(-.25, 2.42 - .1 * d, .5, .84), tae=(-1., -1., 0, -.9), tag=(0, 1.15, 0, .16), b2=(1, 1, 0, 0), tex=[("FIN", 0, 4.45, 1.4, .95 * pop(d + .04, 20), 4)])
    if t < E(14):                                 # cuánto faltaba hasta el centro
        d = t - al(13, .20); return D(MUNDO, t, (3.0 - .5 * d, 5.0 - .2 * d, 8.9 - .35 * d), (0, 2.75, 0), foco=8.4, ab=.4, luz=DIA, a0=(.98 * pop(d + .1), max(0, (d - .75) / .8), .10 * sin(d * 2), 0), a3=(0, 2.4, d * .3, 0), tap=(.1, 5.15 - .35 * ss(0, .3, d), .1, .34 * pop(d - .1)), tae=(.6, .3, 0, -1.), tag=(giro, 0, .5, 0), tex=[("¿CUÁNTO?", -.35, 5.75, .3, .54 * pop(d - .35), 4)])
    if t < E(15):                                 # la manzana
        d = t - T[14]; q = t - al(14, .44); k = ss(0, .55, q); sx, sy = sac(t, q, 7, .06)
        return D(MUNDO, t, (mez(2.9, 1.7, k) + sx, mez(4.9, 4.9, k) + sy, mez(9.0, 5.6, k)), (mez(0, .15, k), mez(2.6, 3.6, k), 0), foco=mez(8.6, 5.3, k), ab=.4, luz=DIA, b0=(1.02 * pop(d + .1), 0, .5 * (1 - ss(0, .5, d)), 0), a3=(0, 2.4, d * .3, 2), tap=(.72 + .02 * sin(t * 60) * k, 4.12 + .55 * (1 - ss(.1, .4, d)), .42, .27 * pop(d - .1)), tae=(.9 if q < .6 else -.9, .8 if q < .6 else -.8, 0, -.6 if q < .6 else .4), tag=(giro, 0, .5, 0),
            tex=[("UNA MANZANA", -.15, 5.6, .3, .58 * pop(d - .02) * (q < 0)), ("¡0,2 %!", .25, 5.05, .9, .42 * pop(q - .35), 4)])
    if t < E(16):                                 # la tapita oxidada
        d = t - T[15]; q = t - al(15, .62); k = ss(0, .9, d); mi = .9 * sin(d * 3)
        return D(suelo(1, 1, tapa=1), t, (mez(-1.2, 0, ss(0, 2.2, d)), 3.4 + .2 * (1 - k), mez(6.2, 7.6, ss(.2, 2.3, d))), (0, 1.05, -.2), foco=7.2, ab=.8, luz=TARDE if q < 0 else DIA, a0=(-3.6, .50, .14, 0), b0=(0, 0, 0, .92), b1=(0, pop(q, 14) if q > 0 else 0, mi, .3), obp=(-1.45, 2.05, -1.1, .50 * (q > 0) * min(1, pop(q))), obe=(1., -.3, .7, -.4), obg=.07 * sin(t * 9),
            tex=[("TAPADO", 0, 2.85, .2, .42 * pop(d - .1) * (q < 0), 4), ("CAMPEÓN", 0, 2.95, .2, .46 * pop(q))])
    d = t - T[16]; k = ss(.12, .5, d)             # la tapa salta y todo vuelve a empezar
    return D(suelo(1, 1, tapa=1), t, *CABO, foco=7.6, ab=.7, luz=HOY, a0=(-3.6, .50, 0, 0), b0=(2.6 * k, 5.2 * k + .06 * sin(t * 70) * (d < .15), .6 * k, .92), b1=(-3.5 * k, 1, .2, .8), obp=(-1.45, 2.05, -1.1, .50), obe=(.8, -.4, .8, .8), obg=-.05)

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt, golpe, crac, splat, tada = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt, R.golpe, R.crac, R.splat, R.tada
    al = lambda i, k: T[i] + (F[i] - T[i]) * k
    def motor_(t, d, f0=55, f1=90, g=.30):        # el taladro girando
        x = tt(d); f = f0 * (f1 / f0) ** (x / d); y = 2 * ((np.cumsum(f) / R.SR) % 1) - 1; pon(p, (R.S.fil(y, 900) + .35 * R.S.fil(R.S.ruido(d), [600, 2600], "band") * (.5 + .5 * np.sin(2 * np.pi * 22 * x))) * np.minimum(1, x / .06) * np.minimum(1, (d - x) / .08), t, g)
    pon(p, desliza(1400, 260, .55), .05, .16); pon(p, splat(240), .62, 1.); pon(p, bum(.5, 130, 45), .62, .8); pon(p, boing(210, .6), .70, .35); pon(p, campana(1320, .6), 1.45, .22)
    t = al(0, .56); pon(p, plop(360, .2), t, .5); pon(p, soplo(.45, 300, 2600, .7), t + .28, .6); golpe(p, t + .72, .8); pon(p, vocecita(240, .35, r, .8), t + .85, .3); motor_(t + .75, .5, 70, 150, .18); pon(p, vocecita(200, .3, r, .7), t + 1.15, .2)
    pon(p, soplo(.9, 900, 90, .4), T[1] - .05, .6); [pon(p, plop(500 + 200 * i, .12), T[1] + .38 + .08 * i, .4) for i in range(2)]; pon(p, tic(True), T[1] + .74, .3)
    pon(p, campana(880, .8), T[2], .25); [pon(p, bum(.2, 140, 60), T[2] + .35 * i, .5) for i in range(5)]; q = al(2, .30); pon(p, boing(300, .3), q + .4, .3); motor_(q + .3, al(2, .66) - q - .3, 50, 110, .34); golpe(p, q + 1.0, .5); motor_(al(2, .66), T[3] - al(2, .66), 90, 210, .30); [pon(p, tic(i % 2), al(2, .66) + .09 * i, .14) for i in range(18)]
    pon(p, bum(.3, 120, 50), T[3], .7); [pon(p, plop(420 + 160 * i, .16), T[3] + 1.05 + .10 * i, .5, (-.6, .6, -.4)[i]) for i in range(3)]; [pon(p, vocecita(620 + 90 * i, .18, r, 1.3), T[3] + 1.5 + .30 * i, .16, (-.5, .5)[i % 2]) for i in range(4)]; pon(p, vocecita(330, .5, r, 1.3), T[4] + .1, .22); [pon(p, vocecita(700 + 80 * i, .14, r, 1.3), T[4] + .3 + .22 * i, .14, (-.5, .5)[i % 2]) for i in range(5)]
    pon(p, desliza(70, 160, .55), T[5], .4); pon(p, splat(180), T[5] + .58, 1.); pon(p, soplo(1.6, 200, 900, .3), T[5] + .55, .5); R.glu(p, T[5] + .6, 28, r, .30); pon(p, vocecita(300, .4, r, 1.3), T[5] + .75, .25)
    c = al(6, .84); motor_(T[6], c - T[6], 80, 300, .36); [pon(p, tic(i % 2), T[6] + .08 * i, .14) for i in range(int((c - T[6]) / .08))]; pon(p, crac(), c, 1.2); golpe(p, c, 1.1); pon(p, crac(), c + .09, .6); [pon(p, campana(r.uniform(900, 2600), .4), c + .05 * i, .12, r.uniform(-.7, .7)) for i in range(6)]
    pon(p, desliza(900, 130, al(7, .60) - T[7], 1.), T[7], .22); pon(p, soplo(al(7, .60) - T[7], 300, 1800, .7), T[7], .6); [pon(p, campana(700 - 50 * i, .3), T[7] + .3 * i, .12, .6 * (-1) ** i) for i in range(6)]; t = al(7, .60); golpe(p, t + .25, .6); pon(p, vocecita(210, .5, r, .7), t + .7, .28)
    t = al(8, .16); pon(p, vocecita(260, .4, r, .75), T[8] + .1, .25); golpe(p, t, 1.); pon(p, vocecita(170, .3, r, 1.1), t + .02, .35); t = al(8, .27); pon(p, desliza(1000, 330, .55), t + .1, .16); pon(p, plop(300, .2), t + .68, .5); motor_(t + 1.1, T[9] - t - 1.2, 80, 190, .28); [pon(p, plop(r.uniform(260, 460), .1), t + 1.2 + .16 * i, .2) for i in range(12)]
    pon(p, campana(990, .7), T[9], .25); q, z = al(9, .30), al(9, .82); [pon(p, tic(i % 2), q + .07 * i, .26) for i in range(int((z - q) / .07))]; pon(p, desliza(220, 900, z - q), q, .10); tada(p, z, (72, 76, 79, 84), .26); golpe(p, z, .5); [pon(p, soplo(.25, 800, 5000, .3), z + .15 * i, .3, .6 * (-1) ** i) for i in range(4)]
    pon(p, desliza(420, 120, .6), T[10], .28); pon(p, vocecita(230, .4, r, .7), T[10] + .2, .3); pon(p, desliza(240, 520, .5), T[11] + .05, .2); pon(p, campana(1320, .5), T[11] + .55, .2); q = al(11, .50); pon(p, desliza(400, 1900, .3), q - .1, .22); golpe(p, q, .8); pon(p, R.sirena(.8), q + .1, .10); pon(p, soplo(.8, 500, 4000, .2), q, .4)
    motor_(T[12], al(12, .55) - T[12], 130, 60, .28); R.glu(p, T[12] + .4, 22, r, .20); q = al(12, .62); pon(p, desliza(620, 90, .9), q - .2, .30); pon(p, boing(120, .8), q + .1, .5); pon(p, splat(150), q + .5, .5); golpe(p, T[13], .9)
    t = al(13, .20); pon(p, plop(300, .2), t, .6); pon(p, soplo(.4, 300, 2500, .6), t, .4); pon(p, plop(620, .12), t + .3, .4); [pon(p, plop(400 + 70 * i, .1), t + .80 + .09 * i, .35) for i in range(9)]
    pon(p, plop(260, .22), T[14], .7); pon(p, crac(), T[14] + .15, .35); q = al(14, .44); pon(p, soplo(.45, 400, 3000, .7), q, .5); motor_(q + .1, .55, 200, 330, .16); pon(p, campana(1174, .9), q + .35, .3); pon(p, vocecita(300, .45, r, .7), q + .7, .25)
    pon(p, bum(.6, 90, 40), T[15], .8); x = tt(.9); pon(p, R.S.fil(R.S.ruido(.9), [300, 900], "band") * np.sin(np.pi * x / .9), T[15], .5); [pon(p, desliza(700, 560, .12), T[15] + .5 + .35 * i, .08) for i in range(3)]; q = al(15, .62); [pon(p, plop(500 + 150 * i, .12), q + .06 * i, .45) for i in range(2)]; tada(p, q + .15, (72, 76, 79), .18)
    pon(p, crac(), T[16] + .12, .7); pon(p, boing(260, .5), T[16] + .14, .5); pon(p, soplo(.45, 400, 3500, .5), T[16] + .12, .5)
if __name__ == "__main__": correr("pozo", cuadro, FIN, VEL, VOZ, efectos, calla=[(T[1], F[1]), (T[7], F[7]), (T[10], T[11])])
