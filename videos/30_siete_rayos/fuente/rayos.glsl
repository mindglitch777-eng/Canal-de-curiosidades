// Piezas del video 30: Roy el guardaparques, la nube con cara, el rayo, el oso, el camión, la casa y el bosque.
// Roy: posición de la cabeza, (escala, giro, paso, -), (boca, enojo, mira x, mira y), manos en medidas propias; rs = (cejas, pelo chamuscado, hollín, llama); so = sombrero (corrimiento, giro; w>90: sin sombrero); ray = 1: se le ve el esqueleto
uniform vec3 gp,gz,gr; uniform vec4 ge,ga,rs,so; uniform float ray;
uniform vec4 nu,nc;                  // nube: (posición, escala), (boca, enojo, mira x, mira y)
uniform vec4 b0,b1;                  // rayo: (desde, cuánto se ve), (hasta, grosor)
uniform vec4 hm;                     // humo: (posición, cantidad)
uniform vec4 bi,ch;                  // bidón: (posición, giro; w>90 no está); chorro: (hasta, cantidad)
uniform vec4 o1,o2,pl; uniform vec3 o3,o4;   // oso: (posición, escala), cara, manos; palo: (posición, giro; w>90 no está)
uniform vec3 f1,f2,c1,c2;            // fondo de gajos, cielo arriba y abajo
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m==50){ vec2 q=p.xy-a3.xy; float s=abs(fract(atan(q.x,q.y)*12./6.28318+a3.z)-.5); c=mix(f1,f2,smoothstep(.24,.26,s)); return true; }
 if(m==60){ c=mix(mix(vec3(.86,.38,.24),vec3(.80,.29,.19),vn(l*1.6)),vec3(.13,.13,.17),rs.z*.85*smoothstep(.60,.66,vn(l*2.9+3.))); return true; }
 if(m==61){ c=mix(vec3(.24,.09,.035),vec3(.035,.03,.04),rs.y); return true; }
 if(m==62){ c=vec3(.60,.58,.56); return true; }
 if(m==66){ c=mix(vec3(1.,.78,.15),vec3(.98,.20,.03),smoothstep(-.35,.45,l.y)); EM=.75; return true; }
 if(m==70){ c=vec3(1.,.90,.62); EM=.85; return true; }
 if(m==71){ c=vec3(.10,.10,.13); return true; }
 if(m==73){ c=vec3(1.,.66,.06); br=2.2; hu=.2; return true; }
 if(m==80){ c=vec3(1.25,.98,.22); EM=.9; return true; }
 if(m==81){ c=vec3(.50,.27,.09); return true; }
 if(m==82){ c=mix(vec3(.80,.62,.30),vec3(.12,.10,.10),rs.z*.75*smoothstep(.45,.65,vn(l*2.6))); return true; }
 if(m==83){ c=vec3(.05,.26,.14); return true; }
 if(m==84){ c=mix(c2,c1,smoothstep(-1.,10.,l.y+.6*sin(l.x*.5))); EM=.55; return true; }
 if(m==85){ c=l.y>a2.w-1.5+.28*sin(l.x*5.)+.2*sin(l.z*7.+1.)?vec3(.92,.93,.97):mix(vec3(.22,.22,.42),vec3(.32,.28,.48),vn(l*1.4)); return true; }
 if(m==86){ c=mix(vec3(.05,.27,.05),vec3(.11,.38,.06),vn(l*vec3(1.4,1.,1.4))); return true; }
 if(m==87){ c=mix(vec3(.01,.27,.20),vec3(.03,.40,.25),vn(l*2.)); return true; }
 if(m==88){ c=mix(vec3(.20,.17,.42),vec3(.62,.62,.86),smoothstep(-.6,.75,l.y)); return true; }
 if(m==89){ c=mix(vec3(.30,.13,.05),vec3(.42,.19,.07),vn(l*2.4)); return true; }
 if(m==90){ c=vec3(.03,.05,.20); EM=.35; return true; }
 if(m==91){ c=vec3(1.,.98,.85); EM=.85; return true; }
 if(m==92){ c=vec3(.80,.52,.28); return true; }
 if(m==93){ c=mix(vec3(.02,.36,.62),vec3(.06,.62,.74),vn(l*vec3(1.4,1.,3.)+t*.5)); br=1.7; return true; }
 if(m==94){ c=l.y>.05?mix(vec3(.20,.50,.42),vec3(.05,.20,.2),step(.62,vn(l*9.))):vec3(.98,.52,.42); br=1.2; return true; }
 if(m==95){ c=mix(vec3(.62,.38,.18),vec3(.74,.48,.24),vn(l*1.6)); return true; }
 if(m==96){ c=l.y<-.12&&l.y>-.36?vec3(.95,.86,.70):vec3(.03,.48,.52); br=.9; return true; }
 if(m==97){ c=vec3(.96,.62,.30); return true; }
 if(m==98){ c=mix(vec3(.66,.07,.08),vec3(.82,.13,.10),step(.5,fract(l.y*2.2))); return true; }
 if(m==99){ c=vec3(.58,.58,.66); return true; }
 return false; }
