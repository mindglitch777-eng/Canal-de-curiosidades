// Piezas del video 37: el tipo del hipo, el chancho, el monstruo del hipo y los decorados.
// Tipo: posición de la cabeza, (escala, giro, paso, estirón), (boca, enojo, mira x, mira y), manos en medidas propias; vi = (canas, barba, verde, ojos saltones); go = 1: gorro de dormir
uniform vec3 gp,gz,gr; uniform vec4 ge,ga,vi; uniform float go;
uniform vec4 cp,ce,cg;               // chancho: (posición, escala), (boca, enojo, mira x, mira y), (giro, perfil, aplaste, pataleo)
uniform vec4 mp,mc,ms; uniform vec3 mz,mr;   // monstruo del hipo: (posición, escala), (boca, enojo, mira x, mira y), (aplaste, giro, lentes, valija), manos
uniform vec4 fg;                     // fantasma: (posición, escala)
uniform vec3 f1,f2,c1,c2;            // fondo de gajos, cielo arriba y abajo
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m==50){ vec2 q=p.xy-a3.xy; float s=abs(fract(atan(q.x,q.y)*12./6.28318+a3.z)-.5); c=mix(f1,f2,smoothstep(.24,.26,s)); return true; }
 if(m==51){ c=mix(vec3(.98,.42,.46),vec3(.90,.28,.36),vn(l*1.4)); c=mix(c,vec3(.30,.10,.08),smoothstep(.70,.74,vn(l*1.25+5.))); return true; }
 if(m==52){ c=vec3(.86,.18,.30); return true; }
 if(m==53){ c=mix(vec3(.30,.05,.62),vec3(.62,.10,.72),smoothstep(-1.,1.1,l.y+.3*sin(l.x*5.))); br=.9; return true; }
 if(m==54){ vec2 q=l.xy; float v=abs(q.y-.02-abs(q.x)*.62+.02); c=mix(vec3(.80,.05,.08),vec3(.95,.90,.78),smoothstep(.02,.04,v)); if(length(q)<.075) c=vec3(.85,.04,.07); return true; }
 if(m==55){ c=mix(vec3(.05,.15,.46),vec3(.09,.24,.60),vn(l*3.)); return true; }
 if(m==56){ c=mix(vec3(.80,.05,.07),vec3(.95,.86,.74),.55*step(.55,fract(l.x*2.4+.25))+.0); c*=mix(1.,.72,step(.55,fract(l.y*2.4))); return true; }
 if(m==57){ c=mix(vec3(.45,.72,.08),vec3(.75,.92,.20),vn(l*2.+t)); EM=.25; return true; }                          // gas
 if(m==58){ c=vec3(.62,.62,.70); return true; }                                                                      // lápida
 if(m==59){ c=vec3(.93,.95,1.); EM=.45; return true; }                                                               // fantasma
 if(m==60){ c=mix(mix(vec3(.86,.38,.24),vec3(.80,.29,.19),vn(l*1.6)),vec3(.30,.60,.10),vi.z); return true; }
 if(m==61){ c=mix(vec3(.24,.09,.035),vec3(.88,.87,.86),vi.x); c=mix(c,vec3(dot(c,vec3(.33))),min(1.,vi.x*2.5)); return true; }
 if(m==62){ c=vec3(.60,.58,.56); return true; }
 if(m==63){ c=vec3(.10,.72,.66); return true; }                                                                      // panza del monstruo
 if(m==65){ c=vec3(.42,.78,.90); br=2.2; hu=.2; return true; }
 if(m==67){ c=mix(vec3(.88,.20,.22),vec3(.62,.05,.12),vn(l*1.3)); br=1.2; return true; }
 if(m==68){ c=mix(vec3(.98,.52,.40),vec3(.85,.20,.22),step(.5,fract(l.x*1.6))); br=1.1; return true; }               // cama elástica
 if(m==69){ c=mix(vec3(.72,.30,.05),vec3(.93,.55,.14),vn(l*3.)); br=1.4; return true; }                              // pollo asado
 if(m==70){ c=vec3(1.,.90,.62); EM=.85; return true; }
 if(m==71){ c=vec3(.10,.10,.13); return true; }
 if(m==73){ c=vec3(1.,.66,.06); br=2.2; hu=.2; return true; }
 if(m==80){ c=vec3(1.25,.80,.16); EM=.9; return true; }
 if(m==84){ c=mix(c2,c1,smoothstep(-1.,10.,l.y+.6*sin(l.x*.5))); EM=.55; return true; }
 if(m==86){ c=mix(vec3(.05,.27,.05),vec3(.11,.38,.06),vn(l*vec3(1.4,1.,1.4))); return true; }
 if(m==98){ c=mix(vec3(.66,.07,.08),vec3(.82,.13,.10),step(.5,fract(l.x*1.3))); return true; }
 if(m==99){ c=vec3(.72,.72,.78); return true; }
 return false; }
