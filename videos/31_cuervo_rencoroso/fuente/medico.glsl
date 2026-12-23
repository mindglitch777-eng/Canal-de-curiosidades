// Piezas del video 24: gente con brazos articulados, la bacteria, el vaso, el ratón, el microscopio y demás.
// Personaje principal (g*) y segundo (h*): posición, (escala, giro, paso, -), (boca, enojo, mira x, mira y), mano izquierda y derecha en medidas propias (cabeza en 0, hombros en y=-1.55).
uniform vec3 gp,gz,gr,hp,hl_,hr_; uniform vec4 ge,ga,he,ha;
uniform float verde,cana; uniform vec3 f1,f2;                 // piel enferma, pelo canoso, colores del fondo
uniform vec3 vp; uniform vec4 vr;                             // vaso: posición, (giro, nivel, escala, -)
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m==50){ vec2 q=p.xy-a3.xy; float s=abs(fract(atan(q.x,q.y)*12./6.28318+a3.z)-.5); c=mix(f1,f2,smoothstep(.24,.26,s)); return true; }
 if(m==60){ c=mix(mix(vec3(.86,.38,.24),vec3(.80,.29,.19),vn(l*1.6)),vec3(.34,.55,.13),verde); return true; }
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
// tipo 0 médico, 1 experto, 2 esposa, 3 6 7 pacientes, 4 compañero
float gente(vec3 p,vec3 c,vec4 e,int tipo,vec4 pa,vec3 mi,vec3 md){ p-=c; float B=length(p-vec3(0,-1.6,0)*e.x)-3.7*e.x; if(B>.6) return B; p.xy=R(-e.y)*p.xy; p/=e.x; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); int sk=tipo==0?60:12;
 float ca=smin(eli(p,vec3(.95,1.05,.90)),eli(p-vec3(0,-.45,.12),vec3(.74,.62,.72)),.25); ca=smin(ca,esf(q-vec3(.97,-.08,0),.21),.10); u(d,ca,sk,l); u(d,eli(p-vec3(0,-.14,.95),vec3(.17,.19,.17)),13,l);
 vec3 f=q-vec3(.36,.17,.76); u(d,eli(f,vec3(.29,.32,.17)),4,l); vec3 pu=vec3(pa.z*.13*s,pa.w*.14,.15); u(d,eli(f-pu,vec3(.115,.13,.05)),5,l); u(d,esf(f-pu-vec3(-.035*s,.045,.045),.030),4,l);
 if(fract(t*.41+c.x*.23+float(tipo)*.31)<.05) u(d,eli(f,vec3(.31,.34,.215)),sk,l);
 int pe=(tipo==1||tipo==4)?62:tipo==3?5:tipo==7?23:61;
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
 else { float g=smax(eli(p-vec3(0,.14,-.12),vec3(1.03,1.06,.96)),-(p.y-.42-fl),.08); for(int i=0;i<5;i++){ float x=float(i)-2.; g=smin(g,cap2(p,vec3(x*.36,.85-.06*x*x,.15),vec3(x*.56,1.55-.13*x*x,.2),.30,.05),.12);} u(d,g*.85,23,l); }
 if(tipo==1||tipo==4){ u(d,torz(q-vec3(.36,.17,.98),.35,.035),73,l); u(d,cap(q,vec3(0,.2,1.02),vec3(.03,.2,1.02),.035),73,l); }
 int ro=(tipo==0||tipo==4)?4:tipo==1?27:tipo==2?22:tipo==3?3:tipo==6?35:33;
 u(d,cap(p,vec3(0,-.9,-.05),vec3(0,-1.3,-.05),.32),sk,l);
 if(tipo==2){ float r=mix(.72,1.30,smoothstep(-1.2,-3.6,p.y)); vec3 k=p-vec3(0,-2.4,-.05); float v=cil(k*vec3(1,1,1.25),r,1.25,.3)*.72; u(d,v,ro,l); u(d,smax(v-.05,abs(p.y+2.35)-.13,.05),3,l); }
 else { bool la=(tipo==0||tipo==4); float y0=la?-2.32:-2.15; u(d,caja(p-vec3(0,y0,-.05),vec3(.82,la?1.12:.95,.54),.42),ro,l);
  if(la){ u(d,caja(p-vec3(0,-1.72,.46),vec3(.24,.42,.07),.05),2,l); u(d,cap2(p,vec3(0,-1.42,.55),vec3(0,-1.98,.56),.07,.11),3,l); u(d,caja(p-vec3(0,-2.85,.49),vec3(.025,.55,.03),.02),71,l); u(d,caja(q-vec3(.44,-2.75,.47),vec3(.21,.20,.05),.04),36,l);
   if(tipo==0){ float st=min(cap(p,vec3(-.36,-1.22,.36),vec3(-.34,-2.0,.56),.055),min(cap(p,vec3(.36,-1.22,.36),vec3(.40,-1.85,.56),.055),torz(p-vec3(.40,-2.02,.54),.0,.17))); u(d,st,1,l); u(d,eli(p-vec3(.40,-2.03,.66),vec3(.13,.13,.08)),10,l); } }
  if(tipo==1){ u(d,caja(p-vec3(0,-1.70,.46),vec3(.22,.45,.06),.05),4,l); u(d,eli(q-vec3(.20,-1.50,.62),vec3(.20,.14,.09)),3,l); u(d,esf(p-vec3(0,-2.35,.50),.06),73,l); }
  if(tipo>2&&tipo!=4) u(d,caja(p-vec3(0,-2.25,.06),vec3(.84,.13,.47),.1),4,l); }
 for(int i=0;i<2;i++){ float g=float(i)*2.-1.; if(g*p.x<-1.) continue; vec3 a=vec3(g*.66,-1.58,-.02),h=i==0?mi:md,k=codo_(a,h,g); vec3 w=mix(k,h,.80); u(d,smin(cap2(p,a,k,.29,.25),cap2(p,k,w,.25,.21),.08),ro,l); float ma=smin(esf(p-h,.235),cap(p-h,vec3(-g*.12,.06,.05),vec3(-g*.22,.20,.10),.075),.08); u(d,ma,sk,l); }
 for(int i=0;i<2;i++){ float g=float(i)*2.-1.; if(g*p.x<-.4&&e.z==0.) continue; float an=e.z==0.?0.:sin(e.z+float(i)*3.14159); float al=max(0.,an)*.45; vec3 a=vec3(g*.36,-3.,-.05),b=vec3(g*(.38+.05*abs(an)),-3.95+al,-.05+.35*an); u(d,cap(p,a,b,.25),tipo==2?12:tipo==1?27:1,l); u(d,eli(p-b-vec3(g*.04,-.15,.19),vec3(.30,.20,.46)),tipo==2?3:tipo<5?9:7,l); }
 return d*e.x*.95; }