float rayos(vec3 p,float z){ vec2 q=p.xy-a3.xy; float an=atan(q.x,q.y)*12./6.28318+a3.z; float s=abs(fract(an)-.5); float r=length(q); return (p.z-z-.22*smoothstep(.20,.30,s)*smoothstep(.2,1.5,r))*.7; }
vec3 codo_(vec3 a,vec3 b,float s){ vec3 m=(a+b)*.5; float h=length(b-a)*.5; return m+normalize(vec3(s*.75,-.75,-.15))*sqrt(max(0.,.98-h*h)); }
float llama(vec3 p,float e){ if(e<.03) return 1e3; p/=e; float B=length(p-vec3(0,.3,0))-1.4; if(B>.4) return B*e; float d=9.; p.x+=.10*sin(p.y*5.-t*14.)*smoothstep(0.,1.,p.y); float f=smin(esf(p,.42),cap2(p,vec3(0,.1,0),vec3(0,1.05+.12*sin(t*17.),0),.36,.03),.15); f=smin(f,cap2(p,vec3(-.25,-.05,0),vec3(-.44,.60+.12*sin(t*15.+2.),0),.24,.03),.1); f=smin(f,cap2(p,vec3(.25,-.05,0),vec3(.44,.52+.12*sin(t*13.+4.),0),.24,.03),.1); u(d,f*.8,66,p); u(d,cap2(p,vec3(0,-.10,.27),vec3(0,.38,.22),.15,.03),70,p); return d*e; }
float sombrero(vec3 h){ float d=9.; u(d,cil(h-vec3(0,.02*sin(atan(h.x,h.z)*2.),0),1.50,.075,.06)*.9,81,h); vec3 c=h-vec3(0,.42,0); float k=cil(c,.86-.18*c.y,.44,.2); k=smax(k,-eli(c-vec3(0,.62,.1),vec3(.22,.34,.8)),.12); u(d,k*.9,81,h); u(d,cil(h-vec3(0,.16,0),.93,.10,.04),71,h); u(d,esf(h-vec3(0,.17,.90),.11),73,h); return d; }
float roy(vec3 p){ if(ge.x<.02) return 1e3; p-=gp; float e=ge.x; float B=length(p-vec3(0,-1.2,0)*e)-4.2*e; if(B>.6) return B; p.xy=R(-ge.y)*p.xy; p/=e; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); bool X=ray>.5;
 float ca=smin(eli(p,vec3(.95,1.05,.90)),eli(p-vec3(0,-.45,.12),vec3(.74,.62,.72)),.25); ca=smin(ca,esf(q-vec3(.97,-.08,0),.21),.10); u(d,ca,60,l);
 if(!X){ u(d,eli(p-vec3(0,-.14,.95),vec3(.19,.20,.18)),13,l);
  vec3 f=q-vec3(.36,.17,.76); u(d,eli(f,vec3(.29,.32,.17)),4,l); vec3 pu=vec3(ga.z*.13*s,ga.w*.14,.15); u(d,eli(f-pu,vec3(.115,.13,.05)),5,l); u(d,esf(f-pu-vec3(-.035*s,.045,.045),.030),4,l);
  if(fract(t*.41+.35)<.05) u(d,eli(f,vec3(.31,.34,.215)),60,l);
  if(rs.x>.5){ vec3 ce=f-vec3(0,.43+.08*(1.-ga.y),.10); ce.xy=R(-.45*ga.y+.15)*ce.xy; u(d,cap2(ce,vec3(-.26,0,0),vec3(.26,0,0),.115,.08),61,l); }
  u(d,eli(q-vec3(.60,-.33,.62),vec3(.17,.12,.10)),29,l);
  if(ga.x>=0.){ vec3 b=p-vec3(0,-.60,.78); u(d,eli(b,vec3(.20+.10*ga.x,.05+.22*ga.x,.12)),5,l); if(ga.x>.3){ u(d,eli(b-vec3(0,-.11*ga.x-.02,.05),vec3(.15,.08,.085)),29,l); u(d,caja(b-vec3(0,.17*ga.x,.075),vec3(.15,.045,.04),.03),4,l);} }
  else { vec3 b=p-vec3(0,-.62,.83); b.y-=-.9*b.x*b.x*(-ga.x)+.045*sin(b.x*22.); u(d,cap(b,vec3(-.26,0,0),vec3(.26,0,0),.045)*.7,5,l); } }
 float fl=.30*max(p.z,0.); float g=smax(eli(p-vec3(0,.12,-.14),vec3(1.04,1.06,.98)),-(p.y-.48-fl),.08); g=smin(g,cap(q,vec3(.96,.45,.02),vec3(.94,.05,.08),.13),.1);
 if(rs.y>.5||X) for(int i=0;i<7;i++){ float x=float(i)-3.; float a=x*.36; g=smin(g,cap2(p,vec3(sin(a)*.8,.25+cos(a)*.62,.05),vec3(sin(a)*(1.75+.2*mod(float(i),2.)),.15+cos(a)*(1.75+.25*mod(float(i),2.)),.1),.24,.03),.10); } u(d,g*.85,61,l);
 if(so.w<90.){ vec3 h=p-vec3(0,.70,-.05)-so.xyz; h.xy=R(-so.w)*h.xy; h.yz=R(.12)*h.yz; int m_=M; vec3 l_=L; float j_=length(h)<2.2?sombrero(h):length(h)-1.7; if(j_<d) d=j_; else {M=m_;L=l_;} }
 u(d,cap(p,vec3(0,-.9,-.05),vec3(0,-1.3,-.05),.32),60,l);
 u(d,caja(p-vec3(0,-2.15,-.05),vec3(.82,.95,.54),.42),82,l);
 if(!X){ u(d,smax(caja(p-vec3(0,-2.15,-.05),vec3(.85,.98,.57),.42),abs(p.y+2.88)-.12,.03),81,l); u(d,caja(p-vec3(0,-2.88,.52),vec3(.17,.14,.06),.04),73,l); u(d,cap2(p,vec3(0,-1.42,.50),vec3(0,-2.35,.54),.07,.13),83,l); vec3 c=p-vec3(.44,-1.80,.50); u(d,eli(c,vec3(.17,.19,.07)),73,l); u(d,caja(p-vec3(-.44,-1.85,.48),vec3(.20,.17,.05),.04),81,l); }
 for(int i=0;i<2;i++){ float k_=float(i)*2.-1.; vec3 a=vec3(k_*.66,-1.58,-.02),h=i==0?gz:gr,k=codo_(a,h,k_),w=mix(k,h,.80); u(d,smin(cap2(p,a,k,.29,.25),cap2(p,k,w,.25,.21),.08),82,l); u(d,smin(esf(p-h,.235),cap(p-h,vec3(-k_*.12,.06,.05),vec3(-k_*.22,.20,.10),.075),.08),60,l);
  float an=ge.z==0.?0.:sin(ge.z+float(i)*3.14159); vec3 b=vec3(k_*(.38+.05*abs(an)),-3.95+max(0.,an)*.45,-.05+.35*an),a2_=vec3(k_*.36,-3.,-.05); u(d,cap(p,a2_,b,.27),83,l); u(d,eli(p-b-vec3(k_*.04,-.15,.19),vec3(.31,.21,.47)),9,l);
  if(X){ u(d,min(cap(p,a+vec3(0,0,.27),k+vec3(0,0,.26),.075),cap(p,k+vec3(0,0,.26),h+vec3(0,0,.24),.065)),91,l); u(d,min(esf(p-k-vec3(0,0,.24),.12),esf(p-h-vec3(0,0,.20),.13)),91,l); u(d,min(cap(p,a2_+vec3(0,0,.27),b+vec3(0,0,.27),.08),cap(p,b+vec3(0,-.15,.55),b+vec3(0,-.15,.70),.10)),91,l); } }
 if(X){ int mm=M; if(mm!=91){ M=90; L=l; } u(d,smin(eli(p-vec3(0,.10,.50),vec3(.70,.70,.55)),caja(p-vec3(0,-.52,.62),vec3(.38,.24,.32),.12),.12),91,l); u(d,eli(q-vec3(.29,.12,1.0),vec3(.20,.22,.14)),90,l); u(d,eli(p-vec3(0,-.20,1.05),vec3(.08,.11,.1)),90,l); vec3 z=p-vec3(0,-.52,.96); z.x=abs(z.x)-.12; u(d,min(caja(z,vec3(.02,.17,.05),.01),caja(p-vec3(0,-.52,.96),vec3(.30,.02,.05),.01)),90,l);
  u(d,cap(p,vec3(0,-1.2,.50),vec3(0,-2.8,.52),.075),91,l); for(int i=0;i<4;i++){ float y=-1.55-.30*float(i); vec3 r=q-vec3(0,y-.25*q.x*q.x,.52); u(d,cap(r,vec3(0),vec3(.55-.05*float(i),0,-.02),.065)*.8,91,l); } u(d,eli(p-vec3(0,-2.85,.45),vec3(.42,.16,.14)),91,l); }
 return d*e*.93; }
