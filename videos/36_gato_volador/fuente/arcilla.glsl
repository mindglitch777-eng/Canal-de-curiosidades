#version 330
// Biblioteca de plastilina. Cada escena agrega su función escena(p) y, si quiere, pinta() para sus colores propios.
in vec2 uv; out vec4 o;
uniform vec3 cam,mir; uniform float foc,t,seed; uniform vec3 kl,kc,fc,rl,rc;
uniform vec3 mpos; uniform mat3 mrot; uniform float mesc,parp,ceja,codo,paso,vuela,mboca,lentes,casco,zapas,mate; uniform vec2 mira;
uniform vec3 hpos; uniform mat3 hrot; uniform float hesc,habre;
uniform sampler2D TX0,TX1,TX2,PZ; uniform vec4 tp0,tp1,tp2; uniform vec3 tc;
uniform vec3 cp1,cp2,tzpos; uniform float tzrota,golpe,tl; uniform vec4 a0,a1,a2,a3;
mat2 R(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float esf(vec3 p,float r){return length(p)-r;}
float eli(vec3 p,vec3 r){float k=length(p/r);return k<.001?-min(r.x,min(r.y,r.z)):k*(k-1.)/length(p/(r*r));}
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.))-r;}
float cap2(vec3 p,vec3 a,vec3 b,float r,float s){vec3 q=p-a,d=b-a;float h=clamp(dot(q,d)/dot(d,d),0.,1.);return length(q-d*h)-mix(r,s,h);}
float caja(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float tor(vec3 p,float a,float b){return length(vec2(length(p.xz)-a,p.y))-b;}
float torz(vec3 p,float a,float b){return length(vec2(length(p.xy)-a,p.z))-b;}
float cil(vec3 p,float r,float h,float e){vec2 d=vec2(length(p.xz)-r,abs(p.y)-h)+e;return min(max(d.x,d.y),0.)+length(max(d,0.))-e;}
float cilz(vec3 p,float r,float h,float e){return cil(p.xzy,r,h,e);}
float h1(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float vn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
int M; vec3 L; float EM=0.;
void u(inout float d,float e,int m,vec3 l){ if(e<d){d=e;M=m;L=l;} }
#define J(E) {float b_=(E); if(b_<d){d=b_;m=M;l=L;}}
float mosca(vec3 p){ if(mesc<.02) return 1e3; p-=mpos; float B=length(p-mrot*vec3(0,1.1,0)*mesc)-2.6*mesc; if(B>.6) return B; p=transpose(mrot)*p/mesc; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz);
 float re=.014*sin(t*3.); p.y-=re; q.y-=re;
 u(d,eli(p-vec3(0,.72,-.45),vec3(.62,.56,.80)),1,l);
 for(int i=0;i<3;i++){ float z=-.95+.36*float(i); u(d,smax(eli(p-vec3(0,.72,-.45),vec3(.62,.56,.80))-.045,abs(p.z-z)-.075,.08),2,l); }
 u(d,smin(eli(p-vec3(0,.86,.12),vec3(.50,.50,.46)),esf(p-vec3(0,1.25,.20),.40),.2),1,l);
 vec3 e=q-vec3(.43,1.52,.30); u(d,esf(e,.47),3,e);
 vec3 f=normalize(vec3(-.08,.0,1.)); u(d,eli(e-f*.24,vec3(.33,.34,.27)),4,l);
 vec3 dir=normalize(vec3(mira.x*.62*s-.05,mira.y*.55,1.)); vec3 c=f*.24+dir*vec3(.20,.22,.25); u(d,eli(e-c,vec3(.165,.175,.055)),5,l); u(d,esf(e-c-vec3(-.055*s,.07,.045),.040),4,l);
 float pl=mix(-.33,.42,parp); vec3 k=e-f*.24; float cas=eli(k,vec3(.375,.385,.315)); cas=smax(cas,-(k.y-pl+.10*k.x*(1.-ceja)),.03); u(d,cas,6,l);
 float cy=.46+.11*ceja; vec3 ce=e-vec3(0,cy,.27); ce.y+=.9*ce.x*ce.x-.04; ce.xy=R(.10-.25*ceja)*ce.xy; if(casco<.5) u(d,cap2(ce,vec3(-.20,0,0),vec3(.19,0,0),.078,.05)*.9,1,l);
 if(casco<.5){ u(d,smin(cap(q,vec3(.10,1.78,.22),vec3(.17,2.22,.10),.045),cap(q,vec3(.17,2.22,.10),vec3(.36,2.44,.12),.045),.06),1,l); u(d,esf(q-vec3(.38,2.46,.13),.10),7,l); }
 else { vec3 h=p-vec3(0,1.86,.12); u(d,max(eli(h,vec3(.74,.56,.66)),-h.y),30,l); u(d,eli(h-vec3(0,.02,.14),vec3(.80,.075,.90)),30,l); u(d,cap(h,vec3(0,.54,-.3),vec3(0,.52,.36),.08),30,l); }
 vec3 b=p-vec3(0,1.17-.05*mboca,.585); if(mboca<.15) b.y-=1.35*b.x*b.x; u(d,eli(b,vec3(.17-.03*mboca,.045+.13*mboca,.07)),5,l); if(mboca>.3) u(d,eli(b-vec3(0,-.07,.03),vec3(.09,.05,.055)),29,l);
 if(lentes>.01){ vec3 g=e-vec3(0,1.4*(1.-lentes),.50); float v=caja(g-vec3(.02,-.02,0),vec3(.36,.22,.07),.07); u(d,v,31,g); u(d,cap(q,vec3(0,1.60+1.4*(1.-lentes),.80),vec3(.3,1.60+1.4*(1.-lentes),.80),.05),31,vec3(9)); }
 vec3 w=q-vec3(.28,1.15,-.35); w.xy=R(-.62-.05*sin(t*5.)-vuela*.75*sin(t*61.))*w.xy; w.xz=R(.35)*w.xz; float al=eli(w-vec3(.95,0,0),vec3(.98,.46,.10)); al=smax(al,-cap(w,vec3(.2,.0,.10),vec3(1.6,.10,.11),.035),.03); al=smax(al,-cap(w,vec3(.6,.03,.10),vec3(1.3,-.22,.10),.03),.03); u(d,al*.95,8,l);
 for(int i=0;i<3;i++){ float fi=float(i); float z=.25-.42*fi; float pa=(paso==0.?0.:max(0.,sin(paso+fi*2.1+s*1.57))*.26)-.14*vuela; vec3 a=vec3(.32,.62,z),r=vec3(.86+.10*fi-.15*vuela,.72+pa,z+.1),g=vec3(1.06+.12*fi-.35*vuela,.10+pa,z+.16); if(i==0&&s>0.&&mate>.5) continue; u(d,smin(cap(q,a,r,.075),cap(q,r,g,.07),.06),1,l); if(zapas<.5) u(d,eli(q-g-vec3(.05,.0,.06),vec3(.17,.10,.20)),7,l); else { vec3 z0=q-g-vec3(.03,.02,.10); u(d,smin(eli(z0-vec3(0,.03,.05),vec3(.17,.14,.27)),eli(z0-vec3(0,.10,-.08),vec3(.14,.17,.14)),.08),i==0?32:i==1?33:35,l); u(d,eli(z0-vec3(0,-.075,.04),vec3(.19,.05,.30)),4,l);} }
 if(mate>.5){ vec3 m=mix(vec3(.98,.78,.62),vec3(.62,.92,.86),codo); vec3 cd=vec3(1.05,.62,.35); u(d,smin(cap(p,vec3(.34,.80,.30),cd,.08),cap(p,cd,m+vec3(.10,-.06,-.05),.075),.06),1,l);
  vec3 g=p-m; if(mate<1.5){ float ma=smin(eli(g-vec3(0,-.02,0),vec3(.27)),cil(g-vec3(0,.18,0),.17,.10,.03),.12); u(d,ma,9,l); u(d,tor(g-vec3(0,.28,0),.165,.035),10,l); u(d,eli(g-vec3(0,.27,0),vec3(.15,.07,.15)),11,l); vec3 bo=mix(vec3(-.30,.74,.10),vec3(-.50,.34,-.12),codo); u(d,cap(g,vec3(.03,.2,0),bo,.030),10,l);} else u(d,cap2(g,vec3(.1,-.15,0),vec3(-.05,1.15,-.25),.06,.035),30,l); }
 return d*mesc; }
float mano(vec3 p){ if(hesc<.02) return 1e3; p-=hpos; if(length(p)>9.5*hesc) return length(p)-9.*hesc; p=transpose(hrot)*p/hesc; float d=9.; vec3 q=p;
 if(length(p-vec3(0,1.,-1.))>7.5) return (length(p-vec3(0,1.,-1.))-7.)*hesc;
 float a=caja(q-vec3(0,.02,-.35),vec3(1.30,.42,1.25),.40);
 for(int i=0;i<4;i++){ float x=float(i)-1.5; vec3 b=vec3(x*.70,-.02,.75); float an=x*(.10+habre*.55); float len=1.55-.16*x*x+.10*x; vec3 n=b+vec3(sin(an),-.02,cos(an))*len*.52,f=n+vec3(sin(an*1.1),-.10,cos(an*1.1))*len*.48; a=smin(a,smin(cap2(q,b,n,.36,.345),cap2(q,n,f,.345,.30),.10),.16); u(d,eli(q-f-vec3(0,.235,.10),vec3(.19,.10,.24)),13,p); }
 a=smin(a,smin(cap2(q,vec3(-.95,-.05,-.9),vec3(-1.95,-.12,-.05),.46,.37),cap2(q,vec3(-1.95,-.12,-.05),vec3(-2.25,-.16,.75),.37,.30),.12),.35); a=smin(a,eli(q-vec3(-.8,-.28,-.75),vec3(.62,.32,.85)),.25); u(d,a,12,p);
 vec3 w0=vec3(0,.05,-1.5),w1=vec3(0,2.2,-3.1),w2=vec3(0,9.,-6.0); u(d,cap(q,w0,w1,.72),12,p);
 vec3 dir=normalize(w2-w1); vec3 r=q-w1-dir*.1; float h=dot(r,dir); float rr=length(r-dir*h); float ma=max(rr-1.18-.10*sin(h*3.2+sin(q.x*2.))*smoothstep(.4,1.5,h)-.05*h,-h+.55); u(d,max(ma,-(rr-.95))*.75,14,p); u(d,length(max(abs(vec2(rr-1.10,h-.42))-vec2(.10,.26),0.))-.10,4,p); u(d,length(r-dir*.42-vec3(.80,.5,.78))-.17,10,p);
 return d*hesc; }
// persona: tipo 0 pibe, 1 mamá. pa = boca(-1..1), enojo, mira.x, mira.y ; cu = cuerpo entero
float PASO=0.;      // si no es 0, el pibe corre: es la fase del paso
float persona(vec3 p,vec3 c,float e,float gi,int tipo,vec4 pa,float cu){ p-=c; float B=cu>.5?length(p-vec3(0,-1.6,0)*e)-3.6*e:length(p-vec3(0,.2,0)*e)-1.9*e; if(B>.7) return B; p.xy=R(-gi)*p.xy; p/=e; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz);
 float ca=smin(eli(p,vec3(.95,1.05,.90)),eli(p-vec3(0,-.45,.12),vec3(.74,.62,.72)),.25); ca=smin(ca,esf(q-vec3(.97,-.08,0),.21),.10); u(d,ca,12,l); u(d,eli(p-vec3(0,-.14,.95),vec3(.17,.19,.17)),13,l);
 vec3 f=q-vec3(.36,.17,.76); u(d,eli(f,vec3(.29,.32,.17)),4,l); vec3 pu=vec3(pa.z*.13*s,pa.w*.14,.15); u(d,eli(f-pu,vec3(.105,.12,.05)),5,l); u(d,esf(f-pu-vec3(-.035*s,.045,.045),.028),4,l);
 vec3 ce=f-vec3(0,.43+.08*(1.-pa.y),.10); ce.xy=R(-.45*pa.y+.15)*ce.xy; u(d,cap2(ce,vec3(-.24,0,0),vec3(.24,0,0),.085,.06),tipo==0?23:24,l);
 u(d,eli(q-vec3(.60,-.33,.62),vec3(.17,.12,.10)),29,l);
 if(pa.x>=0.){ vec3 b=p-vec3(0,-.60,.78); u(d,eli(b,vec3(.20+.10*pa.x,.05+.22*pa.x,.12)),5,l); if(pa.x>.3) u(d,eli(b-vec3(0,-.11*pa.x-.02,.05),vec3(.15,.08,.085)),29,l); if(pa.x>.3) u(d,caja(b-vec3(0,.17*pa.x,.075),vec3(.15,.045,.04),.03),4,l); }
 else { vec3 b=p-vec3(0,-.62,.83); b.y-=-.9*b.x*b.x*(-pa.x)+.045*sin(b.x*22.); u(d,cap(b,vec3(-.26,0,0),vec3(.26,0,0),.045)*.7,5,l); }
 if(tipo==0){ float g=smax(eli(p-vec3(0,.14,-.12),vec3(1.03,1.06,.96)),-(p.y-.42+.45*smoothstep(-.2,.9,p.z)*0.-.30*max(p.z,0.)),.08); for(int i=0;i<5;i++){ float x=float(i)-2.; g=smin(g,cap2(p,vec3(x*.36,.85-.10*x*x*.6,.15),vec3(x*.56,1.62-.13*x*x,.18+.10*mod(float(i),2.)),.30,.05),.12);} u(d,g*.85,23,l); }
 else { float g=smax(eli(p-vec3(0,.12,-.16),vec3(1.08,1.10,.98)),-(p.y-.38-.34*max(p.z,0.)),.08); g=smin(g,cap2(q,vec3(.98,.4,-.1),vec3(1.0,-.45,-.15),.22,.20),.15); g=min(g,eli(p-vec3(0,1.38,-.1),vec3(.50,.44,.48))); u(d,g,24,l); u(d,esf(q-vec3(1.02,-.42,.12),.12),30,l); u(d,torz(q-vec3(.36,.17,.98),.35,.035),10,l); }
 if(cu>.5){ u(d,cap(p,vec3(0,-.9,-.05),vec3(0,-1.3,-.05),.32),12,l);
  if(tipo==0&&PASO!=0.){ float f=PASO+s*1.5708,c0=cos(f),s0=max(0.,sin(f)); u(d,caja(p-vec3(0,-2.15,-.05),vec3(.80,.95,.52),.42),14,l); vec3 co=vec3(1.12,-2.1,-.15-.55*c0),ma=vec3(.98,-1.95+.25*c0,.55-.9*c0); u(d,smin(cap(q,vec3(.66,-1.5,-.05),co,.27),cap(q,co,ma,.24),.12),14,l); u(d,caja(p-vec3(0,-2.15,.47),vec3(.09,.86,.05),.04),4,l); u(d,esf(q-ma,.27),12,l); vec3 ro=vec3(.38,-3.45+.35*s0,.30+.35*c0),pi_=vec3(.40,-3.95+.75*s0,-.15+.85*c0); u(d,smin(cap(q,vec3(.36,-2.95,-.05),ro,.26),cap(q,ro,pi_,.24),.1),1,l); u(d,eli(q-pi_-vec3(.02,-.15,.16),vec3(.30,.20,.46)),7,l); }
  else if(tipo==0){ u(d,smin(caja(p-vec3(0,-2.15,-.05),vec3(.80,.95,.52),.42),cap(q,vec3(.62,-1.55,-.05),vec3(1.02,-2.55,.15),.27),.14),14,l); u(d,caja(p-vec3(0,-2.15,.47),vec3(.09,.86,.05),.04),4,l); u(d,esf(q-vec3(1.05,-2.80,.20),.24),12,l); u(d,cap(q,vec3(.36,-3.,-.05),vec3(.38,-3.95,-.05),.26),1,l); u(d,eli(q-vec3(.42,-4.10,.14),vec3(.30,.20,.46)),7,l); }
  else { float r=mix(.72,1.32,smoothstep(-1.2,-3.6,p.y)); vec3 k=p-vec3(0,-2.4,-.05); float v=cil(k*vec3(1,1,1.25),r,1.25,.3)*.72; u(d,v,27,l); vec3 co=vec3(1.62,-2.25,.15); u(d,smin(cap2(q,vec3(.62,-1.50,-.05),co,.32,.27),cap2(q,co,vec3(.98,-2.75,.48),.27,.22),.10),27,l); u(d,esf(q-vec3(.92,-2.80,.52),.24),12,l); u(d,smax(v-.05,abs(p.y+2.35)-.13,.05),30,l); u(d,cap(q,vec3(.36,-3.5,-.05),vec3(.38,-3.95,-.05),.22),12,l); u(d,eli(q-vec3(.42,-4.10,.14),vec3(.28,.20,.44)),3,l); } }
 return d*e; }
