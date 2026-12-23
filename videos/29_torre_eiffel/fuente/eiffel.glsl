// Piezas del video 29: gente (de medico.glsl) con el estafador, Poisson, el policía y el millonario; la torre con cara, el pez, contrato, valija, billetes, París.
// Personaje principal (g*) y segundo (h*): posición, (escala, giro, paso, -), (boca, enojo, mira x, mira y), mano izquierda y derecha en medidas propias (cabeza en 0, hombros en y=-1.55).
uniform vec3 gp,gz,gr,hp,hl_,hr_; uniform vec4 ge,ga,he,ha;
uniform float verde,cana; uniform vec3 f1,f2;                 // piel enferma, pelo canoso, colores del fondo
uniform vec3 kp,kl_,kr_; uniform vec4 ke,ka; uniform vec4 lf;   // tercer personaje; Lustig: banda de funcionario, sin bigote, traje de preso, sombrero levantado
uniform vec3 vp,wp,tp_; uniform vec4 vr,wr_,te,tg;         // contrato, valija y torre: posición y (giro, -, escala, -); cara de la torre: boca, miedo, mira x, desarme
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m==50){ vec2 q=p.xy-a3.xy; float s=abs(fract(atan(q.x,q.y)*12./6.28318+a3.z)-.5); c=mix(f1,f2,smoothstep(.24,.26,s)); return true; }
 if(m==60){ c=mix(mix(vec3(.86,.38,.24),vec3(.80,.29,.19),vn(l*1.6)),vec3(.90,.03,.03),verde); return true; }
 if(m==74){ c=mix(vec3(.045,.055,.15),mix(vec3(.90,.86,.78),vec3(.03,.03,.05),smoothstep(-.1,.1,sin(l.y*13.))),step(.5,lf.z)); return true; }
 if(m==75){ c=vec3(.33,.15,.06); return true; }
 if(m==80){ hu=.1; c=pow(texture(PZ,vec2((l.x/1.7+.5)*.4375,.5-l.y/2.3)).rgb,vec3(2.2)); return true; }
 if(m==83){ hu=.1; c=pow(texture(PZ,vec2(.5+(l.x/1.5+.5)*.5,(.5-l.y/.75)*.4)).rgb,vec3(2.2)); return true; }
 if(m==84){ hu=.1; c=pow(texture(PZ,vec2(l.x/2.8+.5,.5-l.y/1.75)).rgb,vec3(2.2)); return true; }
 if(m==81){ float f=3.2; float a=abs(fract((l.x+l.z+l.y)*f)-.5),b=abs(fract((l.x+l.z-l.y)*f)-.5); float k=smoothstep(.10,.17,min(a,b)); c=mix(vec3(.80,.34,.08),vec3(.33,.105,.03),k); return true; }
 if(m==82){ hu=.3; br=0.; c=mix(vec3(.98,.62,.45),vec3(.16,.50,.86),smoothstep(0.,7.5,p.y)); EM=.6; return true; }
 if(m==85){ vec2 q=abs(fract(l.xy*vec2(1.25,.95))-.5); c=mix(vec3(.86,.72,.52),vec3(.10,.22,.42),step(q.x,.20)*step(q.y,.28)); return true; }
 if(m==86){ c=mix(vec3(.10,.50,.16),vec3(.55,.80,.45),smoothstep(.12,.09,length(l.xy))); hu=.3; return true; }
 if(m==87){ c=mix(vec3(.03,.50,.55),vec3(.55,.85,.70),smoothstep(.0,-.55,l.y)); br=1.2; return true; }
 if(m==88){ c=mix(vec3(.10,.42,.16),vec3(.92,.93,.97),smoothstep(2.5,2.8,p.y+.35*sin(p.x*5.))); return true; }
 if(m==61){ c=mix(vec3(.20,.075,.03),vec3(.60,.58,.56),cana); return true; }
 if(m==62){ c=vec3(.60,.58,.56); return true; }
 if(m==63){ c=mix(vec3(.13,.62,.10),vec3(.45,.80,.10),smoothstep(-.15,.3,l.y)); br=1.1; hu=.4; return true; }   // bacteria
 if(m==64){ c=mix(vec3(.42,.62,.05),vec3(.70,.80,.12),vn(l*4.)); br=1.4; hu=.3; return true; }                   // caldo
 if(m==65){ c=vec3(.42,.78,.90); br=2.2; hu=.2; return true; }                                                  // vidrio
 if(m==66){ c=mix(vec3(1.,.78,.15),vec3(.98,.20,.03),smoothstep(-.35,.45,l.y)); EM=.75; return true; }           // fuego
 if(m==67){ c=mix(vec3(.88,.20,.22),vec3(.70,.05,.09),vn(l*1.3)); br=1.3; return true; }                         // estómago
 if(m==68){ c=vec3(.50,.72,.16); EM=.15; return true; }
 if(m==69){ c=vec3(.42,.42,.50); return true; }
 if(m==70){ c=vec3(1.,.90,.62); EM=.85; return true; }
 if(m==71){ c=vec3(.10,.10,.13); return true; }
 if(m==72){ c=l.x>0.?vec3(.90,.05,.08):vec3(.92,.90,.86); br=1.8; hu=.2; return true; }                          // cápsula
 if(m==73){ c=vec3(1.,.66,.06); br=2.2; hu=.2; return true; }
 return false; }