float rayos(vec3 p,float z){ vec2 q=p.xy-a3.xy; float an=atan(q.x,q.y)*12./6.28318+a3.z; float s=abs(fract(an)-.5); float r=length(q); return (p.z-z-.22*smoothstep(.20,.30,s)*smoothstep(.2,1.5,r))*.7; }
vec3 codo_(vec3 a,vec3 b,float s){ vec3 m=(a+b)*.5; float h=length(b-a)*.5; return m+normalize(vec3(s*.75,-.75,-.15))*sqrt(max(0.,.98-h*h)); }
float tipo(vec3 p){ if(ge.x<.02) return 1e3; p-=gp; float e=ge.x,B=length(p-vec3(0,-1.2,0)*e)-4.6*e; if(B>.6) return B; p.xy=R(-ge.y)*p.xy; p/=e; p.y+=4.3; p.y/=ge.w; p.xz*=sqrt(ge.w); p.y-=4.3; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); float W=vi.w;
 float ca=smin(eli(p,vec3(.92,1.10,.90)),eli(p-vec3(0,-.50,.12),vec3(.78,.62,.72)),.25); ca=smin(ca,esf(q-vec3(.97,-.08,0),.24),.10); u(d,ca,60,l); u(d,eli(p-vec3(0,-.16,1.0),vec3(.24,.23,.24)),vi.z>.3?60:13,l);
 vec3 f=q-vec3(.36,.19,.76+.10*W); u(d,eli(f,vec3(.29+.10*W,.32+.13*W,.17+.12*W)),4,l); vec3 pu=vec3(ga.z*.13*s,ga.w*.14,.15+.15*W); u(d,eli(f-pu,vec3(.115*(1.-.35*W),.13*(1.-.35*W),.055)),5,l); u(d,esf(f-pu-vec3(-.03*s,.035,.045),.026),4,l);
 if(W<.2&&fract(t*.41+.35)<.05) u(d,eli(f,vec3(.31,.34,.215)),60,l);
 vec3 c_=f-vec3(0,.45+.08*(1.-ga.y)+.16*W,.10); c_.xy=R(-.45*ga.y+.15)*c_.xy; u(d,cap2(c_,vec3(-.26,0,0),vec3(.26,0,0),.115,.08),61,l);
 u(d,eli(q-vec3(.62,-.33,.62),vec3(.17,.12,.10)),vi.z>.3?60:29,l);
 { vec3 b=p-vec3(0,-.70,.80); if(ga.x>=0.){ u(d,eli(b,vec3(.20+.12*ga.x,.05+.26*ga.x,.12)),5,l); if(ga.x>.3){ u(d,eli(b-vec3(0,-.14*ga.x-.02,.05),vec3(.16,.09,.085)),29,l); u(d,caja(b-vec3(0,.20*ga.x,.075),vec3(.15,.045,.04),.03),4,l);} } else { b.y-=-.9*b.x*b.x*(-ga.x)+.045*sin(b.x*22.); u(d,cap(b,vec3(-.24,0,0),vec3(.24,0,0),.045)*.7,5,l); } }
 u(d,smin(cap2(q,vec3(.04,-.40+.04*ga.x,1.0),vec3(.42,-.44+.05*ga.x,.86),.13,.11),cap2(q,vec3(.42,-.44+.05*ga.x,.86),vec3(.66,-.28,.72),.11,.03),.08),61,l);                                  // bigotazo
 if(vi.y>.03){ float y=vi.y; vec3 b=p-vec3(0,-1.02-.65*y,.50); float ba=eli(b,vec3(.60+.12*y,.20+.95*y,.36)); ba=smax(ba,-(eli(p-vec3(0,-.72,.95),vec3(.36,.36,.6))),.08); u(d,(ba-.04*sin(b.x*14.))*.8,61,l); }
 float fl=.30*max(p.z,0.); float g=smax(eli(p-vec3(0,.12,-.14),vec3(1.04,1.10,.98)),-(p.y-.55-fl),.08); g=smin(g,cap(q,vec3(.96,.45,-.05),vec3(.96,.0,-.02),.17),.1); for(int i=0;i<3;i++){ float x=float(i)-1.; g=smin(g,cap2(p,vec3(x*.22,1.1,.1),vec3(x*.45+.12*sin(t*9.+x),1.55+.25*W-.1*x*x,.1),.20,.05),.12); } u(d,g*.85,61,l);
 if(go>.5){ vec3 h=p-vec3(0,.70,-.05); u(d,smax(eli(h,vec3(1.08,.85,1.02)),-h.y,.06),63,l); u(d,smin(cap2(h,vec3(0,.7,0),vec3(.65,1.15,0),.42,.22),cap2(h,vec3(.65,1.15,0),vec3(1.30,.45,.1),.22,.10),.1),63,l); u(d,esf(h-vec3(1.34,.32,.1),.24),4,l); u(d,tor(h-vec3(0,.02,0),1.0,.13),4,l); }
 u(d,cap(p,vec3(0,-.9,-.05),vec3(0,-1.3,-.05),.32),60,l);
 u(d,caja(p-vec3(0,-2.15,-.05),vec3(.84,.95,.56),.42),56,l); u(d,caja(p-vec3(0,-2.62,-.05),vec3(.90,.62,.62),.36),55,l); u(d,caja(p-vec3(0,-1.98,.49),vec3(.46,.42,.07),.05),55,l); u(d,cap(q,vec3(.40,-1.68,.52),vec3(.52,-1.28,.22),.09),55,l); u(d,esf(q-vec3(.38,-1.68,.60),.08),73,l); u(d,caja(p-vec3(0,-1.98,.56),vec3(.22,.17,.04),.03),1,l);
 for(int i=0;i<2;i++){ float k_=float(i)*2.-1.; vec3 a=vec3(k_*.68,-1.58,-.02),h=i==0?gz:gr,k=codo_(a,h,k_),w=mix(k,h,.80); u(d,smin(cap2(p,a,k,.30,.26),cap2(p,k,w,.26,.22),.08),56,l); u(d,smin(esf(p-h,.26),cap(p-h,vec3(-k_*.12,.06,.05),vec3(-k_*.22,.22,.10),.08),.08),60,l);
  float an=ge.z==0.?0.:sin(ge.z+float(i)*3.14159); vec3 b=vec3(k_*(.40+.05*abs(an)),-3.95+max(0.,an)*.45,-.05+.35*an),a2_=vec3(k_*.38,-3.,-.05); u(d,cap(p,a2_,b,.29),55,l); u(d,eli(p-b-vec3(k_*.04,-.15,.19),vec3(.33,.21,.49)),9,l); }
 return d*e*.88*min(1.,ge.w); }
