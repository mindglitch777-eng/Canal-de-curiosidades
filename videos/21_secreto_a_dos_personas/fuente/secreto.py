"""21. El secreto a dos personas. Quien no sabe es de arcilla gris; quien se entera toma color. La cuenta: a las n horas lo saben 2^(n+1)-1.
Antes que nada: python mapas_secreto.py <carpeta de world-atlas> (deja build/mapas_secreto.npz). Después, como dice LEEME.md."""
from plm import *
VEL = 1.15; VOZ, T, F, FIN = motor.encadena("secreto", VEL, .12)
_m = np.load(B + "/mapas_secreto.npz"); tapa = lambda a: np.dstack([a, a, a, np.full_like(a, 255)]).copy(); MUNDO, AR = tapa(_m["mundo"]), tapa(_m["ar"])
BASE = """
uniform float D,k0,k1,k2,k3;
float pop(float x){ return x<=0.?0.:1.-exp(-x*8.8)*cos(x*16.); }
float tierra(vec3 n){ return texture(PZ,vec2(atan(n.x,n.z)/6.28318+.5,asin(clamp(n.y,-1.,1.))/3.14159+.5)).r; }
vec3 PIEL(float i){ i=mod(i,4.); return i<1.?vec3(.88,.42,.27):i<2.?vec3(.50,.20,.09):i<3.?vec3(.95,.55,.38):vec3(.70,.32,.16); }
vec3 ROPA(float i){ return i<1.?vec3(.90,.08,.12):i<2.?vec3(.02,.50,.48):i<3.?vec3(.97,.55,.04):i<4.?vec3(.36,.12,.62):i<5.?vec3(.06,.30,.78):vec3(.92,.20,.42); }
vec3 PELO(float i){ return i<1.?vec3(.10,.04,.03):i<2.?vec3(.05,.03,.06):i<3.?vec3(.60,.10,.03):i<4.?vec3(.95,.60,.10):i<5.?vec3(.30,.12,.04):vec3(.10,.35,.60); }
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m>=100){ int k=m-100; float id=float(k/10); int r=k-10*(k/10); bool s=r>=5; r=s?r-5:r; if(s) c=r==0?ROPA(id):r==1?mix(PIEL(id),PIEL(id)*.86,vn(l*1.6)):r==2?PELO(id):vec3(.93,.88,.78); else c=(r==0?vec3(.23,.25,.36):r==1?vec3(.40,.42,.54):r==2?vec3(.15,.16,.25):vec3(.30,.31,.40))*(.92+.16*vn(l*2.)); return true; }
 if(m==50){ vec2 q=p.xy-a3.xy; float s=abs(fract(atan(q.x,q.y)*12./6.28318+a3.z)-.5); c=mix(cp1,cp2,smoothstep(.24,.26,s)); return true; }
 if(m==51||m==52){ vec3 n; float e,w; if(m==51){ n=l; e=smoothstep(.53,.47,tierra(normalize(l))); w=dot(normalize(p-a1.xyz),normalize(a2.xyz))+.035*sin(l.x*9.+l.y*13.)*step(-.98,a2.w)-a2.w; vec3 g=mix(vec3(.26,.28,.38),vec3(.50,.51,.60),e),k=mix(vec3(.03,.26,.72),mix(vec3(.10,.60,.16),vec3(.96,.60,.08),smoothstep(.35,.65,vn(l*2.2+3.))),e); c=mix(g,k,smoothstep(-.012,.012,w)); c=mix(c,vec3(1.,.62,.06),smoothstep(.07,.0,abs(w))*step(-.98,a2.w)); EM=.5*smoothstep(.07,.0,abs(w))*step(-.98,a2.w); }
  else { w=k0-length(l.xy-a0.xy)+.10*sin(l.x*7.)*sin(l.y*6.); float f=l.y/4.2; vec3 k=abs(f)<.17?vec3(.93,.90,.82):vec3(.12,.50,.88); c=mix(vec3(.40,.42,.54),k,smoothstep(-.02,.02,w)); float o=smoothstep(.16,.0,abs(w)); c=mix(c,vec3(1.,.62,.06),o); EM=.5*o; } return true; }
 if(m==53){ c=vec3(1.,.66,.07); EM=.42; br=.8; return true; }
 if(m==54){ c=mix(vec3(.10,.50,.10),vec3(.16,.62,.14),step(.5,fract(l.x*1.6))); if(max(abs(l.x)-1.16,abs(l.z)-.72)>-.05||abs(l.x)<.03||abs(length(l.xz)-.28)<.03) c=vec3(.95); return true; }
 if(m==55){ c=mix(cp1,cp2,smoothstep(0.,9.,l.y)); EM=.5; return true; }
 if(m==56){ c=cp2*.55; return true; }
 if(m==57){ c=vec3(.13,.13,.20); return true; }
 if(m==58){ c=vec3(.25,.55,.85)*.5; br=1.8; hu=.1; return true; }
 if(m==59){ c=vec3(.40,.85,.14); return true; }
 if(m==60){ c=mix(vec3(.10,.62,.42),vec3(.98,.16,.12),clamp(l.y,0.,1.)); return true; }
 if(m==61){ float k=mod(l.z,3.); c=k<1.?vec3(.24,.26,.40):k<2.?vec3(.30,.30,.46):vec3(.20,.24,.36); return true; }
 if(m==62){ c=vec3(1.,.75,.28); EM=.5; return true; }
 return false; }
float rayos(vec3 p,float z){ vec2 q=p.xy-a3.xy; float an=atan(q.x,q.y)*12./6.28318+a3.z; float s=abs(fract(an)-.5); float r=length(q); return (p.z-z-.22*smoothstep(.20,.30,s)*smoothstep(.2,1.5,r))*.7; }
// el secreto: un globito que brilla
float globito(vec3 p,vec3 c,float e,float s){ if(e<.02) return 1e3; vec3 q=(p-c)/e; float B=length(q)-1.; if(B>.4) return B*e; q.x*=s; float d=9.; u(d,smin(eli(q,vec3(.62,.46,.26)),cap2(q,vec3(-.22,-.25,0),vec3(-.52,-.68,0),.16,.03),.12),53,q); for(int i=0;i<3;i++) u(d,esf(q-vec3((float(i)-1.)*.27,.03+.05*sin(t*14.-float(i)),.25),.085),5,q); return d*e*.9; }
// personita: pies en c, 2.1 de alto. id 0..5 cambia ropa, piel y pelo; sb: ya sabe; pa: boca(-1..1), ceño, mirada; br: brazos 0 abajo 1 arriba
float gente(vec3 p,vec3 c,float e,float id,float sb,vec4 pa,float br,float gi){ if(e<.02) return 1e3; p-=c; float B=length(p-vec3(0,1.15,0)*e)-1.5*e; if(B>.4) return B; p/=e; p.xz=R(gi)*p.xz; vec3 l=p; float d=9.,s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); id=mod(id,6.); int k=100+10*int(id)+(sb>.5?5:0);
 u(d,smin(cap2(p,vec3(0,.50,0),vec3(0,.92,0),.42,.27),cil(p-vec3(0,.32,0),.40,.16,.12),.1),k,l);
 vec3 co=mix(vec3(.60,.62,.12),vec3(.66,1.05,.10),br),ma=mix(vec3(.62,.34,.25),vec3(.74,1.55,.15),br); u(d,smin(cap(q,vec3(.27,.93,0),co,.115),cap(q,co,ma,.10),.05),k,l); u(d,esf(q-ma,.15),k+1,l);
 u(d,eli(q-vec3(.21,.08,.09),vec3(.18,.12,.25)),k+3,l);
 float ca=smin(eli(p-vec3(0,1.52,0),vec3(.52,.54,.49)),esf(q-vec3(.52,1.48,0),.12),.06); u(d,ca,k+1,l); u(d,esf(p-vec3(0,1.44,.51),.105),k+1,l);
 vec3 f=q-vec3(.20,1.60,.41); float ab=1.+.22*max(0.,-pa.y); u(d,eli(f,vec3(.17,.19*ab,.10)),4,l); vec3 pu=vec3(pa.z*.08*s,pa.w*.09,.085); u(d,eli(f-pu,vec3(.075,.085,.035)),5,l); u(d,esf(f-pu-vec3(-.025*s,.03,.028),.02),4,l);
 vec3 ce=f-vec3(0,.25+.08*max(0.,-pa.y),.06); ce.xy=R(-.5*pa.y+.1)*ce.xy; u(d,cap(ce,vec3(-.13,0,0),vec3(.13,0,0),.045),k+2,l);
 if(sb>.5) u(d,eli(q-vec3(.35,1.35,.34),vec3(.10,.07,.06)),29,l);
 if(pa.x>=0.){ vec3 b=p-vec3(0,1.24,.43); u(d,eli(b,vec3(.12+.06*pa.x,.03+.13*pa.x,.07)),5,l); if(pa.x>.3) u(d,eli(b-vec3(0,-.07*pa.x,.03),vec3(.09,.05,.05)),29,l); }
 else { vec3 b=p-vec3(0,1.22,.45); b.y+=(pa.x<-1.5?-3.2:.9*(-pa.x))*b.x*b.x; u(d,cap(b,vec3(-.15,0,0),vec3(.15,0,0),.028)*.7,5,l); }
 vec3 h=p-vec3(0,1.52,-.03); float g; float fr=-(p.y-1.72-.35*max(p.z,0.));
 if(id<1.){ g=smax(eli(h,vec3(.57,.60,.54)),fr,.05); g=smin(g,eli(p-vec3(.12,2.06,.18),vec3(.34,.15,.26)),.1); }
 else if(id<2.){ g=smax(eli(h-vec3(0,.02,-.06),vec3(.60,.62,.56)),fr,.05); g=smin(g,cap2(q,vec3(.50,1.6,-.12),vec3(.56,.82,-.10),.17,.13),.12); }
 else if(id<3.){ g=smax(esf(h-vec3(0,.22,-.06),.66),-(p.y-1.80-.3*max(p.z,0.)),.06); g=g-.035*sin(p.x*14.)*sin(p.y*14.)*sin(p.z*14.); }
 else if(id<4.){ g=smax(eli(h,vec3(.57,.59,.54)),fr,.05); g=min(g,eli(p-vec3(0,2.16,-.08),vec3(.24,.22,.23))); }
 else if(id<5.){ g=smax(eli(h,vec3(.58,.60,.56)),-(p.y-1.80),.03); g=min(g,eli(p-vec3(0,1.82,.42),vec3(.42,.05,.32))); }
 else { g=smax(eli(h,vec3(.56,.58,.53)),fr,.05); for(int i=0;i<4;i++) g=smin(g,cap2(p,vec3(0,1.95,.18-.18*float(i)),vec3(0,2.38-.06*abs(float(i)-1.),.14-.24*float(i)),.13,.03),.07); }
 u(d,g*.85,id>3.5&&id<4.5?k:k+2,l); return d*e; }
// multitud: personitas simples en una grilla infinita; w>0 ya sabe
float mini(vec3 q,float id,float sb){ float d=9.; vec3 l=q; id=floor(mod(id,6.)); int k=100+10*int(id)+(sb>.5?5:0); u(d,cap2(q,vec3(0,.20,0),vec3(0,.48,0),.21,.13),k,l); u(d,esf(q-vec3(0,.78,0),.25),k+1,l); vec3 a=vec3(abs(q.x),q.yz); u(d,esf(a-vec3(.095,.82,.215),.062),4,l); u(d,esf(a-vec3(.09,.82,.265),.032),5,l); u(d,smax(esf(q-vec3(0,.81,-.02),.285),-(q.y-.88-.3*max(q.z,0.)),.03),k+2,l); u(d,eli(q-vec3(0,.68,.235),vec3(.06,.045,.03)),5,l); float br=step(.5,fract(id*.37+.2)); u(d,cap(a,vec3(.13,.46,0),vec3(.29,sb>.5?.80:.24,.06),.055),k,l); return d; }
float multi(vec3 p,float s,vec3 o,float r){ if(p.y>1.9*s) return p.y-1.6*s; vec2 i=floor(p.xz/s+.5); float h=h1(vec3(i,3.)); vec3 q=p/s; q.xz-=i; q.xz+=.10*(vec2(h,fract(h*7.3))-.5); float w=r-length(i*s-o.xz)+.5*(h-.5); q.y-=w>0.?.22*abs(sin(t*6.5+h*6.28)):0.; float sb=w>0.?1.:0.; q.xz=R((h-.5)*.9)*q.xz; return mini(q/.95,h*17.,sb)*.95*s*.72; }
// planeta con cara: a1=(centro, radio) a2=(eje de la mancha, coseno del borde) a0=(longitud al frente, boca, ceño, mirada y)
float globo(vec3 p){ vec3 q=(p-a1.xyz)/a1.w; float B=length(q)-1.25; if(B>.3) return B*a1.w; float d=9.; float g=.06*sin(t*3.); vec3 n=normalize(q); n.xz=R(a0.x)*n.xz; float ti=smoothstep(.58,.42,tierra(n)); u(d,(length(q)-1.-.045*ti)*.72,51,n);
 float s=sign(q.x); vec3 f=vec3(abs(q.x),q.yz)-vec3(.27,.20,.94); float ab=1.+.25*max(0.,-a0.z); u(d,eli(f,vec3(.20,.23*ab,.12)),4,q); vec3 pu=vec3(k3*.09*s,a0.w*.10,.10); u(d,eli(f-pu,vec3(.085,.10,.04)),5,q); u(d,esf(f-pu-vec3(-.03*s,.035,.03),.024),4,q); vec3 ce=f-vec3(0,.31+.10*max(0.,-a0.z),.03); ce.xy=R(-.5*a0.z+.1)*ce.xy; u(d,cap(ce,vec3(-.17,0,0),vec3(.17,0,0),.05),5,q);
 if(a0.y>=0.){ vec3 b=q-vec3(0,-.24,.985); u(d,eli(b,vec3(.14+.10*a0.y,.03+.17*a0.y,.09)),5,q); if(a0.y>.3) u(d,eli(b-vec3(0,-.10*a0.y,.04),vec3(.12,.06,.06)),29,q); } else { vec3 b=q-vec3(0,-.24,.99); b.y+=.7*b.x*b.x*(-a0.y); u(d,cap(b,vec3(-.18,0,0),vec3(.18,0,0),.035)*.7,5,q); }
 return d*a1.w; }
#define INI float d=9e3; int m=0; vec3 l=vec3(0);
#define FINI M=m; L=l; return d;
"""
SUSURRO = BASE + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-2.6))) J((M=56,L=p,p.y+.03*vn(p*2.))) float a=D-k0,b=D-k1; float sa=step(0.,a),sb=step(0.,b);
 J(persona(p,vec3(.0,2.95+.03*sin(t*9.),-.5),.80,k2,0,a1,1.))
 float ja=sa*.55*abs(sin(a*9.))*exp(-a*3.),jb=sb*.55*abs(sin(b*9.))*exp(-b*3.);
 J(gente(p,vec3(-1.30,.0+ja,.75),1.02+.12*sa*exp(-a*6.),1.,sa,vec4(sa>.5?1.:-.2,sa>.5?-1.:.1,sa>.5?0.:.9,.4),sa*(.7+.3*sin(t*20.)),sa>.5?0.:-.45))
 J(gente(p,vec3(1.30,.0+jb,.75),1.02+.12*sb*exp(-b*6.),5.,sb,vec4(sb>.5?1.:-.2,sb>.5?-1.:.1,sb>.5?0.:-.9,.4),sb*(.7+.3*sin(t*20.)),sb>.5?0.:.45))
 float ka=clamp((D-k0+.42)/.42,0.,1.),kb=clamp((D-k1+.42)/.42,0.,1.);
 if(ka<1.) J(globito(p,mix(vec3(-.25,2.5,.8),vec3(-1.35,2.1,1.5),ka)+vec3(0,.7*sin(ka*3.14),0),.30+.40*ka,1.)) if(kb<1.&&(kb>0.||k0<k1-.45)) J(globito(p,mix(vec3(.25,2.5,.8),vec3(1.35,2.1,1.5),kb)+vec3(0,.7*sin(kb*3.14),0),(.30+.40*kb)*step(.001,kb),-1.))
 FINI }"""
MUNDITO = BASE + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.4))) J(globo(p)) for(int i=0;i<3;i++){ float f=float(i)-1.; float h=.16*abs(sin(t*7.+f)); vec3 q=p-a1.xyz; q.xy=R(f*.30)*q.xy; J(gente(q,vec3(0,a1.w*1.0+h,0),.46,f<0.?1.:f>0.?5.:2.,1.,vec4(.7,-.6,-f*.5,-.8),.5+.5*sin(t*9.+f*2.),0.)) } FINI }"""
ARBOL = BASE + """
float flecha(vec3 p,vec3 a,vec3 b,float k){ if(k<=.01) return 1e3; return cap(p,a,mix(a,b,k),.055); }
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-1.6))) vec3 A=vec3(0,3.55,0);
 { float d2=9.; u(d2,cil(p-A,.62,.09,.06),4,p); for(int i=0;i<2;i++){ float x=i==0?-1.12:1.12; vec3 b=vec3(x,1.95,0); u(d2,cil(p-b,.56*pop(D-.5)+.001,.09,.06),4,p); u(d2,flecha(p,A+vec3(0,-.1,-.1),b+vec3(0,1.2,-.3),clamp((D-k0+.3)/.3,0.,1.)),53,p); if(D>k0+.1) for(int j=0;j<2;j++){ float y=x+(j==0?-.56:.56); vec3 c=vec3(y,.42,.2); u(d2,cil(p-c,.46*pop(D-k0-.1)+.001,.08,.05),4,p); u(d2,flecha(p,b+vec3(0,-.1,-.1),c+vec3(0,1.1,-.3),clamp((D-k1+.3)/.3,0.,1.)),53,p);} } J(d2*.9) }
 float ju=.10*abs(sin(t*8.)); J(gente(p,A+vec3(0,.09+ju,0),.64,2.,1.,vec4(.8,-.4,.6*sin(t*5.),-.6),.4+.4*sin(t*8.),0.))
 for(int i=0;i<2;i++){ float x=i==0?-1.12:1.12; float a=D-k0,s=step(0.,a); J(gente(p,vec3(x,2.04+s*(.4*exp(-a*4.)*abs(sin(a*10.))+.06*abs(sin(t*8.+x))),0),.60*pop(D-.5)*(1.+.2*s*exp(-a*7.)),i==0?1.:5.,s,vec4(s>.5?.9:-.2,s>.5?-.8:.2,-x*.5,s>.5?-.7:.8),s*(.6+.4*sin(t*9.+x)),0.))
  for(int j=0;j<2;j++){ float y=x+(j==0?-.56:.56); float b=D-k1,r=step(0.,b); J(gente(p,vec3(y,.50+r*(.4*exp(-b*4.)*abs(sin(b*10.))),.2),.47*pop(D-k0-.1-.05*float(j))*(1.+.2*r*exp(-b*7.)),float(i*2+j)+(i*2+j>1?1.:0.),r,vec4(r>.5?.9:-.2,r>.5?-.9:.2,-y*.3,r>.5?0.:.9),r,0.)) } }
 float ka=(D-k0+.5)/.5,kb=(D-k1+.5)/.5; for(int i=0;i<2;i++){ float x=i==0?-1.12:1.12; if(ka>0.&&ka<1.) J(globito(p,mix(vec3(0,4.6,.7),vec3(x,3.2,.7),ka),.5,-sign(x)*-1.)) if(kb>0.&&kb<1.) for(int j=0;j<2;j++) J(globito(p,mix(vec3(x,3.,.7),vec3(x+(j==0?-.56:.56),1.5,.8),kb),.38,1.)) }
 FINI }"""