float rayos(vec3 p,float z){ vec2 q=p.xy-a3.xy; float an=atan(q.x,q.y)*12./6.28318+a3.z; float s=abs(fract(an)-.5); float r=length(q); return (p.z-z-.22*smoothstep(.20,.30,s)*smoothstep(.2,1.5,r))*.7; }
vec3 codo_(vec3 a,vec3 b,float s){ vec3 m=(a+b)*.5; float h=length(b-a)*.5; return m+normalize(vec3(s*.75,-.75,-.15))*sqrt(max(0.,.98-h*h)); }
// tipo 1 señor canoso, 3 6 7 chatarreros, 8 Lustig, 9 Poisson, 10 policía, 11 millonario
float gente(vec3 p,vec3 c,vec4 e,int tipo,vec4 pa,vec3 mi,vec3 md){ p-=c; float B=length(p-vec3(0,-1.6,0)*e.x)-3.7*e.x; if(B>.6) return B; p.xy=R(-e.y)*p.xy; p/=e.x; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); int sk=tipo==9?60:12;
 float ca=smin(eli(p,vec3(.95,1.05,.90)),eli(p-vec3(0,-.45,.12),vec3(.74,.62,.72)),.25); ca=smin(ca,esf(q-vec3(.97,-.08,0),.21),.10); u(d,ca,sk,l); u(d,eli(p-vec3(0,-.14,.95),vec3(.17,.19,.17)),13,l);
 vec3 f=q-vec3(.36,.17,.76); u(d,eli(f,vec3(.29,.32,.17)),4,l); vec3 pu=vec3(pa.z*.13*s,pa.w*.14,.15); u(d,eli(f-pu,vec3(.115,.13,.05)),5,l); u(d,esf(f-pu-vec3(-.035*s,.045,.045),.030),4,l);
 if(fract(t*.41+c.x*.23+float(tipo)*.31)<.05) u(d,eli(f,vec3(.31,.34,.215)),sk,l);
 int pe=(tipo==1||tipo==4||tipo==11)?62:(tipo==3||tipo==8)?5:tipo==7?23:61;
 vec3 ce=f-vec3(0,.43+.08*(1.-pa.y),.10); ce.xy=R(-.45*pa.y+.15)*ce.xy; u(d,cap2(ce,vec3(-.24,0,0),vec3(.24,0,0),.085,.06),pe,l);
 u(d,eli(q-vec3(.60,-.33,.62),vec3(.17,.12,.10)),29,l);
 if(pa.x>=0.){ vec3 b=p-vec3(0,-.60,.78); u(d,eli(b,vec3(.20+.10*pa.x,.05+.22*pa.x,.12)),5,l); if(pa.x>.3){ u(d,eli(b-vec3(0,-.11*pa.x-.02,.05),vec3(.15,.08,.085)),29,l); u(d,caja(b-vec3(0,.17*pa.x,.075),vec3(.15,.045,.04),.03),4,l);} }
 else { vec3 b=p-vec3(0,-.62,.83); b.y-=-.9*b.x*b.x*(-pa.x)+.045*sin(b.x*22.); u(d,cap(b,vec3(-.26,0,0),vec3(.26,0,0),.045)*.7,5,l); }
 float fl=.30*max(p.z,0.);
 if(tipo==0){ float g=smax(eli(p-vec3(0,.14,-.12),vec3(1.05,1.07,.98)),-(p.y-.50-fl),.08); vec3 k=p-vec3(-.22,.93,.42); k.xy=R(-.16)*k.xy; g=smin(g,eli(k,vec3(.80,.30,.48)),.12); k=p-vec3(.58,.98,.40); k.xy=R(.5)*k.xy; g=smin(g,eli(k,vec3(.42,.25,.36)),.08); g=smin(g,cap(q,vec3(.95,.45,.05),vec3(.93,.10,.12),.12),.1); u(d,g*.9,pe,l); }
 else if(tipo==1){ u(d,smin(esf(q-vec3(.93,.28,-.15),.30),esf(q-vec3(.80,.0,-.45),.36),.15),62,l); u(d,cap2(q,vec3(.10,-.40,.96),vec3(.50,-.50,.82),.15,.06),62,l); u(d,eli(p-vec3(0,-1.12,.45),vec3(.52,.42,.38)),62,l); }
 else if(tipo==2){ float g=smax(eli(p-vec3(0,.12,-.14),vec3(1.10,1.13,1.0)),-(p.y-.42-fl),.08); g=smin(g,cap2(q,vec3(1.0,.35,-.15),vec3(1.12,-1.05,-.12),.27,.33),.15); u(d,g*.9,61,l); u(d,esf(q-vec3(.98,-.42,.18),.10),30,l); u(d,cap(p,vec3(-.92,.78,.1),vec3(.92,.78,.1),.02)+9.,3,l); }
 else if(tipo==4){ float g=smax(eli(p-vec3(0,.10,-.16),vec3(1.05,1.03,.98)),-(p.y-.62-fl),.08); g=smin(g,cap(q,vec3(.97,.5,.0),vec3(.95,.0,.05),.14),.1); u(d,g*.9,62,l); }
 else if(tipo==3){ float g=smax(eli(p-vec3(0,.14,-.12),vec3(1.03,1.06,.96)),-(p.y-.45-fl),.08); g=smin(g,caja(p-vec3(0,1.12,.02),vec3(.72,.26,.55),.2),.15); u(d,g*.9,5,l); }
 else if(tipo==6){ float g=smax(eli(p-vec3(0,.12,-.14),vec3(1.07,1.10,.98)),-(p.y-.42-fl),.08); g=min(g,esf(q-vec3(1.12,.62,-.1),.42)); u(d,g*.9,61,l); }
 else if(tipo==8){ u(d,smax(eli(p-vec3(0,.10,-.14),vec3(1.05,1.05,.98)),-(p.y-.45-fl),.08)*.9,5,l); vec3 h=p-vec3(0,.86+lf.w,-.06); h.yz=R(-.12)*h.yz; u(d,cil(h,1.32,.05,.05),74,l); float co=smax(cil(h-vec3(0,.38,0),.90-.10*h.y,.42,.16),-eli(h-vec3(0,.95,0),vec3(.28,.16,.75)),.1); u(d,co,74,l); u(d,cil(h-vec3(0,.20,0),.935,.11,.04),30,l);
  if(lf.y<.5) u(d,smin(cap2(q,vec3(.04,-.36,.93),vec3(.42,-.40,.84),.085,.075),cap2(q,vec3(.42,-.40,.84),vec3(.66,-.14,.74),.075,.025),.06),5,l); }
 else if(tipo==9){ u(d,smin(esf(q-vec3(.93,.25,-.15),.26),esf(q-vec3(.80,.0,-.45),.34),.15),61,l); u(d,cap(p,vec3(0,1.02,.05),vec3(.18,1.35,.1),.03),61,l); u(d,torz(q-vec3(.36,.17,.98),.35,.04),30,l); u(d,eli(q-vec3(.13,-.40,.93),vec3(.17,.07,.08)),61,l); }
 else if(tipo==10){ u(d,smax(eli(p-vec3(0,.10,-.16),vec3(1.05,1.03,.98)),-(p.y-.55-fl),.08)*.9,61,l); vec3 h=p-vec3(0,1.02,0); u(d,cil(h,.88-.08*h.y,.36,.08),35,l); u(d,cil(h-vec3(0,-.24,0),.92,.08,.03),30,l); u(d,eli(h-vec3(0,-.30,.75),vec3(.72,.07,.48)),5,l); u(d,esf(h-vec3(0,.10,.86),.13),30,l); u(d,cap2(q,vec3(.08,-.38,.95),vec3(.55,-.50,.80),.16,.06),61,l); }
 else if(tipo==11){ vec3 h=p-vec3(0,.84,-.05); u(d,cil(h,1.25,.05,.05),5,l); u(d,cil(h-vec3(0,.55,0),.80+.10*h.y,.55,.06),5,l); u(d,cil(h-vec3(0,.18,0),.85,.12,.04),3,l); u(d,torz(p-vec3(.36,.17,.98),.36,.05),73,l); u(d,smin(esf(q-vec3(.80,-.45,.25),.34),eli(p-vec3(0,-1.02,.40),vec3(.62,.42,.42)),.25),62,l); }
 else { float g=smax(eli(p-vec3(0,.14,-.12),vec3(1.03,1.06,.96)),-(p.y-.42-fl),.08); for(int i=0;i<5;i++){ float x=float(i)-2.; g=smin(g,cap2(p,vec3(x*.36,.85-.06*x*x,.15),vec3(x*.56,1.55-.13*x*x,.2),.30,.05),.12);} u(d,g*.85,23,l); }
 if(tipo==1||tipo==4){ u(d,torz(q-vec3(.36,.17,.98),.35,.035),73,l); u(d,cap(q,vec3(0,.2,1.02),vec3(.03,.2,1.02),.035),73,l); }
 int ro=tipo==8?74:tipo==9?75:tipo==10?35:tipo==11?30:(tipo==0||tipo==4)?4:tipo==1?27:tipo==2?22:tipo==3?3:tipo==6?35:33;
 u(d,cap(p,vec3(0,-.9,-.05),vec3(0,-1.3,-.05),.32),sk,l);
 if(tipo==2){ float r=mix(.72,1.30,smoothstep(-1.2,-3.6,p.y)); vec3 k=p-vec3(0,-2.4,-.05); float v=cil(k*vec3(1,1,1.25),r,1.25,.3)*.72; u(d,v,ro,l); u(d,smax(v-.05,abs(p.y+2.35)-.13,.05),3,l); }
 else { bool la=(tipo==0||tipo==4); float y0=la?-2.32:-2.15; u(d,caja(p-vec3(0,y0,-.05),vec3(.82,la?1.12:.95,.54),.42),ro,l);
  if(la){ u(d,caja(p-vec3(0,-1.72,.46),vec3(.24,.42,.07),.05),2,l); u(d,cap2(p,vec3(0,-1.42,.55),vec3(0,-1.98,.56),.07,.11),3,l); u(d,caja(p-vec3(0,-2.85,.49),vec3(.025,.55,.03),.02),71,l); u(d,caja(q-vec3(.44,-2.75,.47),vec3(.21,.20,.05),.04),36,l);
   if(tipo==0){ float st=min(cap(p,vec3(-.36,-1.22,.36),vec3(-.34,-2.0,.56),.055),min(cap(p,vec3(.36,-1.22,.36),vec3(.40,-1.85,.56),.055),torz(p-vec3(.40,-2.02,.54),.0,.17))); u(d,st,1,l); u(d,eli(p-vec3(.40,-2.03,.66),vec3(.13,.13,.08)),10,l); } }
  if(tipo==1){ u(d,caja(p-vec3(0,-1.70,.46),vec3(.22,.45,.06),.05),4,l); u(d,eli(q-vec3(.20,-1.50,.62),vec3(.20,.14,.09)),3,l); u(d,esf(p-vec3(0,-2.35,.50),.06),73,l); }
  if(tipo==8){ if(lf.z<.5){ float ca_=caja(p-vec3(0,-1.72,.46),vec3(.26+.12*(p.y+1.7),.44,.07),.05); u(d,ca_,4,l); u(d,cap2(p,vec3(0,-1.42,.56),vec3(0,-2.0,.57),.075,.12),3,l); u(d,caja(p-vec3(.52,-1.85,.49),vec3(.13,.08,.05),.03),4,l);} if(lf.x>.02){ vec3 k=p-vec3(0,-2.05,.02); k.xy=R(.75)*k.xy; u(d,caja(k,vec3(1.25*lf.x,.14,.60),.05),3,l); u(d,cilz(p-vec3(-.45,-1.75,.62),.17*lf.x,.05,.03),73,l);} }
  if(tipo==9){ u(d,caja(p-vec3(0,-1.72,.46),vec3(.22,.45,.06),.05),4,l); u(d,eli(q-vec3(.20,-1.46,.62),vec3(.20,.13,.09)),2,l); }
  if(tipo==10||tipo==11) u(d,min(esf(vec3(q.x-.2,p.y+1.75,p.z-.50),.075),esf(vec3(q.x-.2,p.y+2.2,p.z-.50),.075)),tipo==10?73:5,l);
  if(tipo==3||tipo==6||tipo==7||tipo==10) u(d,caja(p-vec3(0,-2.25,.06),vec3(.84,.13,.47),.1),4,l); }
 for(int i=0;i<2;i++){ float g=float(i)*2.-1.; if(g*p.x<-1.) continue; vec3 a=vec3(g*.66,-1.58,-.02),h=i==0?mi:md,k=codo_(a,h,g); vec3 w=mix(k,h,.80); u(d,smin(cap2(p,a,k,.29,.25),cap2(p,k,w,.25,.21),.08),ro,l); float ma=smin(esf(p-h,.235),cap(p-h,vec3(-g*.12,.06,.05),vec3(-g*.22,.20,.10),.075),.08); u(d,ma,sk,l); }
 for(int i=0;i<2;i++){ float g=float(i)*2.-1.; if(g*p.x<-.4&&e.z==0.) continue; float an=e.z==0.?0.:sin(e.z+float(i)*3.14159); float al=max(0.,an)*.45; vec3 a=vec3(g*.36,-3.,-.05),b=vec3(g*(.38+.05*abs(an)),-3.95+al,-.05+.35*an); u(d,cap(p,a,b,.25),tipo==2?12:tipo==1?27:tipo==8?74:tipo==9?75:1,l); u(d,eli(p-b-vec3(g*.04,-.15,.19),vec3(.30,.20,.46)),tipo==2?3:(tipo<5||tipo>7)?5:7,l); }
 return d*e.x*.95; }
