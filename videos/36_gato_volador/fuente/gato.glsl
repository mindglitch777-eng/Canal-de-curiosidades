// Piezas del video 36: el gato (sirve para cualquier pose) y sus amigos. Va después de medico.glsl.
// c: centro de la cabeza; e: escala por eje (para aplastarlo); r: rotación; k: (boca -1..1, enojo, mira x, mira y); b: dónde termina el cuerpo;
// m0 m1: patas de adelante; p0 p1: patas de atrás; x: (diente roto, membrana de ardilla, vendas, pelaje 0 naranja 1 fantasma 2 oro 3 gris 4 violeta 5 milanesa); y: (ojos en cruz, lentes, corona, aureola)
// Todo en medidas propias: cabeza en 0, pies parado en y=-3.4, sentado en y=-3.1
struct Ga{vec3 c,e;mat3 r;vec4 k;vec3 b,m0,m1,p0,p1;vec4 x,y;};
uniform vec3 Ac,Ae,Ab,Am0,Am1,Ap0,Ap1; uniform mat3 Ar; uniform vec4 Ak,Ax,Ay;
uniform vec3 Bc,Be,Bb,Bm0,Bm1,Bp0,Bp1; uniform mat3 Br; uniform vec4 Bk,Bx,By;
uniform float gt,ht;                       // inclinación hacia adelante de cada persona
#define GA Ga(Ac,Ae,Ar,Ak,Ab,Am0,Am1,Ap0,Ap1,Ax,Ay)
#define GB Ga(Bc,Be,Br,Bk,Bb,Bm0,Bm1,Bp0,Bp1,Bx,By)
float tri(vec3 p,vec3 a,vec3 b,vec3 c){ vec3 ba=b-a,pa=p-a,cb=c-b,pb=p-b,ac=a-c,pc=p-c,n=cross(ba,ac); return sqrt((sign(dot(cross(ba,n),pa))+sign(dot(cross(cb,n),pb))+sign(dot(cross(ac,n),pc))<2.)?min(min(dot(ba*clamp(dot(ba,pa)/dot(ba,ba),0.,1.)-pa,ba*clamp(dot(ba,pa)/dot(ba,ba),0.,1.)-pa),dot(cb*clamp(dot(cb,pb)/dot(cb,cb),0.,1.)-pb,cb*clamp(dot(cb,pb)/dot(cb,cb),0.,1.)-pb)),dot(ac*clamp(dot(ac,pc)/dot(ac,ac),0.,1.)-pc,ac*clamp(dot(ac,pc)/dot(ac,ac),0.,1.)-pc)):dot(n,pa)*dot(n,pa)/dot(n,n)); }
float gato(vec3 p,Ga g){ p=transpose(g.r)*(p-g.c); float es=min(g.e.x,min(g.e.y,g.e.z)); p/=g.e; float B=length(p-vec3(0,-1.1,-.4))-3.9; if(B>.5) return B*es; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); int ti=int(g.x.w); int fu=100+ti; int cr=ti==0||ti==3||ti==4?4:fu; bool fa=ti==1;
 float ca=smin(eli(p,vec3(1.10,.92,.86)),eli(q-vec3(.45,-.32,.36),vec3(.52,.44,.44)),.25); ca=smin(ca,cap2(q,vec3(.62,.50,0),vec3(.88,1.26,-.05),.36,.09),.10); u(d,ca,fu,l); u(d,cap2(q,vec3(.63,.60,.23),vec3(.84,1.12,.08),.17,.04),29,l);
 u(d,eli(q-vec3(.19,-.36,.80),vec3(.27,.21,.20)),cr,l+vec3(9)); u(d,eli(p-vec3(0,-.17,.97),vec3(.14,.10,.09)),29,l);
 for(int i=0;i<2;i++) u(d,cap(q,vec3(.42,-.32-.10*float(i),.88),vec3(1.50,-.12-.34*float(i)+.05*sin(t*9.),.80),.024),4,l);
 vec3 f=q-vec3(.43,.17,.68);
 if(g.y.x>.5){ u(d,min(cap(f,vec3(-.2,-.2,.17),vec3(.2,.2,.12),.065),cap(f,vec3(-.2,.2,.17),vec3(.2,-.2,.12),.065)),5,l); }
 else { u(d,eli(f,vec3(.32,.37,.20)),110,l); vec3 pu=vec3(g.k.z*.14*s,g.k.w*.15,.165); u(d,eli(f-pu,vec3(.115+.05*max(g.k.x,0.),.215,.055)),5,l); u(d,esf(f-pu-vec3(-.045*s,.08,.045),.042),4,l); }
 if(g.y.y>.5){ u(d,caja(f-vec3(0,0,.22),vec3(.40,.25,.07),.07),31,f); u(d,cap(q,vec3(0,.22,.92),vec3(.4,.22,.92),.05),31,vec3(9)); }
 vec3 ce=f-vec3(0,.47+.08*(1.-g.k.y),.08); ce.xy=R(-.45*g.k.y+.10)*ce.xy; if(ti!=5) u(d,cap2(ce,vec3(-.22,0,0),vec3(.24,0,0),.075,.05),9,l);
 if(g.k.x>.15){ vec3 b=p-vec3(0,-.62,.66); float o=g.k.x; u(d,eli(b,vec3(.24+.10*o,.08+.26*o,.22)),5,l); u(d,eli(b-vec3(0,-.14*o,.14),vec3(.17,.10,.10)),29,l); vec3 z=b-vec3(0,.17*o,.20); u(d,cap2(z,vec3(-.17,.04,0),vec3(-.17,-.17,.02),.065,.012),4,l); float h=g.x.x>.5?-.03:-.17; u(d,cap2(z,vec3(.17,.04,0),vec3(.17,h,.02),.065,g.x.x>.5?.055:.012),4,l); }
 else { vec3 b=q-vec3(.15,-.55,.92); b.y-=1.8*b.x*b.x*(g.k.x<-.3?-1.:1.); u(d,cap(b,vec3(-.14,0,0),vec3(.14,0,0),.035)*.7,5,l); if(g.x.x>.5) u(d,caja(p-vec3(.17,-.62,.93),vec3(.07,.06,.04),.02),4,l); }
 float cu=cap2(p,vec3(0,-1.0,-.10),g.b,.52,.68); if(fa) cu=smin(cu,cap2(p,g.b,g.b+vec3(.35*sin(t*5.+g.c.x),-1.0,-.1),.62,.08),.2); u(d,cu,fu,l+vec3(0,0,7)); if(g.b.z>-1.&&!fa) u(d,cap2(p,vec3(0,-1.15,.12),g.b+vec3(0,.05,.22),.36,.52),cr,l+vec3(9));
 if(!fa) for(int i=0;i<4;i++){ float o=mod(float(i),2.)*2.-1.; bool ad=i<2; vec3 a=ad?vec3(o*.40,-1.30,.05):g.b+vec3(o*.36,-.12,0),h=i==0?g.m0:i==1?g.m1:i==2?g.p0:g.p1; u(d,cap2(p,a,h,.25,.20),fu,l+vec3(3,0,3)); u(d,eli(p-h-vec3(0,-.02,.07),vec3(.28,.24,.32)),(g.x.z>.5&&i==2)?4:cr,l+vec3(9)); if(g.x.z>.5&&i==2) u(d,cap(p,mix(a,h,.5),h,.33),4,l+vec3(9)); }
 else for(int i=0;i<2;i++){ float o=float(i)*2.-1.; u(d,cap2(p,vec3(o*.40,-1.25,.1),i==0?g.m0:g.m1,.24,.22),fu,l); }
 if(!fa&&ti!=5){ vec3 z0=g.b+vec3(0,-.25,-.45),z1=z0+vec3(.75,.0,-.45),z2=z1+vec3(.55+.15*sin(t*6.),.65,0),z3=z2+vec3(-.10+.35*sin(t*6.-1.),.65,0); u(d,smin(cap(p,z0,z1,.17),smin(cap(p,z1,z2,.16),cap2(p,z2,z3,.16,.13),.08),.08),fu,l); }
 if(g.x.y>.02) for(int i=0;i<2;i++){ float o=float(i)*2.-1.; vec3 a=vec3(o*.40,-1.30,-.05),b=(i==0?g.m0:g.m1),c=(i==0?g.p0:g.p1),h=g.b+vec3(o*.36,-.12,-.05); vec3 me=mix(b,c,.5)*vec3(.80,1.,1.); float w=min(min(tri(p,a,b,me),tri(p,a,me,h)),tri(p,h,me,c)); u(d,w-.075*g.x.y,cr==4?111:fu,l); }
 if(g.x.z>.5){ vec3 w=p; w.xy=R(.35)*w.xy; u(d,smax(ca-.045,abs(w.y-.58)-.15,.04),4,l+vec3(9)); w=p; w.xy=R(-.25)*w.xy; u(d,smax(cu-.05,min(abs(w.y+1.55)-.12,abs(w.y+2.05)-.10),.04),4,l+vec3(9)); }
 if(g.y.z>.5){ vec3 k=p-vec3(0,1.02,.0); float an=atan(k.x,k.z)*7./6.28318; float h=.20+.34*(1.-2.*abs(fract(an)-.5)); float w=max(abs(length(k.xz)-.46)-.05,max(-k.y-.08,k.y-h))*.6; u(d,w,30,l); u(d,esf(k-vec3(0,.12,.52),.10),3,l); }
 if(g.y.w>.02){ u(d,tor(p-vec3(0,1.62+.06*sin(t*5.),0),.62,.085),112,l); }
 return d*es*.9; }
