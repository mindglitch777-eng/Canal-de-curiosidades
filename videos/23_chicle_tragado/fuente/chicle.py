"""Video 23: ¿qué pasa si te tragás un chicle? En plastilina. Ver plm.py para los modos."""
from plm import *
VEL = 1.15; VOZ, T, F, FIN = motor.encadena("chicle", VEL, .12)
# golpes dentro de cada frase (silencios medidos en la grabación)
PLAF = T[3] + 1.50; FRUT = T[4] + 1.12; NIENT = T[5] + .80; NO = T[6] + 1.68; HASTA = T[7] + 1.44; LENTO = T[8] + 2.45; HOLA = T[9] + .97; NO2 = T[10] + .78; PEOR = T[10] + 1.35; TODO = T[11] + 2.0; BOLA = T[12] + .88; TAPA = T[12] + 2.08; DIARIO = T[14] + 1.56; CUENTO = T[15] + 1.13

# ---------- piezas comunes: colores, el chicle y sus amigos ----------
COMUN = RAYOS + """
uniform vec4 g0,g1,g2,g3,b0,b1; uniform vec3 pa1,pa2; uniform float bata;
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m==50){ br=1.1; c=mix(vec3(.98,.20,.46),vec3(.93,.56,.60),g3.x)*(.93+.14*vn(l*3.)); return true; }
 if(m==51){ vec2 q=p.xy-a3.xy; float s=abs(fract(atan(q.x,q.y)*12./6.28318+a3.z)-.5); c=mix(pa1,pa2,smoothstep(.24,.26,s)); return true; }
 if(m==52){ br=1.6; hu=.5; c=mix(vec3(.20,.045,.34),vec3(.34,.07,.42),vn(l*1.6)); return true; }          // tejido por dentro
 if(m==53){ br=2.; hu=.3; c=mix(vec3(.30,.72,.02),vec3(.62,.92,.06),vn(l*1.2+vec3(0,t*.6,0))); EM=.30; return true; } // ácido
 if(m==54){ br=.8; c=vec3(.95,.93,.92); return true; }                                                      // azúcar
 if(m==55){ br=1.; c=vec3(.88,.03,.06); vec2 k=vec2(atan(l.x,l.z)*2.2,l.y*4.5); k.x+=.5*mod(floor(k.y),2.); if(length((fract(k)-.5)*vec2(1.,.8))<.17) c=vec3(1.,.80,.25); return true; }
 if(m==56){ br=.5; hu=.2; c=mix(vec3(.78,.40,.08),vec3(.96,.62,.18),vn(l*7.)); return true; }               // milanesa
 if(m==57){ br=1.3; c=mix(vec3(.90,.32,.16),vec3(.82,.22,.14),vn(l*1.3)); return true; }                    // músculo por fuera
 if(m==58){ vec2 g=l.xy*1.05; g.x+=.5*mod(floor(g.y),2.); vec2 f=abs(fract(g)-.5); c=max(f.x,f.y)>.46?vec3(.75,.85,.86):vec3(.16,.60,.66)*(.9+.2*h1(vec3(floor(g),1.))); br=1.2; hu=.3; return true; }
 if(m==59){ br=1.8; hu=.3; c=vec3(.93,.93,.92); return true; }                                             // loza
 if(m==60){ float s=step(.5,fract(atan(l.x,l.z)*8./6.2832)); c=mix(vec3(.90,.05,.08),vec3(.95,.92,.88),s); br=1.; return true; } // flotador
 if(m==61){ EM=.55; c=mix(vec3(.24,.03,.16),vec3(.60,.12,.20),smoothstep(5.,0.,length(l.xy-vec2(0,2.6)))); return true; }
 if(m==27&&bata>.5){ c=vec3(.90,.93,.95); return true; } if(m==30&&bata>.5&&l.y<-1.){ c=vec3(.05,.55,.60); return true; }
 return false; }
void ojos(inout float d,vec3 p,float s,float r,vec2 mi){ vec3 q=vec3(abs(p.x)-s,p.yz); float k=sign(p.x); u(d,esf(q,r),4,p); vec3 dir=normalize(vec3(mi.x*.8*k,mi.y*.8,1.)); u(d,eli(q-dir*r*.80,vec3(.52,.58,.40)*r),5,p); u(d,esf(q-dir*r*.98-vec3(-.2*k,.24,.12)*r,.17*r),4,p); }
// bolita de chicle simple, con ojos
float chiq(vec3 p,vec3 c,float e,float g,vec2 mi){ p-=c; float B=length(p)-1.35*e; if(B>.4) return B; p.xy=R(-g)*p.xy; p/=e; float d=9.; float f=smin(eli(p,vec3(1.,.86,.85)),min(esf(p-vec3(.55,.42,.1),.50),esf(p-vec3(-.6,-.25,.15),.52)),.35); u(d,f,50,p); ojos(d,p-vec3(0,.22,.72),.31,.30,mi); vec3 b=p-vec3(0,-.30,.86); u(d,eli(b,vec3(.17,.13,.10)),5,p); return d*e; }
// el protagonista: o apoyo de los pies, e escala, gi giro, fa (boca -1..1, enojo, mira x, mira y), br (brazo izq, brazo der, paso, lentes), es estirón
float chi(vec3 p,vec3 o,float e,float gi,vec4 fa,vec4 bz,float es){ if(e<.02) return 1e3; p-=o; float B=length(p-vec3(0,1.1*e*es,0))-(1.55+.6*max(es-1.,0.))*e; if(B>.6) return B; vec3 pv=vec3(0,1.*e,0); p-=pv; p.xy=R(-gi)*p.xy; p+=pv; p/=e; float d=9.; float an=1./sqrt(es); vec3 k=vec3(p.x/an,p.y/es,p.z/an); float s=sign(p.x);
 vec3 c=k-vec3(0,1.05,0); float f=smin(eli(c,vec3(.80,.74,.60)),eli(c-vec3(.30,.42,-.02),vec3(.46,.42,.42)),.30); f=smin(f,eli(c-vec3(-.42,-.28,.02),vec3(.52,.44,.50)),.28); f=smin(f,eli(c-vec3(.40,-.32,.02),vec3(.46,.40,.46)),.28); f=smin(f,esf(c-vec3(-.40,.52,0),.26),.25);
 f+=.018*sin(c.x*7.+c.y*4.)*sin(c.y*6.-c.x*3.); u(d,f*min(an,1./max(1.,.0001))*.9,50,k);
 vec3 q=vec3(abs(c.x),c.yz); 
 vec3 oj=q-vec3(.29,.20,.50); float r=.29; u(d,esf(oj,r)*an,4,c); vec3 dir=normalize(vec3(fa.z*.75*s,fa.w*.75,1.)); u(d,eli(oj-dir*.225,vec3(.145,.165,.115))*an,5,c); u(d,esf(oj-dir*.28-vec3(-.055*s,.07,.04),.048)*an,4,c);
 vec3 ce=oj-vec3(0,.37+.05*(1.-fa.y),.12); ce.xy=R(-.5*fa.y+.18)*ce.xy; u(d,cap2(ce,vec3(-.20,0,0),vec3(.20,0,0),.065,.045)*an,24,c);
 u(d,eli(q-vec3(.62,-.10,.42),vec3(.13,.09,.09))*an,3,c);
 if(fa.x>=.1){ vec3 b=c-vec3(0,-.24,.57); u(d,eli(b,vec3(.17+.10*fa.x,.05+.20*fa.x,.10))*an*.9,5,c); u(d,eli(b-vec3(0,-.10*fa.x-.02,.05),vec3(.13,.03+.05*fa.x,.07))*an,29,c); if(fa.x>.4) u(d,caja(b-vec3(0,.15*fa.x,.06),vec3(.13,.035,.035),.025)*an,4,c); }
 else { vec3 b=c-vec3(0,-.22,.60); float w=fa.x<0.?-1.:1.; b.y-=w>0.?1.5*b.x*b.x-.05:-1.1*b.x*b.x+.03*sin(b.x*24.); u(d,cap(b,vec3(-.22,0,0),vec3(.22,0,0),.042)*.7*an,5,c); }
 if(bz.w>.02){ vec3 g=oj-vec3(0,1.2*(1.-bz.w),.33); u(d,caja(g,vec3(.335,.27,.08),.10)*an,31,g); u(d,cap(q,vec3(0,.24+1.2*(1.-bz.w),.86),vec3(.2,.24+1.2*(1.-bz.w),.86),.045)*an,31,vec3(9)); }
 float a=s<0.?bz.x:bz.y; vec3 h=q-vec3(.72,-.10,.05); vec3 co=vec3(cos(a*.7-.5),sin(a*.7-.5),.25)*.42, mn=co+vec3(cos(a),sin(a),.35)*.42; u(d,smin(cap(h,vec3(-.1,0,0),co,.105),cap(h,co,mn,.095),.06)*an,50,c); vec3 z=h-mn; vec3 v=normalize(vec3(cos(a),sin(a),.35)); u(d,smin(esf(z,.165),min(cap(z,vec3(0),v*.26+vec3(-.10,.05,0),.07),cap(z,vec3(0),v*.26+vec3(.08,-.04,0),.07)),.06)*an,4,c); 
 vec3 y=vec3(abs(p.x),p.yz); float pp=bz.z==0.?0.:max(0.,sin(bz.z+s*1.57))*.24; u(d,cap(y,vec3(.30,.55*es,0),vec3(.33,.16+pp,.05),.12),50,c); u(d,eli(y-vec3(.35,.12+pp,.14),vec3(.20,.13,.30)),7,c);
 return d*e; }
float chi1(vec3 p){ return chi(p,g0.xyz,g0.w,g3.y,g1,g2,max(g3.z,.3)); }
// persona con la ventanita en la panza: c cabeza, e escala
float panza(vec3 p,vec3 c,float e,vec4 fa,float ba){ float d=9e3; int m=M; vec3 l=L; J(persona(p,c,e,0.,0,fa,1.)) vec3 q=(p-c)/e; if(length(q-vec3(0,-2.1,.5))<1.8){ float D=9.; u(D,torz(q-vec3(0,-2.12,.56),.70,.11),30,vec3(0)); u(D,cilz(q-vec3(0,-2.12,.46),.70,.10,.03),52,q*2.); D*=e; J(D) } if(ba>.02){ float D=9.; vec3 b=q-vec3(0,-1.05,.62); if(length(b)<2.){ float x=abs(b.x); float g=eli(b,vec3(.72,.55*ba+.05,.30)); g=smin(g,cap2(b,vec3(0,-.1,0),vec3(.05,-1.05*ba,.1),.32,.06),.2); g=smax(g,-eli(b-vec3(0,.46,.2),vec3(.36,.26,.4)),.05); u(D,g*.8,23,b);} D*=e; J(D) } M=m;L=l; return d; }
"""
BOCA = COMUN + """
float escena(vec3 p){ float d=9e3; u(d,rayos(p,-3.4),51,p); int m=M; vec3 l=L; J(persona(p,vec3(0,2.75,0),1.70,a0.x,0,a1,1.)) if(a0.y>.02){ float D=9.; u(D,eli(p-vec3(0,2.75-1.70*a0.z,.62),vec3(.62,.52,.5)*a0.y),12,p); J(D) } M=m;L=l;
 if(a0.w>.5){ float D=9.; vec3 b=p-vec3(0,1.70,1.36); D=eli(b,vec3(.80,.72,.30)); if(D<d){d=D;m=5;l=p;} M=m;L=l; u(d,eli(b-vec3(0,-.50,.12),vec3(.50,.30,.32)),29,p); u(d,caja(b-vec3(0,.33,.20),vec3(.40,.10,.09),.07),4,p); }
 m=M;l=L; J(chi1(p)) M=m;L=l; return d; }"""