float nube(vec3 p){ float e=nu.w; if(e<.03) return 1e3; p-=nu.xyz; float B=length(p)-1.75*e; if(B>.4) return B; p/=e; p.y-=.03*sin(t*5.); vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz);
 float c=smin(esf(p,.82),esf(p-vec3(-.88,-.14,0),.58),.12); c=smin(c,esf(p-vec3(.90,-.10,0),.60),.12); c=smin(c,esf(p-vec3(-.42,.48,-.05),.55),.12); c=smin(c,esf(p-vec3(.45,.42,-.1),.60),.12); c=smax(c,-(p.y+.58),.2); u(d,c,88,l);
 vec3 f=q-vec3(.30,.12,.72); u(d,eli(f,vec3(.24,.28,.16)),4,l); vec3 pu=vec3(nc.z*.10*s,nc.w*.12,.13); u(d,eli(f-pu,vec3(.10,.115,.05)),5,l); u(d,esf(f-pu-vec3(-.03*s,.04,.045),.028),4,l);
 vec3 w=f-vec3(0,.36,.08); w.xy=R(-.6*nc.y+.1)*w.xy; u(d,cap2(w,vec3(-.22,0,0),vec3(.22,0,0),.085,.06),71,l);
 vec3 b=p-vec3(0,-.30,.76); if(nc.x<.3) { b.y-=1.0*b.x*b.x; u(d,cap(b,vec3(-.24,0,0),vec3(.24,0,0),.05)*.7,5,l); } else { b.y-=.5*b.x*b.x; u(d,eli(b,vec3(.30,.05+.14*nc.x,.12))*.8,5,l); u(d,caja(b-vec3(0,.09*nc.x+.02,.08),vec3(.21,.045,.04),.03),4,l); u(d,eli(b-vec3(0,-.09*nc.x,.05),vec3(.15,.06,.07)),29,l); }
 u(d,eli(q-vec3(.60,-.16,.52),vec3(.13,.09,.08)),29,l); return d*e*.9; }