float pelota(vec3 p,vec3 c,float r,float gi,float ap){ p-=c; p.y/=ap; p/=r; float B=length(p)-1.7; if(B>.4) return B*r*ap; p.xy=R(-gi)*p.xy; float d=9.; vec3 q=vec3(abs(p.x),p.yz); vec3 l=p; u(d,smin(esf(p,1.),cap2(q,vec3(.5,.72,.1),vec3(.74,1.32,.05),.28,.07),.1),100,l); vec3 f=q-vec3(.34,.20,.84); u(d,eli(f,vec3(.26,.31,.17)),110,l); u(d,eli(f-vec3(0,0,.14),vec3(.07,.10,.05)),5,l); u(d,eli(p-vec3(0,-.10,1.),vec3(.12,.09,.08)),29,l); u(d,eli(p-vec3(0,-.42,.86),vec3(.17,.20,.12)),5,l); for(int i=0;i<4;i++){ float a=float(i)*1.57+.785; u(d,eli(p-vec3(cos(a)*.80,sin(a)*.80,.50),vec3(.24,.20,.22)),4,l); } u(d,smax(esf(p,1.03),abs(length(p.xy-vec2(1.6,0))-1.25)-.04,.03),4,l); return d*r*ap*.9; }
float paloma(vec3 p,vec3 c,float e,float w){ p-=c; p/=e; float B=length(p)-1.7; if(B>.4) return B*e; float d=9.; vec3 q=vec3(abs(p.x),p.yz); u(d,smin(eli(p-vec3(0,-.45,0),vec3(.55,.62,.6)),esf(p-vec3(0,.35,.15),.42),.2),62,p); u(d,cap2(p,vec3(0,.28,.5),vec3(0,.20,.85),.12,.03),7,p); vec3 f=q-vec3(.21,.48,.46); u(d,esf(f,.17),4,p); u(d,esf(f-vec3(0,0,.13),.075),5,p); vec3 a=q-vec3(.45,-.25,0); a.xy=R(w)*a.xy; u(d,eli(a-vec3(.55,0,0),vec3(.62,.12,.34)),69,p); return d*e*.9; }
float nubes(vec3 p,float y,float z,float v){ float d=9e3; for(int i=0;i<4;i++){ float f=float(i); vec3 c=vec3(mod(f*2.3+t*v,9.)-4.5,y+.9*sin(f*2.7),z-.5*mod(f,2.)); vec3 k=(p-c)/vec3(1.1,.85,.8); d=min(d,smin(smin(esf(k,.62),esf(k-vec3(.75,-.12,0),.42),.2),esf(k-vec3(-.75,-.15,.05),.45),.2)*.8); } return d; }
// fachada de rascacielos: off = cuánto subió
float fachada(vec3 p,float z,float off){ float d=9e3; vec3 q=p; q.y-=off; u(d,p.z-z-.03*vn(q*2.),120,q); float n=floor(q.y/2.6+.5); u(d,caja(q-vec3(0,n*2.6-1.3,z),vec3(30,.13,.28),.06),17,q); return d; }
float viento(vec3 p,float v){ float d=9e3; for(int i=0;i<9;i++){ float f=float(i); float h=fract(t*v+f*.37); vec3 c=vec3(-2.7+.68*f+.2*sin(f*5.),-6.+16.*h,-1.2+2.6*fract(f*.61)); d=min(d,cap(p,c,c+vec3(0,1.1,0),.028)); } return d; }
float resor(vec3 p,float h,float r){ float n=6.; float e=h/n; float y=clamp(floor(p.y/e+.5),0.,n)*e; vec3 q=vec3(p.x,p.y-y,p.z); q.y+=.12*e*q.x/r; return tor(q,r,.07)*.8; }
float tuerca(vec3 p,float r,float a){ p.xy=R(a)*p.xy; float an=atan(p.x,p.y)*8./6.28318; float w=length(p.xy)-r-.13*r*smoothstep(-.2,.2,cos(an*6.28318)); return max(max(w,abs(p.z)-.10),.35*r-length(p.xy))*.7; }
float polvo(vec3 p,float k){ float d=9e3; if(k<=0.||k>=1.) return d; for(int i=0;i<8;i++){ float f=float(i); float s=mod(f,2.)*2.-1.; vec3 c=vec3(s*(.5+.15*f+2.0*k),.25+.35*fract(f*.6)+1.1*k*fract(f*.43),.9+.5*sin(f*2.)); d=min(d,esf(p-c,.40*sin(3.1416*min(1.,k*.8+.2)))); } return d; }
vec3 incl(vec3 p,vec3 c,float a){ p-=c; p.yz=R(a)*p.yz; return p+c; }
#define PIBE(P) J(gente(incl(P,gp,gt),gp,ge,7,ga,gz,gr))
#define DOC(P) J(gente(incl(P,hp,ht),hp,he,0,ha,hl_,hr_))