// bacteria: boca 0..1, enojo, tipo de lentes
float bicho(vec3 p,vec3 c,float e,float gi,float fa,vec3 g){ p-=c; float B=length(p)-2.1*e; if(e<.02) return 1e3; if(B>.3*e+.1) return B; p.xy=R(-gi)*p.xy; p/=e; vec3 l=p; float d=9.; float y=.20*sin(p.x*2.7+fa); vec3 q=p; q.y-=y;
 u(d,cap(q,vec3(-.80,0,0),vec3(.75,0,0),.42)*.82,63,q);
 for(int i=0;i<3;i++){ float k=float(i)-1.; vec3 w=p-vec3(-1.15,.20*sin(-3.1+fa)+k*.20,0); float h=smoothstep(0.,-.35,w.x); w.y-=k*.30*max(-w.x,0.)+.12*h*sin(w.x*7.+t*13.+k*2.); u(d,cap2(w,vec3(-.85,0,0),vec3(.1,0,0),.035,.075)*.65,7,l); }
 vec3 o_=p-vec3(.38,.22+.20*sin(1.03+fa),.30); vec3 z=vec3(abs(o_.x)-.21,o_.yz); u(d,esf(z,.215),4,l); vec3 k=o_; k.x=abs(k.x)-.21; u(d,eli(k-vec3(0,.0,.18),vec3(.105,.12,.065)),5,l); u(d,esf(k-vec3(-.03,.045,.235),.03),4,l);
 if(g.z>.5){ u(d,caja(k-vec3(0,0,.25),vec3(.20,.13,.05),.05),71,l); u(d,cap(o_,vec3(-.3,.08,.25),vec3(.3,.08,.25),.045),71,l); }
 else { vec3 w=k-vec3(0,.27,.06); w.xy=R(-.5*g.y+.2)*w.xy; u(d,cap(w,vec3(-.13,0,0),vec3(.13,0,0),.048),71,l); }
 vec3 b=o_-vec3(0,-.33,.10); if(g.x<.15) b.y-=1.1*b.x*b.x; u(d,eli(b,vec3(.17,.04+.12*g.x,.06)),5,l); if(g.x>.3) u(d,eli(b-vec3(0,-.06*g.x-.01,.03),vec3(.09,.05,.05)),29,l);
 return d*e*.95; }
