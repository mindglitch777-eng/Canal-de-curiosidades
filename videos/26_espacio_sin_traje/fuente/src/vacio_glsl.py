"""Piezas de plastilina del video 26: pibe en pijama que se hincha, técnico con casco y manguera, pulmones con cara, boca que hierve,
calorcitos, batería de oxígeno, cronómetro, claqueta, compuerta. Se apoya en espacio_glsl.py (astronautas, cabina, estrellas, planetas)."""
from espacio_glsl import BASE as _B
_COL = """
 if(m==70){ vec2 g=l.xy*1.9; g.x+=.5*mod(floor(g.y),2.); c=mix(vec3(.10,.48,.80),vec3(.92,.88,.76),smoothstep(.27,.22,length(fract(g)-.5))); return true; }
 if(m==71){ c=mix(vec3(.38,.02,.05),vec3(.80,.13,.17),smoothstep(-3.5,1.2,p.z)); return true; }
 if(m==72){ c=vec3(.62,.88,.95); br=2.4; hu=.15; return true; }
 if(m==73){ c=mix(vec3(.95,.38,.42),vec3(.86,.24,.32),vn(l*2.)); br=.9; return true; }
 if(m==74){ c=mix(vec3(.55,.82,.98),vec3(.86,.95,1.),vn(l*2.5)); br=2.2; hu=.3; return true; }
 if(m==75){ c=mix(vec3(.86,.38,.24),vec3(.80,.29,.19),vn(l*1.6)); c=mix(c,vec3(.38,.66,.92),uk.x); c=mix(c,vec3(.93,.20,.16),uk.y); return true; }
 if(m==76){ EM=.35; c=mix(vec3(1.,.70,.08),vec3(.98,.25,.03),smoothstep(-.2,.35,l.y)); return true; }
 if(m==77){ float w=fract((l.x+l.y)*1.5); c=w<.5?vec3(.02,.02,.04):vec3(.90,.86,.78); return true; }
 if(m==78){ float w=fract((l.x+l.y)*.9); c=w<.5?vec3(.05,.05,.08):vec3(.98,.62,.05); return true; }
 if(m==79){ c=mix(vec3(.95,.93,.90),vec3(.72,.74,.86),vn(l*3.)); EM=.2; return true; }
"""
V = _B.replace("bool pinta(", "uniform vec4 uh,uk; uniform vec3 hp,hm1,hm2; uniform mat3 hr_; uniform float he,hl,hw,hk; uniform vec4 hf;\nbool pinta(", 1).replace(" return false; }", _COL + " return false; }", 1) + """
float rayos(vec3 p,float z){ vec2 q=p.xy-a3.xy; float an=atan(q.x,q.y)*12./6.28318+a3.z; float s=abs(fract(an)-.5); float r=length(q); return (p.z-z-.22*smoothstep(.20,.30,s)*smoothstep(.2,1.5,r))*.7; }
#define GAJO(zz,c1,c2) { float g_=fract(atan(p.x-a3.x,p.y-a3.y)*12./6.28318+a3.z); u(d,rayos(p,zz),g_>.25&&g_<.75?c1:c2,p); }
// carita: ojos y boca sobre una pieza; g = mira x, mira y, boca (-1 triste, 0 a 1 abierta)
float cari(vec3 q,vec3 g){ float s=sign(q.x); vec3 k=vec3(abs(q.x)-.21,q.yz); float d=9.; u(d,eli(k,vec3(.19,.23,.12)),4,q); vec3 w=k-vec3(g.x*.08*s,g.y*.09,.09); u(d,eli(w,vec3(.085,.10,.05)),5,q); u(d,esf(w-vec3(-.03*s,.035,.035),.025),4,q);
 vec3 b=q-vec3(0,-.36,.02); if(g.z<0.){ b.y+=1.4*b.x*b.x; u(d,cap(b,vec3(-.15,0,0),vec3(.15,0,0),.04)*.7,5,q);} else { if(g.z<.2) b.y-=1.4*b.x*b.x; u(d,eli(b,vec3(.14,.04+.12*g.z,.07)),5,q);} return d; }
// el pibe en pijama. uf = boca, enojo, mira x, mira y ; uh = hinchado, cachetes, lengua, párpado cerrado ; uk = azul de frío, colorado, -, -
float vos(vec3 p){ if(ue<.02) return 1e3; p-=up; float H=uh.x; float B=length(p-ur*vec3(0,-1.5,0)*ue)-(4.1+.4*H)*ue; if(B>.6) return B; p=transpose(ur)*p/ue; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz);
 if(p.y>-1.9){ float K=uh.y; float ca=smin(eli(p,vec3(.95+.16*H,1.05,.90+.1*H)),eli(p-vec3(0,-.45,.12),vec3(.74+.35*H,.62+.12*H,.72+.15*H)),.25); ca=smin(ca,esf(q-vec3(.97+.14*H,-.08,0),.21),.10); if(K>.02) ca=smin(ca,esf(q-vec3(.50+.12*K,-.44,.40),.36+.24*K),.10); u(d,ca,75,l); u(d,eli(p-vec3(0,-.12,.97),vec3(.18,.18,.18)),13,l);
 vec3 f=q-vec3(.36,.20,.78); float gr=1.+.14*K; u(d,eli(f,vec3(.29,.32,.17)*gr),4,l); vec3 pu=vec3(uf.z*.13*s,uf.w*.14,.15*gr); u(d,eli(f-pu,vec3(.115,.13,.05)),5,l); u(d,esf(f-pu-vec3(-.035*s,.045,.045),.030),4,l);
 if(uh.w>.03){ float cas=eli(f,vec3(.32,.35,.235)*gr); u(d,smax(cas,-(f.y-mix(.36,-.27,uh.w)),.03),75,l); }
 vec3 ce=f-vec3(0,.45+.08*(1.-uf.y),.10); ce.xy=R(-.45*uf.y+.15)*ce.xy; u(d,cap2(ce,vec3(-.24,0,0),vec3(.24,0,0),.09,.06),9,l);
 if(K>.3){ vec3 b=p-vec3(0,-.52,.92); u(d,torz(b,.10,.075),29,l); u(d,eli(b,vec3(.10,.10,.05)),5,l); }
 else if(uf.x>=0.){ vec3 b=p-vec3(0,-.60,.80+.1*H); u(d,eli(b,vec3(.20+.10*uf.x,.05+.22*uf.x,.12)),5,l); if(uf.x>.3){ u(d,eli(b-vec3(0,-.11*uf.x-.02,.05),vec3(.15,.08,.085)),29,l); u(d,caja(b-vec3(0,.17*uf.x,.075),vec3(.15,.045,.04),.03),4,l);} }
 else { vec3 b=p-vec3(0,-.62,.85+.1*H); b.y-=-.9*b.x*b.x*(-uf.x)+.045*sin(b.x*22.); u(d,cap(b,vec3(-.26,0,0),vec3(.26,0,0),.045)*.7,5,l); }
 if(uh.z>.02) u(d,smin(cap2(p,vec3(0,-.66,.82),vec3(.06,-.80-.22*uh.z,1.02),.13,.15),esf(p-vec3(.06,-.82-.24*uh.z,1.02),.15),.08),29,l);
 u(d,smax(eli(p-vec3(0,.10,-.14),vec3(1.05+.16*H,1.08,.98)),p.y-.62+.0*p.z,.06)+max(0.,(p.z-.32)*.9),9,l);
 float y0=.62; vec3 g=p-vec3(0,y0,-.05); u(d,smin(smax(eli(g,vec3(1.02,.72,.98)),-g.y,.05),smin(cap2(p,vec3(.10,1.10,-.05),vec3(.75,1.72+.08*sin(t*4.),-.05),.50,.28),cap2(p,vec3(.75,1.72+.08*sin(t*4.),-.05),vec3(1.38,1.40+.16*sin(t*4.-.8),0.),.28,.13),.12),.2)*.85,abs(fract((l.x*.5+l.y)*2.2)-.5)<.25?3:4,l); u(d,tor(g*vec3(1,1,1.03),1.0,.15),4,l); u(d,esf(p-vec3(1.46,1.28+.16*sin(t*4.-.8),0),.23),30,l); }
 float to=smin(caja(p-vec3(0,-2.10,-.05),vec3(.80,.92,.54),.42),esf(q-vec3(.64,-1.62,-.05),.33),.15); if(H>.02) to=smin(to,eli(p-vec3(0,-2.20,0),vec3(.8+.95*H,.9+.42*H,.55+.85*H)),.2);
 float w=.14*H; for(int i=0;i<2;i++){ float g=i==0?1.:-1.; vec3 a=vec3((.76+.55*H)*g,-1.62,0),h=i==0?ua1:ua2; vec3 co=mix(a,h,.5)+vec3(.26*g,-.20,-.05); vec3 dr=normalize(h-co); to=smin(to,smin(cap(p,a,co,.26+w),cap(p,co,h-dr*.2,.23+w),.1),.06); float ma=esf(p-h,.25+.6*w); ma=smin(ma,cap(p,h,h+dr*.22+vec3(-.20*g,.14,.1),.10+.5*w),.06); u(d,ma,75,l); }
 vec3 kn=mix(vec3(.44+.25*H,-3.45,.10),vec3(.54,-2.95,.95),ul),fo=mix(vec3(.48+.45*H,-4.05,-.12),vec3(.62,-3.75,1.05),ul)+vec3(0,.05,.20)*sin(t*3.2+s*1.4); to=smin(to,smin(cap(q,vec3(.36+.2*H,-2.8,-.05),kn,.30+w),cap(q,kn,fo,.27+w),.1),.12); u(d,to,70,l);
 for(int i=0;i<3;i++) u(d,esf(p-vec3(0,-1.65-.42*float(i),.50+.85*H*(1.-.12*abs(float(i)-1.))),.085),30,l);
 vec3 z=q-fo-vec3(0,-.16,.16); u(d,eli(z,vec3(.32,.23,.46)),19,l); u(d,cap2(z,vec3(.10,.18,.12),vec3(.16,.52,.0),.09,.07),19,l); u(d,cap2(z,vec3(-.10,.18,.12),vec3(-.14,.52,.0),.09,.07),19,l);
 return d*ue*.95; }
// párpados y casco abierto para los astronautas de espacio_glsl
float extra(vec3 p,vec3 c,float e,mat3 r,float w,float k){ if(e<.02) return 1e3; p-=c; if(length(p)>2.2*e) return length(p)-1.7*e; p=transpose(r)*p/e; vec3 q=vec3(abs(p.x),p.yz); float d=9.;
 if(w>.03){ vec3 f=q-vec3(.36,.17,.76); u(d,smax(eli(f,vec3(.32,.35,.225)),-(f.y-mix(.36,-.27,w)),.03),12,p); }
 if(k>.5){ vec3 h=p-vec3(0,.10,.0); u(d,smax(abs(length(h)-1.46)-.07,h.z-.42,.05),4,p); u(d,torz(h-vec3(0,0,.42),1.40,.13),30,p); u(d,cilz(h.zyx-vec3(0,0,0),.30,1.58,.08),2,p); }
 return d*e; }
// suma una carita a la pieza d2 sin perder el color de las otras
#define CARI(E) { int m_=M; vec3 l_=L; float e_=(E); if(e_<d2) d2=e_; else { M=m_; L=l_; } }
#define VOS J(vos(p))
#define TEC J(astro(p,hp,he,hr_,hf,hm1,hm2,2,hl)) J(extra(p,hp,he,hr_,hw,hk))
#define RES J(astro(p,hp,he,hr_,hf,hm1,hm2,1,hl)) J(extra(p,hp,he,hr_,hw,hk))
float manguera(vec3 p,vec3 a,vec3 b,float s){ float d=9e3; vec3 m=(a+b)*.5+vec3(0,-s,.3),v=a; if(length(p-m)>length(a-b)+s+1.) return length(p-m)-length(a-b)-s; for(int i=1;i<=9;i++){ float f=float(i)/9.; vec3 w=mix(mix(a,m,f),mix(m,b,f),f); d=min(d,cap(p,v,w,.13)); v=w; } M=22; L=p; return d-.02*sin(length(p-a)*22.); }
float nube(vec3 p,vec3 a,vec3 dr,float n,float e){ float d=9e3; for(int i=0;i<12;i++){ float f=fract(t*1.5+float(i)/12.); vec3 c=a+dr*f+vec3(sin(float(i)*2.4),cos(float(i)*3.7),sin(float(i)*5.1)*.5)*f*e; float r=n*(.12+.34*f)*(1.-smoothstep(.65,1.,f)); if(r>.01) d=min(d,(esf(p-c,r))*.9);} M=79; L=p; return d; }
float claqueta(vec3 p,vec3 c,float e,float ab){ p-=c; if(length(p)>3.*e) return length(p)-2.5*e; p/=e; float d=9.; u(d,caja(p,vec3(1.5,1.0,.12),.08),5,p); for(int i=0;i<3;i++) u(d,caja(p-vec3(0,.35-.45*float(i),.12),vec3(1.2,.05,.04),.03),4,p); u(d,caja(p-vec3(0,1.18,0),vec3(1.5,.16,.13),.05),77,p); vec3 q=p-vec3(-1.45,1.40,0); q.xy=R(ab)*q.xy; u(d,caja(q-vec3(1.45,.10,0),vec3(1.5,.16,.13),.05),77,q); return d*e; }
float bateria(vec3 p,vec3 c,float e,float n){ p-=c; if(length(p)>3.*e) return length(p)-2.5*e; p/=e; float d=9.; float b=caja(p,vec3(.80,1.55,.35),.18); u(d,max(b,-caja(p-vec3(0,0,.35),vec3(.58,1.33,.25),.08)),4,p); u(d,cil(p-vec3(0,1.68,0),.32,.16,.06),10,p); u(d,caja(p,vec3(.7,1.4,.1),.05),5,p);
 for(int i=0;i<5;i++){ float y=-1.05+.525*float(i); float a=clamp(n-float(i),0.,1.); if(a>.05) u(d,caja(p-vec3(0,y,.22),vec3(.50*a,.21*a,.16),.09),n>3.?33:n>1.5?22:3,p);} return d*e; }
float reloj(vec3 p,vec3 c,float e,float a){ p-=c; if(length(p)>3.3*e) return length(p)-2.9*e; p/=e; float d=9.; float r=length(p.xy); u(d,cilz(p,2.0,.22,.08),4,p); u(d,torz(p,2.05,.26),3,p); u(d,cil(p-vec3(0,2.5,0),.26,.28,.06),10,p); u(d,cil(p-vec3(0,2.82,0),.42,.14,.06),30,p);
 float an=mod(atan(p.y,p.x)+.3142,.6283)-.3142; u(d,caja(vec3(r*cos(an)-1.58,r*sin(an),p.z-.22),vec3(.17,.05,.06),.03),5,p); vec3 q=p; q.xy=R(-a)*q.xy; u(d,cap2(q,vec3(0,-.3,.34),vec3(0,1.42,.34),.10,.05),3,p); u(d,esf(p-vec3(0,0,.34),.18),5,p); return d*e; }
"""
def esc(s): return V + "float escena(vec3 p){ float d=9e3; int m=0; vec3 l;" + s + " return d; }"
IN, OUT = " m=M;l=L; ", " M=m;L=l; "
NAVE = """ if(b1.y>.02){ vec3 q=p-b0.xyz; q.xy=R(b0.w)*q.xy; q/=b1.y; float B=length(q*vec3(.62,1,1))-2.; if(B>.6) d=min(d,B*b1.y); else { float d2=9.; u(d2,cil(q.yxz,1.05,1.25,.22),50,q); u(d2,cil(q.yxz-vec3(0,1.30,0),.62,.28,.10),10,q); u(d2,cil(q.yxz-vec3(0,-1.42,0),.72,.22,.06),9,q); for(int i=0;i<2;i++) u(d2,cil(q.yxz-vec3(0,i==0?-.95:.95,0),1.10,.10,.04),30,q); vec3 s=vec3(q.x,abs(q.y),q.z); u(d2,cap(s,vec3(0,1.,-.2),vec3(0,1.6,-.2),.08),4,q); u(d2,caja(s-vec3(0,2.15,-.2),vec3(.62,.62,.06),.04),63,q); u(d2,torz(q-vec3(0,0,.98),.66,.13),3,q); u(d2,cilz(q-vec3(0,0,1.0),.62,.06,.02),65,q); d2*=b1.y; J(d2) } } """
FUEGO = """ if(b2.x>.02) for(int i=0;i<26;i++){ float f=float(i); vec3 n=normalize(vec3(sin(f*2.4),cos(f*1.7+.3),.55*sin(f*3.9)+.35)); float a=b2.x; float d2=9.; u(d2,esf(p-b3.xyz-n*a*(2.0+.9*fract(f*.37)),b2.y*(.55+.4*fract(f*.61)))*.9,61,vec3(fract(f*.29)*1.1)); J(d2) } """
S_ESP = esc("d=espacio(p);" + IN + "J(bola(p,vec3(-1.6,-7.9,-4.2),7.4)) " + NAVE + "VOS" + OUT)
S_ERR = esc("GAJO(-3.,3,24)" + IN + "VOS" + OUT)
S_PULM = esc("GAJO(-3.2,27,1)" + IN + """ { float d2=9.; vec3 q=vec3(abs(p.x),p.yz); float s=sign(p.x); float I=b0.x,X=b0.y; u(d2,cap(p,vec3(0,3.55,-.2),vec3(0,6.5,-.2),.30),36,p); u(d2,smax(cap(p,vec3(0,3.55,-.2),vec3(0,6.5,-.2),.35),abs(mod(p.y,.5)-.25)-.09,.05),4,p); u(d2,cap(q,vec3(0,3.55,-.2),vec3(.75,3.05,-.2),.22),36,p);
  if(X<.5){ float e=.86+.52*I; vec3 k=q-vec3(.20+.86*e,2.15+.1*I,0); float lu=smin(eli(k-vec3(0,-.25*e,0),vec3(.82,.98,.62)*e),eli(k-vec3(-.12*e,.55*e,0),vec3(.52,.75,.50)*e),.35); u(d2,lu*.9,73,p); vec3 c=vec3(p.x-s*(.20+.86*e),p.y-2.25,p.z-.60*e); CARI(cari(c/1.25,vec3(-s*b0.w,.3,I>.5?.9:.1))*1.25) }
  else { vec3 k=q-vec3(.95,1.95,0); k.x+=.10*sin(k.y*5.+t*6.); float lu=smin(eli(k-vec3(0,-.35,0),vec3(.62,.62,.35)),eli(k-vec3(-.1,.45,0),vec3(.32,.62,.30)),.25); u(d2,lu*.8,73,p); vec3 c=vec3(p.x-s*.95,p.y-1.85,p.z-.34); CARI(cari(c,vec3(0,-.6,-1.))) vec3 b=k-vec3(.12,.62,.32); for(int i=0;i<2;i++){ vec3 w=b; w.xy=R(i==0?.75:-.75)*w.xy; u(d2,caja(w,vec3(.36,.11,.07),.05),21,w);} 
   for(int i=0;i<14;i++){ float f=float(i); vec3 n=vec3(sin(f*2.4)*3.2,1.6*cos(f*1.7)+2.*b0.z*(1.-1.6*b0.z),1.+sin(f*3.1)); float r=.20*(1.-b0.z)*(.6+.5*fract(f*.37)); if(r>.01) u(d2,esf(p-vec3(s*0.,2.3,.4)-n*b0.z,r),i%3==0?22:73,p);} }
  J(d2) }""" + OUT)