float chancho(vec3 p){ float e=cp.w; if(e<.02) return 1e3; p-=cp.xyz; float B=length(p)-3.1*e; if(B>.5) return B; p.xy=R(-cg.x)*p.xy; p/=e; float k=1.+cg.z; p.y*=k; p.xz/=sqrt(k); p.xz=R(cg.y)*p.xz; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz);
 float c=eli(p-vec3(0,0,-.55),vec3(1.50,1.28,1.65)); c=smin(c,eli(p-vec3(0,.30,.85),vec3(1.05,.92,.80)),.3); u(d,c,51,l);
 u(d,cilz(p-vec3(0,.16,1.72),.46,.20,.12),52,l); u(d,eli(q-vec3(.17,.16,1.93),vec3(.09,.14,.06)),5,l);
 { vec3 h=q-vec3(.70,1.02,.80); h.xy=R(.5+.12*sin(t*9.))*h.xy; u(d,smax(eli(h,vec3(.36,.58,.16)),-(h.y+.35),.1),52,l); }
 vec3 f=q-vec3(.42,.66,1.42); u(d,eli(f,vec3(.25,.28,.17)),4,l); vec3 pu=vec3(ce.z*.10*s,ce.w*.12,.14); u(d,eli(f-pu,vec3(.10,.115,.05)),5,l); u(d,esf(f-pu-vec3(-.03*s,.04,.045),.028),4,l); vec3 w=f-vec3(0,.33,.06); w.xy=R(-.55*ce.y+.1)*w.xy; u(d,cap2(w,vec3(-.23,0,0),vec3(.23,0,0),.08,.05),71,l);
 { vec3 b=p-vec3(0,-.42,1.40); if(ce.x>.2){ u(d,eli(b,vec3(.42,.07+.22*ce.x,.25)),5,l); u(d,eli(b-vec3(0,-.13*ce.x,.12),vec3(.25,.10,.14)),29,l); u(d,caja(vec3(abs(b.x)-.18,b.y-.15*ce.x,b.z-.17),vec3(.08,.07,.05),.03),4,l); } else { b.y-=.7*b.x*b.x; u(d,cap(b-vec3(0,0,.16),vec3(-.35,0,0),vec3(.35,0,0),.05)*.8,5,l); } }
 for(int i=0;i<2;i++){ float z=i==0?.35:-1.35; float a=cg.w*.35*sin(t*22.+float(i)*2.+s*1.5); vec3 h=q-vec3(.82,-.95,z); h.yz=R(a)*h.yz; u(d,cap2(h,vec3(0),vec3(.06,-.62,0),.34,.28),51,l+vec3(9)); u(d,cil(h-vec3(.06,-.82,0),.30,.14,.08),71,l); }
 { vec3 h=p-vec3(0,.45,-2.25); float a=h.z*-7.; h.xy-=vec2(cos(a),sin(a))*.18; u(d,cap(h,vec3(0,0,.1),vec3(0,0,-.75),.075)*.5,52,l); }
 return d*e*.88/max(1.,k); }