float vaso(vec3 p){ if(vr.z<.02) return 1e3; p-=vp; float B=length(p)-1.05*vr.z; if(B>.4) return B; p.xy=R(-vr.x)*p.xy; p/=vr.z; float d=9.; float r=.50+.08*p.y;
 float c=max(cil(p,r,.75,.05),-cil(p-vec3(0,.12,0),r-.09,.75,.03)); c=max(c,-caja(p-vec3(0,.06,.6),vec3(.40,.60,.5),.12)); u(d,c*.9,65,p); u(d,tor(p-vec3(0,.74,0),.555,.045),65,p);
 float h=.70*vr.y; u(d,cil(p-vec3(0,-.62+h+.025*sin(p.x*7.+t*9.)*step(.05,vr.y),0),r-.10,max(h,.01),.04)*.9,64,p); int m=M; vec3 l=L;
 if(vr.y>.12) for(int i=0;i<3;i++){ float f=float(i); vec3 k=vec3(.17*sin(t*1.9+f*2.1),-.50+(.25+.42*f)*vr.y+.04*sin(t*4.+f*2.),.42); J(bicho(p,k,.17,.35*sin(t*3.+f),t*8.+f,vec3(.8,0,0))) }
 M=m;L=l; return d*vr.z; }
float llama(vec3 p,float e){ if(e<.03) return 1e3; p/=e; float B=length(p-vec3(0,.3,0))-1.4; if(B>.4) return B*e; float d=9.; p.x+=.10*sin(p.y*5.-t*14.)*smoothstep(0.,1.,p.y); float f=smin(esf(p,.42),cap2(p,vec3(0,.1,0),vec3(0,1.05+.12*sin(t*17.),0),.36,.03),.15); f=smin(f,cap2(p,vec3(-.25,-.05,0),vec3(-.44,.60+.12*sin(t*15.+2.),0),.24,.03),.1); f=smin(f,cap2(p,vec3(.25,-.05,0),vec3(.44,.52+.12*sin(t*13.+4.),0),.24,.03),.1); u(d,f*.8,66,p); u(d,cap2(p,vec3(0,-.12,.26),vec3(0,.35,.24),.22,.03),70,p); return d*e; }
float raton(vec3 p,vec3 c,float e,float br_){ p-=c; float B=length(p-vec3(0,.2,0)*e)-2.7*e; if(B>.5) return B; p/=e; float d=9.; vec3 q=vec3(abs(p.x),p.yz); vec3 l=p;
 u(d,smin(eli(p-vec3(0,-1.,0),vec3(.72,.85,.6)),eli(p,vec3(.72,.62,.62)),.2),69,l); u(d,eli(p-vec3(0,-1.05,.28),vec3(.48,.60,.38)),36,l);
 vec3 o_=q-vec3(.68,.66,-.05); u(d,eli(o_,vec3(.46,.48,.14)),69,l); u(d,eli(o_-vec3(0,0,.10),vec3(.32,.34,.08)),29,l);
 u(d,cap2(p,vec3(0,-.15,.45),vec3(0,-.18,.88),.32,.14),69,l); u(d,esf(p-vec3(0,-.15,1.02),.12),29,l); u(d,caja(p-vec3(0,-.46,.78),vec3(.10,.13,.04),.03),4,l);
 vec3 f=q-vec3(.27,.17,.52); u(d,eli(f,vec3(.20,.24,.13)),4,l); u(d,eli(f-vec3(-.03,0,.11),vec3(.09,.11,.05)),5,l); u(d,esf(f-vec3(-.05,.05,.16),.025),4,l); u(d,cap(f,vec3(-.16,.24,.05),vec3(.16,.33,.03),.05),71,l);
 vec3 k=vec3(1.30,-.72,.1),h=vec3(1.12,.10+.18*br_,.25); u(d,smin(smin(cap2(q,vec3(.55,-.62,0),k,.20,.27),cap2(q,k,h,.27,.15),.08),esf(q-vec3(.98,-.52,.1),.26),.12),69,l); u(d,esf(q-h,.20),29,l);
 u(d,eli(q-vec3(.38,-1.85,.2),vec3(.28,.16,.42)),29,l); vec3 w=p-vec3(.5,-1.6,-.4); w.y-=.35*sin(w.x*2.5+t*4.); u(d,cap2(w,vec3(0),vec3(1.7,.2,0),.12,.04)*.7,29,l); return d*e; }
float sala(vec3 p,float z){ float d=9e3; u(d,p.y+.03*vn(p*vec3(.35,1,1.5)),15,p); u(d,p.z-z-.06*vn(p*.8),16,p); u(d,caja(p-vec3(0,.35,z+.1),vec3(30,.40,.18),.08),17,p); return d; }
float cuadrito(vec3 p,vec2 b){ float d=9.; u(d,caja(p,vec3(b,.08),.05),30,p); u(d,caja(p-vec3(0,0,.05),vec3(b-.13,.08),.02),4,p); for(int i=0;i<3;i++) u(d,caja(p-vec3(0,(1.-float(i))*b.y*.42,.13),vec3(b.x*(i==0?.35:.62),.035,.03),.02),i==0?3:62,p); return d; }
#define BARRY J(gente(p,gp,ge,0,ga,gz,gr))
#define INI float d=9e3; int m; vec3 l;
#define YA m=M;l=L;
#define FINN M=m;L=l; return d;