S_CINE = esc("GAJO(-3.6,1,27) for(int i=0;i<2;i++){ float x=i==0?-2.75:2.75; vec3 q=p-vec3(x,0,-1.6); u(d,max(caja(q,vec3(.42,20.,.12),.05),-caja(vec3(q.x,mod(q.y+t*4.,.9)-.45,q.z),vec3(.20,.24,.5),.08)),5,p); }" + IN + "VOS " + FUEGO + "if(b0.w>.02) J(claqueta(p,b0.xyz,b0.w,b1.x))" + OUT)
S_GLOBO = esc("d=espacio(p);" + IN + "J(bola(p,vec3(2.6,6.0,-8.),1.1)) VOS RES if(b1.x>.5){ float d2=9.; vec3 a=b0.xyz,b=hp+he*hm1; vec3 q=p; q.y+=.16*sin(p.x*7.+t*5.)*smoothstep(0.,.3,min(a.y-p.y,p.y-b.y)); u(d2,cap(q,a,b,.045)*.7,4,p); J(d2) }" + OUT)
S_FRIO = esc("d=espacio(p);" + IN + """VOS { float d2=9.; vec3 c=up-vec3(0,1.25,0);
  if(b0.x>0.){ if(b0.y<=0.){ vec3 q=p-vec3(0,-.1,0); for(int i=0;i<7;i++){ float f=float(i); vec3 a=up+ue*(i<4?vec3((i<2?-1.:1.)*(.70+.27*mod(f,2.)),.50,.62-.3*mod(f,2.)):i==4?vec3(0,-.26,1.08):vec3(f<5.5?-.26:.26,-.95,.62)); u(d2,cap2(q,a,a-vec3(0,ue*(i==4?.24:i>4?.30:.45+.35*fract(f*.6)),0),.12,.02),74,p);} u(d2,smax(caja(p-up-vec3(0,-3.25,0)*ue,vec3(1.35,1.15,1.05)*ue,.12),-esf(p-up-ue*vec3(.9,-2.0,1.2),.4*ue),.05),74,p); }
   else for(int i=0;i<16;i++){ float f=float(i); vec3 n=vec3(sin(f*2.4)*3.4,2.6*cos(f*1.9),1.2+sin(f*3.1)); float r=.34*(1.-b0.y)*(.6+.6*fract(f*.37)); if(r>.01){ vec3 q=p-c-vec3(0,-.6,.3)-n*b0.y; q.xy=R(f+b0.y*5.)*q.xy; u(d2,caja(q,vec3(r,r*.7,r*.6),.05),74,p);} } }
  J(d2) d2=9e2; if(b1.x>.02) for(int i=0;i<7;i++){ float f=float(i)/7.; float a=f*6.28318+t*.55; float r=1.0+.16*abs(sin(t*6.+f*20.)); vec3 k=c+vec3(sin(a)*1.72*r,cos(a)*2.45*r,.75); vec3 q=(p-k)/(.42*b1.x); if(length(q)<2.){ d2=9.; u(d2,smin(esf(q,.62),cap2(q,vec3(0,.3,0),vec3(.10*sin(t*9.+f*9.),1.02,0),.34,.04),.2),76,q); CARI(cari((q-vec3(0,0,.58))/1.05,vec3(sin(t*4.+f*9.),.2,-1.))) d2*=.42*b1.x*.9; J(d2) } else d=min(d,(length(q)-1.5)*.42*b1.x); d2=9e2; }
  J(d2) }""" + OUT)