float sala(vec3 p,float z){ float d=9e3; u(d,p.y+.03*vn(p*vec3(.35,1,1.5)),15,p); u(d,p.z-z-.06*vn(p*.8),16,p); u(d,caja(p-vec3(0,.35,z+.1),vec3(30,.40,.18),.08),17,p); return d; }

float tw(float y){ return 1.45*exp(-.62*y)+.07; }
float cuerpo_(vec3 q){ float y=clamp(q.y,0.,6.); float w=tw(y); float th=max(.36*exp(-.42*y),smoothstep(2.3,2.9,y)*w*.5); vec2 a=abs(abs(q.xz)-(w-th)); float d=max(a.x,a.y)-th; return d*.55; }
// la torre: 6.2 de alto por escala, con cara. tg: boca, miedo, mira x, desarme 0..1
float torre(vec3 p){ if(te.z<.02) return 1e3; p-=tp_; p.xy=R(-te.x)*p.xy; p/=te.z; float g=tg.w; float B=caja(p-vec3(0,3.1+g*.8,0),vec3(1.7+g*.4,3.4+g*1.2,1.7),.1); if(B>.4) return B*te.z; float d=9.; 
 for(int i=0;i<3;i++){ float f=float(i); vec3 q=p; q.y-=f*g*.85+g*.10*sin(t*9.+f*2.); q.xy=R(g*.13*sin(t*7.+f*2.))*q.xy; float y0=i==0?0.:i==1?1.42:2.92,y1=i==0?1.42:i==1?2.92:6.; float b=smax(cuerpo_(q),abs(q.y-(y0+y1)*.5)-(y1-y0)*.5,.03);
  u(d,b,81,q);
  if(i==0){ vec3 k=vec3(abs(q.x),q.y-.12,abs(q.z)); u(d,max(min(torz(k-vec3(0,0,tw(.75)-.03),.86,.075),torz(k.zyx-vec3(0,0,tw(.75)-.03),.86,.075)),-q.y),30,q); u(d,caja(q-vec3(0,1.38,0),vec3(.86,.11,.86),.04),30,q); for(int j=0;j<1;j++) u(d,caja(k-vec3(1.16,0.,1.16),vec3(.42,.14,.42),.05),36,q); }
  if(i==1){ u(d,caja(q-vec3(0,2.90,0),vec3(.46,.09,.46),.04),30,q); vec3 e=vec3(abs(q.x)-.30,q.y-2.34,q.z-.52); float s=sign(q.x); u(d,esf(e,.30),4,q); u(d,eli(e-vec3(tg.z*.12*s,-.02,.25),vec3(.12,.14,.07)*(1.-.35*tg.y)),5,q); u(d,esf(e-vec3(tg.z*.12*s-.04*s,.05,.31),.03),4,q); vec3 c=e-vec3(0,.40+.06*tg.y,.05); c.xy=R(.5*tg.y-.1)*c.xy; u(d,cap(c,vec3(-.18,0,0),vec3(.18,0,0),.05),5,q); vec3 b_=q-vec3(0,1.78,.66); if(tg.x<0.) b_.y+=.9*b_.x*b_.x-.05; else b_.y-=.5*b_.x*b_.x; u(d,eli(b_,vec3(.23,.05+.17*abs(tg.x),.10))*.8,5,q); }
  if(i==2){ u(d,caja(q-vec3(0,5.2,0),vec3(.24,.08,.24),.03),30,q); u(d,cap2(q,vec3(0,5.9,0),vec3(0,6.35,0),.07,.03),10,q); vec3 k=q-vec3(.28,6.22,0); k.y+=.05*sin(k.x*9.-t*9.); u(d,caja(k,vec3(.28,.17,.03),.02)*.8,k.x<-.09?1:k.x<.09?4:3,q); } }
 return d*te.z; }