vec3 zz(int i,int N,vec3 A,vec3 B,vec2 n){ float k=float(i)/float(N); float j=h1(vec3(float(i),floor(t*12.),2.)); return mix(A,B,k)+vec3(n,0)*(i==0||i==N?0.:(mod(float(i),2.)*2.-1.)*(.10+.07*j)*(N==3?1.9:1.))*(1.1-.5*k)*min(length(B-A),3.2); }
float rayo(vec3 p,vec4 A,vec4 B){ if(A.w<.02) return 1e3; vec2 v=normalize(B.xy-A.xy); vec2 n=vec2(-v.y,v.x); float bb=cap(p,A.xyz,B.xyz,.75); if(bb>.4) return bb; float d=9.; vec3 a=A.xyz; int N=length(B.xyz-A.xyz)<2.3?3:6; for(int i=1;i<=N;i++){ if(float(i-1)/float(N)>A.w) break; vec3 b=zz(i,N,A.xyz,B.xyz,n); float r=B.w*(1.15-.11*float(i))*clamp(length(B.xyz-A.xyz)/2.6,.45,1.); vec3 o_=vec3(v,0)*.10; d=min(d,cap2(p,a-o_,b+o_,r*1.05,r*.62)); a=b; } M=80; L=p; return d*.9; }
float humo(vec3 p){ if(hm.w<.02) return 1e3; float B=length(p-hm.xyz-vec3(0,.7,0))-1.5; if(B>.4) return B; float d=9.; for(int i=0;i<4;i++){ float f=float(i); float k=fract(t*.8+f*.25); u(d,esf(p-hm.xyz-vec3(.25*sin(f*2.6+t*2.+k*3.),1.6*k,.1*cos(f*4.)),(.10+.20*k)*(1.-k*k)*hm.w+.005),99,p); } return d; }
float bidon(vec3 p){ if(bi.w>90.) return 1e3; p-=bi.xyz; if(length(p)>1.1) return length(p)-.85; p.xy=R(-bi.w)*p.xy; float d=9.; float c=caja(p,vec3(.40,.44,.24),.10); u(d,c,35,p); u(d,caja(p-vec3(0,-.02,.0),vec3(.27,.24,.28),.06),4,p); vec3 g=p-vec3(0,-.05,.29); u(d,smin(esf(g,.10),cap2(g,vec3(0),vec3(0,.19,0),.08,.015),.05),35,p); u(d,length(max(abs(vec2(length((p-vec3(-.10,.46,0)).xy)-.17,p.z))-.02,0.))-.055,35,p); u(d,cil(p-vec3(.27,.50,0),.10,.10,.03),3,p); return d; }
float chorro(vec3 p){ if(ch.w<.02) return 1e3; vec3 A=bi.xyz+vec3(-sin(bi.w)*.55+cos(bi.w)*.27,cos(bi.w)*.55+sin(bi.w)*.27,0.); float B=length(p-ch.xyz)-1.9; float d=9.; if(min(B,cap(p,A,ch.xyz,.5))>.4) return min(B,cap(p,A,ch.xyz,.5)); for(int i=0;i<5;i++){ float k=(float(i)+fract(t*5.))/5.; d=smin(d,esf(p-mix(A,ch.xyz,k)-vec3(0,.25*sin(3.14*k),0),.17+.04*sin(float(i)*3.)),.2); } for(int i=0;i<8;i++){ float f=float(i); float k=fract(t*2.+f*.37); d=min(d,esf(p-ch.xyz-vec3(cos(f*2.4)*1.3*k,.7*k-1.5*k*k,.4+sin(f*2.4)*.8*k),.13*(1.-.6*k))); } M=93; L=p; return d*.9; }
float pino(vec3 p,float e){ p/=e; float B=max(length(p.xz)-1.15,abs(p.y-1.8)-1.9); if(B>.5) return B*e; float d=9.; u(d,cap(p,vec3(0),vec3(0,.8,0),.20),9,p); for(int i=0;i<3;i++){ float f=float(i); vec3 q=p-vec3(0,.70+.82*f,0); float r=1.05-.24*f,h=1.35-.1*f; float an=atan(q.x,q.z); float k=max((length(q.xz)*(1.+.05*sin(an*7.+f))-r*(1.-q.y/h))*.72,-q.y)-.06; u(d,k*.9,87,p); } return d*e; }
// bosque: pasto, sierras con nieve, pinos; sx = cuánto se corrió el paisaje
float bosque(vec3 p,float sx){ float d=9e3; u(d,p.z+12.,84,p); vec3 g=p+vec3(sx,0,0); u(d,(p.y+.05*vn(g*1.6)-.9*smoothstep(-4.,-9.,p.z)*(.6+.4*sin(g.x*.35)))*.85,86,g);
 vec3 k=p+vec3(sx*.25,0,0); float n=floor(k.x/4.6+.5); vec3 c=vec3(k.x-n*4.6,k.y,p.z+9.8); float h=4.2+1.6*h1(vec3(n,4.,1.)); float mo=(length(c.xz*vec2(1.,1.3))*1.25+c.y-h+.25*vn(k*1.7))*.55; if(mo<d){ d=mo; M=85; L=vec3(k.x,k.y+a2.w-h,k.z); }
 int m=M; vec3 l=L; n=floor(g.x/2.3+.5); float r=h1(vec3(n,7.,3.)); c=vec3(g.x-n*2.3-(r-.5)*.5,p.y-.05,p.z+5.4+1.3*r); J(pino(c,.85+.35*r)) n=floor((g.x+1.)/2.9+.5); c=vec3(g.x+1.-n*2.9,p.y-.04,p.z+3.1); { float x=min(esf(c,.24),esf(c-vec3(.27,-.05,.1),.17))*.9; if(x<d){d=x;m=99;l=c;} } M=m;L=l; return d; }