SILLON = BASE + """
float escena(vec3 p){ INI { float e=9e3; u(e,p.y+.03*vn(p*vec3(.35,1,1.5)),15,p); u(e,p.z+3.4-.06*vn(p*.8),16,p); u(e,caja(p-vec3(0,.35,-3.3),vec3(30,.45,.2),.08),4,p); u(e,cil(p-vec3(0,.02,.4),2.6,.05,.04),19,p);
 vec3 q=p-vec3(0,0,-.75); float b=.04*sin(t*4.); u(e,caja(q-vec3(0,1.5,-.55),vec3(2.0,1.05,.38),.34),2,q); u(e,caja(q-vec3(0,.62+b*.5,.10),vec3(1.75,.36,.75),.26),2,q); vec3 s=vec3(abs(q.x)-1.93,q.yz); u(e,caja(s-vec3(0,.95,.05),vec3(.32,.62,.80),.28),2,q); u(e,cap(vec3(abs(q.x)-1.7,q.y,q.z-.6),vec3(0,.05,0),vec3(0,.3,0),.12),9,q);
 vec3 c=p-vec3(1.55,4.1,-3.25); u(e,caja(c,vec3(.62,.75,.10),.06),30,c); u(e,caja(c-vec3(0,0,.08),vec3(.48,.60,.06),.03),35,c); u(e,esf(c-vec3(0,-.05,.14),.27),22,c); J(e) }
 for(int i=0;i<3;i++){ float f=float(i)-1.; J(gente(p,vec3(f*1.16,.70+.05*abs(sin(t*4.+f*1.3)),-.35),1.0,i==0?1.:i==1?0.:5.,1.,vec4(-2.,-.1,.5*sin(t*1.8+f*.4),.1*sin(t*2.)),i==1?.12:.0,0.)) }
 { vec3 q=p-vec3(0,1.32+.05*sin(t*4.),.42); float e=9.; u(e,smin(eli(q,vec3(.24)),cil(q-vec3(0,.17,0),.16,.09,.03),.1),9,q); u(e,cap(q,vec3(.02,.2,0),vec3(.10,.62,-.06),.03),10,q); u(e,tor(q-vec3(0,.26,0),.15,.035),10,q); J(e) }
 FINI }"""