float etiqueta(vec3 p,vec3 c,float a,float e){ if(e<.02) return 1e3; p-=c; p.xy=R(a)*p.xy; p/=e; float B=length(p-vec3(0,-.5,0))-1.2; if(B>.3) return B*e; float d=9.; u(d,cap(p,vec3(0),vec3(0,-.55,0),.03),4,p); vec3 q=p-vec3(0,-.88,0); u(d,caja(q,vec3(.75,.375,.05),.04),83,q); u(d,torz(q-vec3(0,.37,0),.07,.03),10,q); return d*e; }
float contrato(vec3 p){ if(vr.z<.02) return 1e3; p-=vp; p.xy=R(-vr.x)*p.xy; p/=vr.z; float B=caja(p,vec3(.9,1.2,.2),.05); if(B>.3) return B*vr.z; p.z+=.06*sin(p.x*3.+p.y*1.5); float d=9.; u(d,caja(p,vec3(.85,1.15,.045),.03)*.85,80,p); return d*vr.z; }
float pluma(vec3 p,vec3 c,float a,float e){ if(e<.02) return 1e3; p-=c; p.xy=R(a)*p.xy; p/=e; float d=9.; u(d,cap2(p,vec3(0),vec3(0,.28,0),.015,.10),73,p); u(d,cap2(p,vec3(0,.30,0),vec3(0,1.45,0),.13,.11),1,p); u(d,cil(p-vec3(0,.42,0),.145,.05,.02),30,p); u(d,cap(p,vec3(0,1.0,.13),vec3(0,1.42,.13),.03),30,p); return d*e; }
float billete(vec3 q){ if(length(q)>.7) return length(q)-.4; return caja(q,vec3(.32,.17,.03),.02); }
float lluvia(vec3 p,float vel,float z){ float d=9.; for(int i=0;i<10;i++){ float f=float(i); vec3 q=p-vec3(-2.3+4.6*fract(f*.618),6.6-6.4*fract(t*vel+f*.37),z+.6*sin(f*4.)); if(length(q)>.7){ d=min(d,length(q)-.4); continue; } q.xy=R(t*2.+f)*q.xy; q.yz=R(t*3.+f*2.)*q.yz; u(d,billete(q),86,q);} return d; }
float valija(vec3 p){ if(wr_.z<.02) return 1e3; p-=wp; p.xy=R(-wr_.x)*p.xy; p/=wr_.z; float B=length(p)-1.25; if(B>.3) return B*wr_.z; float d=9.; u(d,caja(p,vec3(.82,.55,.26),.10),9,p); vec3 q=vec3(abs(p.x),p.yz); u(d,caja(q-vec3(.48,0,0),vec3(.09,.57,.285),.05),30,p); u(d,max(torz(p-vec3(0,.58,0),.24,.06),-(p.y-.5)),5,p); u(d,caja(p-vec3(0,.38,.28),vec3(.12,.09,.05),.03),73,p); for(int i=0;i<3;i++){ vec3 k=p-vec3(-.45+.45*float(i),.57,.05); k.xy=R(.5*(float(i)-1.)+.8)*k.xy; u(d,billete(k),86,k);} return d*wr_.z; }
float diario(vec3 p,vec3 c,float a,float e){ p-=c; p.xy=R(a)*p.xy; p/=e; float B=caja(p,vec3(1.45,.95,.4),.05); if(B>.3) return B*e; p.z-=.16*abs(p.x)-.05; float d=9.; u(d,caja(p,vec3(1.4,.875,.045),.02)*.8,84,p); return d*e; }
float pez(vec3 p,vec3 c,float e,float gi,float bo){ if(e<.02) return 1e3; p-=c; float B=length(p)-2.2*e; if(B>.4) return B; p.xy=R(-gi)*p.xy; p/=e; vec3 l=p; float d=9.; float s=sin(t*11.);
 vec3 q=p; q.z+=.12*sin(p.x*2.-t*9.); u(d,smin(eli(q,vec3(1.05,.78,.55)),cap2(q,vec3(-.8,0,0),vec3(-1.25,0,0),.30,.14),.2),87,l); vec3 k=vec3(q.x+1.55,abs(q.y)-.30,q.z+.10*s); k.xy=R(.65)*k.xy; u(d,eli(k,vec3(.48,.20,.09)),7,l); k=q-vec3(-.1,.80,0); k.xy=R(.35)*k.xy; u(d,eli(k,vec3(.55,.28,.09)),7,l); k=q-vec3(-.15,-.22,.55); k.xy=R(.5+.4*s)*k.xy; u(d,eli(k-vec3(-.25,0,0),vec3(.36,.17,.08)),7,l);
 vec3 o_=p-vec3(.52,.27,.42); o_.x=abs(o_.x)-.23; u(d,esf(o_,.24),4,l); u(d,eli(o_-vec3(.02,0,.20),vec3(.11,.13,.06)),5,l); u(d,torz(o_-vec3(0,0,.14),.25,.035),30,l);
 vec3 b=p-vec3(.70,-.26,.42); u(d,eli(b,vec3(.20+.05*bo,.09+.17*bo,.14)),29,l); u(d,eli(b-vec3(0,0,.08),vec3(.13+.04*bo,.025+.14*bo,.10)),5,l); u(d,eli(vec3(abs(b.x)-.12,b.y-.17-.12*bo,b.z-.06),vec3(.14,.05,.06)),61,l); vec3 m=p-vec3(.25,-.70,.38); m.x=abs(m.x); u(d,eli(m-vec3(.17,0,0),vec3(.17,.13,.09)),2,l); return d*e*.85; }
