"""Personitas, multitudes, planeta con cara y mapas: piezas del video 21 (secreto a dos personas), para importar."""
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