BONDI = BASE + """
float torre(vec3 q,vec3 b,float id){ float d=9.; float B=caja(q,b,.1); if(B>.5) return B; u(d,B,61,vec3(q.xy,id)); vec3 w=q; w.x=mod(w.x+.35,.7)-.35; w.y=mod(w.y+.45,.9)-.45; w.z-=b.z; u(d,max(caja(w,vec3(.2,.24,.05),.04),max(abs(q.x)-b.x+.1,abs(q.y)-b.y+.3)),62,q); return d; }
float escena(vec3 p){ INI { float e=9e3; u(e,p.z+8.,55,p); u(e,p.y+.02*vn(p*3.),57,p); vec3 r=p-vec3(0,0,2.1); r.x=mod(r.x+D*7.+1.2,2.4)-1.2; u(e,caja(r,vec3(.65,.035,.13),.03),30,p); vec3 v=p; float x=v.x+D*2.6; float i=floor(x/2.7); v.x=(fract(x/2.7)-.5)*2.7; float h=2.+1.6*h1(vec3(i,2,5)); u(e,1e3,57,p); J(e*.95) J(torre(v-vec3(0,h,-4.6),vec3(1.12,h,.8),i)*.9) }
 float bo=.07*abs(sin(t*11.)); vec3 q=p-vec3(0,.35+bo,0); q.xy=R(.025*sin(t*8.))*q.xy; q/=k0; float e=9e3; float hin=1.+.05*sin(t*11.); 
 if(length(q-vec3(0,1.4,0))<4.2){
 float cu=caja(q-vec3(0,1.35,0),vec3(2.12,1.15,.78)*vec3(hin,1,hin),.32); vec3 w=q-vec3(-.28,1.80,.8); float cel=clamp(floor(w.x/.78+.5),-1.,2.); w.x-=cel*.78; float hu=caja(w,vec3(.32,.36,.5),.10); vec3 pu=q-vec3(-1.62,1.42,.8); hu=min(hu,caja(pu,vec3(.26,.72,.5),.1)); u(e,smax(cu,-hu,.05),3,q); u(e,caja(q-vec3(0,1.35,0),vec3(1.95,1.0,.30),.1),57,q);
 u(e,caja(q-vec3(.27,1.08,.80*hin),vec3(1.80,.10,.06),.04),4,q); u(e,caja(q-vec3(.27,.84,.80*hin),vec3(1.80,.06,.06),.03),30,q); u(e,caja(q-vec3(0,2.52,0),vec3(1.9,.10,.62),.08),4,q); u(e,esf(q-vec3(2.10,.72,.55),.17),62,q); u(e,caja(q-vec3(0,.34,.0),vec3(2.18,.10,.80),.07),10,q);
 for(int i=0;i<2;i++){ vec3 c=q-vec3(i==0?-1.02:1.32,.18,.66); u(e,cilz(c,.44,.17,.08),5,c); c.xy=R(-t*16.)*c.xy; u(e,cilz(c-vec3(0,0,.12),.24,.08,.04),10,c); u(e,caja(c-vec3(0,0,.2),vec3(.20,.05,.04),.02),3,c);} J(e*k0)
 for(int i=0;i<5;i++){ float f=float(i); vec3 c=i<4?vec3(-1.06+.78*f,.78+.10*abs(sin(t*9.+f*2.)),.42):vec3(-1.62,.16+.06*sin(t*13.),.42); J(gente(q,c,.62,mod(f*2.+1.,6.),1.,vec4(.9*abs(sin(t*7.+f)),mod(f,2.)<.5?-1.:.4,.9*sin(t*5.+f*2.),.2),i<4?.9:.3,0.)*k0) }
 for(int i=0;i<4;i++){ float f=float(i); J(gente(q,vec3(-1.35+.90*f,2.58+.22*abs(sin(t*8.+f*1.7)),-.05),.62,mod(f*5.+2.,6.),1.,vec4(1.,-.8,.6*sin(t*4.+f),0.),.6+.4*sin(t*12.+f*2.),0.)*k0) }
 } else { float b=(length(q-vec3(0,1.4,0))-3.9)*k0; if(b<d) d=max(b,.05); }
 FINI }"""