S_OXI = esc("GAJO(-3.,1,27)" + IN + "VOS J(bateria(p,b0.xyz,.95,b0.w))" + OUT)
S_REL = esc("GAJO(-3.4,2,1)" + IN + "J(reloj(p,vec3(0,3.0,-1.1),1.0,b0.x)) VOS" + OUT)
S_BOCA = esc("""u(d,smax(-eli(p-vec3(0,2.5,-.6),vec3(3.6,3.7,3.6)),p.z-1.2,.3)*.8,71,p); { vec3 q=p-vec3(0,-.35,-.1); float g=eli(q,vec3(2.5,1.75,2.7)); g+=.16*exp(-q.x*q.x*18.)*smoothstep(-.5,1.,q.y)-.03*sin(p.x*9.)*sin(p.z*9.); u(d,g*.8,29,p); }
 for(int i=0;i<6;i++){ float x=float(i)-2.5; u(d,caja(p-vec3(x*.80,5.35-.05*x*x,1.0-.10*x*x),vec3(.38,.62,.24),.17),4,p); } u(d,smin(cap(p,vec3(-3.,5.7,1.0),vec3(0,6.2,1.3),.42),cap(p,vec3(3.,5.7,1.0),vec3(0,6.2,1.3),.42),.2),29,p);""" + IN + """{ float d2=9.; vec3 q=p-vec3(.10*sin(t*7.),0,0); u(d2,smin(cap2(q,vec3(0,5.8,-1.9),vec3(0,4.2,-1.7),.30,.30),esf(q-vec3(0,3.75,-1.6),.58),.25),73,p); CARI(cari((q-vec3(0,3.80,-1.05))/1.1,vec3(sin(t*5.),-1.,.9))*1.1) J(d2) }
 { float d2=9.; u(d2,eli(p-vec3(0,1.20,.55),vec3(1.75,.30,1.15))-.04*sin(p.x*6.+t*13.)*sin(p.z*5.+t*9.),72,p); for(int i=0;i<16;i++){ float f=float(i); float k=fract(t*(1.1+.5*fract(f*.37))+f*.317); float x=1.45*sin(f*2.4+floor(t*(1.1+.5*fract(f*.37))+f*.317)); vec3 c=vec3(x,1.25+b0.x*k*(1.1+1.2*fract(f*.61)),.7+.6*sin(f*3.7)); float r=(.12+.30*k)*(1.-smoothstep(.90,1.,k))*b0.x; if(r>.02) u(d2,esf(p-c,r),72,p); } d2*=.8; J(d2) }""" + OUT)