float taza(vec3 z){ float d=9.; if(length(z-vec3(0,1.,0))>2.8) return length(z-vec3(0,1.,0))-2.1; float ta=max(cil(z-vec3(0,1.1,0),1.05-.05*(1.1-z.y),1.1,.14),-cil(z-vec3(0,1.6,0),.86,1.2,.08)); u(d,ta*.95,19,z); u(d,cil(z-vec3(0,1.75,0),.88,.05,.02),9,z); vec3 y=z-vec3(-1.15,1.15,0); u(d,length(vec2(length(y.xy)-.50,y.z))-.16,19,z); vec3 c=z-vec3(.25,1.12,1.0); c.x=abs(c.x); u(d,cap(c,vec3(0,-.24,0),vec3(.17,.10,0),.15),4,z); return d; }
float anicos(vec3 z,float g){ float d=9.; float B=length(z-vec3(0,1.2,0))-1.6-5.*g; if(B>.5) return B; for(int i=0;i<13;i++){ float f=float(i); float a=f*2.4; vec3 v=vec3(cos(a)*(1.6+1.3*fract(f*.37)),3.2+3.4*fract(f*.61),sin(a)*1.5+.9); vec3 c=vec3(cos(a)*.6,.5+1.2*fract(f*.31),sin(a)*.6)+v*g-vec3(0,7.5,0)*g*g; c.y=max(c.y,.12); vec3 q=z-c; float r=f+g*(5.+f)*step(.13,c.y); q.xy=R(r)*q.xy; q.yz=R(r*.7)*q.yz; if(i<9) u(d,caja(q,vec3(.42,.32,.10)*(.7+.5*fract(f*.77)),.09),i==4?4:19,q); else u(d,esf(z-c,.17),9,q);} return d; }
float cocina(vec3 p){ float d=9e3; u(d,p.y+.03*vn(p*vec3(.35,1,1.5)),15,p); u(d,p.z+7.5-.06*vn(p*.8),16,p); u(d,caja(p-vec3(0,.6,-7.4),vec3(30,.7,.25),.1),17,p);
 vec3 v=p-vec3(-3.3,6.6,-7.4); float ve=max(caja(v,vec3(2.3,3.0,.30),.12),-caja(v,vec3(1.95,2.65,1.),.05)); ve=min(ve,min(caja(v,vec3(.11,2.8,.16),.06),caja(v,vec3(2.1,.11,.16),.06))); u(d,ve,17,p); u(d,caja(v+vec3(0,0,.08),vec3(2.0,2.7,.10),.01),18,v);
 vec3 m=p-vec3(3.7,0,-2.4); if(length(m)<3.2){ u(d,max(eli(m-vec3(0,.28,0),vec3(1.95,.26,1.5)),-eli(m-vec3(0,.50,0),vec3(1.6,.26,1.2))),20,m); vec3 c=m-vec3(0,.72,-.25); float a=atan(c.x,c.z+.35); float r=length(c.xz+vec2(0,.35)); float gr=.46*(1.-pow(min(abs(a)/2.15,1.),2.2)*.72); gr*=1.+.13*abs(sin(a*5.5)); float me=length(vec2(r-.95,c.y))-gr; if(abs(a)>2.15) me=max(me,.12); u(d,me*.75,21,m);} else u(d,length(m)-2.3,20,m);
 for(int i=0;i<5;i++){ float fi=float(i); vec3 b=vec3(sin(fi*2.4)*(1.5+.42*fi),.07,1.7+cos(fi*3.7)*1.0); if(golpe>=0.) b.y+=max(0.,(5.2+2.*sin(fi*5.))*golpe-11.*golpe*golpe); u(d,esf(p-b,.09+.05*sin(fi*9.)),21,p-b); }
 int m0=M; vec3 l0=L; if(tzpos.x>-50.){ float b=tzrota>0.?anicos(p-tzpos,tzrota):taza(p-tzpos); if(b<d) d=b; else {M=m0;L=l0;} } return d; }