VENTANA = COMUN + """
float escena(vec3 p){ float d=9e3; u(d,rayos(p,-2.8),51,p); u(d,p.y+.04*vn(p*2.),27,p); int m=M; vec3 l=L; J(panza(p,vec3(0,4.3*a0.x+.02,-.2),a0.x,a1,a0.y)) J(chi1(p)) M=m;L=l; return d; }"""
TOBO = COMUN + """
float escena(vec3 p){ float d=9e3; u(d,p.z+26.,61,p); vec3 q=p; float w=p.z*.35+a0.x*.35; q.x-=.75*sin(w)*smoothstep(3.,-6.,p.z); q.y-=2.3-.012*p.z*p.z*step(p.z,0.); float z=p.z-a0.x*1.; float r=length(q.xy); float f=max(abs(r-2.15-.10*sin(z*2.6))-.28,q.y-.55-.2*sin(z*1.3)); u(d,f*.7,52,vec3(p.xy,z)); float zz=mod(z,3.4)-1.7; u(d,length(vec2(r-2.35,zz))*.8-.26,57,vec3(q.xy,z));
 for(int i=0;i<4;i++){ float s=float(i); vec3 c=vec3(sin(s*2.2)*1.1,1.0+.5*s,mod(a0.x*1.3+s*4.3,17.)-13.); c.x+=.75*sin(c.z*.35+a0.x*.35)*smoothstep(3.,-6.,c.z); u(d,eli(p-c,vec3(.13,.13,.34)),35,p); }
 int m=M; vec3 l=L; J(chi1(p)) M=m;L=l; return d; }"""