PLAZA = BASE + """
float escena(vec3 p){ INI J((M=55,L=p,p.z+16.)) J((M=56,L=p,p.y+.02*vn(p*2.))) J(multi(p,1.0,vec3(0,0,1.),k0)) FINI }"""
OBELISCO = BASE + """
float torre(vec3 q,vec3 b,float id){ float d=9.; float B=caja(q,b,.1); if(B>.5) return B; u(d,B,61,vec3(q.xy,id)); vec3 w=q; w.x=mod(w.x+.45,.9)-.45; w.y=mod(w.y+.5,1.)-.5; w.z-=b.z; u(d,max(caja(w,vec3(.24,.28,.05),.04),max(abs(q.x)-b.x+.1,abs(q.y)-b.y+.3)),62,q); return d; }
float escena(vec3 p){ INI J((M=55,L=p,p.z+18.)) J((M=57,L=p,p.y+.02*vn(p*2.))) vec3 o=p-vec3(0,-1.7,-4.); float e=9.; float w=mix(.62,.42,clamp(o.y/6.6,0.,1.)); u(e,max(caja(o-vec3(0,3.3,0),vec3(w,3.4,w),.05),o.y-6.7)*.9,4,o); u(e,(max(abs(o.x),abs(o.z))+(o.y-6.65)*.52-.42)*.8+(o.y<6.6?9.:0.),4,o); u(e,caja(o-vec3(0,5.7,w-.02),vec3(.09,.13,.05),.02),5,o); u(e,caja(o-vec3(0,1.85,0),vec3(1.1,.25,1.1),.1),4,o); J(e)
 for(int i=0;i<2;i++){ float s=i==0?-1.:1.; J(torre(p-vec3(s*4.6,2.4,-9.),vec3(1.7,2.6+.5*s,1.5),float(i)*2.)) J(torre(p-vec3(s*4.2,1.4,-4.),vec3(1.0,1.9,1.5),1.)) }
 if(max(abs(o.x),abs(o.z))>1.35) J(multi(p,.62,vec3(0),99.)) else d=min(d,max(.03,1.45-max(abs(o.x),abs(o.z)))); FINI }"""
CANCHA = BASE + """
float escena(vec3 p){ INI J((M=56,L=p,p.y+.02*vn(p*2.))) vec3 q=p; q.z*=1.25; float r=length(q.xz); float e=9e3; u(e,caja(p-vec3(0,.05,0),vec3(1.16,.08,.72),.03),54,p);
 float al=clamp((r-1.42)*.95,0.,1.05); float ta=max(p.y-.12-al,max(1.36-r,r-2.42))*.6; u(e,ta,4,p); u(e,max(abs(r-2.42)-.07,abs(p.y-.62)-.70)*.7,3,p); 
 for(int i=0;i<4;i++){ vec3 c=p-vec3(i<2?-1.72:1.72,0,(mod(float(i),2.)<.5?-1.:1.)*1.42); u(e,cap(c,vec3(0),vec3(0,2.2,0),.05),10,c); u(e,caja(c-vec3(0,2.3,0),vec3(.26,.16,.06),.04),62,c); }
 J(e)
 if(r>1.3&&r<2.45){ float k=clamp(floor((r-1.5)/.20+.5),0.,4.); float R0=1.5+.20*k; float n=floor(6.28318*R0/.235); float a=atan(q.z,q.x)/6.28318*n; float j=floor(a+.5); float g=j/n*6.28318; float h=h1(vec3(j,k,7.)); vec3 c=vec3(cos(g)*R0,.12+(R0-1.42)*.95,sin(g)*R0/1.25); J(mini((p-c-vec3(0,.10*abs(sin(t*8.+h*6.3)),0))/.24,h*17.,1.)*.24*.6) }
 else if(r>=2.45){ float w=k0; float s=.30; vec2 i=floor(p.xz/s+.5); vec2 z=i*s; z.y*=1.25; float lz=length(z); if(lz>2.62&&lz<w){ float h=h1(vec3(i,3.)); vec3 c=vec3(i.x*s,.14*abs(sin(t*9.+h*6.3)),i.y*s); J(mini((p-c)/.29,h*17.,1.)*.29*.6) } else { float g=p.y-.55; if(g>.1&&g<d) d=g; else if(g<=.1) d=min(d,.09); } }
 else if(r>=1.2&&r<=1.3) d=min(d,.09);
 for(int i=0;i<9;i++){ float f=float(i); float x=fract(D*.9+f*.37); float a=f*2.4; vec3 c=vec3(cos(a)*(1.9+1.5*x),1.25+2.2*x-3.4*x*x,sin(a)*(1.5+1.2*x)); if(k1>.5) J(gente(p,c,.26,f,1.,vec4(1.,-1.,0.,0.),1.,f)) }
 FINI }"""