float letra(vec3 p,sampler2D X,vec4 T,int m){ if(T.w<.02) return 1e3; vec3 q=p-T.xyz; q.yz=R(tl)*q.yz; q/=T.w; float b=caja(q,vec3(3.0,1.0,.4),.1); if(b>.4) return b*T.w; vec2 k=q.xy/vec2(5.6,1.8667)+.5; float d=texture(X,clamp(k,.003,.997)).r*100./768.*5.6; vec2 w=vec2(d-.03,abs(q.z)-.20); M=m; L=p-T.xyz; return (length(max(w+.10,0.))+min(max(w.x+.10,w.y+.10),0.)-.10)*T.w*.8; }
//ESCENA
float dist(vec3 p){ float d=escena(p); int m=M; vec3 l=L;
#ifdef MOSCA
 J(mosca(p))
#endif
#ifdef MANO
 J(mano(p))
#endif
 J(letra(p,TX0,tp0,int(tc.x))) J(letra(p,TX1,tp1,int(tc.y))) J(letra(p,TX2,tp2,int(tc.z)))
 M=m;L=l; return d; }
vec3 nor(vec3 p,float e){ vec2 k=vec2(1,-1)*e; vec3 g=k.xyy*dist(p+k.xyy)+k.yyx*dist(p+k.yyx)+k.yxy*dist(p+k.yxy)+k.xxx*dist(p+k.xxx); float w=length(g); return w>1e-9?g/w:normalize(cam-p); }
float ruid(){return fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5);}
float som(vec3 p,vec3 l,float k){ float r=1.,s=.04+.10*ruid(); for(int i=0;i<26;i++){ float h=dist(p+l*s); r=min(r,.5+.5*h*k/s); if(r<0.) break; s+=clamp(h,.05,.6); if(s>11.) break; } r=max(r,0.); return r*r*(3.-2.*r); }
float rel(vec3 p,float f){ p+=seed*.13; float a=vn(p*2.3)*.55+vn(p*6.)*.22; vec3 c=floor(p*.9+.5); vec3 g=p*.9-c+(.3*vec3(h1(c),h1(c+7.),h1(c+3.))-.15); float r=length(g*vec3(1,1.35,1)); float hu=sin((r+.05*vn(p*3.))*70.)*smoothstep(.42,.18,r)*step(.35,h1(c+1.)); return a+hu*.045*f+vn(p*24.)*.05; }
vec3 color(int m,vec3 l,vec3 p,out float br,out float hu){ br=.35; hu=1.; vec3 c=vec3(1,0,1); if(pinta(m,l,p,br,hu,c)) return c;
 if(m==1) return vec3(.075,.10,.24); if(m==2) return vec3(.05,.50,.52); if(m==3){br=.6;return vec3(.80,.045,.07);} if(m==4){hu=.4;br=.5;return vec3(.90,.86,.78);} if(m==5){br=1.;hu=.2;return vec3(.012,.012,.03);} if(m==6) return vec3(.55,.02,.06); if(m==7) return vec3(.95,.42,.04);
 if(m==8){br=.8;hu=.5;return vec3(.45,.80,.88);} if(m==9) return vec3(.30,.10,.035); if(m==10){br=1.6;hu=.3;return vec3(.62,.64,.70);} if(m==11) return vec3(.16,.34,.04);
 if(m==12) return mix(vec3(.86,.38,.24),vec3(.80,.29,.19),vn(l*1.6)); if(m==13){br=.6;return vec3(.95,.56,.44);} if(m==14) return mix(vec3(.02,.42,.27),vec3(.02,.36,.24),vn(l*2.));
 if(m==15){ float ta=floor(l.x/1.9+.5); float g=vn(vec3(l.x*7.+ta*9.,1.,l.z*.55+ta*4.)); vec3 c=mix(vec3(.40,.165,.06),vec3(.56,.26,.10),g); float j=fract(l.x/1.9+.5); c*=mix(.35,1.,smoothstep(.0,.035,min(j,1.-j))); return c*(.86+.28*h1(vec3(ta,3,1))); }
 if(m==16){ vec2 g=l.xy*.75+vec2(0,.3); g.x+=.5*mod(floor(g.y),2.); return mix(cp1,cp2,smoothstep(.24,.20,length(fract(g)-.5))); }
 if(m==17) return vec3(.88,.80,.66); if(m==18){ br=.1; EM=.75; return mix(vec3(.35,.68,1.1),vec3(.30,.62,.20),smoothstep(-.6,-.75,l.y-.35*sin(l.x*1.6))); }
 if(m==19) return vec3(.90,.10,.26); if(m==20) return vec3(.06,.55,.54); if(m==21){br=.7;return mix(vec3(.72,.30,.06),vec3(.92,.55,.16),vn(l*5.));}
 if(m==22) return vec3(.98,.63,.05); if(m==23) return vec3(.93,.27,.03); if(m==24) return vec3(.62,.07,.03); if(m==27) return vec3(.24,.09,.50); if(m==29) return vec3(.92,.22,.22); if(m==30) return vec3(.98,.60,.04); if(m==31){br=2.2;hu=.1;return mix(vec3(.015,.015,.04),vec3(.25,.18,.6),smoothstep(.05,.0,abs(l.x+l.y+.1)-.05));} if(m==32) return vec3(.90,.06,.08); if(m==33) return vec3(.05,.60,.16); if(m==35) return vec3(.02,.42,.75); if(m==36) return vec3(.90,.84,.74); return c; }