// una mano del monstruo cuelga de cada lado; mz y mr dicen adónde van
float monstruo(vec3 p){ float e=mp.w; if(e<.02) return 1e3; p-=mp.xyz; float B=length(p)-2.5*e; if(B>.5) return B; p.xy=R(-ms.y)*p.xy; p/=e; float k=1.+ms.x; p.y+=1.4; p.y*=k; p.xz/=sqrt(k); p.y-=1.4; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); float bo=mc.x;
 float c=eli(p,vec3(1.18,1.12,1.0)); vec3 n=normalize(p+1e-4); c-=.075*max(0.,sin(n.x*13.)*sin(n.y*13.+1.)*sin(n.z*13.)); u(d,c*.85,53,l); u(d,eli(p-vec3(0,-.62,.35),vec3(.78,.45,.70)),63,l);
 u(d,smin(cap2(q,vec3(.62,.85,0),vec3(.92,1.28,.05),.23,.16),cap2(q,vec3(.92,1.28,.05),vec3(.80,1.66,.12),.16,.03),.08),30,l);
 { vec3 h=p-vec3(-.40,.42,.80); u(d,esf(h,.40),4,l); vec3 pu=vec3(mc.z*.18,mc.w*.18,.34); u(d,eli(h-pu,vec3(.16,.18,.09)),5,l); u(d,esf(h-pu-vec3(-.05,.06,.08),.04),4,l); h=p-vec3(.42,.48,.80); u(d,esf(h,.29),4,l); pu=vec3(mc.z*.12,mc.w*.12,.24); u(d,eli(h-pu,vec3(.11,.13,.08)),5,l); u(d,esf(h-pu-vec3(-.03,.05,.06),.03),4,l); }
 { vec3 w=q-vec3(.42,.86-.14*mc.y,.95); w.xy=R(-.60*mc.y+.1)*w.xy; u(d,cap2(w,vec3(-.32,0,0),vec3(.30,0,0),.10,.07),71,l); }
 if(ms.z>.02){ float y=.45+1.7*(1.-ms.z); vec3 g=q-vec3(.42,y,1.20); u(d,caja(g,vec3(.40,.27,.07),.10),31,g); u(d,cap(p,vec3(-.2,y+.1,1.22),vec3(.2,y+.1,1.22),.06),31,vec3(9)); }
 { vec3 b=p-vec3(0,-.30-.12*bo,.90); if(bo<.15){ b.y-=.55*b.x*b.x; u(d,cap(b,vec3(-.50,0,0),vec3(.50,0,0),.06)*.7,5,l); u(d,cap2(vec3(abs(b.x)-.3,b.y,b.z-.03),vec3(0),vec3(0,-.16,0),.07,.01),4,l); }
  else { u(d,eli(b,vec3(.55+.15*bo,.08+.38*bo,.24)),5,l); u(d,eli(b-vec3(0,-.24*bo,.10),vec3(.36,.14*bo+.03,.18)),29,l); for(int i=0;i<4;i++){ float x=(float(i)-1.5)*.24; float y=(.08+.38*bo)*sqrt(max(0.,1.-x*x/.42)); u(d,cap2(b-vec3(x,y-.02,.16),vec3(0),vec3(0,-.20,0),.09,.015),4,l); if(i==1||i==2) u(d,cap2(b-vec3(x*1.6,-y+.03,.16),vec3(0),vec3(0,.16,0),.08,.015),4,l); } } }
 for(int i=0;i<2;i++){ float g=float(i)*2.-1.; vec3 a=vec3(g*1.02,-.15,.1),h=i==0?mz:mr,m_=(a+h)*.5+vec3(g*.18,-.18,0); u(d,smin(cap2(p,a,m_,.17,.14),cap2(p,m_,h,.14,.14),.06),53,l); u(d,esf(p-h,.24),30,l); for(int j=0;j<3;j++) u(d,cap2(p-h,vec3(0),vec3((float(j)-1.)*.22,.28,.08),.09,.06),30,l);
  u(d,cap(p,vec3(g*.45,-.95,0),vec3(g*.48,-1.28,.05),.19),53,l); u(d,eli(p-vec3(g*.52,-1.42,.22),vec3(.34,.17,.46)),30,l); }
 if(ms.w>.5){ vec3 v=p-mr-vec3(.05,-.62,.05); u(d,caja(v,vec3(.62,.42,.20),.10),9,l); u(d,caja(vec3(abs(v.x)-.36,v.yz),vec3(.07,.44,.22),.03),73,l); u(d,length(max(abs(vec2(length(v.xy-vec2(0,.44))-.18,v.z))-.02,0.))-.05,71,l); }
 return d*e*.88/max(1.,k); }