float camion(vec3 p,float ve){ float B=caja(p-vec3(0,1.9,0),vec3(2.5,2.,1.4),.1); if(B>.4) return B; p.y-=.05*sin(t*31.)*ve; vec3 l=p; float d=9.; vec3 c=p-vec3(-.05,2.45,0); float cab=caja(c,vec3(1.12,1.20,.95),.28); cab=max(cab,-caja(c-vec3(.0,.18,0),vec3(.86,.72,3.),.22)); cab=max(cab,-caja(c-vec3(0,.1,0),vec3(1.6,.60,.70),.1)); u(d,cab,96,p-vec3(0,1.55,0));
 u(d,caja(p-vec3(0,1.15,0),vec3(2.15,.48,1.0),.18),96,p-vec3(0,1.40,0)); u(d,caja(p-vec3(-1.65,1.72,0),vec3(.55,.18,1.0),.08),96,vec3(9)); u(d,caja(p-vec3(1.55,1.62,0),vec3(.62,.24,.92),.18),96,vec3(9)); u(d,esf(p-vec3(2.08,1.30,.62),.21),70,p); u(d,caja(p-vec3(2.15,.80,0),vec3(.13,.15,1.05),.08),10,p); u(d,caja(p-vec3(-2.12,.80,0),vec3(.13,.15,1.05),.08),10,p); u(d,cap(p,vec3(.30,1.38,1.01),vec3(.55,1.38,1.01),.05),10,p);
 vec3 e=p-vec3(-.55,1.18,1.02); u(d,cilz(e,.23,.04,.02),73,p); vec3 r=vec3(abs(p.x)-1.30,p.y-.62,p.z-.75); u(d,cilz(r,.60,.28,.12),71,p); vec3 z=r; z.xy=R(t*14.*ve)*z.xy; u(d,cilz(r-vec3(0,0,.22),.30,.10,.05),4,p); u(d,min(caja(z-vec3(0,0,.33),vec3(.25,.05,.03),.02),caja(z-vec3(0,0,.33),vec3(.05,.25,.03),.02)),10,p); return d*.95; }