EX = BASE + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-2.6))) float s=step(k0,D),a=D-k0; float j=s*.35*abs(sin(a*10.))*exp(-a*3.);
 J(gente(p,vec3(0,-1.35+j,0),2.15,1.,s,vec4(s>.5?.95:-.6,s>.5?-1.:.35,0.,s>.5?.1:-.9),.0,.04*sin(t*22.)*s))
 { vec3 q=p-vec3(-1.05,.75+.05*sin(t*40.)*(1.-s)+j,1.75); q.xy=R(.18)*q.xy; q.yz=R(-.35)*q.yz; float e=9.; u(e,caja(q,vec3(.42,.72,.09),.08),5,q); u(e,caja(q-vec3(0,0,.07),vec3(.35,.60,.04),.03),58,q); J(e) J(globito(q,vec3(0,.05,.16),.42*pop(D-.1),1.)) }
 float z=pop(D-k0-.05); if(z>.02) for(int i=0;i<2;i++){ float x=i==0?1.:-1.; vec3 q=p-vec3(0,3.92,.4); q.xy=R(x*(.10+.35*smoothstep(.2,.7,a)))*q.xy; q.x-=-x*.32*smoothstep(.2,.7,a); q/=z*.74; q.x=-x*q.x; vec3 h=q; h.x=abs(h.x); float c=min(9.,smin(eli(h-vec3(.30,.20,0),vec3(.40,.40,.26)),cap2(h,vec3(.22,.05,0),vec3(.0,-.62,0),.34,.06),.12)); c=smax(c,-(q.x-.10*(abs(fract(q.y*2.2)-.5)*4.-1.)),.03); M=3;L=q; J((M=3,L=q,c*z*.48)) }
 FINI }"""
MAPA = BASE + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-2.2))) J((M=56,L=p,p.y+.75+.03*vn(p*2.))) vec3 q=p-vec3(-.05,2.40,0); q/=k1; q.xz=R(k2)*q.xz; float B=caja(q,vec3(2.0,2.35,.4),.1); if(B>.4) d=min(d,B*k1); else { float x=(texture(PZ,clamp(q.xy/4.4*vec2(.625,1.)+.5,.003,.997)).r-.5)*2.*32./640.*4.4; vec2 w=vec2(x,abs(q.z)-.20)+.07; float e=length(max(w,0.))+min(max(w.x,w.y),0.)-.07; J((M=52,L=q,e*k1*.75))
  float g=9.; vec3 f=q-vec3(-.12,.75,.26); float s=sign(f.x); f.x=abs(f.x)-.30; float ab=k3>0.?1.25:1.; u(g,eli(f,vec3(.24,.27*ab,.12)),4,q); vec3 pu=vec3((k3>0.?0.:.10*sin(t*3.))*s,k3>0.?0.:-.02,.10); u(g,eli(f-pu,vec3(.10,.115,.04)),5,q); u(g,esf(f-pu-vec3(-.03*s,.04,.03),.028),4,q); vec3 b=q-vec3(-.14,.17,.25); u(g,eli(b,vec3(.13+.10*k3,.045+.17*k3,.08)),5,q); if(k3>.3) u(g,eli(b-vec3(0,-.11,.04),vec3(.13,.07,.05)),29,q); vec3 ce=f-vec3(0,.36+.08*k3,.02); ce.xy=R(-.35*(1.-k3)*s*0.+.1)*ce.xy; u(g,cap(ce,vec3(-.17,0,0),vec3(.17,0,0),.055),5,q);
  float z=.13+.03*sin(t*9.); u(g,esf(q-vec3(a0.xy,.24),z),53,q); J(g*k1) }
 for(int i=0;i<2;i++){ float x=i==0?-1.50:1.46; J(gente(p,vec3(x,-.55+(k3>0.?.3*abs(sin(t*9.+x)):0.),1.0),.72,i==0?4.:3.,1.,vec4(k3>0.?1.:-.1,k3>0.?-1.:.2,-x*.5,.8),k3>0.?1.:.1,0.)) }
 FINI }"""
PLANETA = BASE + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-4.))) J(globo(p))
 if(k0>0.) for(int i=0;i<9;i++){ float f=float(i); float a=f*.698+t*.5; vec3 q=p-a1.xyz; q.xy=R(a)*q.xy; J(gente(q,vec3(0,a1.w*1.03+.18*abs(sin(t*8.+f*2.)),-.1),.44*k0,mod(f,6.),1.,vec4(1.,-.7,0.,0.),.6+.4*sin(t*11.+f),0.)) }
 if(k1>0.) for(int i=0;i<5;i++){ float f=float(i); float x=fract(D*.8+f*.2); float a=2.2-f*.75; vec3 n=normalize(a2.xyz); vec3 c=a1.xyz+normalize(vec3(-.55+1.4*x,sin(a+x)*.9,.62))*a1.w*(1.08+.35*sin(x*3.14)); J(globito(p,c,.42*sin(x*3.14),1.)) }
 FINI }"""
MITAD = BASE + """
float escena(vec3 p){ INI J((M=55,L=p,p.z+16.)) J((M=56,L=p,p.y+.02*vn(p*2.))) if(p.y>1.9) d=min(d,p.y-1.6); else { vec2 i=floor(p.xz+.5); float h=h1(vec3(i,3.)); vec3 q=p; q.xz-=i; float w=k0-i.x-.4+.25*sin(i.y*2.); float s=w>0.?1.:0.; q.y-=s*.26*abs(sin(t*7.+h*6.28)); q.xz=R(s>.5?-.7:.55)*q.xz; J(mini(q/.98,h*17.,s)*.68) }
 FINI }"""
UNO = BASE + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.2))) J((M=56,L=p,p.y+.03*vn(p*2.))) float a=D-k0,s=step(0.,a);
 J(gente(p,vec3(0,.25+s*.5*abs(sin(a*9.))*exp(-a*2.),.2),1.75*(1.+.15*s*exp(-a*6.)),3.,s,vec4(s>.5?1.:-.7,s>.5?-1.:-.5,s>.5?0.:sin(t*9.),0.),s*(.8+.2*sin(t*20.)),.05*sin(t*45.)*(1.-s)))
 for(int i=0;i<6;i++){ float f=float(i); float x=(mod(f,2.)<.5?-1.:1.); float r=floor(f/2.); vec3 c=vec3(x*(1.75-.10*r),.05+.2*abs(sin(t*8.+f*1.7)),1.35-1.35*r); J(gente(p,c*vec3(pop(D-.1*f+.35),1,1)+vec3(x*4.*(1.-pop(D-.1*f+.35)),0,0),.92,mod(f+(f>2.?1.:0.),6.),1.,vec4(.9*abs(sin(t*10.+f)),-.3,0.,.3),.3,x*.45))
  float k=clamp((D-k0+.55-.03*f)/.5,0.,1.); if(k>0.&&k<1.) J(globito(p,mix(c+vec3(0,2.2,.3),vec3(x*.4,2.9,1.4),k)+vec3(0,.5*sin(k*3.14),0),.5,x)) }
 FINI }"""