// hipito: versión baratita para las multitudes
float hipito(vec3 p,float e,float f){ p/=e; if(length(p)>1.9) return (length(p)-1.5)*e; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); u(d,eli(p,vec3(1.,.95,.9)),53,p); u(d,cap2(q,vec3(.55,.75,0),vec3(.80,1.25,0),.20,.05),30,p); u(d,esf(q-vec3(.36,.30,.72),.30),4,p); u(d,esf(q-vec3(.34,.30,.97),.12),5,p); u(d,eli(p-vec3(0,-.32,.78),vec3(.38,.10+.22*abs(sin(t*9.+f)),.2)),5,p); return d*e*.9; }
// lluvia de hipitos en dos capas
float lluvia(vec3 p,float vel){ float d=9e3; for(int k=0;k<2;k++){ float fk=float(k); float pa=.98-.10*fk; vec3 q=p-vec3(.45*fk,0,-1.9-1.0*fk); float n=clamp(floor(q.x/pa+.5),-5.,5.); float yy=q.y+vel*t*(1.-.2*fk)+3.7*h1(vec3(n,fk,2.)); float m=floor(yy/pa+.5); vec3 c=vec3(q.x-n*pa,yy-m*pa,q.z); c.xy=R(.6*sin(t*6.+m*2.+n*3.))*c.xy; int M0=M; vec3 L0=L; float x=hipito(c,.33,m*2.+n); if(x<d) d=x; else {M=M0;L=L0;} } return d*.8; }
float campo(vec3 p,float sx){ float d=9e3; u(d,p.z+12.,84,p); vec3 g=p+vec3(sx,0,0); u(d,(p.y+.05*vn(g*1.6)-1.1*smoothstep(-4.5,-9.,p.z)*(.6+.4*sin(g.x*.5)))*.85,86,g);
 { float n=floor(g.x/1.15+.5); vec3 c=vec3(g.x-n*1.15,p.y,p.z+3.4); u(d,caja(c-vec3(0,.55,0),vec3(.11,.62,.07),.05),4,c); u(d,min(caja(p-vec3(0,.42,-3.47),vec3(30,.08,.04),.03),caja(p-vec3(0,.85,-3.47),vec3(30,.08,.04),.03)),4,p); }
 vec3 b=g-vec3(2.3,1.3,-7.2); if(length(b)<4.){ u(d,caja(b,vec3(1.35,1.35,1.),.08),98,b); vec3 r=b-vec3(0,1.3,0); u(d,max(max(abs(r.x)*.8+r.y*.6-1.02,-r.y-.1),abs(r.z)-1.2)*.95,71,b); u(d,caja(b-vec3(0,-.45,1.),vec3(.52,.85,.08),.04),4,b); u(d,caja(b-vec3(0,-.45,1.06),vec3(.42,.75,.08),.04),32,b); } else u(d,length(b)-3.2,98,b);
 return d; }
float panza(vec3 p,float hunde,float x0){ float d=9e3; u(d,(p.z+3.2-.30*sin(p.y*2.2+.4*sin(p.x*1.5))-.15*vn(p*2.))*.7,67,p); vec3 q=vec3(abs(p.x),p.yz); u(d,(3.1+.3*sin(p.y*3.)-q.x-.10*(p.z+3.))*.8,67,p);
 for(int i=0;i<4;i++){ float y=2.5+1.05*float(i); vec3 h=q-vec3(0,y-.10*q.x*q.x,-2.55-.05*q.x*q.x); u(d,cap(h,vec3(.35,0,0),vec3(3.,0,0),.19)*.7,4,p); } u(d,cap(p,vec3(0,1.9,-2.6),vec3(0,7.,-2.6),.26),4,p);
 float y=.75+.28*cos(p.x*.75)-hunde*exp(-(p.x-x0)*(p.x-x0)*1.1); u(d,max(abs(p.y-y)-.13,abs(p.z+.6)-1.9)*.6-.04,68,p); u(d,(p.y+.6+.1*sin(p.x*3.))*.8,67,p); return d; }