S_UNO = esc("GAJO(-3.2,2,35) u(d,p.y+.25+.02*vn(p*3.),1,p);" + IN + "VOS TEC { float d2=9.; if(b0.x>.02) for(int i=0;i<2;i++){ vec3 q=p-vec3(i==0?-1.75:1.75,3.3,.3); q.x*=i==0?1.:-1.; q.x-=.18*sin(t*12.); u(d2,caja(q-vec3(-.35,0,0),vec3(.42,.16,.14),.06),30,p); vec2 k=q.xy-vec2(.55,0); u(d2,max(max(k.x*.5+abs(k.y)*.86,-k.x-.6)-.0,abs(q.z)-.14)*.9-.04,30,p);} J(d2) }" + OUT)
S_CAM = esc("d=cabina(p,vec3(0,90,-3.45)); { vec3 q=p-vec3(0,2.9,-3.2); u(d,torz(q,2.9,.30),10,p); float r=length(q.xy); float an=mod(atan(q.y,q.x)+.2618,.5236)-.2618; u(d,esf(vec3(r*cos(an)-2.9,r*sin(an),q.z-.30),.12),30,p); u(d,caja(p-vec3(2.2,4.0,-1.9),vec3(.55,.55,.5),.12),3,p); u(d,cilz(p-vec3(2.2,4.0,-1.4),.36,.08,.03),4,p); vec3 g=p-vec3(2.2,4.0,-1.28); g.xy=R(-b0.x)*g.xy; u(d,cap(g,vec3(0,-.05,0),vec3(0,.28,0),.045),5,p); }" + IN + "TEC J(manguera(p,vec3(2.2,3.45,-1.6),b1.xyz,b1.w)) if(b0.y>.02) J(nube(p,b2.xyz,b3.xyz,b0.y,b2.w))" + OUT)
S_COM = esc("GAJO(-3.2,7,22)" + IN + """TEC { float d2=9.; u(d2,caja(p-vec3(0,.55,1.1),vec3(4.,.16,1.25),.08),15,p.zyx*1.); u(d2,caja(p-vec3(0,.40,2.38),vec3(4.,.35,.06),.05),4,p); vec3 q=p-vec3(-.15,.80,1.45); u(d2,cil(q,1.35,.07,.05),4,p); u(d2,tor(q-vec3(0,.05,0),1.3,.08),35,p); vec3 k=q-vec3(-.35,.20,.05); u(d2,(eli(k,vec3(.82,.17,.58))-.03*vn(p*9.))*.8,21,p); for(int i=0;i<9;i++){ float f=float(i); vec3 w=q-vec3(.72+.22*sin(f*2.4),.16+.055*f*.6,.05+.38*cos(f*1.9)); w.xz=R(f*1.3)*w.xz; w.xy=R(.25*sin(f))*w.xy; u(d2,caja(w,vec3(.34,.07,.07),.03),22,p);} 
  vec3 h=hp+he*hm2; u(d2,cap(p,h+vec3(0,-.25,.1),h+vec3(.12,.62,.15),.05),10,p); u(d2,caja(p-h-vec3(.14,.75,.15),vec3(.20,.16,.08),.05),21,p); J(d2) }""" + OUT)