float trucha(vec3 p,float e){ p/=e; if(length(p)>1.6) return (length(p)-1.3)*e; float d=9.; vec3 l=p; p.z+=.10*sin(p.x*4.+t*16.); u(d,smin(eli(p,vec3(.72,.32,.20)),smax(cap2(p,vec3(-.6,0,0),vec3(-1.05,0,0),.08,.34),abs(p.z)-.05,.05),.08)*.85,94,l); u(d,eli(p-vec3(-.02,.30,0),vec3(.24,.16,.05)),94,l); vec3 q=vec3(p.xy,abs(p.z)); u(d,esf(q-vec3(.43,.08,.14),.10),4,l); u(d,esf(q-vec3(.46,.08,.21),.055),5,l); return d*e*.9; }
// oso: cara (boca, enojo, mira x, mira y), manos en medidas propias
float oso(vec3 p,vec3 c,vec3 e,vec4 pa,vec3 mi,vec3 md){ p-=c; float B=length(p-vec3(0,-1.4,0)*e.x)-3.4*e.x; if(B>.6) return B; p.xy=R(-e.y)*p.xy; p/=e.x; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz);
 float k=smin(eli(p,vec3(1.08,.95,.90)),eli(q-vec3(.55,-.35,.15),vec3(.52,.50,.60)),.2); k=smin(k,esf(q-vec3(.80,.78,-.05),.34),.1); u(d,k,89,l); u(d,eli(q-vec3(.80,.78,.20),vec3(.19,.19,.12)),92,l);
 u(d,eli(p-vec3(0,-.28,.88),vec3(.50,.38,.42)),92,l); u(d,eli(p-vec3(0,-.06,1.24),vec3(.21,.15,.14)),5,l); vec3 b=p-vec3(0,-.46,1.17); if(pa.x>.2){ u(d,eli(b,vec3(.27,.06+.20*pa.x,.14)),5,l); u(d,eli(b-vec3(0,-.12*pa.x,.05),vec3(.17,.08,.1)),29,l); vec3 z=vec3(abs(b.x)-.15,b.y-.13*pa.x,b.z-.10); u(d,cap2(z,vec3(0,.04,0),vec3(0,-.10,0),.05,.015),4,l);} else { b.y-=.8*b.x*b.x; u(d,cap(b,vec3(-.2,0,0),vec3(.2,0,0),.045)*.8,5,l); }
 vec3 f=q-vec3(.38,.26,.72); u(d,eli(f,vec3(.23,.26,.17)),4,l); vec3 pu=vec3(pa.z*.10*s,pa.w*.11,.14); u(d,eli(f-pu,vec3(.10,.11,.05)),5,l); u(d,esf(f-pu-vec3(-.03*s,.04,.045),.028),4,l); vec3 w=f-vec3(0,.35,.08); w.xy=R(-.5*pa.y+.1)*w.xy; u(d,cap2(w,vec3(-.22,0,0),vec3(.22,0,0),.10,.07),71,l);
 u(d,smin(eli(p-vec3(0,-2.15,-.1),vec3(1.30,1.45,1.0)),cap(p,vec3(0,-.8,-.05),vec3(0,-1.3,-.05),.6),.3),89,l); u(d,eli(p-vec3(0,-2.25,.30),vec3(.92,1.08,.72)),92,l);
 for(int i=0;i<2;i++){ float g=float(i)*2.-1.; vec3 a=vec3(g*.95,-1.35,0),h=i==0?mi:md,m=(a+h)*.5+vec3(g*.35,-.25,0); u(d,smin(smin(cap2(p,a,m,.42,.36),cap2(p,m,h,.36,.32),.1),esf(p-h,.36),.05),89,l); for(int j=0;j<3;j++) u(d,cap2(p-h,vec3((float(j)-1.)*.17,.12,.28),vec3((float(j)-1.)*.19,.26,.40),.06,.02),4,l); u(d,cap(p,vec3(g*.60,-3.1,0),vec3(g*.62,-3.6,.05),.44),89,l); u(d,eli(p-vec3(g*.64,-3.72,.32),vec3(.42,.26,.56)),89,l); }
 return d*e.x*.92; }