float pieza(vec3 p,float z){ float d=9e3; u(d,p.y+.03*vn(p*vec3(.35,1,1.5)),15,p); u(d,p.z-z-.06*vn(p*.8),16,p); u(d,caja(p-vec3(0,.35,z+.1),vec3(30,.40,.18),.08),17,p); return d; }
float cama(vec3 p,float hu){ float d=9.; if(length(p-vec3(0,.8,0))>4.) return length(p-vec3(0,.8,0))-3.2; float y=.95-hu*exp(-p.x*p.x*1.2); vec3 q=vec3(abs(p.x),p.yz); u(d,caja(p-vec3(0,.48,0),vec3(2.0,.26,1.15),.08),9,p); u(d,(caja(p-vec3(0,y,0),vec3(1.92,.25,1.1),.18))*.75,4,p); u(d,caja(p-vec3(0,y-.12,.12),vec3(1.96,.24,1.12),.16)*.75,35,p); u(d,cap(q,vec3(2.0,.0,1.0),vec3(2.0,1.35,1.0),.12),9,p); u(d,cap(q,vec3(2.0,.0,-1.1),vec3(2.0,2.3,-1.1),.13),9,p); u(d,esf(q-vec3(2.0,2.42,-1.1),.20),73,p); u(d,esf(q-vec3(2.0,1.45,1.0),.18),73,p); u(d,caja(p-vec3(0,1.6,-1.1),vec3(2.,.5,.09),.08),9,p); return d*.9; }
float sobre(vec3 q){ return caja(q,vec3(.40,.27,.035),.03); }
// montaña de cartas: altura a0.x, voladoras a0.y (0..1), explosión a0.z
float cartas(vec3 p){ float d=9e3; float al=a0.x*exp(-p.x*p.x*.10)*exp(-(p.z)*(p.z)*.12); float s=(p.y-al+.25)*.6; d=s; M=36; L=p; if(p.y<al+1.2&&p.y>-1.) for(int k=0;k<2;k++){ float f=float(k); vec2 g=p.xz+vec2(.27,.21)*f; vec2 n=floor(g/.56+.5); vec3 r=vec3(h1(vec3(n,f)),h1(vec3(n,f+4.)),h1(vec3(n,f+8.))); vec2 o_=n*.56-vec2(.27,.21)*f; float h=a0.x*exp(-o_.x*o_.x*.10)*exp(-o_.y*o_.y*.12); vec3 q=p-vec3(o_.x,h-.12+.12*f,o_.y); q.xz=R(r.x*6.)*q.xz; q.yz=R(1.0+.8*(r.y-.5))*q.yz; q.xy=R(r.z*2.-1.)*q.xy; u(d,sobre(q)*.55,54,q); } return d; }
float voladoras(vec3 p){ float d=9e3; if(a0.y>.01) for(int i=0;i<12;i++){ float f=float(i); float k=fract(t*1.5+f*.283); vec3 q=p-vec3(2.6*sin(f*2.4)*(.5+.5*k),7.6-7.*k,.9*cos(f*3.1)+.6); if(length(q)>.6){ d=min(d,length(q)-.48); continue; } q.xy=R(f+t*5.)*q.xy; q.yz=R(f*2.+t*3.)*q.yz; u(d,sobre(q),54,q); }
 if(a0.z>.0) for(int i=0;i<16;i++){ float f=float(i); float a=f*2.4,g=a0.z; vec3 q=p-vec3(cos(a)*(2.2+2.*fract(f*.37))*g*1.6,2.+(5.+4.*fract(f*.61))*g-8.*g*g,.8+1.4*sin(a)*g); if(length(q)>.6){ d=min(d,length(q)-.48); continue; } q.xy=R(f+g*9.)*q.xy; q.yz=R(f*2.+g*7.)*q.yz; u(d,sobre(q),54,q); } return d; }
float pollo(vec3 p){ if(length(p)>1.7) return length(p)-1.3; float d=9.; vec3 q=vec3(abs(p.x),p.yz); float c=smin(eli(p,vec3(.68,.80,.60)),eli(p-vec3(0,-.35,.1),vec3(.74,.55,.62)),.2); c=smin(c,cap2(q,vec3(.50,-.35,.2),vec3(.85,.10,.30),.28,.14),.12); c=smin(c,cap2(q,vec3(.60,.25,.1),vec3(.92,-.10,.2),.17,.12),.1); u(d,c,69,p); u(d,cap(q,vec3(.85,.10,.30),vec3(1.0,.36,.36),.075),4,p); u(d,esf(q-vec3(1.03,.42,.36),.10),4,p); vec3 f=q-vec3(.22,.32,.55); u(d,esf(f,.18),4,p); u(d,esf(f-vec3(0,0,.14),.075),5,p); u(d,eli(p-vec3(0,-.05,.60),vec3(.16,.17,.09)),5,p); return d*.9; }
// licuadora: a1 = (posición, nivel de leche), giro con t
float licuadora(vec3 p){ p-=a1.xyz; if(length(p-vec3(0,1.6,0))>3.6) return length(p-vec3(0,1.6,0))-3.; float d=9.; u(d,cil(p-vec3(0,.42,0),1.02-.22*p.y,.42,.14)*.9,32,p); u(d,cilz(p-vec3(0,.40,.95),.20,.10,.05),4,p); u(d,cap(p,vec3(0,.40,1.05),vec3(.10,.52,1.06),.05),71,p); u(d,cil(p-vec3(0,.90,0),.72,.10,.05),10,p);
 float r=.98+.16*(p.y-2.); float j=max(cil(p-vec3(0,2.25,0),r,1.32,.06),-cil(p-vec3(0,2.35,0),r-.11,1.4,.04)); j=max(j,-caja(p-vec3(0,2.3,1.),vec3(.78,1.10,.9),.2)); u(d,j*.9,65,p); u(d,cil(p-vec3(0,3.62,0),1.26,.13,.08),71,p); u(d,cil(p-vec3(0,3.85,0),.42,.14,.08),71,p); u(d,length(max(abs(vec2(length((p-vec3(1.22,2.35,0)).xy*vec2(1.,.62))-.48,p.z))-vec2(.05,.10),0.))*.8-.05,65,p);
 float h=1.0+a1.w; float w=length(p.xz); float an=atan(p.x,p.z); u(d,max(cil(p-vec3(0,.95+a1.w*.5,0),r-.14,a1.w*.5+.04+.10*sin(an*3.+t*22.)*w+.16*w*w-.10,.05),-9.)*.7,36,p); return d*.9; }