ESTO = COMUN + """
float ola(vec3 p){ return .42+.07*sin(p.x*2.1+t*3.)+.06*sin(p.x*1.1-p.z*1.7+t*2.1)+a0.z*.55*exp(-pow((length(p.xz-vec2(a0.y,.4))-a0.x*4.5)*1.6,2.)); }
float escena(vec3 p){ float d=9e3; int m; vec3 l; float pl=.16*abs(sin(p.x*1.9+.5*sin(p.y*1.3))); float ap=.10*sin(t*2.4); u(d,(p.z+3.3-pl*1.8+.10*p.y*0.)*.75,52,p); vec3 q=vec3(abs(p.x+.0),p.yz); float bo=2.95+ap-.55*smoothstep(3.6,6.6,p.y)+.18*sin(p.y*2.6); u(d,max((bo-q.x),p.z-.9)*.7,57,p); u(d,smax(p.y-ola(p),p.z-2.6,.1)*.8,53,p);
 for(int i=0;i<7;i++){ float f=float(i); float k=fract(t*.55+f*.37); vec3 c=vec3(sin(f*4.1)*2.0,.42+k*1.5,-.6+1.3*cos(f*2.7)); u(d,esf(p-c,(.10+.10*fract(f*.61))*(1.-k*k)),53,p); }
 if(a0.x>0.&&a0.x<1.1) for(int i=0;i<11;i++){ float f=float(i),a=f*2.4; vec3 c=vec3(a0.y+cos(a)*(1.1+fract(f*.37))*a0.x*1.6,.4+(4.6+3.*fract(f*.61))*a0.x-7.5*a0.x*a0.x,.6+sin(a)*a0.x*1.5); u(d,esf(p-c,.20-.08*fract(f*.7)),53,p); }
 m=M;l=L;
 if(a1.w>.03){ vec3 c=(p-a1.xyz)/a1.w; float D=9.; if(length(c)<1.9){ vec3 k=c; k.xy=R(.12*sin(t*5.))*k.xy; u(D,caja(k,vec3(.72,.72,.6),.16)+.025*vn(k*14.),54,k); ojos(D,k-vec3(0,.16,.58),.27,.24,vec2(.2*sin(t*6.),.5)); u(D,eli(k-vec3(0,-.28,.62),vec3(.15,.13,.08)),5,k); vec3 h=vec3(abs(k.x),k.yz); u(D,smin(cap(h,vec3(.7,-.05,0),vec3(1.05,.55+.15*sin(t*18.),.15),.09),esf(h-vec3(1.08,.62+.15*sin(t*18.),.17),.15),.05),54,k);} else D=length(c)-1.5; D*=a1.w; J(D) }
 if(a2.w>.03){ vec3 c=(p-a2.xyz)/a2.w; float D=9.; if(length(c)<2.){ vec3 k=c; k.xy=R(-.12*sin(t*5.+1.))*k.xy; u(D,smin(eli(k-vec3(0,.18,0),vec3(.82,.66,.70)),esf(k-vec3(0,-.52,0),.34),.55),55,k); for(int i=0;i<5;i++){ float a=float(i)*1.2566; u(D,cap2(k,vec3(0,.78,0),vec3(sin(a)*.62,.86,cos(a)*.62),.16,.05),33,k);} u(D,cap(k,vec3(0,.8,0),vec3(.1,1.12,0),.07),33,k); ojos(D,k-vec3(0,.22,.62),.27,.24,vec2(.2*sin(t*6.),.5)); u(D,eli(k-vec3(0,-.20,.68),vec3(.15,.13,.08)),5,k); vec3 h=vec3(abs(k.x),k.yz); u(D,smin(cap(h,vec3(.7,.05,0),vec3(1.05,.55+.15*sin(t*18.),.15),.09),esf(h-vec3(1.08,.62+.15*sin(t*18.),.17),.15),.05),55,vec3(9.,.05,1.));} else D=length(c)-1.6; D*=a2.w; J(D) }
 if(b0.w>.02){ vec3 q=p-b0.xyz; q.yz=R(.18)*q.yz; float D=9.; u(D,tor(q,1.02*b0.w,.30*b0.w),60,q); J(D) }
 if(b1.w>.02){ float D=9.; for(int i=0;i<5;i++){ float f=float(i)-2.; vec3 A=vec3(2.75,b1.y+f*.62+.3,-.3),B=vec3(b1.x,b1.y+f*.17,.15); float h=clamp(dot(p-A,B-A)/dot(B-A,B-A),0.,1.); vec3 c=mix(A,B,h); c.y-=.25*sin(3.1416*h)*b1.z; u(D,(length(p-c)-mix(.24,.12,smoothstep(0.,.5,h))+.05*sin(3.1416*h))*.8,50,p);} J(D) }
 J(chi1(p)) M=m;L=l; return d; }"""
TRIPA = COMUN + """
float gr(vec3 p,vec3 c,float e,int q0){ p-=c; float B=length(p)-1.3*e; if(B>.4) return B; p/=e; float d=9.; if(q0==0){ u(d,smin(eli(p-vec3(0,.15,0),vec3(.82,.72,.6)),esf(p-vec3(0,-.55,0),.36),.4),22,p);} else { u(d,cilz(p,.85,.16,.08),10,p); u(d,torz(p-vec3(0,0,.15),.68,.06),10,p);} ojos(d,p-vec3(0,.2,q0==0?.52:.16),.28,.26,vec2(.5,.1)); u(d,eli(p-vec3(0,-.28,q0==0?.58:.2),vec3(.18,.10,.08)),5,p); return d*e; }
float escena(vec3 p){ float d=9e3; int m; vec3 l; u(d,p.z+4.2-.3*sin(p.x*1.1+1.)*sin(p.y*1.3),57,p*.6); vec3 q=p-vec3(0,2.35,0); float wx=p.x-a0.x; float ap=a0.y*exp(-wx*wx*1.6); float R0=1.72+.10*sin((p.x+a0.w)*3.2)-ap; if(a0.z>.5) R0-=1.25*smoothstep(.7,2.3,p.x)*(1.-a1.w); float r=length(q.yz*vec2(1.,.95)); float tb=smax(abs(r-R0-.14)-.17,q.z-.35,.12); u(d,tb*.62,r<R0+.06?52:57,p);
 if(ap>.05){ float an=torz(vec3(0),1.,1.); vec3 k=vec3(wx,q.yz); float rr=length(vec2(length(q.yz)-R0-.34,wx))-.27; u(d,max(rr,q.z-.6)*.8,3,k); }
 m=M;l=L;
 if(b0.w>.02) J(gr(p,b0.xyz,b0.w,0)) if(b1.w>.02) J(gr(p,b1.xyz,b1.w,1))
 if(a2.w>.02){ vec3 k=(p-a2.xyz)/a2.w; float D=9.; if(length(k)<2.2){ k.xy=R(-.12+.08*sin(t*22.))*k.xy; float f=smin(eli(k,vec3(1.22,.80,.30)),eli(k-vec3(.75,.35,0),vec3(.55,.42,.28)),.3)+.05*vn(k*9.); u(D,f*.8,56,k); ojos(D,k-vec3(.35,.22,.30),.27,.25,vec2(.6,.0)); vec3 b=k-vec3(.35,-.22,.36); u(D,eli(b,vec3(.26,.14,.08)),5,k); u(D,caja(b-vec3(0,.07,.05),vec3(.2,.04,.04),.03),4,k); for(int i=0;i<2;i++){ float a=t*24.+3.14*float(i); vec3 y=k-vec3(-.25+.55*float(i),-.65,.1); vec3 fo=vec3(.38*cos(a),-.55+.22*max(0.,sin(a)),0); u(D,cap(y,vec3(0),fo,.10),56,k); u(D,eli(y-fo-vec3(.1,-.05,.05),vec3(.26,.14,.17)),35,k);} } else D=length(k)-1.7; D*=a2.w; J(D) }
 if(a1.z>.02){ vec3 k=(p-vec3(a1.xy,.1))/a1.z; float D=9.; if(length(k)<1.6){ float gi=b1.x; k.xy=R(gi)*k.xy; float f=esf(k,.86); for(int i=0;i<9;i++){ float a=float(i)*2.4,z=-.35+.15*float(i); vec3 v=normalize(vec3(cos(a),sin(a),z+.25)); f=smin(f,esf(k-v*.60,.42),.10); } u(D,f*.85,50,k); for(int i=0;i<5;i++){ float a=float(i)*1.2566+.3; vec3 v=normalize(vec3(cos(a)*.75,sin(a)*.75,.9)); vec3 k2=k-v*.92; k2.xy=R(-gi)*k2.xy; ojos(D,k2,.135,.13,vec2(.4*sin(t*7.+a),.3*cos(t*5.+a))); u(D,eli(k2-vec3(0,-.22,.05),vec3(.09,.075,.05)),5,k);} } else D=length(k)-1.2; D*=a1.z; J(D) }
 for(int i=0;i<5;i++){ if(a3.w<.5) break; float f=float(i); float k=clamp(a3.x*1.25-.06*f,0.,1.); vec3 c=mix(vec3(-3.4-.9*f,1.4+.25*mod(f,2.),.2),vec3(.1+.35*cos(f*1.256),2.35+.45*sin(f*1.256),.2),k*k*(3.-2.*k)); c.y+=.35*abs(sin(t*9.+f)); J(chiq(p,c,.44*a3.y,.3*sin(t*8.+f),vec2(.7,.0))) }
 J(chi1(p)) M=m;L=l; return d; }"""
