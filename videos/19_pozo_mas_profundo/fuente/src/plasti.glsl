#version 330
in vec2 uv; out vec4 o;
uniform vec3 cam,mir; uniform float foc,toma,t,seed;
uniform vec3 mpos; uniform float mesc,parp,ceja,codo,inc,paso; uniform vec2 mira;
uniform vec3 hpos; uniform float hcab,habre,golpe; uniform vec3 tpos; uniform float tesc; uniform sampler2D TX;
mat2 R(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float esf(vec3 p,float r){return length(p)-r;}
float eli(vec3 p,vec3 r){float k=length(p/r);return k<.001?-min(r.x,min(r.y,r.z)):k*(k-1.)/length(p/(r*r));}
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.))-r;}
float cap2(vec3 p,vec3 a,vec3 b,float r,float s){vec3 q=p-a,d=b-a;float h=clamp(dot(q,d)/dot(d,d),0.,1.);return length(q-d*h)-mix(r,s,h);}
float caja(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float tor(vec3 p,float a,float b){return length(vec2(length(p.xz)-a,p.y))-b;}
float cil(vec3 p,float r,float h,float e){vec2 d=vec2(length(p.xz)-r,abs(p.y)-h)+e;return min(max(d.x,d.y),0.)+length(max(d,0.))-e;}
float h1(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float vn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
// materiales
int M; vec3 L; 
void u(inout float d,float e,int m,vec3 l){ if(e<d){d=e;M=m;L=l;} }
float mosca(vec3 p){ if(mesc<.02) return 1e3; p-=mpos; float B=length(p-vec3(0,1.1*mesc,0))-2.5*mesc; if(B>.6) return B; p/=max(mesc,.001); p.xy=R(inc)*p.xy; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz);
 float re=.035*sin(t*3.); p.y-=re*.4; q.y-=re*.4;
 // cuerpo
 float ab=eli(p-vec3(0,.72,-.45),vec3(.62,.56,.80)); u(d,ab-.0,1,l);
 for(int i=0;i<3;i++){ float z=-.95+.36*float(i); float an=abs(p.z-z)-.075; u(d,smax(ab-.045,an,.08),2,l); }
 u(d,smin(eli(p-vec3(0,.86,.12),vec3(.50,.50,.46)),esf(p-vec3(0,1.25,.20),.40),.2),1,l);
 // ojos
 vec3 e=q-vec3(.43,1.52,.30); u(d,esf(e,.47),3,l);
 vec3 f=normalize(vec3(-.08,.0,1.)); u(d,eli(e-f*.24,vec3(.33,.34,.27)),4,l);
 vec3 dir=normalize(vec3(mira.x*.62*s-.05,mira.y*.55,1.)); vec3 c=vec3(0,0,.0)+f*.24+dir*vec3(.20,.22,.25); u(d,eli(e-c,vec3(.165,.175,.055)),5,l);
 u(d,esf(e-c-vec3(-.055*s,.07,.045),.040),4,l);
 // párpado: cascarón que baja
 float pl=mix(-.33,.42,parp); vec3 k=e-f*.24; float cas=eli(k,vec3(.375,.385,.315)); cas=smax(cas,-(k.y-pl+.10*k.x*(1.-ceja)),.03); u(d,cas,6,l);
 // cejas
 float cy=.46+.11*ceja; vec3 ce=e-vec3(0,cy,.27); ce.y+=.9*ce.x*ce.x-.04; ce.xy=R(.10-.25*ceja)*ce.xy; u(d,cap2(ce,vec3(-.20,0,0),vec3(.19,0,0),.078,.05)*.9,1,l);
 // antenas
 u(d,smin(cap(q,vec3(.10,1.78,.22),vec3(.17,2.22,.10),.045),cap(q,vec3(.17,2.22,.10),vec3(.36,2.44,.12),.045),.06),1,l); u(d,esf(q-vec3(.38,2.46,.13),.10),7,l);
 // boca: sonrisa
 vec3 b=p-vec3(0,1.17,.585); b.y-=.45*b.x*b.x*3.; u(d,eli(b,vec3(.17,.045,.07)),5,l);
 // alas
 vec3 w=q-vec3(.28,1.15,-.35); w.xy=R(-.62-.05*sin(t*5.))*w.xy; w.xz=R(.35)*w.xz; float al=eli(w-vec3(.95,0,0),vec3(.98,.46,.10)); al=smax(al,-cap(w,vec3(.2,.0,.10),vec3(1.6,.10,.11),.035),.03); al=smax(al,-cap(w,vec3(.6,.03,.10),vec3(1.3,-.22,.10),.03),.03); u(d,al,8,l);
 // patas
 for(int i=0;i<3;i++){ float fi=float(i); float z=.25-.42*fi; float pa=paso==0.?0.:max(0.,sin(paso+fi*2.1+s*1.57))*.22; vec3 a=vec3(.32,.62,z),r=vec3(.86+.10*fi,.72+pa,z+.1),g=vec3(1.06+.12*fi,.10+pa,z+.16); if(i==0&&s>0.) continue; u(d,smin(cap(q,a,r,.075),cap(q,r,g,.07),.06),1,l); u(d,eli(q-g-vec3(.05,.0,.06),vec3(.17,.10,.20)),7,l); }
 // brazo con mate
 vec3 m=mix(vec3(.98,.78,.62),vec3(.62,.92,.86),codo); vec3 cd=vec3(1.05,.62,.35); u(d,smin(cap(p,vec3(.34,.80,.30),cd,.08),cap(p,cd,m+vec3(.10,-.06,-.05),.075),.06),1,l);
 vec3 g=p-m; float ma=smin(eli(g-vec3(0,-.02,0),vec3(.27,.27,.27)),cil(g-vec3(0,.18,0),.17,.10,.03),.12); u(d,ma,9,l); u(d,tor(g-vec3(0,.28,0),.165,.035),10,l); u(d,eli(g-vec3(0,.27,0),vec3(.15,.07,.15)),11,l);
 vec3 bo=mix(vec3(-.30,.74,.10),vec3(-.50,.34,-.12),codo); u(d,cap(g,vec3(.03,.2,0),bo,.030),10,l);
 return d*mesc; }
float mano(vec3 p){ p-=hpos; float B=length(p-vec3(0,2.,-1.6))-5.6; vec3 l0=p; p.yz=R(-hcab)*p.yz; float d=9.; vec3 q=p; float k=.42;
 if(length(p-vec3(0,1.,-1.))>7.5) return length(p-vec3(0,1.,-1.))-7.;
 float a=caja(q-vec3(0,.02,-.35),vec3(1.30,.42,1.25),.40);
 for(int i=0;i<4;i++){ float x=float(i)-1.5; vec3 b=vec3(x*.70,-.02,.75); float an=x*(.10+habre*.55); float len=1.55-.16*x*x+.10*x; vec3 n=b+vec3(sin(an),-.02,cos(an))*len*.52,f=n+vec3(sin(an*1.1),-.10,cos(an*1.1))*len*.48; float fi=smin(cap2(q,b,n,.36,.345),cap2(q,n,f,.345,.30),.10); a=smin(a,fi,.16); vec3 uu=q-f-vec3(0,.235,.10); u(d,eli(uu,vec3(.19,.10,.24)),13,p); }
 a=smin(a,smin(cap2(q,vec3(-.95,-.05,-.9),vec3(-1.95,-.12,-.05),.46,.37),cap2(q,vec3(-1.95,-.12,-.05),vec3(-2.25,-.16,.75),.37,.30),.12),.35);
 a=smin(a,eli(q-vec3(-.8,-.28,-.75),vec3(.62,.32,.85)),.25);
 // pliegues de la palma
 vec3 pz=q-vec3(0,-.42,0); a=smax(a,-cap(pz,vec3(-.9,.0,.35),vec3(.55,.0,.15),.045),.09); a=smax(a,-cap(pz,vec3(-.35,.0,-.15),vec3(1.0,.0,.42),.045),.09); a=smax(a,-smin(cap(pz,vec3(-.55,0,.2),vec3(-.15,0,-.6),.04),cap(pz,vec3(-.15,0,-.6),vec3(-.2,0,-1.2),.04),.1),.09);
 u(d,a,12,p);
 // muñeca, puño y manga
 vec3 w0=vec3(0,.05,-1.5),w1=vec3(0,2.2,-3.1),w2=vec3(0,9.,-6.0); u(d,cap(q,w0,w1,.72),12,p);
 vec3 dir=normalize(w2-w1); vec3 r=q-w1-dir*.1; float h=dot(r,dir); float rr=length(r-dir*h); float ma=max(rr-1.18-.10*sin(h*3.2+sin(q.x*2.))*smoothstep(.4,1.5,h)-.05*h,-h+.55); ma=max(ma,-(rr-.95)*1.); u(d,ma*.75,14,p); vec2 cu=vec2(rr-1.10,h-.42); u(d,length(max(abs(cu)-vec2(.10,.26),0.))-.10,4,p); u(d,length(r-dir*.42-vec3(.75,-.15,1.0)*.0-vec3(.80,.5,.78))-.17,10,p);
 return d; }
float cosas(vec3 p){ float d=9e3; 
 u(d,p.y+.03*vn(p*vec3(.35,1,1.5)),15,p); 
 u(d,p.z+7.5-.06*vn(p*.8),16,p);
 // marco inferior
 u(d,caja(p-vec3(0,.6,-7.4),vec3(30,.7,.25),.1),17,p);
 // ventana
 vec3 v=p-vec3(-3.3,6.6,-7.4); float ve=max(caja(v,vec3(2.3,3.0,.30),.12),-caja(v,vec3(1.95,2.65,1.),.05)); ve=min(ve,min(caja(v,vec3(.11,2.8,.16),.06),caja(v,vec3(2.1,.11,.16),.06))); u(d,ve,17,p); u(d,caja(v+vec3(0,0,.08),vec3(2.0,2.7,.10),.01),18,v);
 // taza
 vec3 z=p-vec3(-3.35,0,-2.6); if(length(z-vec3(0,1.,0))<2.6){ float ta=max(cil(z-vec3(0,1.1,0),1.05-.10*(1.1-z.y)*.5,1.1,.14),-cil(z-vec3(0,1.6,0),.86,1.2,.08)); u(d,ta*.95,19,z); vec3 y=z-vec3(-1.15,1.15,0); u(d,length(vec2(length(y.xy)-.50,y.z))-.16,19,z); vec3 c=z-vec3(.25,1.12,1.0); c.x=abs(c.x); u(d,cap(c,vec3(0,-.24,0),vec3(.17,.10,0),.15),4,z);} else u(d,length(z-vec3(0,1.,0))-1.9,19,z);
 // medialuna en un plato
 vec3 m=p-vec3(3.7,0,-2.4); if(length(m)<3.2){ u(d,max(eli(m-vec3(0,.28,0),vec3(1.95,.26,1.5)),-eli(m-vec3(0,.50,0),vec3(1.6,.26,1.2))),20,m); vec3 c=m-vec3(0,.72,-.25); float a=atan(c.x,c.z+.35); float r=length(c.xz+vec2(0,.35)); float gr=.46*(1.-pow(min(abs(a)/2.15,1.),2.2)*.72); gr*=1.+.13*abs(sin(a*5.5)); float me=length(vec2(r-.95,c.y))-gr; if(abs(a)>2.15) me=max(me,.12); u(d,me*.75,21,m);} else u(d,length(m)-2.3,20,m);
 // migas; saltan con el golpe
 for(int i=0;i<7;i++){ float fi=float(i); vec3 b=vec3(sin(fi*2.4)*(1.5+.42*fi),.07,1.7+cos(fi*3.7)*1.0); if(golpe>=0.){ float g=golpe; b.y+=max(0.,(5.2+2.*sin(fi*5.))*g-11.*g*g); b.xz*=1.+.5*min(g,.5);} u(d,esf(p-b,.09+.05*sin(fi*9.)),21,p-b); }
 return d; }
float letras(vec3 p){ p-=tpos; p.x/=1.; float e=tesc; vec3 q=p/e; float b=caja(q,vec3(3.0,1.0,.4),.1); if(tesc<.02) return 1e3; if(b>.4) return b*e; vec2 k=q.xy/vec2(5.6,1.8667)+.5; float d=texture(TX,clamp(k,.003,.997)).r*100./768.*5.6; vec2 w=vec2(d-.03,abs(q.z)-.20); return (length(max(w+.10,0.))+min(max(w.x+.10,w.y+.10),0.)-.10)*e*.8; }
float map(vec3 p){ float d=cosas(p); float s=mosca(p),h; if(s<d) d=s; else { } int m=M; return d; }
float dist(vec3 p){ float a=cosas(p); a=min(a,mosca(p)); a=min(a,mano(p)); return min(a,letras(p)); }
int quien(vec3 p,out vec3 l){ float a=cosas(p); int m=M; l=L; float b=mosca(p); if(b<a){a=b;m=M;l=L;} b=mano(p); if(b<a){a=b;m=M;l=L;} b=letras(p); if(b<a){m=22;l=p-tpos;} return m; }
vec3 nor(vec3 p,float e){ vec2 k=vec2(1,-1)*e; return normalize(k.xyy*dist(p+k.xyy)+k.yyx*dist(p+k.yyx)+k.yxy*dist(p+k.yxy)+k.xxx*dist(p+k.xxx)); }
float som(vec3 p,vec3 l,float k){ float r=1.,s=.04+.10*fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5); for(int i=0;i<26;i++){ float h=dist(p+l*s); r=min(r,.5+.5*h*k/s); if(r<0.) break; s+=clamp(h,.05,.6); if(s>11.) break; } r=max(r,0.); return r*r*(3.-2.*r); }
// huellas dactilares y abolladuras
float rel(vec3 p,float f){ p+=seed*.13; float a=vn(p*2.3)*.55+vn(p*6.)*.22; vec3 c=floor(p*.9+.5); vec3 g=p*.9-c+(.3*vec3(h1(c),h1(c+7.),h1(c+3.))-.15); float r=length(g*vec3(1,1.35,1)); float hu=sin((r+.05*vn(p*3.))*70.)*smoothstep(.42,.18,r)*step(.35,h1(c+1.)); return a+hu*.045*f+vn(p*24.)*.05; }
vec3 color(int m,vec3 l,vec3 p,out float br,out float hu){ br=.35; hu=1.;
 if(m==1) return vec3(.075,.10,.24); if(m==2) return vec3(.05,.50,.52); if(m==3){br=.6; return vec3(.80,.045,.07);} if(m==4){hu=.4;br=.5;return vec3(.90,.86,.78);} if(m==5){br=1.;hu=.2;return vec3(.012,.012,.03);} if(m==6) return vec3(.55,.02,.06); if(m==7) return vec3(.95,.42,.04);
 if(m==8){br=.8;hu=.5;return vec3(.45,.80,.88);} if(m==9) return vec3(.30,.10,.035); if(m==10){br=1.6;hu=.3;return vec3(.62,.64,.70);} if(m==11) return vec3(.16,.34,.04);
 if(m==12) return mix(vec3(.86,.38,.24),vec3(.80,.29,.19),vn(l*1.6)); if(m==13){br=.8;return vec3(.97,.66,.56);} if(m==14) return mix(vec3(.02,.42,.27),vec3(.02,.36,.24),step(.5,fract(l.y*.0+vn(l*2.))));
 if(m==15){ float ta=floor(l.x/1.9+.5); float g=vn(vec3(l.x*7.+ta*9.,1.,l.z*.55+ta*4.)); vec3 c=mix(vec3(.40,.165,.06),vec3(.56,.26,.10),g); float j=abs(fract(l.x/1.9)-.0); c*=mix(.35,1.,smoothstep(.0,.035,min(j,1.-j))); return c*(.86+.28*h1(vec3(ta,3,1))); }
 if(m==16){ vec2 g=l.xy*.75+vec2(0,.3); g.x+=.5*mod(floor(g.y),2.); vec2 c=fract(g)-.5; float r=length(c); return mix(toma<1.5?vec3(.86,.40,.10):vec3(.22,.20,.55),toma<1.5?vec3(.95,.62,.26):vec3(.34,.30,.72),smoothstep(.24,.20,r)); }
 if(m==17) return vec3(.88,.80,.66); if(m==18){ br=.1; float s=smoothstep(-.6,-.75,l.y-.35*sin(l.x*1.6)); return mix(toma<1.5?vec3(.45,.85,1.5):vec3(.10,.14,.45),toma<1.5?vec3(.35,.75,.25):vec3(.04,.12,.18),s); }
 if(m==19) return vec3(.90,.14,.30); if(m==20) return vec3(.06,.55,.54); if(m==21){br=.7;return mix(vec3(.72,.30,.06),vec3(.92,.55,.16),vn(l*5.));} return toma<1.5?vec3(.98,.66,.05):vec3(.98,.60,.05); }