float paris(vec3 p){ float d=9e3; u(d,p.y+.04*vn(p*2.),36,p); u(d,p.z+9.,82,p); for(int i=0;i<5;i++){ float f=float(i); vec3 q=p-vec3((f-2.)*2.35,1.3+.25*sin(f*4.),-6.2); if(abs(q.x)>1.6){ d=min(d,abs(q.x)-1.15); continue; } u(d,caja(q,vec3(1.12,1.35,.8),.06),85,q); vec3 k=q-vec3(0,1.65,0); u(d,caja(k*vec3(1.+.18*k.y,1,1),vec3(1.12,.42,.8),.10)*.85,i%2==0?1:27,q); u(d,caja(q-vec3(.55,2.2,0),vec3(.16,.32,.16),.04),24,q);} for(int i=0;i<3;i++){ float f=float(i); vec3 q=p-vec3(-2.6+2.6*f+.25*sin(t*.8+f),5.6-.8*mod(f,2.),-7.5); u(d,smin(eli(q,vec3(.8,.32,.3)),eli(q-vec3(.2,.25,0),vec3(.42,.35,.3)),.15),4,p);} return d; }
#define INI float d=9e3; int m; vec3 l;
#define YA m=M;l=L;
#define FINN M=m;L=l; return d;
#define LUS J(gente(p,gp,ge,8,ga,gz,gr))
#define OTRO(T) J(gente(p,hp,he,T,ha,hl_,hr_))
#define TERC(T) J(gente(p,kp,ke,T,ka,kl_,kr_))