LABE = COMUN + """
float cam_(vec2 q){ float d=9.; for(int i=0;i<4;i++){ float y=4.65-1.12*float(i); d=min(d,length(vec2(max(abs(q.x)-1.15,0.),q.y-y))); if(i<3){ float s=mod(float(i),2.)<.5?1.:-1.; vec2 k=vec2(q.x*s-1.15,q.y-y+.56); if(k.x>0.) d=min(d,abs(length(k)-.56)); } } d=min(d,length(vec2(max(abs(q.x+2.4)-1.3,0.),q.y-4.65))); return min(d,length(vec2(max(abs(q.x+2.4)-1.3,0.),q.y-1.29))); }
float escena(vec3 p){ float d=9e3; float k=cam_(p.xy); float pul=.05*sin(t*7.-p.x*2.-p.y*2.); u(d,p.z+1.2,27,p); float ex=smax(k-.60+pul*.4,abs(p.z+.45)-.45,.22); ex=smax(ex,-smax(k-.40-pul,-p.z-.55,.08),.06); u(d,ex*.72,(k<.44)?52:57,p); int m=M; vec3 l=L; J(chi1(p)) M=m;L=l; return d; }"""
BANO = COMUN + """
float escena(vec3 p){ float d=9e3; u(d,p.z+3.2,58,p); u(d,p.y+.02*vn(p*3.),35,p); u(d,caja(p-vec3(0,.3,-3.1),vec3(30,.32,.2),.08),59,p);
 vec3 q=p-vec3(0,0,-.3); u(d,caja(q-vec3(0,3.2,-1.7),vec3(1.35,1.05,.55),.2),59,q); u(d,caja(q-vec3(0,4.32,-1.7),vec3(1.48,.13,.66),.1),59,q); u(d,cap(q,vec3(.85,3.75,-1.05),vec3(.45,3.70,-.95),.09),10,q);
 vec3 b=q-vec3(0,1.35,0); float ta=smin(eli(b,vec3(1.38,1.15,1.35)),cil2_(q),.35); ta=smax(ta,b.y-.42,.08); ta=smax(ta,-eli(b-vec3(0,.45,0),vec3(1.02,.85,1.0)),.08); u(d,ta*.85,59,q); vec3 k=b-vec3(0,.50,0); u(d,(length(vec2(length(k.xz*vec2(1.,1.03))-1.18,k.y*1.5))-.17)*.7,a0.y>.5?3:7,q); u(d,max(cil(b-vec3(0,.22+.04*sin(t*8.+p.x*5.),0),.95,.06,.02),0.-9.),35,b);
 if(a0.x>0.&&a0.x<1.) for(int i=0;i<10;i++){ float f=float(i),a=f*2.4; vec3 c=vec3(cos(a)*(.9+fract(f*.37))*a0.x*1.5,1.7+(4.6+3.*fract(f*.61))*a0.x-7.5*a0.x*a0.x,sin(a)*a0.x*1.4); u(d,esf(p-c,.17-.07*fract(f*.7)),35,p); }
 vec3 r=p-vec3(-2.05,2.9,-2.5); u(d,cilz(r.zyx,.42,.36,.08),4,r); u(d,caja(r-vec3(0,-.55,.40),vec3(.34,.6,.03),.02),4,r);
 int m=M; vec3 l=L; float c1=chi1(p); J(c1) M=m;L=l; return d; }""".replace("float escena", "float cil2_(vec3 q){ return cil(q-vec3(0,.35,-.1),.78-.18*q.y,.40,.1); }\nfloat escena")
PREMIO = COMUN + """
float escena(vec3 p){ float d=9e3; u(d,rayos(p,-2.8),51,p); u(d,p.y+.03*vn(p*2.),14,p); int m=M; vec3 l=L; if(a0.w<.5) { J(persona(p,vec3(1.15,3.55,-.6),.80,.04*sin(t*9.),1,a1,1.)) } J(persona(p,a0.w<.5?vec3(-1.15,2.0,.1):vec3(0,2.75,-.1),a0.w<.5?.46:1.12,.04*sin(t*14.),0,a2,1.))
 float n=a0.x; vec3 A=a0.w<.5?vec3(.55,1.65,.4):vec3(0,6.6,1.6),B=a0.w<.5?vec3(-1.15,1.73,.55):vec3(0,2.08,.95); float hh=a0.w<.5?1.6:0.;
 for(int i=0;i<4;i++){ float k=fract(n+float(i)*.25); if(a0.w>.5&&false) break; if(a0.y<.5&&i>0) break; vec3 c=mix(A,B,k); c.y+=hh*4.*k*(1.-k); if(a0.w>.5) c.x+=.5*sin(float(i)*2.+k*3.)*(1.-k); J(chiq(p,c,(a0.w<.5?.24:.36)*(1.-.5*smoothstep(.8,1.,k)),n*4.+float(i),vec2(0,-.5))) }
 if(a0.z>.02){ vec3 q=(p-vec3(-1.15,3.55,.2))/a0.z; float D=9.; if(length(q)<1.6){ q.xy=R(.2*sin(t*6.))*q.xy; float a=atan(q.x,q.y); float w=6.28318/5.; float s=mod(a+w*.5,w)-w*.5; float r=length(q.xy); vec2 k=vec2(r*abs(sin(s)),r*cos(s)); float e=dot(k-vec2(0,.72),normalize(vec2(.72,.46))); u(D,smax(e,abs(q.z)-.12,.08)*.8,30,vec3(0)); } else D=length(q)-1.; D*=a0.z; J(D) }
 M=m;L=l; return d; }"""
MEDI = COMUN + """
float escena(vec3 p){ float d=9e3; u(d,p.y+.02*vn(p*3.),2,p); u(d,p.z+3.4,58,p); u(d,caja(p-vec3(0,.3,-3.3),vec3(30,.32,.2),.08),59,p); int m=M; vec3 l=L; J(persona(p,vec3(1.0,3.95,-.9),.90,-.03*sin(t*8.),1,a1,1.)) { vec3 q=(p-vec3(1.0,3.95,-.9))/.9; float D=9.; u(D,torz((q-vec3(0,.78,.92)).xyz,.24,.07),10,q); u(D,cilz(q-vec3(0,.78,.90),.22,.05,.02),4,q); D*=.9; J(D) } J(persona(p,vec3(-1.45,1.85+a0.w,-.5),.42,.05*sin(t*12.),0,a2,1.))
 { float D=9.; vec3 q=p-vec3(-.15,0,.9); u(D,caja(q-vec3(0,.85,0),vec3(1.15,.10,.75),.08),10,q); u(D,cil(q-vec3(0,.4,0),.12,.4,.03),10,q); J(D) }
 { vec3 k=(p-a0.xyz)/.72; float D=9.; if(length(k)<1.7){ k.y/=a3.w; float f=esf(k,.86); for(int i=0;i<9;i++){ float a=float(i)*2.4,z=-.35+.15*float(i); vec3 v=normalize(vec3(cos(a),sin(a),z+.25)); f=smin(f,esf(k-v*.60,.42),.10); } u(D,f*.8*min(a3.w,1.),50,k); for(int i=0;i<5;i++){ float a=float(i)*1.2566+.3; vec3 v=normalize(vec3(cos(a)*.75,sin(a)*.75,.9)); vec3 k2=k-v*.92; ojos(D,k2,.135,.13,vec2(.4*sin(t*7.+a),.3*cos(t*5.+a))); u(D,eli(k2-vec3(0,-.22,.05),vec3(.09,.075,.05)),5,k);} } else D=length(k)-1.3; D*=.72; J(D) } M=m;L=l; return d; }"""
CONTRA = COMUN + """
float escena(vec3 p){ float d=9e3; u(d,rayos(p,-2.6),51,p); u(d,p.y+.04*vn(p*2.),a0.x>.5?24:33,p); int m=M; vec3 l=L;
 if(a0.x>.5){ for(int i=0;i<14;i++){ float f=float(i); float fi=mod(f,5.); vec3 c=vec3((fi-2.)*1.02+.25*sin(f*3.),.45+.82*floor(f/5.),-.9+.5*sin(f*2.3)); float k=clamp((a0.y-.07*f)*3.2,0.,1.); if(k<=0.) continue; c.y+=6.5*(1.-k*k); J(chiq(p,c,.50,.6*sin(f*5.),vec2(.4*sin(t*6.+f),.4))) } }
 if(a0.z>.02){ vec3 q=(p-vec3(0,4.15,a0.x>.5?1.0:.2))/a0.z; float D=9.; if(length(q)<2.2){ if(a0.x>.5){ q.xy=abs(q.xy); u(D,caja(vec3(R(-.7854)*q.xy,q.z),vec3(1.15,.22,.2),.12),32,q);} else u(D,smin(cap(q,vec3(-.75,.05,0),vec3(-.2,-.55,0),.22),cap(q,vec3(-.2,-.55,0),vec3(.95,.70,0),.22),.05),4,q); } else D=length(q)-1.6; D*=a0.z; J(D) }
 J(chi1(p)) M=m;L=l; return d; }"""