// casa: ab = cuánto está abierta la puerta (1 abierta)
float casa(vec3 p,float ab){ float B=caja(p-vec3(0,2.4,0),vec3(2.5,2.6,1.6),.1); if(B>.5) return B; float d=9.; float w=caja(p-vec3(0,1.45,0),vec3(1.95,1.50,1.2),.12); w=max(w,-caja(p-vec3(-.62,1.05,1.),vec3(.62,1.12,1.5),.08)); u(d,w,97,p); u(d,caja(p-vec3(-.62,1.3,-.55),vec3(.8,1.3,.05),.02)-.09,70,p); vec3 r=p-vec3(0,2.85,0); u(d,max((abs(r.x)*.72+r.y*.70-1.72),max(-r.y,abs(r.z)-1.5))*.9-.06,98,p); u(d,caja(p-vec3(1.35,4.1,-.2),vec3(.26,.6,.26),.06),32,p);
 vec3 v=p-vec3(1.05,1.65,1.22); u(d,caja(v,vec3(.52,.55,.08),.05),4,p); u(d,caja(v-vec3(0,0,.05),vec3(.42,.45,.07),.03),70,p); u(d,min(caja(v,vec3(.05,.5,.15),.02),caja(v,vec3(.5,.05,.15),.02)),4,p); u(d,caja(v-vec3(0,-.68,.12),vec3(.62,.13,.18),.05),9,p); vec3 z=p-vec3(-1.22,1.05,1.22); z.xz=R(1.75*ab)*z.xz; u(d,caja(z-vec3(.60,0,0),vec3(.58,1.08,.07),.05),2,p); u(d,esf(z-vec3(1.05,-.05,.12),.09),73,p); return d*.9; }