TRES = BASE + """
float virus(vec3 q){ float d=9.; u(d,esf(q,.80),59,q); vec3 n=normalize(q); for(int i=0;i<14;i++){ float f=float(i)+.5; float y=1.-2.*f/14.; float a=f*2.39996; vec3 v=vec3(sqrt(1.-y*y)*cos(a),y,sqrt(1.-y*y)*sin(a)); if(v.z>.80) continue; u(d,cap(q,v*.75,v*1.05,.07),59,q); u(d,esf(q-v*1.10,.14),3,q);} vec3 f=vec3(abs(q.x)-.27,q.y-.15,q.z-.70); float s=sign(q.x); u(d,eli(f,vec3(.20,.22,.12)),4,q); u(d,eli(f-vec3(-.03,-.02,.10),vec3(.08,.09,.04)),5,q); vec3 c=f-vec3(0,.25,.04); c.xy=R(-.45)*c.xy; u(d,cap(c,vec3(-.18,0,0),vec3(.18,0,0),.05),5,q); vec3 b=q-vec3(0,-.28,.74); b.y-=.9*b.x*b.x; u(d,eli(b,vec3(.26,.11,.09)),5,q); return d; }
float meme(vec3 q){ float d=9.; u(d,caja(q,vec3(.78,1.22,.12),.12),5,q); u(d,caja(q-vec3(0,.02,.09),vec3(.68,1.05,.05),.04),35,q); vec3 c=q-vec3(0,.08,.16); u(d,eli(c,vec3(.55,.55,.22)),22,q); vec3 e=vec3(abs(c.x)-.22,c.y-.12+1.6*pow(abs(abs(c.x)-.22),2.),c.z-.17); u(d,cap(e,vec3(-.12,0,0),vec3(.12,0,0),.04)*.7,5,q); vec3 b=c-vec3(0,-.17,.16); u(d,smax(eli(b,vec3(.31,.27,.09)),b.y-.06,.03),5,q); u(d,eli(b-vec3(0,-.14,.05),vec3(.17,.09,.05)),29,q); vec3 l=vec3(abs(c.x)-.50,c.y-.02,c.z-.16); l.y+=.05*sin(t*18.); u(d,eli(l,vec3(.10,.15,.08)),35,q); return d; }
float una(vec3 q){ return k0<.5?globito(q,vec3(0),1.55,1.):k0<1.5?meme(q):virus(q); }
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.6))) float g=pop(D); vec3 q=(p-vec3(0,2.35,.6))/(g*1.02+.001); q.xy=R(.12*sin(t*10.))*q.xy; float B=length(q)-1.5; if(B>.4) d=min(d,B*g*1.02); else J(una(q)*g*.95)
 float n=k1; for(int i=0;i<10;i++){ float f=float(i); float z=pop(D-k2-.05*f); if(z<.02) continue; vec3 c=vec3((mod(f,2.)<.5?-1.:1.)*(1.55+.35*sin(f*2.)),.55+.95*floor(f/2.)+.15*sin(t*7.+f),-.9+.3*sin(f*3.)); vec3 k=(p-c)/(.42*z); k.xy=R(.35*sin(t*8.+f*2.))*k.xy; float b=length(k)-1.5; if(b>.4) d=min(d,b*.42*z); else J(una(k)*.40*z) }
 FINI }"""