CUEN = COMUN + """
float escena(vec3 p){ float d=9e3; u(d,rayos(p,-2.6),51,p); u(d,p.y+.03*vn(p*2.),27,p); u(d,cil(p-vec3(0,.42,.4),1.95,.42,.12),2,p); if(a0.x>0.&&a0.x<1.2) for(int i=0;i<12;i++){ float f=float(i),a=f*2.4; vec3 c=vec3(cos(a)*(1.+fract(f*.37))*a0.x*3.2,1.1+(3.6+3.*fract(f*.61))*a0.x-7.5*a0.x*a0.x,.4+sin(a)*a0.x*2.); c.y=max(c.y,.12); u(d,esf(p-c,.20-.09*fract(f*.7)),22,p); } int m=M; vec3 l=L; J(chi1(p)) M=m;L=l; return d; }"""

_dib = dibuja
def dibuja(*a, **k):                              # los parámetros vuelven a cero en cada plano
    return _dib(*a, **{**{n: (0., 0., 0., 0.) for n in ("a0", "a1", "a2", "a3", "b0", "b1")}, "bata": 0., **k})
def chi(x=0, y=0, z=.5, e=1., gi=0., boca=.05, eno=0., mira=(0, 0), bi=-.9, bd=-.9, paso=0., len=0., es=1., pal=0.):
    return dict(g0=(x, y, z, max(e, .001)), g1=(boca, eno, *mira), g2=(bi, bd, paso, len), g3=(pal, gi, es, 0))
def ray(a, b, cy=2.6, v=.3, t=0.): return dict(pa1=a, pa2=b, a3=(0, cy, t * v, 0))
ROJ = ((.80, .16, .12), (.96, .52, .10)); TUR = ((.05, .46, .50), (.10, .30, .58)); VIO = ((.22, .12, .52), (.52, .14, .52)); VER = ((.10, .55, .25), (.40, .74, .16)); SAN = ((.50, .03, .08), (.12, .05, .24)); CEL = ((.12, .50, .78), (.30, .70, .88))
INT = dict(kl=norm((.35, .60, .95)), kc=(1.72, 1.27, .90), fc=(.24, .20, .42), rl=norm((-.75, .5, -.55)), rc=(1.4, .75, .6))
MAL = dict(kl=norm((.1, .35, .95)), kc=(1.7, .55, .40), fc=(.10, .12, .34), rl=norm((-.75, .4, -.55)), rc=(1.8, .3, .3))