float vasote(vec3 p){ p-=a2.xyz; if(length(p)>1.6) return length(p)-1.2; float d=9.; float r=.52+.09*p.y; u(d,max(cil(p,r,.85,.05),-cil(p-vec3(0,.2,0),r-.08,.85,.03))*.9,65,p); u(d,cil(p-vec3(0,.05,0),r+.015-.0,.62,.05)*.9,36,p); u(d,cap(p,vec3(.05,.2,0),vec3(-.12,1.35,.0),.075),3,p); return d; }
float tubo(vec3 p){ vec3 q=p-a1.xyz; float d=9.; if(length(q-vec3(0,1.2,0))<2.6){ u(d,smin(cil(q-vec3(0,1.1,0),.62,1.05,.25),esf(q-vec3(0,2.0,0),.55),.1),33,q); u(d,cil(q-vec3(0,2.62,0),.18,.16,.04),10,q); u(d,torz(q-vec3(0,2.86,0),.22,.07),3,q); vec3 k=q-vec3(0,1.25,.62); u(d,eli(k,vec3(.40,.36,.12)),4,q); u(d,caja(k-vec3(0,-.36,0),vec3(.20,.14,.10),.05),4,q); vec3 w=vec3(abs(k.x)-.15,k.yz); u(d,esf(w-vec3(0,-.02,.10),.11),5,q); u(d,min(cap(k,vec3(-.02,-.34,.09),vec3(-.02,-.46,.09),.02),cap(vec3(abs(k.x)-.1,k.yz),vec3(0,-.34,.09),vec3(0,-.46,.09),.02)),5,q); u(d,eli(k-vec3(0,-.18,.12),vec3(.04,.06,.04)),5,q); } else u(d,length(q-vec3(0,1.2,0))-2.,33,q);
 vec3 A=a1.xyz+vec3(0,2.62,0),C=gp+vec3(0,-.62*ge.w-4.3*(1.-ge.w),1.05)*ge.x,m_=(A+C)*.5+vec3(0,-.9,.5); vec3 a=A; for(int i=1;i<=6;i++){ float k=float(i)/6.; vec3 b=mix(mix(A,m_,k),mix(m_,C,k),k); u(d,cap(p,a,b,.10),71,p); a=b; }
 u(d,eli(p-C,vec3(.42,.36,.30)*ge.x*1.25),71,p); u(d,cilz(p-C-vec3(0,0,.28)*ge.x,.17*ge.x*1.2,.10,.03),33,p); return d; }
float gas(vec3 p){ float d=9e3; if(a2.w<.02) return d; for(int i=0;i<9;i++){ float f=float(i); float k=fract(t*.55+f*.37); vec3 c=a2.xyz+vec3(1.7*sin(f*2.4+t)*(.3+k),2.6*k,.7*cos(f*3.)); float r=(.16+.34*k)*(1.-k*k)*a2.w; d=smin(d,smin(esf(p-c,r),min(esf(p-c-vec3(r*1.1,r*.3,0),r*.75),esf(p-c-vec3(-r*.9,r*.5,.05),r*.8)),.12),.2); } M=57; L=p; return d*.85; }
// escopeta de historieta apuntando arriba; f = fogonazo
float escopeta(vec3 p,vec3 c,float g,float f){ p-=c; if(length(p)>4.) return length(p)-3.4; p.xy=R(-g)*p.xy; float d=9.; u(d,smax(cap2(p,vec3(0,.2,0),vec3(0,1.55,0),.11,.17)-.0,-cap(p,vec3(0,1.6,0),vec3(0,2.2,0),.13),.03),10,p); u(d,tor(p-vec3(0,1.66,0),.19,.05),73,p); u(d,cap2(p,vec3(0,.35,0),vec3(.04,-.1,0),.14,.14),9,p); u(d,cap2(p,vec3(.04,-.1,0),vec3(.22,-.85,0),.13,.24),9,p);
 if(f>.02){ vec3 q=p-vec3(0,2.05,.05); float a=atan(q.x,q.y); float r=length(q.xy); u(d,length(max(vec2(r-(.62+.30*cos(a*9.))*f,abs(q.z)-.10),0.))*.55-.05,80,p); u(d,esf(q-vec3(0,0,.1),.34*f),70,p); } return d*.9; }