float flor(vec3 p,int c){ if(length(p-vec3(0,.4,0))>.9) return length(p-vec3(0,.4,0))-.6; float d=9.; p.x-=.06*sin(t*3.+p.z*9.)*p.y; u(d,cap(p,vec3(0),vec3(0,.6,0),.045),33,p); vec3 q=p-vec3(0,.68,.05); float a=atan(q.x,q.y); float n=floor(a/1.2566+.5)*1.2566; vec3 k=q; k.xy-=vec2(sin(n),cos(n))*.16; u(d,eli(k,vec3(.12,.12,.06)),c,p); u(d,esf(q-vec3(0,0,.05),.09),22,p); return d; }
float iconito(vec3 p,float e){ if(e<.03) return 1e3; p/=e; if(length(p)>1.) return (length(p)-.7)*e; float d=min(cap2(p,vec3(.16,.50,0),vec3(-.12,.02,0),.13,.10),min(cap(p,vec3(-.12,.02,0),vec3(.14,.02,0),.10),cap2(p,vec3(.14,.02,0),vec3(-.12,-.52,0),.11,.03))); M=80; L=p; return d*e; }
float palo(vec3 p){ if(pl.w>90.) return 1e3; p-=pl.xyz; if(length(p)>2.4) return length(p)-2.1; p.xy=R(-pl.w)*p.xy; float d=9.; float w=.05*sin(p.y*5.); p.x+=w; u(d,cap2(p,vec3(0,-.2,0),vec3(0,1.75,0),.10,.17),9,p); u(d,cap2(p,vec3(0,1.0,0),vec3(.32,1.35,0),.07,.05),9,p); u(d,eli(p-vec3(.40,1.42,0),vec3(.14,.08,.04)),33,p); return d*.9; }
#define INI float d=9e3; int m; vec3 l;
#define YA m=M;l=L;
#define FINN J(roy(p)) J(nube(p)) J(rayo(p,b0,b1)) J(humo(p)) J(bidon(p)) J(chorro(p)) J(llama(p-gp-vec3(-sin(ge.y)*.95,.95*cos(ge.y),.42)*ge.x,rs.w*1.55*ge.x)) M=m;L=l; return d;