def cuadro(t):
    E = lambda i: T[i] - .06
    if t < E(1):                                  # se lo traga
        k = ss(.38, .66, t); g = t - .68; sx, sy = sac(t, g, 8, .10); w = ss(0, .3, t)
        return dibuja(BOCA, t, (sx, 2.55 + sy, 8.6 - .5 * t), (0, 2.6, 0), 2.35, foco=6.9, ab=.5, **ray(*TUR, t=t, v=1.), a0=(.03 * sin(t * 40) * (g > 0), pop(g) * (g < .5) * .9, .95 + 1.1 * max(g, 0), float(g < 0)), a1=(0. if g < 0 else -.4, -.4, 0, -.5 if g < 0 else -.7),
            tex=[("¡GLUP!", 0, 4.75, .9, .60 * pop(g))], **chi(0, mez(1.75, 1.45, k), mez(2.5, 1.75, k), mez(.62, .02, k) if g < 0 else 0, boca=1., mira=(.4 * sin(t * 20), .5), bi=1.1 + .3 * sin(t * 34), bd=1.1 - .3 * sin(t * 34), paso=t * 34, gi=.12 * sin(t * 22) + 7 * k, eno=-.6))
    if t < E(2):                                  # siete años esperando
        d = t - T[1]; n = min(7, 1 + int(max(0, d - .30) / .20)); cr = mez(.66, 1.12, (n - 1) / 6); q = d - .30 - (n - 1) * .20; esc = cr * (1 + .05 * exp(max(q, 0), 9)); cab = 4.3 * esc; hy = cab - 2.12 * esc
        return dibuja(VENTANA, t, (.35 * sin(d * 1.5), 2.6, 10.6), (0, 2.75, 0), 2.35, foco=10., ab=.6, **ray(*VIO, t=t), a0=(esc, max(0, (n - 4) / 3.), 0, 0), a1=(-.1 if n < 7 else .5, 0, 0, -.6),
            tex=[(f"AÑO {n}", 0, 6.25 if n > 5 else 5.75, .5, .74 * (1 + .12 * exp(max(q, 0), 12)) * pop(d + .02))], **chi(0, hy - .52 * esc, .25 + .35 * esc, .47 * esc, mira=(0, .0) if n < 4 else (.7, .3), boca=.05 if n < 4 else -.5, eno=0 if n < 5 else .8, bi=-1.1, bd=-.9 if n < 4 else -.2 + .5 * sin(t * 25), paso=t * 14 if n > 3 else 0))
    if t < E(3):                                  # adentro de la boca
        d = t - T[2]; k = ss(.25, .92, d) ** 1.5
        return dibuja(BOCA, t, (0, mez(2.55, 1.70, k), mez(8.4, 1.80, k)), (0, mez(2.6, 1.68, k), 0), 2.35, foco=mez(6.9, 1.2, k), ab=.5, **ray(*ROJ, t=t, v=1.), a0=(0, 0, 0, 1), a1=(0, -.4, 0, .5 - d), tex=[("¡VAMOS!", 0, 4.75, .9, .56 * pop(d) * (k < .6))], **chi(e=0))
    if t < PLAF - .04:                            # tobogán
        d = t - T[3]; z = d * 15; k = d / 1.5
        return dibuja(TOBO, t, (.3 * sin(d * 4), 3.2, 8.0), (.2 * sin(d * 3), 1.9, -2), 2.0, foco=6.6, ab=.8, luz=INT, a0=(z, 0, 0, 0), tex=[("¡UIIIIII!", 0, 3.75, 3.6, .38 * pop(d - .1) * (1 + .04 * sin(t * 40)))],
            **chi(.75 * sin(z * .35) * .55, .38 + .10 * abs(sin(d * 9)), mez(-3.5, 2.2, ss(-.1, 1.4, d)), 1.15, gi=.35 * cos(z * .35), boca=1., mira=(0, .2), bi=1.3 + .3 * sin(t * 25), bd=1.3 - .3 * sin(t * 25), eno=-.5))
    if t < E(4):                                  # plaf
        d = t - PLAF; y = 1.0 * ss(.45, .9, d) - 2.4 + .0; ag = ss(.42, .75, d); sx, sy = sac(t, d, 6, .16); ac = t - (T[3] + 2.85)
        return dibuja(ESTO, t, (.3 - .2 * d + sx, 2.5 + sy, 10.6 - .5 * d), (0, 2.45, 0), 2.45, foco=9.8, ab=.7, luz=INT, a0=(max(d, .001), 0, exp(d, 1.6), 0), tex=[("¡PLAF!", 0, 5.0, .5, .70 * pop(d) * (ac < 0)), ("ÁCIDO", 0, 5.1, .5, .68 * pop(ac), 33)],
            **chi(0, mez(-2.2, -.35, pop(d - .40, 11)) if d > .4 else -2.4, .5, 1.05, boca=.9, eno=-.6, mira=(.5 * sin(t * 13), -.4), bi=1.0 + .4 * sin(t * 28), bd=1.0 - .4 * sin(t * 28)))
    if t < E(5):                                  # chau azúcar, chau frutilla
        d = t - T[4]; f = t - FRUT; k1 = ss(.35, 1.05, d); k2 = ss(.35, 1.15, f); p1 = pop(d + .1)
        return dibuja(ESTO, t, (.25 * sin(d), 2.4, 10.2 - .3 * d), (0, 2.35, 0), 2.45, foco=9.6, ab=.7, luz=INT, a0=(-1, 0, 0, 0), a1=(-1.55, 1.35 - 1.5 * k1, .7, .82 * p1 * (1 - .75 * k1) * (k1 < .99)), a2=(1.55, 1.40 - 1.5 * k2, .7, .82 * p1 * (1 - .75 * k2) * (k2 < .99)),
            tex=[("CHAU AZÚCAR", 0, 5.0, .4, .74 * pop(d) * (f < 0), 4), ("CHAU FRUTILLA", 0, 5.0, .4, .74 * pop(f), 32)], **chi(0, .22 + .06 * sin(t * 4), -.2, .98, gi=.05 * sin(t * 6), boca=-.6, eno=-.8, mira=(-.8 if f < 0 else .8, -.1), bi=-.6 if f > 0 else .7 + .5 * sin(t * 22), bd=-.6 if f < 0 else .7 + .5 * sin(t * 22), pal=.55 * ss(0, 1., d) + .45 * ss(0, 1., f)))
    if t < E(6):                                  # ni se entera
        d = t - T[5]; n = t - NIENT; y = .72 + .08 * sin(t * 3.2); 
        return dibuja(ESTO, t, (-.6 + .5 * d, 2.3, 9.6 - .5 * d), (0, 2.2, 0), 2.4, foco=8.7, ab=.7, luz=INT, a0=(-1, 0, 0, 0), b0=(0, y, .5, 1.12), tex=[("NI SE ENTERA", 0, 4.85, .4, .74 * pop(n))],
            **chi(0, y - .42, .42, 1.12, gi=.10 * sin(t * 3.2), boca=.05, mira=(0, 0), len=ss(.25, .55, d), bi=.45, bd=.45 + .15 * sin(t * 9), eno=-.2, pal=1))
    if t < E(7):                                  # ¿pegada? ¡no!
        d = t - T[6]; n = t - NO; tir = .16 * abs(sin(d * 7)); k = ss(0, .18, n); x = mez(.55 - tir, -.75, k); sx, sy = sac(t, n, 7, .12)
        return dibuja(ESTO, t, (-.2 + sx, 2.4 + sy, 10.2 - .5 * d), (.1, 2.4, 0), 2.45, foco=9.6, ab=.7, luz=INT, a0=(max(n - .1, 0.) if n > .1 else -1, -.75, exp(n, 2) * (n > .1), 0), b1=(x + .55, 1.75, .3 + tir * 2, 1. if n < .02 else 0.), tex=[("¿PEGADA?", 0, 5.0, .5, .76 * pop(d) * (n < 0), 4), ("¡NO!", 0, 4.9, .6, .84 * pop(n), 32)],
            **chi(x, .45 + 1.5 * k * exp(max(n - .05, 0), 7) - .25 * k, .45, 1.08, gi=.22 + tir if n < 0 else 6.283 * ss(0, .3, n), boca=-.8 if n < 0 else .9, eno=.9 if n < 0 else -.5, mira=(-.6, .2) if n < 0 else (.0, .1), bi=.2 + .3 * sin(t * 24) if n < 0 else 1.1, bd=.1 if n < 0 else 1.1, paso=t * 26 if n < 0 else 0, es=1 + tir * .8 if n < 0 else 1 - .15 * exp(n, 6) * sin(n * 30), pal=1))
    if t < E(8):                                  # la panza empuja
        d = t - T[7]; h = t - HASTA; v = d / (F[7] - T[7]); on = (d * 1.75) % 1; px = -2.6 + 1.6 * v + .55 * (ss(0, .4, on) - on); wx = -2.4 + 1.7 * v + .8 * ss(0, .45, on) * (1 - ss(.5, 1, on)) - .45; x = -.95 + .95 * v + .22 * ss(.1, .45, on) * (1 - ss(.6, 1, on)); jm = .28 * abs(sin(pi * min(1, on * 1.6)))
        return dibuja(TRIPA, t, (-.1 + .2 * v, 2.4, 10.2), (0, 2.55, 0), 2.45, foco=9.6, ab=.6, luz=INT, a0=(x - 1.25, 1.02 * ss(0, .35, on) * (1 - .6 * ss(.6, 1, on)), 0, d * 1.2), b0=(x + 1.28, 1.62 + jm * .9, .3, .52 * pop(h)), b1=(x + 2.2, 1.55 + jm * .6, .2, .46 * pop(h - .25)), tex=[("¡EMPUJÁ!", 0, 5.25, .3, .76 * pop(d) * (h < 0) * (1 + .08 * exp(on, 5)), 4), ("HASTA ESTO", 0, 5.25, .3, .74 * pop(h))],
            **chi(x, .92 + jm, .3, .88, gi=-.22 * ss(0, .3, on) * (1 - ss(.5, 1, on)), boca=.8, mira=(-.5, .1) if h < 0 else (.8, .0), eno=-.6, bi=.5, bd=.8, paso=t * 20, es=1 - .16 * sin(on * 6.28), pal=1))
    if t < LENTO:                                 # metros y metros
        d = t - T[8]; k = min(1., max(0., (d + .05) / 2.45)); L4 = [2.55, 2.3, 2.3, 2.6]; bend = pi * .56; tot = sum(L4) + 3 * bend; s = k * tot; x = y = 0; g = 0.
        for i in range(4):
            sg = 1 if i % 2 == 0 else -1; y0 = 4.65 - 1.12 * i
            if s <= L4[i] or i == 3: x = sg * (-1.15 - (L4[i] - 2.3) * (i == 0) + s); y = y0; break
            s -= L4[i]
            if s <= bend: a = s / .56; x = sg * (1.15 + .56 * sin(a)); y = y0 - .56 + .56 * cos(a); break
            s -= bend
        m = 1 + int(k * 6.99)
        return dibuja(LABE, t, (.5 * sin(d * .9), 2.5, 10.4), (0, 2.85, 0), 2.45, foco=10.1, ab=.5, luz=INT, tex=[(f"{m} METRO" + "S" * (m > 1), 0, 6.05, .3, .70 * pop(d) * (1 + .1 * exp((k * 6.99) % 1, 8)))], **chi(x, y - .42, .05, .47, gi=.25 * sin(t * 17), boca=.6 if m < 5 else -.6, mira=(.7, 0), bi=.2 + .5 * sin(t * 17), bd=.2 - .5 * sin(t * 17), paso=t * 24, pal=1))
    if t < E(9):                                  # la milanesa lo pasa
        d = t - LENTO; mx = mez(-3.6, 3.7, ss(.10, 1.25, d))
        return dibuja(TRIPA, t, (0, 2.4, 10.2), (0, 2.55, 0), 2.45, foco=9.6, ab=.6, luz=INT, a0=(-9, 0, 0, d * 1.5), a2=(mx, 2.05 + .10 * abs(sin(t * 22)), 1.0, .98), tex=[("¡PERMISO!", 0, 5.25, .3, .76 * pop(d - .22))], **chi(-.55 + .45 * d, .92, -.25, .92, gi=.10 * sin(t * 7), boca=-.7, eno=.5 if mx > 0 else -.3, mira=(-.8 if mx < -.6 else .9, .1), bi=-.7, bd=-.7 + 1.5 * ss(.7, .9, d), paso=t * 7, pal=1))
    if t < E(10):                                 # hola, inodoro
        d = t - T[9]; h = t - HOLA; n = 1 + min(2, int(max(d, 0) / .32)); cae = ss(-.28, 0, h); sx, sy = sac(t, h, 7, .08); yy = mez(8., .2, cae ** 1.5) if h < 0 else mez(.75, 1.25, pop(h - .12, 12)) if h > .12 else .8
        return dibuja(BANO, t, (.4 - .2 * d + sx, 3.9 + sy, 9.8 - .5 * d), (0, 2.75, 0), 2.4, foco=9.0, ab=.7, luz=DIA, a0=(h if h > 0 else -1, 0, 0, 0), tex=[(f"DÍA {n}", 0, 5.6, .0, .76 * pop(d) * (1 + .10 * exp((max(d, 0) / .32) % 1, 6)) * (h < -.2)), ("¡HOLA!", 0, 5.55, .0, .70 * pop(h - .05))],
            **chi(0, yy, -.25, 1.0 if h < -.02 else pop(h - .1, 14), gi=3.3 * (1 - cae) if h < 0 else .08 * sin(t * 9), boca=.9, mira=(0, .1), eno=-.6, bi=.5 if h > 0 else 1.2, bd=1.0 + .45 * sin(t * 20), pal=1))
    if t < E(11):                                 # ¿listo? no
        d = t - T[10]; n = t - NO2; w = t - PEOR; osc = n > 0; k = ss(-.05, .9, w); sx, sy = sac(t, n, 7, .10)
        return dibuja(BANO, t, (sx, mez(3.7, 3.4, k) + sy, mez(9.2, 5.6, k)), (0, mez(2.75, 2.9, k), 0), 2.4, foco=mez(8.6, 5.2, k), ab=.7, luz=MAL if osc else DIA, a0=(-1, 1, 0, 0), tex=[("¿LISTO?", 0, 5.6, 0, .80 * pop(d) * (n < 0)), ("NO.", 0, 5.55, 0, 1.0 * pop(n) * (w < 0), 32), ("FALTA LO PEOR", 0, 4.42, .3, .46 * pop(w), 32)],
            **chi(0, 1.25, -.25, 1.0, gi=.02 * sin(t * 50) * osc, boca=.05 if not osc else -.9, eno=-.2 if not osc else -1., mira=(0, 0) if not osc else (.6 * sin(t * 5), .15), len=1. - ss(0, .12, n), bi=.4 if not osc else -.4, bd=.4 if not osc else -.4, pal=1))
    if t < TODO:                                  # el premio
        d = t - T[11]; q = d * 1.5
        return dibuja(PREMIO, t, (-.3 + .25 * d, 2.4, 10.6 - .4 * d), (0, 2.6, 0), 2.45, foco=10., ab=.6, **ray(*CEL, t=t), a0=(q % 1, 0, .62 * pop(d - .75), 0), a1=(.6, -.5, -.7, -.4), a2=(.9 if q % 1 > .55 else .35, -.6, .6, .5), tex=[("¡PREMIO!", 0, 5.55, .3, .76 * pop(d - .7))], **chi(e=0))
    if t < E(12):                                 # se los tragaba todos
        d = t - TODO; n = 1 + int(d * 11)
        return dibuja(PREMIO, t, (0, 2.6, 9.6 - .8 * d), (0, 2.9, 0), 2.35, foco=8.5, ab=.6, **ray(*ROJ, t=t, v=1.2), a0=(d * 2.6 % 1, 1, 0, 1), a1=(0, 0, 0, 0), a2=(1., -.5, 0, .8), tex=[(f"x{n}", 1.1, 5.45, .9, .44 * pop(d) * (1 + .12 * exp(d * 11 % 1, 5)))], **chi(e=0))
    if t < E(13):                                 # la bola y el tapón
        d = t - T[12]; b = t - BOLA; q = t - TAPA; j = ss(0, .62, d); bs = pop(b, 13) if b > 0 else 0; av = ss(.35, 1.2, b); sx, sy = sac(t, q, 7, .16); x = mez(.1, 1.02, av)
        return dibuja(TRIPA, t, (.1 + sx, 2.4 + sy, 10.3 - .5 * ss(0, .3, q)), (.15, 2.55, 0), 2.45, foco=9.7, ab=.6, luz=INT if q < 0 else MAL, a0=(-9, 0, 1, 0), a1=(x, 2.35, mez(.95, 1.18, av) * bs * (1 + .05 * exp(max(q, 0), 5) * sin(q * 40)), 0), b1=(-3.5 * av, 0, 0, 0), a3=(j, 1. if b < .04 else 0., 0, 1. if b < .04 else 0.),
            tex=[("¡TODOS JUNTOS!", 0, 5.25, .3, .72 * pop(d) * (b < 0), 4), ("LA BOLA", 0, 5.25, .3, .68 * pop(b) * (q < 0)), ("¡TAPADO!", 0, 5.25, .3, .76 * pop(q), 32)], **chi(e=0, pal=0))
    if t < E(14):                                 # los médicos
        d = t - T[13]; c = t - T[13] - .42; ba = .16 * abs(sin(c * 9)) * exp(max(c, 0), 3); y = 1.72 + ba + 5 * (1 - ss(-.3, 0, c)); sx, sy = sac(t, c, 7, .09); q = 1 - .28 * exp(max(c, 0), 6) * cos(c * 24) * (c > 0)
        return dibuja(MEDI, t, (-.4 + .3 * d + sx, 2.7 + sy, 10.6 - .5 * d), (-.1, 2.75, 0), 2.42, foco=10., ab=.6, luz=DIA, bata=1., a0=(-.15, y, .9, .35 * abs(sin(t * 9)) * (c > .3)), a1=(.75 if c > 0 else .1, -.3, -.7, -.6), a2=(.9 if c > .1 else -.6, -.5, .8, .2), a3=(0, 0, 0, q), tex=[("¡AFUERA!", 0, 5.75, .2, .72 * pop(c, 14))], **chi(e=0))
    if t < E(15):                                 # uno no, todos los días sí
        a, b = t - T[14], t - DIARIO
        if b < -.03: return dibuja(CONTRA, t, (.4 - .4 * a, 2.4, 9.8 - .3 * a), (0, 2.5, 0), 2.4, foco=9.1, ab=.6, **ray(*TUR, t=t), a0=(0, 0, .92 * pop(a - .42), 0), tex=[("UNO", 0, 5.65, .3, .80 * pop(a))], **chi(0, .02 + .18 * abs(sin(t * 8)), .6, 1.15, gi=.10 * sin(t * 8), boca=.8, eno=-.4, bi=-.6, bd=1.2, len=ss(.5, .7, a), paso=t * 16))
        sx, sy = sac(t, b - .72, 7, .1); return dibuja(CONTRA, t, (sx, 2.4 + sy, 10.0 - .3 * b), (0, 2.6, 0), 2.4, foco=9.3, ab=.6, luz=TARDE, **ray(*SAN, t=t, v=.8), a0=(1, b + .12, .98 * pop(b - .72), 0), tex=[("TODOS LOS DÍAS", 0, 5.75, .3, .72 * pop(b), 4)], **chi(0, .02, .75, .92, gi=.05 * sin(t * 40), boca=-.9, eno=-1., mira=(.5 * sin(t * 8), .8), bi=1.1, bd=1.1))
    if t < E(16):                                 # puro cuento
        d = t - T[15]; c = t - CUENTO; baja = ss(-.10, 0, c); sx, sy = sac(t, c, 6, .20); ap = mez(1., .16, baja)
        return dibuja(CUEN, t, (.3 - .2 * d + sx, 2.7 + sy, 10.6), (0, 2.7, 0), 2.45, foco=9.9, ab=.7, luz=INT, **ray(*VIO, t=t, v=.6), a0=(c if c > 0 else -1, 0, 0, 0), tex=[("7 AÑOS", .0, 1.47 + .06 * abs(sin(t * 6)), .6, .70 * pop(d + .05) * (c < -.03)), ("PURO CUENTO", 0, 5.55, .3, .74 * pop(c - .04))], ma=mano(.0, mez(5.6 + .25 * sin(t * 40) * ss(.3, 1, d), 1.30, baja) + 1.6 * ss(.7, 1.0, c), .5, rx(-.40 * (1 - baja)), .82, .12 + .2 * baja) if d > .35 else mano(0, 9.5 - 3.9 * ss(0, .35, d), .5, rx(-.40), .82, .12),
            **chi(*((0, 2.02, .6) if c < -.3 else (mez(0, -1.30, ss(-.3, -.1, c)), 2.02 * (1 - ss(-.2, -.05, c)) + 1.1 * sin(pi * ss(-.3, -.02, c)), mez(.6, 2.2, ss(-.3, -.1, c)))), .72, boca=.05 if c < -.6 else .9, mira=(0, 0) if c < -.6 else (.4, .8), eno=0 if c < -.6 else -.7, bi=-.8 if c < -.4 else 1.1, bd=-.8 if c < -.4 else 1.1, paso=0 if c > -.3 else t * 12))
    if t < FIN + .2:                              # y vos...
        d = t - T[16]; k = ss(1.2, 2.45, d); e = .95; y = 4.3 * e + .02; hy = y - 2.12 * e
        return dibuja(VENTANA, t, (.3 * (1 - k) * sin(d * 1.3), mez(2.5, 3.9, k), mez(10.4, 6.7, k)), (0, mez(2.7, 3.95, k), 0), 2.38, foco=mez(9.8, 6.2, k), ab=.6, **ray(*TUR, t=t, v=.7), a0=(e, 0, 0, 0), a1=(-.5 - .2 * sin(t * 9), -.8, .55 * sin(t * 4.5) * (d < 1.2), -.8 if d < 1.2 else .15),
            tex=[("¿VOS TAMBIÉN?", 0, 5.95, .3, .72 * pop(d - .5) * (k < .55))], **chi(0, hy - .50 * e, .56, .45, boca=.8, mira=(0, .3), eno=-.5, bi=-.7, bd=1.0 + .45 * sin(t * 18)))