float humo(vec3 p,vec3 c,float g){ if(g<=0.||g>1.) return 1e3; float d=9e3; for(int i=0;i<8;i++){ float f=float(i); vec3 q=p-c-vec3(cos(f*2.4)*(.35+1.7*sqrt(g)),.7*g+sin(f*2.4)*(.2+1.2*sqrt(g)),.4*sin(f*4.)); float r=(.12+.26*sin(3.14*min(g*1.6,1.)))*(1.-g*g); d=smin(d,smin(esf(q,r),min(esf(q-vec3(r*1.1,-r*.2,.03),r*.8),esf(q-vec3(-r,-r*.25,0),r*.75)),.06),.06); } M=99; L=p; return d*.9; }
float lapida(vec3 p,vec3 c,float e){ if(e<.03) return 1e3; p-=c; p/=e; if(length(p-vec3(0,1.2,0))>3.) return (length(p-vec3(0,1.2,0))-2.4)*e; float d=9.; u(d,smin(caja(p-vec3(0,1.0,0),vec3(1.12,1.05,.26),.12),max(cilz(p-vec3(0,1.95,0),1.12,.26,.10),-9.),.05),58,p); u(d,eli(p-vec3(0,0,.3),vec3(1.9,.35,1.1)),9,p); vec3 q=vec3(abs(p.x)-1.25,p.y,p.z-.8); u(d,cap(q,vec3(0),vec3(0,.62,0),.05),33,p); vec3 k=q-vec3(0,.72,.02); float a=atan(k.x,k.y); u(d,(eli(k,vec3(.24,.24,.12))-.05*cos(a*5.))*.7,19,p); u(d,esf(k-vec3(0,0,.12),.09),22,p); return d*e; }
float fantasma(vec3 p){ float e=fg.w; if(e<.03) return 1e3; p-=fg.xyz; if(length(p)>2.6*e+.4) return length(p)-2.3*e; p/=e; p.x+=.12*sin(p.y*3.+t*7.)*smoothstep(.3,-1.6,p.y); vec3 q=vec3(abs(p.x),p.yz); float d=9.; float an=atan(p.x,p.z); float c=smin(esf(p,.85),cap2(p,vec3(0,-.2,0),vec3(0,-1.2,0),.80,.95),.1); c=smax(c,-(p.y+1.55+.16*sin(an*6.+t*6.)),.08); c=smin(c,cap2(q,vec3(.75,-.6,.1),vec3(1.35,-.15+.2*sin(t*8.),.2),.24,.15),.12); u(d,c*.85,59,p);
 vec3 f=q-vec3(.28,.18,.72); u(d,eli(f,vec3(.13,.19,.10)),5,p); u(d,esf(f-vec3(-.03,.07,.09),.04),4,p); u(d,smin(cap2(q,vec3(.03,-.16,.86),vec3(.32,-.20,.78),.11,.09),cap2(q,vec3(.32,-.20,.78),vec3(.52,-.05,.68),.09,.03),.06),62,p); u(d,eli(p-vec3(0,-.40,.82),vec3(.14,.05+.13*a3.w,.08)),5,p); u(d,tor(p-vec3(0,1.25+.05*sin(t*5.),0),.48,.07),73,p); return d*e*.9; }
float confeti(vec3 p){ float n=floor(p.x/.62+.5); float d=9e3; for(int k=0;k<2;k++){ float f=float(k); vec3 q=vec3(p.x-n*.62-.15*sin(t*3.+n),p.y+t*2.6+5.*h1(vec3(n,f,1.)),p.z-.6+2.*f+.6*h1(vec3(n,f,5.))); float m=floor(q.y/1.3+.5); q.y-=m*1.3; q.xy=R(t*5.+n+m)*q.xy; q.yz=R(t*4.+m)*q.yz; int c=int(mod(n*3.+m*2.+f,5.)); u(d,caja(q,vec3(.10,.06,.02),.015)*.6,c==0?3:c==1?22:c==2?2:c==3?19:33,q); } return d; }
#define INI float d=9e3; int m; vec3 l;
#define YA m=M;l=L;
#define FINN J(tipo(p)) J(chancho(p)) J(monstruo(p)) J(fantasma(p)) M=m;L=l; return d;