S_RES = esc("d=espacio(p);" + IN + "J(bola(p,vec3(1.8,-7.7,-4.2),7.2)) " + NAVE + "VOS RES if(b0.x>-90.&&b3.w>.02) J(nube(p,b2.xyz,b3.xyz,b3.w,b2.w))" + OUT)
S_PUER = esc("d=cabina(p,vec3(0,90,0)); { vec3 q=p-vec3(0,2.75,-3.5); float h=caja(q,vec3(1.45,2.45,30.),.6); d=max(d,-h); u(d,max(abs(caja(q,vec3(1.6,2.6,3.),.7))-.20,abs(q.z-.1)-.32),30,p); vec3 w=q-vec3(3.3*b0.x,0,-.35); u(d,max(caja(w,vec3(1.62,2.6,.14),.3),q.x-1.6-9.*b0.x),78,w); } " + IN + "{float e=espacio(p); if(e<d){d=e;m=M;l=L;}} J(bola(p,vec3(.9,-3.6,-9.),4.0)) VOS { float d2=9.; for(int i=0;i<3;i++){ float f=float(i); vec3 c=b1.xyz+vec3(-1.6+1.5*f,sin(f*4.)*.8,0); c=mix(c,vec3(0,2.9,-8.),b1.w*(.8+.2*fract(f*.6))); vec3 q=p-c; q.xy=R(t*3.+f*2.)*q.xy; q.xz=R(t*2.+f)*q.xz; if(i==0) u(d2,smin(cil(q,.24,.28,.06),torz(q-vec3(.28,0,0),.16,.06),.05),4,p); else if(i==1) u(d2,caja(q,vec3(.36,.46,.07),.05),2,p); else u(d2,smin(cap(q,vec3(0,.35,0),vec3(0,-.1,0),.15),cap(q,vec3(0,-.12,0),vec3(.28,-.2,.05),.15),.08),22,p); } J(d2) }" + OUT)