def efectos(p, r, R):
    import numpy as np; pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt
    pon(p, vocecita(700, .5, r, 1.3), .05, .3); pon(p, desliza(900, 220, .35), .36, .25); pon(p, plop(240, .25), .68, 1.); pon(p, boing(150, .5), .72, .4)
    [pon(p, campana(R.nota(72 + 2 * i), .3), T[1] + .30 + .20 * i, .16) for i in range(7)]; [pon(p, tic(i % 2), T[1] + .1 * i, .25) for i in range(17)]; pon(p, vocecita(420, .3, r, .7), T[1] + 1.5, .25)
    pon(p, soplo(.8, 300, 3000, .8), T[2] + .2, .5); pon(p, desliza(300, 1500, 1.4), T[3] + .05, .12); pon(p, soplo(1.5, 400, 2600, .8), T[3], .5); pon(p, vocecita(760, 1.0, r, 1.5), T[3] + .3, .22)
    pon(p, R.splat(200), PLAF, 1.2); R.golpe(p, PLAF, .8); R.glu(p, PLAF + .3, 14, r, .22)
    for a in (T[4], FRUT): pon(p, vocecita(820 if a == T[4] else 640, .35, r, 1.3), a + .1, .25); R.glu(p, a + .4, 9, r, .2); pon(p, desliza(700, 150, .6), a + .45, .15); pon(p, R.S.fil(R.S.ruido(.7), 3500, "high") * np.exp(-tt(.7) * 4), a + .4, .22)
    R.tada(p, NIENT, (72, 76, 79), .16); R.glu(p, T[5] + .1, 5, r, .14)
    [pon(p, desliza(170, 300 + 30 * i, .3), T[6] + .15 + .45 * i, .22) for i in range(3)]; pon(p, plop(500, .2), NO, 1.); pon(p, boing(230, .6), NO + .02, .5); pon(p, R.splat(260), NO + .22, .6)
    for i in range(5): pon(p, bum(.35, 95, 45), T[7] + i / 1.75, .8); pon(p, R.splat(180), T[7] + i / 1.75 + .05, .3)
    pon(p, plop(620, .15), HASTA, .6); pon(p, campana(1500, .4), HASTA + .25, .25)
    R.pasos(p, T[8], 20, .115, .25); [pon(p, tic(True), T[8] + 2.45 * i / 7, .35) for i in range(1, 7)]; R.pasos(p, LENTO + .1, 16, .07, .5); pon(p, soplo(1.0, 400, 3000, .5), LENTO + .2, .5); pon(p, campana(1900, .3), LENTO + .3, .2); pon(p, campana(1900, .3), LENTO + .42, .2)
    [pon(p, campana(R.nota(74 + 3 * i), .4), T[9] + .32 * i, .2) for i in range(3)]; R.cae(p, 1400, .28, HOLA - .28, .2); pon(p, R.splat(330), HOLA, 1.1); R.glu(p, HOLA + .1, 8, r, .2); pon(p, vocecita(620, .35, r, 1.3), HOLA + .3, .2)
    R.tada(p, T[10], (72, 76, 79), .14); R.golpe(p, NO2, 1.); pon(p, desliza(80, 48, 1.2), PEOR, .45); [pon(p, bum(.3, 70, 38), PEOR + .3 * i, .8) for i in range(4)]
    [pon(p, desliza(400, 900, .2), T[11] + i / 1.5, .12) for i in range(3)]; [pon(p, plop(380, .15), T[11] + (i + .95) / 1.5, .5) for i in range(3)]; R.tada(p, T[11] + .75, (76, 79, 84), .14); [pon(p, plop(r.uniform(300, 700), .1), TODO + .091 * i, .4, r.uniform(-.4, .4)) for i in range(11)]
    R.pasos(p, T[12], 10, .08, .35); pon(p, R.splat(220), BOLA, 1.); pon(p, boing(120, .6), BOLA, .4); [pon(p, bum(.25, 80 + 6 * i, 45), BOLA + .35 + .13 * i, .6) for i in range(6)]; R.golpe(p, TAPA, 1.); pon(p, R.crac(), TAPA, .5); pon(p, vocecita(170, .5, r, .7), TAPA + .5, .3)
    R.cae(p, 1300, .3, T[13] + .12, .2); pon(p, R.splat(170), T[13] + .42, 1.); pon(p, bum(.5, 110, 45), T[13] + .42, .8); R.tada(p, T[13] + .55, (72, 76, 79, 84), .15)
    pon(p, campana(1320, .7), T[14] + .42, .35); pon(p, campana(1760, .7), T[14] + .50, .3); [pon(p, plop(r.uniform(200, 420), .14), DIARIO + .07 * i + .15, .45, r.uniform(-.6, .6)) for i in range(14)]; pon(p, bum(.5, 120, 45), DIARIO + .72, .9); pon(p, vocecita(150, .4, r, .8), DIARIO + .72, .4)
    pon(p, plop(500, .2), T[15], .5); pon(p, desliza(250, 700, .7), T[15] + .35, .10); R.golpe(p, CUENTO, 1.1); pon(p, R.crac(), CUENTO, .8); R.tada(p, CUENTO + .1, (72, 77, 81), .14)
    pon(p, desliza(160, 110, .5), T[16], .2); [pon(p, bum(.22, 75, 42), T[16] + .5 + .42 * i, .6) for i in range(5)]; pon(p, vocecita(700, .3, r, 1.3), T[16] + 1.0, .16); pon(p, soplo(.6, 300, 2500, .9), FIN - .6, .3)

if __name__ == "__main__": correr("chicle", cuadro, FIN, VEL, VOZ, efectos, calla=[(PLAF - .15, PLAF + .5), (NO2 - .05, T[11]), (TAPA - .1, T[13])])