void main(){ vec2 s=(uv*2.-1.)*vec2(.5625,1.); vec3 f=normalize(mir-cam),r=normalize(cross(f,vec3(0,1,0))),v=cross(r,f); vec3 rd=normalize(f*foc+r*s.x+v*s.y); float d=.5,h=0.; int i=0; 
 for(i=0;i<110;i++){ h=dist(cam+rd*d); if(h<.0012*d||d>40.) break; d+=h*.92; }
 vec3 p=cam+rd*d,l; int m=quien(p,l); float br,hu; vec3 al=color(m,l,p,br,hu); al=pow(al,vec3(1.05));
 vec3 n=nor(p,.004+.0008*d); { float am=(m==15||m==16)?.024:.050; float e=.012; float r0=rel(l,hu); vec3 g=vec3(rel(l+vec3(e,0,0),hu),rel(l+vec3(0,e,0),hu),rel(l+vec3(0,0,e),hu))-r0; g/=e; n=normalize(n-am*(g-n*dot(g,n))*1.5); }
 bool B=toma>1.5; vec3 kl=B?normalize(vec3(-.55,.75,.45)):normalize(vec3(.62,.85,.62)); vec3 kc=B?vec3(.95,1.0,1.65)*.95:vec3(1.75,1.30,.86)*.98; vec3 fc=B?vec3(.30,.16,.50):vec3(.17,.23,.40); vec3 rl=B?normalize(vec3(.75,.35,-.65)):normalize(vec3(-.75,.5,-.55)); vec3 rc=B?vec3(2.2,1.05,.35):vec3(1.4,.95,.6);
 float di=dot(n,kl); float so=di>-.2?som(p+n*.03,kl,7.):0.; vec3 wr=vec3(.30,.12,.10); vec3 df=clamp((di+wr)/(1.+wr),0.,1.)*mix(so,1.,.0); 
 float ao=1.; for(int j=1;j<=4;j++){ float e=.10*float(j*j)*.6; ao-=(e-dist(p+n*e))*.34/float(j)/ (.35+e); } ao=clamp(ao,.08,1.);
 float fr=pow(1.-max(dot(n,-rd),0.),4.); vec3 hv=normalize(kl-rd); float sp=pow(max(dot(n,hv),0.),28.)*.35*br*so+pow(max(dot(n,hv),0.),160.)*br*so*.8;
 float sk=.55+.45*n.y; vec3 c=al*(kc*df+fc*sk*ao*1.35+(B?vec3(.35,.13,.05):vec3(.40,.17,.06))*max(-n.y,0.)*ao*.55); c+=al*rc*(m==15?.35:1.)*pow(max(dot(n,rl),0.),1.5)*ao*.55+rc*fr*max(dot(n,rl)+.35,0.)*.35*ao; c+=kc*sp*.5; c+=fc*fr*.35*ao; c*=mix(vec3(1),vec3(.82,.72,.78)+.28*ao,.6);
 if(m==10) c+=vec3(.5,.6,.75)*pow(vn(reflect(rd,n)*3.+4.),2.)*ao; if(m==18) c=al*(B?.8:.95);
 o=vec4(c,d); }