BARRAS = BASE + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-2.4))) J((M=56,L=p,p.y+.02*vn(p*2.))) for(int i=0;i<9;i++){ float f=float(i); float h=.034*pow(2.,f)*pop((i<7?D-.12*f:D-k0-.13*(f-7.))*(i<7?1.:.8)); if(h<.004) continue; vec3 c=p-vec3(-1.92+.48*f,h*.5,0); float e=caja(c,vec3(.20,h*.5+.06,.24),.07); J((M=60,L=vec3(p.x,f/7.,p.z),e*.9)) }
 float s=step(k0,D),a=D-k0; J(gente(p,vec3(-.96+.0*s,.22+.5*s*abs(sin(a*9.))*exp(-a*2.5),.05),.62,0.,1.,vec4(s>.5?1.:-2.,s>.5?-1.:.0,s>.5?1.:-.2,s>.5?.9:.1),s,s>.5?-.5:0.))
 FINI }"""
RONDA = BASE + """
vec3 pos(float i){ return i<.5?vec3(-1.45,.15,.9):i<1.5?vec3(-.62,1.05,-1.):i<2.5?vec3(.75,1.05,-1.):vec3(1.45,.15,.9); }
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.6))) { float e=9e3; u(e,p.y+.03*vn(p*2.),56,p); u(e,caja(p-vec3(0,.5,-1.),vec3(1.9,.55,.7),.15),4,p); J(e) }
 for(int i=0;i<4;i++){ float f=float(i); vec3 c=pos(f); J(gente(p,c+vec3(0,.05*abs(sin(t*9.+f)),0),1.0,f<.5?1.:f<1.5?2.:f<2.5?3.:5.,1.,k0>.5?vec4(-1.*0.+.35*abs(sin(t*12.+f)),.8,-sign(c.x)*.8,.0):vec4(.7*abs(sin(t*11.+f*2.)),-.2,-sign(c.x)*.8,.1),k0>.5?.0:.25,sign(c.x)*.4)) }
 for(int i=0;i<6;i++){ float f=float(i); float x=t*1.5+f*.37; float n=floor(x),k=fract(x); float a=mod(n+f,4.),b=mod(a+1.+mod(n*3.+f,3.),4.); J(globito(p,mix(pos(a),pos(b),k)+vec3(0,2.05+.9*sin(k*3.14),.6),.40*smoothstep(0.,.15,k)*smoothstep(1.,.85,k),1.)) }
 FINI }"""
CIELO = ((1., .60, .25), (.35, .18, .62)); GRIS = ((.30, .28, .46), (.40, .38, .58)); FUEGO = ((.95, .30, .12), (.98, .62, .10)); AGUA = ((.03, .42, .55), (.06, .58, .62)); UVA = ((.22, .12, .52), (.42, .16, .62)); FRUTI = ((.80, .12, .36), (.95, .32, .42)); PASTO = ((.06, .44, .30), (.16, .60, .34))
TIEMPO = "HORA %d"
def hora(d, n, cu, y=5.35, y2=4.42, e2=.70, x=0): return [(TIEMPO % n, x, y, .4, .56 * pop(d + .05), 4), (cu, x, y2, .4, e2 * pop(d - .28), 22)]
def tapa_mancha(f): return 1 - 2 * f                      # parte de la superficie de la esfera -> coseno del borde
def cuadro(t):
    E = lambda i: T[i] - .06
    if t < E(1) or t >= E(17):
        v = t >= E(17); d = t - (T[17] if v else 0.); sx, sy = sac(t, d - (.45 if not v else 9), 8, .05)
        if v: return dibuja(SUSURRO, t, (.0, 2.35, 9.6 - 1.2 * ss(0, .7, d)), (0, 2.35, 0), 2.45, foco=8.2, ab=.7, pared=UVA, a3=(0, 2.6, t * .05, 0), D=d, k0=9., k1=9.9, k2=.05 * sin(t * 9), a1=(.55 * abs(sin(t * 13)), 0, .0, .1), tex=[("¿Y VOS?", 0, 4.95, .5, .60 * pop(d))])
        return dibuja(SUSURRO, t, (.25 * sin(d * 2) + sx, 2.35 + sy, 9.8 - .5 * d), (0, 2.35, 0), 2.45, foco=9.1, ab=.7, pared=UVA, a3=(0, 2.6, t * .05, 0), D=d, k0=.52, k1=1.18, k2=.14 * (1 if d < .55 else -1 if d < 1.2 else 0), a1=(.6 * abs(sin(t * 13)) if d < 1.2 else .1, 0, -.9 if d < .55 else .9 if d < 1.2 else 0, -.4), tex=[("PSST...", 0, 5.2, .5, .74 * pop(d + .12))])
    if t < E(2):
        d = t - T[1]; k = ss(0, .5, d); return dibuja(MUNDITO, t, (.3 - .2 * d, 2.6 + 1.6 * (1 - k), mez(5.6, 10.6, k)), (0, mez(3.9, 2.35, k), 0), 2.45, foco=9.2, ab=.6, pared=GRIS, piz=MUNDO, a0=(1.15 - .30 * d, -.35, .1, .9), a1=(0, 1.75, 0, 1.62), a2=(0, 1, 0, 2.), a3=(0, 2., d * .3, 0), k3=.6 * sin(t * 4), tex=[("¿CUÁNTO TARDA?", 0, 5.25, .5, .74 * pop(d - .35))])
    if t < E(3):
        d = t - T[2]; return dibuja(ARBOL, t, (.35 * sin(d * 1.3), 2.6, 10.6 - .15 * d), (0, 2.55, 0), 2.45, foco=10., ab=.4, pared=AGUA, a3=(0, 4., d * .15, 0), D=d, k0=1.75, k1=2.95, tex=[("+1 HORA", 0, 5.55, .3, .56 * pop(d - 1.7) * (d < 2.85)), ("+2 HORAS", 0, 5.55, .3, .56 * pop(d - 2.9)), ("LA REGLA", 0, 5.55, .3, .56 * pop(d) * (d < 1.65), 4)])
    if t < E(4):
        d = t - T[3]; return dibuja(SILLON, t, (.4 - .25 * d, 2.3, 10.4 - .35 * d), (0, 2.3, 0), 2.45, foco=9.9, ab=.7, pared=AMAR, D=d, tex=hora(d, 1, "3 PERSONAS", e2=.62))
    if t < E(5):
        d = t - T[4]; k = pop(d + .02, 9); return dibuja(BONDI, t, (.5 - .3 * d, 1.9, 10.4 - .3 * d), (.0, 2.25, 0), 2.45, foco=9.6, ab=.7, luz=TARDE, pared=CIELO, D=d, k0=.98, tex=hora(d, 5, "63 PERSONAS", 5.62, 4.86, .58))
    if t < E(6):
        d = t - T[5]; m = 1.32
        if d < m: return dibuja(PLAZA, t, (.3 * d, 2.6 + 1.2 * d, 7.4), (0, 1.5 + .1 * d, 0), 2.2, foco=7., ab=.8, luz=TARDE, pared=CIELO, D=d, k0=1.0 + 11 * ss(.05, 1.0, d), tex=hora(d, 10, "2.000", 3.9, 3.1, .60))
        e = d - m; sx, sy = sac(t, e - .5, 7, .09); return dibuja(EX, t, (sx, 2.1 + sy, 9.8 - .6 * e), (0, 2.25, 0), 2.45, foco=8.6, ab=.6, pared=FRUTI, a3=(0, 2.6, e * .35, 0), D=e, k0=.42, tex=[("TU EX", 0, 4.98, .5, .50 * pop(e - .05), 4)])
    if t < E(7):
        d = t - T[6]; k = ss(1.7, 3.6, d); return dibuja(CANCHA, t, (1.8 * sin(.35 * d - .5), 6.6 + .6 * k, 7.4 + 1.6 * k), (0, .95 + .1 * k, 0), 2.35, foco=9.3, ab=.6, luz=DIA, pared=PASTO, D=d, k0=2.5 + 5.5 * ss(1.9, 3.3, d), k1=float(d > 1.7), tex=[*hora(d, 16, "130.000", 4.32, 3.55, .56)] if d < 2.15 else [("NO ENTRAN", 0, 4.1, .4, .57 * pop(d - 2.15))])
    if t < E(8):
        d = t - T[7]; k = ss(0, 1.6, d); return dibuja(OBELISCO, t, (.9 - .9 * k, 1.5 + 2.6 * k, 6.6 + 1.6 * k), (0, 2.3 + .4 * k, -2.), 2.0, foco=9., ab=.6, luz=TARDE, pared=CIELO, D=d, tex=[("HORA 20", 0, mez(5.25, 6.55, k), -1., .60 * pop(d + .05), 4), ("2 MILLONES", 0, mez(4.35, 5.62, k), -1., .74 * pop(d - .3))])
    BA = (.1266 * 4.4, .1064 * 4.4, 0, 0)
    if t < E(9):
        d = t - T[8]; w = 2.42; u = 3.02; return dibuja(MAPA, t, (.5 * sin(d * 1.1), 2.3, 10.4 - .25 * d), (0, 2.3, 0), 2.45, foco=9.9, ab=.5, pared=UVA, piz=AR, a3=(0, 2.4, d * .12, 0), D=d, a0=BA, k0=.12 + .03 * sin(t * 6), k1=max(.02, pop(d + .05, 11)), k2=.16 * sin(d * 1.6), k3=0., tex=[("¿CUÁNTO FALTA?", 0, 5.35, .5, .72 * pop(d - .3) * (d < w - .03), 4), ("¿UN MES?", 0, 5.35, .5, .62 * pop(d - w) * (d < u - .03)), ("¿UNA SEMANA?", 0, 5.35, .5, .72 * pop(d - u), 19)])
    if t < E(10):
        d = t - T[9]; sx, sy = sac(t, d - .05, 5, .12); return dibuja(MAPA, t, (sx, 2.3 + sy, 10.1 - .4 * d), (0, 2.3, 0), 2.45, foco=9.7, ab=.5, pared=FUEGO, piz=AR, a3=(0, 2.4, d * .5, 0), D=d, a0=BA, k0=.15 + 5.2 * ss(0, .62, d), k1=1. + .08 * exp(d, 5) * cos(d * 20), k2=0., k3=1., tex=[("¡5 HORAS!", 0, 5.3, .7, .73 * pop(d + .04))])
    if t < E(11):
        d = t - T[10]; k = ss(.0, .9, d); return dibuja(PLANETA, t, (.4 - .3 * d, 2.4, 10.8 - .4 * d), (0, 2.3, 0), 2.45, foco=9.2, ab=.5, luz=DIA, pared=UVA, piz=MUNDO, a0=(.35 - .08 * d, .55 + .25 * sin(t * 9), -.5, -.4), a1=(0, 1.9, 0, 1.78), a2=(-.70, -.45, .50, tapa_mancha(.02 + .238 * k)), a3=(0, 2., d * .2, 0), D=d, k0=0., k1=1., k3=-.7, tex=hora(d, 30, "2.000 MILLONES", 5.45, 4.55, .66))
    if t < E(12):
        d = t - T[11]; return dibuja(MITAD, t, (.4 - .4 * d, 3.6, 7.6 - .3 * d), (0, 1.45, 0), 2.2, foco=7.6, ab=.7, pared=CIELO, luz=TARDE, D=d, k0=.4 + .1 * sin(t * 5) - 3. * (1 - ss(0, .45, d)), tex=hora(d, 31, "MEDIO PLANETA", 3.75, 2.98, .58))
    if t < E(13):
        d = t - T[12]; b = .98; sx, sy = sac(t, d - b, 6, .10); return dibuja(UNO, t, (sx, 2.5 + sy, 10.6 - .9 * ss(0, .9, d)), (0, 2.35, 0), 2.45, foco=9.4, ab=.6, pared=GRIS if d < b else FUEGO, a3=(0, 2.6, t * .1, 0), D=d, k0=b, tex=[("¿Y LA OTRA MITAD?", 0, 5.4, .4, .74 * pop(d) * (d < b), 4), ("¡1 HORA MÁS!", 0, 5.4, .4, .78 * pop(d - b))])
    if t < E(14):
        d = t - T[13]; sx, sy = sac(t, d - .55, 5, .08); f = mez(.52, 1.02, ss(.05, .75, d)); return dibuja(PLANETA, t, (sx, 2.3 + sy, 11.4 - .4 * d), (0, 2.3, 0), 2.45, foco=9.8, ab=.45, pared=FUEGO, piz=MUNDO, a0=(.35 + .35 * d, 1., -1., 0), a1=(0, 1.95 + .10 * abs(sin(t * 7)), 0, 1.36), a2=(-.70, -.45, .50, tapa_mancha(f)), a3=(0, 2., d * .4, 0), D=d, k0=max(0., pop(d - .55)), k1=0., k3=0., tex=[("32 HORAS", 0, 5.45, .5, .76 * pop(d))])
    if t < E(15):
        d = t - T[14]; c = [0, 1.30, 2.05]; i = max(j for j in range(3) if d >= c[j] - 1e-6 or j == 0); e = d - c[i]; return dibuja(TRES, t, (.0, 2.4, 10.4 - .4 * e), (0, 2.4, 0), 2.45, foco=9.4, ab=.6, pared=[UVA, FUEGO, FRUTI][i], a3=(0, 2.4, t * .15, 0), D=e + .04, k0=float(i), k2=.22, tex=[(["CHISMES", "MEMES", "VIRUS"][i], 0, 5.35, .5, .74 * pop(e + .03), 4)])
    if t < E(16):
        d = t - T[15]; b = 1.15; k = ss(b, b + .5, d); sx, sy = sac(t, d - b - .1, 5, .10); return dibuja(BARRAS, t, (mez(-.7, 0, k) + sx, mez(1.5, 2.6, k) + sy, mez(6.4, 10.4, k)), (mez(-.7, 0, k), mez(1.3, 2.4, k), 0), 2.45, foco=mez(6, 9.9, k), ab=.5, pared=AGUA, a3=(0, 1., d * .1, 0), D=d + .1, k0=b + .1, tex=[("TODO TRANQUI", -.7, 2.75, .3, .41 * pop(d) * (d < b), 4), ("¡PUM!", -.75, 4.6, .4, .66 * pop(d - b - .1))])
    if t < FIN:
        d = t - T[16]; b = 1.35; return dibuja(RONDA, t, (.4 * sin(d), 2.7, 10.4), (0, 2.35, 0), 2.45, foco=9.8, ab=.5, pared=PASTO if d < b else FRUTI, a3=(0, 2.5, t * .08, 0), D=d, k0=float(d > b), tex=[("SE FRENA", 0, 5.35, .4, .70 * pop(d - .1) * (d < b), 4), ("¡YA LO SABÍA!", 0, 5.35, .4, .74 * pop(d - b))])
def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt; n = R.nota
    def psst(t, g=.35, pan=0.): x = tt(.28); pon(p, R.S.fil(R.S.ruido(.28), 3800, "high") * np.minimum(1, x / .02) * np.exp(-x * 11), t, g, pan)
    def pinta_(t, m=72, g=.3, pan=0.): pon(p, plop(n(m), .16), t, g * 1.4, pan); pon(p, campana(n(m + 12), .7), t + .02, g * .7, pan)
    def murmullo(a, b, m, g=.12): [pon(p, vocecita(r.uniform(240, 620), r.uniform(.10, .22), r, r.uniform(.8, 1.4)), r.uniform(a, max(a + .01, b - .2)), g, r.uniform(-.8, .8)) for _ in range(m)]
    def marca_(t, k): [pon(p, tic(i % 2), t + .05 * i, .3) for i in range(4)]; pon(p, campana(n(67 + k), .8), t + .28, .32); pon(p, bum(.35, 130, 50), t + .28, .6)
    psst(.03, .5); pinta_(.52, 72, .35, -.5); psst(.80, .4); pinta_(1.18, 76, .35, .5); murmullo(1.2, 1.9, 3)
    a = T[1]; pon(p, soplo(.6, 300, 1800, .5), a - .08, .6); pon(p, boing(200, .4), a + .35, .3); [pon(p, tic(i % 2), a + .5 + .2 * i, .25) for i in range(8)]
    a = T[2]; pon(p, bum(.3, 140, 60), a, .5); [pon(p, plop(400 + 90 * i), a + .5 + .06 * i, .3) for i in range(2)]; psst(a + 1.25, .35); [pinta_(a + 1.75 + .05 * i, 72 + 4 * i, .32, i - .5) for i in range(2)]; psst(a + 2.45, .35); [pinta_(a + 2.95 + .05 * i, 76 + 3 * i, .26, (i - 1.5) / 2) for i in range(4)]
    for i, k in ((3, 0), (4, 2), (5, 4), (6, 5), (7, 7), (10, 9), (11, 11)): marca_(T[i], k)
    pon(p, soplo(.5, 300, 900, .5), T[3] + 1.4, .3)
    a = T[4]; mo = tt(F[4] - a); pon(p, R.S.fil(2 * ((np.cumsum(62 * (1 + .12 * np.sin(2 * np.pi * 1.1 * mo))) / R.SR) % 1) - 1, 420) * np.minimum(1, mo / .1), a, .30); [pon(p, sum(np.sin(2 * np.pi * f * tt(.2)) for f in (392, 494)) * np.minimum(1, (.2 - tt(.2)) / .03), a + z, .12) for z in (.5, .75)]; murmullo(a + .3, F[4], 14, .12)
    a = T[5]; murmullo(a, a + 1.3, 18, .10); pon(p, desliza(300, 900, .8), a + .1, .12); a += 1.32; [pon(p, desliza(160, 150, .16), a + .02 + .2 * i, .35) for i in range(2)]; pinta_(a + .42, 69, .35); pon(p, R.crac(), a + .66, .5); pon(p, vocecita(700, .5, r, 1.5), a + .5, .28)
    a = T[6]; oh = tt(F[6] - a); ola = R.S.fil(R.S.ruido(F[6] - a), [350, 1700], "band"); pon(p, ola * np.minimum(1, oh / .3) * (.5 + .5 * oh / oh[-1]), a, .30); murmullo(a, F[6], 20, .08); [pon(p, desliza(400 + 60 * i, 1000, .2), a + 1.9 + .17 * i, .10, r.uniform(-.7, .7)) for i in range(9)]
    murmullo(T[7], F[7], 16, .10); pon(p, soplo(1.4, 200, 1600, .6), T[7], .4)
    a = T[8]; pon(p, boing(150, .5), a, .35); [pon(p, bum(.22, 90, 48), a + .5 * i, .6) for i in range(8)]; [pon(p, tic(i % 2), a + .25 * i, .22) for i in range(15)]; [pon(p, plop(f, .18), a + z, .5) for f, z in ((330, 2.42), (260, 3.02))]
    a = T[9]; R.golpe(p, a, .9); R.tada(p, a + .05, (72, 76, 79, 84), .20); pon(p, soplo(.7, 300, 4000, .8), a, .6); murmullo(a, F[9], 8, .12)
    pon(p, desliza(140, 420, 1.2), T[10], .2); murmullo(T[10], F[10], 16, .09); murmullo(T[11], F[11], 14, .10); pon(p, desliza(110, 70, 1.4), T[11], .3)
    a = T[12]; [pon(p, bum(.2, 95, 50), a + .22 * i, .7) for i in range(4)]; pon(p, vocecita(300, .5, r, .8), a + .2, .2); psst(a + .55, .5); R.golpe(p, a + .98, .7); [pinta_(a + .98 + .04 * i, 72 + 3 * i, .2) for i in range(4)]
    a = T[13]; pon(p, soplo(.8, 200, 4000, .8), a, .6); R.golpe(p, a + .6, .8); R.tada(p, a + .6, (72, 76, 79, 84, 88), .2); murmullo(a + .6, F[13], 18, .12); [pon(p, campana(r.uniform(1800, 4200), .4), a + .7 + .07 * i, .08, r.uniform(-.8, .8)) for i in range(16)]
    a = T[14]; [(pon(p, boing(f, .35), a + c, .35), [pon(p, plop(500 + 60 * i, .1), a + c + .24 + .05 * i, .22, (-1) ** i * .5) for i in range(8)]) for f, c in ((220, 0), (280, 1.30), (150, 2.05))]
    a = T[15]; [pon(p, plop(280 + 30 * i, .1), a + .12 * i, .22) for i in range(7)]; pon(p, desliza(180, 1500, .35), a + 1.15, .35); R.golpe(p, a + 1.25, .9)
    a = T[16]; murmullo(a, F[16], 16, .11); [psst(a + .3 + .5 * i, .16, (-1) ** i * .6) for i in range(5)]; pon(p, vocecita(200, .4, r, .8), a + 1.35, .35); pon(p, bum(.4, 120, 50), a + 1.35, .6)
    pon(p, soplo(.4, 300, 2000, .5), T[17] - .1, .4)
if __name__ == "__main__": correr("secreto", cuadro, FIN, VEL, VOZ, efectos, calla=[(T[8], F[9]), (T[12], T[12] + 1.), (T[15] + .9, T[15] + 1.3)])