void main(){ vec2 s=(uv*2.-1.)*vec2(.5625,1.); vec3 f=normalize(mir-cam),r=normalize(cross(f,vec3(0,1,0))),v=cross(r,f); vec3 rd=normalize(f*foc+r*s.x+v*s.y); float d=.5,h=0.;
 for(int i=0;i<110;i++){ h=dist(cam+rd*d); if(h<.0012*d||d>40.) break; d+=h*.92; }
 vec3 p=cam+rd*d; dist(p); int m=M; vec3 l=L; float br,hu; vec3 al=color(m,l,p,br,hu); float em=EM; al=pow(al,vec3(1.05));
 vec3 n=nor(p,.004+.0008*d); { float am=(m==15||m==16)?.024:.050; float e=.012; float r0=rel(l,hu); vec3 g=vec3(rel(l+vec3(e,0,0),hu),rel(l+vec3(0,e,0),hu),rel(l+vec3(0,0,e),hu))-r0; g/=e; n=normalize(n-am*(g-n*dot(g,n))*1.5); }
 float di=dot(n,kl); float so=di>-.2?som(p+n*.03,kl,7.):0.; vec3 wr=vec3(.30,.12,.10); vec3 df=clamp((di+wr)/(1.+wr),0.,1.)*so;
 float ao=1.; for(int j=1;j<=4;j++){ float e=.10*float(j*j)*.6; ao-=(e-dist(p+n*e))*.34/float(j)/(.35+e); } ao=clamp(ao,.08,1.);
 float fr=pow(1.-max(dot(n,-rd),0.),4.); vec3 hv=normalize(kl-rd); float sp=pow(max(dot(n,hv),0.),28.)*.35*br*so+pow(max(dot(n,hv),0.),160.)*br*so*.8;
 vec3 c=al*(kc*df+fc*(.55+.45*n.y)*ao*1.35+vec3(.38,.16,.06)*max(-n.y,0.)*ao*.55); c+=al*rc*(m==15?.35:1.)*pow(max(dot(n,rl),0.),1.5)*ao*.55+rc*fr*max(dot(n,rl)+.35,0.)*.35*ao; c+=kc*sp*.5+fc*fr*.35*ao; c*=mix(vec3(1),vec3(.82,.72,.78)+.28*ao,.6);
 if(m==10) c+=vec3(.5,.6,.75)*pow(vn(reflect(rd,n)*3.+4.),2.)*ao; c=mix(c,al*1.15,em); if(any(isnan(c))||any(isinf(c))) c=al*.6; o=vec4(c,d); }   // un solo píxel NaN se vuelve una mancha negra con el desenfoque
