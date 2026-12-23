"""Piezas de plastilina del video 20: caca con cara, astronautas, cabina, inodoro espacial, bolsa, naves y planetas."""
BASE = """
uniform vec3 up,ua1,ua2; uniform mat3 ur; uniform float ue,ul,gv; uniform vec4 uf; uniform vec4 kp,kf; uniform mat3 kr; uniform vec4 b0,b1,b2,b3;
float estr(vec2 q,float k){ vec2 i=floor(q*k),f=fract(q*k)-.5; float h=h1(vec3(i,3.)); vec2 o=vec2(h1(vec3(i,7.)),h1(vec3(i,11.)))*.6-.3; return h>.72?smoothstep(.02+.16*(h-.72)*3.,.0,length(f-o)-.02):0.; }
vec3 tierra(vec3 n,float g){ n.xz=R(g)*n.xz; float v=vn(n*2.3+4.)*.65+vn(n*5.+2.)*.35; vec3 c=mix(vec3(.02,.22,.62),vec3(.03,.42,.72),vn(n*4.)); c=mix(c,vec3(.10,.50,.13),smoothstep(.50,.53,v)); c=mix(c,vec3(.72,.52,.22),smoothstep(.66,.70,v)); return c; }
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m==14&&gv>.5){ c=vec3(.84,.84,.82); return true; }
 if(m==50){ c=vec3(.86,.85,.82); br=.5; return true; }
 if(m==51){ c=mix(vec3(.40,.165,.045),vec3(.30,.11,.03),vn(l*3.)); br=.9; return true; }
 if(m==52){ vec2 i=floor(p.xy/1.5+.5); float h=h1(vec3(i,2.)); c=mix(cp1,cp2,h); c*=.85+.3*h1(vec3(i,5.)); return true; }
 if(m==53){ vec2 i=floor(p.xz/1.3+.5); c=mix(cp2,cp1,h1(vec3(i,8.)))*.72; return true; }
 if(m==54){ EM=.9; vec2 q=l.xy; vec3 e=vec3(.03,.03,.13)+vec3(.9,.9,.8)*estr(q+.3,3.2); vec2 w=q-vec2(.5,-.75); float r=length(w); if(r<1.15){ vec3 n=vec3(w/1.15,sqrt(max(0.,1.-r*r/1.32))); e=tierra(n,t*.06)*1.25*(.35+.75*max(0.,dot(n,normalize(vec3(-.4,.7,.6)))))+vec3(.1,.3,.6)*pow(1.-n.z,3.); float nu=vn(n*vec3(3.,7.,3.)+vec3(t*.1,0,0)); e=mix(e,vec3(.95),smoothstep(.62,.68,nu)*.8);} else e+=vec3(.1,.35,.8)*exp(-(r-1.15)*7.); c=e; return true; }
 if(m==55){ float h=h1(floor(l*2.+.5)); float on=step(.45,fract(h*7.+t*(.5+h))); c=h<.33?vec3(.95,.10,.12):h<.66?vec3(.98,.62,.05):vec3(.10,.85,.55); EM=.75*on; return true; }
 if(m==56){ EM=.9; float v=vn(vec3(p.xy*.22,1.))*.7+vn(vec3(p.xy*.6,3.))*.3; c=mix(vec3(.035,.03,.12),vec3(.21,.07,.33),smoothstep(.35,.8,v)); c=mix(c,vec3(.03,.18,.36),smoothstep(.55,.85,vn(vec3(p.xy*.3,9.)))); return true; }
 if(m==57){ EM=.95; c=vec3(1.,.88,.55); return true; }
 if(m==58){ c=tierra(normalize(l),b3.w); br=.6; return true; }
 if(m==59){ c=mix(vec3(.62,.60,.62),vec3(.44,.42,.48),vn(l*1.4)); return true; }
 if(m==60){ float r=length((l-vec3(b1.xy,0))/vec3(1.,.9,1.)); c=mix(vec3(.33,.13,.04),vec3(.42,.76,.86),smoothstep(b1.z-.12,b1.z+.12,r)); br=1.6; hu=.4; return true; }
 if(m==61){ EM=.55; c=mix(vec3(1.,.66,.04),vec3(.92,.10,.02),clamp(l.x,0.,1.)); return true; }
 if(m==62){ vec2 k=l.xy/vec2(4.0,2.5)+.5; c=pow(texture(PZ,k).rgb,vec3(1.7)); EM=.85; hu=.2; return true; }
 if(m==63){ vec2 g=abs(fract(l.xy*2.2)-.5); c=max(g.x,g.y)>.44?vec3(.75,.78,.85):vec3(.03,.13,.50); br=1.4; return true; }
 if(m==64){ EM=.9; c=mix(vec3(.28,.12,.42),vec3(.02,.03,.16),smoothstep(0.,6.5,p.y)); return true; }
 if(m==65){ c=vec3(.012,.01,.03); return true; }
 if(m==66){ c=vec3(.08,.045,.04); return true; }
 if(m==67){ c=mix(vec3(.03,.24,.16),vec3(.05,.34,.17),vn(p*2.)); return true; }
 if(m==68){ float w=abs(fract(l.x*4.)-.5); c=w>.42&&l.y>0.?vec3(.1):vec3(.98,.66,.08); return true; }
 return false; }
float caca(vec3 p,vec3 c,float e,mat3 r,vec4 f){ if(e<.02) return 1e3; p-=c; float B=length(p)-1.75*e; if(B>.6) return B; p=transpose(r)*p/e; float d=9.; vec3 q=vec3(abs(p.x),p.yz); float s=sign(p.x); float on=.03*sin(t*6.); p.x+=on*p.y;
 float a=eli(p-vec3(0,-.62,0),vec3(1.12,.40,1.0)); a=smin(a,eli(p-vec3(.04,-.10,0),vec3(.88,.38,.82)),.09); a=smin(a,eli(p-vec3(-.03,.38,0),vec3(.62,.33,.60)),.09); a=smin(a,smin(cap2(p,vec3(0,.70,0),vec3(.10,1.05,.02),.30,.14),cap2(p,vec3(.10,1.05,.02),vec3(-.10,1.28,.05),.13,.05),.1),.08); u(d,a*.9,51,p);
 vec3 k=q-vec3(.31,.10,.74); u(d,eli(k,vec3(.27,.31,.17)),4,p); vec3 g=k-vec3(f.x*.12*s,f.y*.13,.14); u(d,eli(g,vec3(.115,.13,.06)),5,p); u(d,esf(g-vec3(-.04*s,.05,.05),.035),4,p);
 if(f.w<.95) { float cas=eli(k,vec3(.31,.35,.26)); u(d,smax(cas,-(k.y-mix(-.30,.34,f.w)),.03),51,p+3.); }
 u(d,eli(q-vec3(.68,-.38,.74),vec3(.15,.10,.10)),29,p);
 if(f.z>=0.){ vec3 b=p-vec3(0,-.42,.90); if(f.z<.25){ b.y-=1.1*b.x*b.x; u(d,cap(b,vec3(-.24,0,0),vec3(.24,0,0),.05)*.8,5,p);} else { u(d,eli(b,vec3(.18+.12*f.z,.06+.20*f.z,.13)),5,p); u(d,eli(b-vec3(0,-.12*f.z,.07),vec3(.15,.08,.08)),29,p);} }
 else { vec3 b=p-vec3(0,-.42,.92); b.y+=1.1*b.x*b.x-.05; u(d,cap(b,vec3(-.22,0,0),vec3(.22,0,0),.05)*.8,5,p); }
 return d*e; }
// astronauta: c = centro de la cabeza, h1/h2 = manos (x>0 y x<0) en unidades de cabeza, id 0 colorado, 1 con gorro de piloto, 2 morocho de bigote; lg 0 colgando, 1 sentado
float astro(vec3 p,vec3 c,float e,mat3 r,vec4 pa,vec3 m1,vec3 m2,int id,float lg){ if(e<.02) return 1e3; p-=c; float B=length(p-r*vec3(0,-1.6,0)*e)-4.*e; if(B>.6) return B; p=transpose(r)*p/e; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz);
 if(p.y>-1.6){ float ca=smin(eli(p,vec3(.95,1.05,.90)),eli(p-vec3(0,-.45,.12),vec3(.74,.62,.72)),.25); ca=smin(ca,esf(q-vec3(.97,-.08,0),.21),.10); u(d,ca,12,l); u(d,eli(p-vec3(0,-.14,.95),vec3(.17,.19,.17)),13,l);
 vec3 f=q-vec3(.36,.17,.76); u(d,eli(f,vec3(.29,.32,.17)),4,l); vec3 pu=vec3(pa.z*.13*s,pa.w*.14,.15); u(d,eli(f-pu,vec3(.105,.12,.05)),5,l); u(d,esf(f-pu-vec3(-.035*s,.045,.045),.028),4,l);
 vec3 ce=f-vec3(0,.43+.08*(1.-pa.y),.10); ce.xy=R(-.45*pa.y+.15)*ce.xy; u(d,cap2(ce,vec3(-.24,0,0),vec3(.24,0,0),.085,.06),id==0?23:id==1?9:66,l); u(d,eli(q-vec3(.60,-.33,.62),vec3(.17,.12,.10)),29,l);
 if(pa.x>=0.){ vec3 b=p-vec3(0,-.60,.78); u(d,eli(b,vec3(.20+.10*pa.x,.05+.22*pa.x,.12)),5,l); if(pa.x>.3){ u(d,eli(b-vec3(0,-.11*pa.x-.02,.05),vec3(.15,.08,.085)),29,l); u(d,caja(b-vec3(0,.17*pa.x,.075),vec3(.15,.045,.04),.03),4,l);} }
 else { vec3 b=p-vec3(0,-.62,.83); b.y-=-.9*b.x*b.x*(-pa.x)+.045*sin(b.x*22.); u(d,cap(b,vec3(-.26,0,0),vec3(.26,0,0),.045)*.7,5,l); }
 float ln=p.y-.42-.30*max(p.z,0.);
 if(id==0){ float g=smax(eli(p-vec3(0,.14,-.12),vec3(1.03,1.06,.96)),-ln,.08); for(int i=0;i<5;i++){ float x=float(i)-2.; g=smin(g,cap2(p,vec3(x*.36,.85-.10*x*x*.6,.15),vec3(x*.56,1.62-.13*x*x,.18+.10*mod(float(i),2.)),.30,.05),.12);} u(d,g*.85,23,l); }
 else if(id==1){ float g=smax(eli(p-vec3(0,.12,-.12),vec3(1.08,1.10,1.02)),-(ln+.05),.08); g=smin(g,cap2(q,vec3(.98,.3,-.1),vec3(.86,-.62,.05),.20,.16),.12); u(d,g,abs(p.x)>.42?66:4,l);  }
 else { float g=smax(eli(p-vec3(0,.16,-.12),vec3(1.05,1.12,.98)),-(ln+.04),.08); g=smin(g,cap2(p,vec3(-.6,.92,.35),vec3(.65,1.08,.35),.24,.30),.15); u(d,g*.9,66,l); u(d,cap2(q,vec3(.02,-.36,.98),vec3(.36,-.46,.82),.13,.06)*.9,66,l); } }
 float to=smin(caja(p-vec3(0,-2.15,-.05),vec3(.84,.92,.58),.44),esf(q-vec3(.72,-1.62,-.05),.36),.15); vec3 kn=mix(vec3(.46,-3.5,.12),vec3(.56,-2.95,.95),lg),fo=mix(vec3(.50,-4.15,-.20),vec3(.62,-3.75,1.05),lg)+vec3(0,.05,.18)*sin(t*3.+s*1.3); to=smin(to,smin(cap(q,vec3(.38,-2.85,-.05),kn,.32),cap(q,kn,fo,.29),.1),.12);
 u(d,to,50,l); u(d,tor(p-vec3(0,-1.14,-.02),.60,.15),2,l); u(d,eli(q-fo-vec3(0,-.18,.14),vec3(.33,.22,.46)),7,l); u(d,smax(to-.05,abs(p.y+2.85)-.09,.04),7,l);
 u(d,caja(p-vec3(0,-2.12,.56),vec3(.36,.27,.12),.08),2,l); u(d,esf(vec3(abs(p.x)-.14,p.yz)-vec3(0,-2.05,.70),.075),30,l); u(d,caja(p-vec3(0,-2.26,.68),vec3(.22,.045,.04),.03),3,l);
 for(int i=0;i<2;i++){ float g=i==0?1.:-1.; vec3 a=vec3(.86*g,-1.62,0),h=i==0?m1:m2; vec3 co=mix(a,h,.5)+vec3(.30*g,-.22,-.05); vec3 dr=normalize(h-co); u(d,smin(cap(p,a,co,.28),cap(p,co,h-dr*.2,.25),.1),50,l); u(d,cap(p,h-dr*.30,h-dr*.22,.29),7,l); float ma=esf(p-h,.27); ma=smin(ma,cap(p,h,h+dr*.22+vec3(-.20*g,.14,.1),.10),.06); u(d,ma,12,l); }
 return d*e; }
#define US J(astro(p,up,ue,ur,uf,ua1,ua2,0,ul))
#define KA J(caca(p,kp.xyz,kp.w,kr,kf))
float boton(vec3 p){ return 0.; }
float cabina(vec3 p,vec3 v){ float d=9e3; vec2 w=mod(p.xy+.75,1.5)-.75; u(d,caja(vec3(w,p.z+3.6),vec3(.72,.72,.25),.16)*.9,52,p); u(d,p.z+3.75,65,p);
 vec2 f=mod(p.xz+.65,1.3)-.65; u(d,caja(vec3(f.x,p.y+.55,f.y),vec3(.62,.25,.62),.10)*.9,53,p);
 vec2 id=floor((p.xy+.75)/1.5); if(h1(vec3(id,4.))>.62&&p.z<-2.){ vec2 g=mod(w+.21,.42)-.21; u(d,max(esf(vec3(g,p.z+3.34),.11),max(abs(w.x),abs(w.y))-.6),55,p); }
 vec3 z=p-v; float r=length(z.xy); if(r<2.6){ if(d<9e2){ d=max(d,-cilz(z,1.5,1.,.02)); } u(d,torz(z-vec3(0,0,.1),1.62,.27),30,z); u(d,z.z+.35,54,z); float an=mod(atan(z.y,z.x)+.3927,.7854)-.3927; u(d,esf(vec3(r*cos(an)-1.62,r*sin(an),z.z-.36),.09),10,z); }
 u(d,cap(p,vec3(2.55,-1.,-2.9),vec3(2.55,9.,-2.9),.20),2,p); u(d,cap(p,vec3(2.98,-1.,-2.7),vec3(2.98,9.,-2.7),.15),3,p); vec3 y=p; y.y=mod(y.y+1.2,2.4)-1.2; u(d,cil(y-vec3(2.55,0,-2.9),.27,.12,.05),10,p);
 u(d,cap(p,vec3(-2.9,.7,-2.8),vec3(-2.9,2.3,-2.8),.10),22,p);
 return d; }
float espacio(vec3 p){ float d=9e3; u(d,p.z+11.,56,p); vec2 i=floor(p.xy/1.7+.5); vec2 q=p.xy-i*1.7; float h=h1(vec3(i,1.)); q+=vec2(h1(vec3(i,2.)),h1(vec3(i,3.)))*1.-.5; float e=h>.45?.05+.12*(h-.45)*(1.+.3*sin(t*5.+h*40.)):.0; if(e>0.) u(d,(length(vec3(q,p.z+10.2))-e)*.8,57,p); return d; }
float bola(vec3 p,vec3 c,float r){ vec3 q=p-c; float b=length(q)-r; if(b>.6) return b; float d=9.; float v=vn(normalize(q)*2.3+4.); u(d,b,58,q); return d; }
float luna(vec3 p,vec3 c,float r){ vec3 q=p-c; float b=length(q)-r; if(b>.6) return b; float d=b; for(int i=0;i<9;i++){ float f=float(i)+1.; vec3 n=normalize(vec3(sin(f*2.4)*.9,cos(f*1.7)*.8,.75)); float k=r*(.10+.12*fract(f*.37)); float x=length(q-n*r); d=smax(d,-(x-k*.8),.12); d=smin(d,length(vec2(x-k,b))-.07*k-.03,.12);} M=59; L=q; return d*.8; }
float vater(vec3 q,float ag){ float B=length(q-vec3(0,.9,0))-2.; if(B>.5) return B; float d=9.; float an=atan(q.x,q.z); u(d,cil(q-vec3(0,.65,0),.80+.10*q.y,.65,.12)*.9,50,q); u(d,cil(q-vec3(0,.42,0),.92,.10,.05),2,q); u(d,max(cil(q-vec3(0,1.42,0),1.18,.20,.12),-cil(q-vec3(0,1.6,0),ag,.6,.03)),2,q); u(d,tor(q*vec3(1,.8,1)-vec3(0,1.31,0),(ag+1.12)*.5,(1.08-ag)*.42)*.8,4,q); u(d,cil(q-vec3(0,1.22,0),ag+.02,.05,.01),65,q);
 vec3 s=vec3(abs(q.x),q.yz); u(d,cap(s,vec3(1.2,1.4,.1),vec3(1.2,2.0,.5),.10),30,q); u(d,esf(s-vec3(1.2,2.05,.54),.17),3,q); for(int i=0;i<3;i++) u(d,esf(q-vec3(-.3+.3*float(i),.95,.93),.09),i==0?3:i==1?30:33,q); return d; }
"""
