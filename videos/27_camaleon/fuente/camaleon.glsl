// Camaleón y escenografía del corto 27. Se suma a arcilla.glsl.
// Cada camaleón se arma con dos matrices. Pose K: [x,y,z,escala] [giro,boca,párpado,inflado] [mirada ojo +z (x,y), mirada ojo -z (x,y)] [paso,lengua,cuerpo (1 entero),guantes]
// Color H: [base] [rayas] [base nueva] [rayas nuevas]; el .w de cada una: cuadritos, cuánto avanzó el color nuevo, brillo viejo, brillo nuevo.
uniform mat4 K0,K1,H0,H1;
float espi(vec3 p,float r0,float gr){ float d=9.; float an=mod(atan(p.y,p.x)-1.5708,6.28318); for(int k=0;k<3;k++){ float th=an+6.28318*float(k); if(th>14.) continue; float r=r0*(1.-.062*th); d=min(d,length(vec2(length(p.xy)-r,p.z))-gr*(1.-.035*th)); } return d*.8; }
float cama(vec3 p,mat4 K,int id){ float e=K[0].w; if(e<.02) return 1e3; p-=K[0].xyz; float B=length(p-vec3(0,1.2,0)*e)-(3.1+K[3].y)*e; if(B>.6) return B; p.xz=R(-K[1].x)*p.xz; p/=e; int mb=70+id; vec3 l=p; float d=9.; float s=p.z<0.?-1.:1.; float in_=K[1].w,bo=K[1].y; vec3 q=vec3(p.xy,abs(p.z));
 // cuerpo alto y angosto, lomo arqueado
 float cu=smin(eli(q-vec3(-.05,1.22+.05*in_,0),vec3(1.30,.72+.26*in_,.50)),eli(q-vec3(.95,1.35,0),vec3(.62,.55,.42)),.3);
 // cabeza con casco
 vec3 h=q-vec3(1.55,1.62,0); float ca=smin(eli(h,vec3(.62,.46,.46)),eli(h-vec3(.58,-.16,0),vec3(.46,.27,.33)),.22); ca=smin(ca,cap2(h,vec3(-.10,.20,0),vec3(-.62,.92,0),.34,.10),.28);
 cu=smin(cu,ca,.22);
 // cola: sale del lomo y se enrosca
 if(K[3].z>.5){ cu=smin(cu,cap2(q,vec3(-1.0,1.15,0),vec3(-2.05,1.17,0),.36,.17),.25); cu=smin(cu,espi(q-vec3(-2.05,.52,0),.65,.165),.05); }
 u(d,cu,mb,l);
 // mandíbula, boca y lengua
 vec3 j=q-vec3(1.40,1.36,0); vec3 g=j; g.xy=R(bo*.62)*g.xy; u(d,eli(g-vec3(.60,-.10,0),vec3(.68,.17,.33)),mb,l);
 if(bo>.05){ g=j; g.xy=R(bo*.30)*g.xy; u(d,eli(g-vec3(.50,-.02,0),vec3(.60,.04+.26*bo,.29)),76,l); }
 if(K[3].y>.02){ vec3 a=vec3(1.9,1.33,0),b=a+vec3(K[3].y,0,0); u(d,cap(q,a,b,.085),29,l); u(d,esf(q-b,.19),29,l); }
 u(d,esf(h-vec3(.96,-.05,.12),.035),5,l);
 // ojo de torreta: cada uno mira para donde quiere
 vec2 mi=s>0.?K[2].xy:K[2].zw; vec3 o=h-vec3(.16,.13,.36); vec3 di=normalize(vec3(mi.x,mi.y,.95)); u(d,esf(o,.37),mb,l); u(d,esf(o-di*.17,.275),4,l); u(d,esf(o-di*.375,.125),5,l); u(d,esf(o-di*.47-vec3(-.03,.05,.0),.035),4,l);
 float pa=esf(o-di*.13,.345); pa=smax(pa,-(o.y-mix(-.36,.40,K[1].z)),.03); u(d,pa,mb,l);
 // cresta
 float cx=clamp(floor(q.x/.27+.5),-4.,2.)*.27; float cy=1.16+(.70+.27*in_)*sqrt(max(0.,1.-cx*cx/1.72)); u(d,cap2(q,vec3(cx,cy,0),vec3(cx-.07,cy+.20,0),.10,.02)*.9,72+id,l);
 // patas con manitos de pinza
 for(int i=0;i<2;i++){ float f=K[3].x+float(i)*3.1416+(s>0.?0.:3.1416); float an=K[3].x==0.?0.:1.; float li=an*max(0.,sin(f))*.35,sw=an*cos(f)*.30; float x=i==0?.72:-.72; vec3 r0=vec3(x,.92,.34),r1=vec3(x+(i==0?.38:-.38)+sw*.4,.62+li*.5,.62),r2=vec3(x+(i==0?.16:-.10)+sw,.13+li,.36);
  if(i==0&&K[3].w>.5){ r1=vec3(1.15,.72,.66); r2=vec3(1.75,.72+.12*sin(t*9.+s),.55); u(d,smin(eli(q-r2-vec3(.12,0,0),vec3(.34,.30,.29)),esf(q-r2-vec3(.0,.20,-.12),.15),.1),74+id,l); }
  u(d,smin(cap2(q,r0,r1,.25,.165),cap2(q,r1,r2,.165,.13),.12),mb,l); if(i==1||K[3].w<.5){ u(d,min(eli(q-r2-vec3(.13,-.05,.05),vec3(.17,.12,.13)),eli(q-r2-vec3(-.13,-.05,.05),vec3(.17,.12,.13))),mb,l); } }
 return d*e*.93; }
vec3 piel(mat4 H,vec3 l,inout float br){ float x=l.x+.22*(vn(l*3.)-.5)+.12*sin(l.y*4.); float cu=smoothstep(-1.6,-1.3,l.x)*smoothstep(1.35,1.05,l.x); float ra=smoothstep(.10,.38,sin(x*7.2+.4))*mix(.55,1.,cu); ra=max(ra,smoothstep(.10,.06,abs(l.y-1.32-.05*sin(l.x*5.)))*cu*.9);
 float fr=mix(3.1,-3.3,H[1].w); float k=smoothstep(fr-.22,fr+.22,l.x+.15*sin(l.y*6.)); if(H[1].w<.001) k=0.; vec3 a=mix(H[0].rgb,H[1].rgb,ra),b=mix(H[2].rgb,H[3].rgb,ra); if(H[0].w>.01){ vec2 c=floor(l.xy*2.6); a=mix(a,mix(vec3(.02),vec3(.92,.88,.80),mod(c.x+c.y,2.)),H[0].w); }
 EM=mix(H[2].w,H[3].w,k); EM=max(EM,.7*k*(1.-k)*4.*step(.001,H[1].w)*step(H[1].w,.999)); br=.6; return mix(a,b,k); }
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m==70){ c=piel(H0,l,br); return true; } if(m==71){ c=piel(H1,l,br); return true; }
 if(m==72||m==73){ mat4 H=m==72?H0:H1; vec3 b=H[1].w>.5?H[3].rgb:H[1].rgb; c=b; EM=H[1].w>.5?H[3].w:H[2].w; return true; }
 if(m==74){ c=vec3(.85,.04,.07); br=.7; return true; } if(m==75){ c=vec3(.04,.22,.80); br=.7; return true; }
 if(m==76){ c=vec3(.42,.03,.07); return true; }
 if(m==50){ c=mix(vec3(.01,.15,.13),vec3(.02,.27,.20),vn(l*.8)); return true; }
 if(m==51){ float n=smoothstep(.045,.02,abs(l.x))+.5*smoothstep(.05,.02,abs(fract(l.y*2.2-abs(l.x)*1.3)-.5)); c=mix(mix(vec3(.03,.34,.10),vec3(.08,.50,.12),vn(l*1.5)),vec3(.30,.70,.20),n*.55); return true; }
 if(m==52){ float n=smoothstep(.045,.02,abs(l.x)); c=mix(mix(vec3(.01,.26,.20),vec3(.02,.38,.26),vn(l*1.5)),vec3(.10,.55,.36),n*.6); return true; }
 if(m==53){ c=mix(vec3(.22,.10,.05),vec3(.36,.18,.08),vn(l*vec3(1.2,7.,7.))); return true; }
 if(m==54){ c=vec3(.95,.12,.42); return true; } if(m==55){ c=vec3(.05,.66,.70); return true; } if(m==56){ c=vec3(.99,.62,.05); return true; }
 if(m==57){ c=vec3(.95,.10,.45); EM=.75+.35*sin(t*23.)*step(.9,sin(t*3.1)); return true; } if(m==58){ c=vec3(.10,.95,.90); EM=.9; return true; }
 if(m==59){ float k=step(.5,fract(t*3.+l.x*.0+a3.w)); c=mix(vec3(.30,.16,.04),vec3(1.2,.85,.25),k); EM=.2+.7*k; return true; }
 if(m==60){ vec2 k=floor(p.xz/.95+.5); bool n=mod(k.x+k.y,2.)<.5; vec2 f=abs(fract(p.xz/.95+.5)-.5); c=n?vec3(.05,.035,.06):vec3(.90,.84,.72); c*=mix(.55,1.,smoothstep(.5,.47,max(f.x,f.y))); br=.8; return true; }
 if(m==61){ vec2 q=p.xy-a3.xy; float s=abs(fract(atan(q.x,q.y)*12./6.28318+a3.z)-.5); c=mix(cp1,cp2,smoothstep(.24,.26,s)); return true; }
 if(m==62){ c=mix(vec3(.30,.66,.95),vec3(.70,.92,1.),smoothstep(8.,-1.,l.y)); EM=.5; return true; }
 if(m==63){ c=a1.xyz; EM=a1.w; br=1.6; return true; }                    // cristales y luz que devuelven
 if(m==64){ c=vec3(1.,.97,.88); EM=1.; return true; }
 if(m==65){ c=a2.xyz; EM=.5; return true; } if(m==66){ c=vec3(a0.w>.0?.9:.2,.75,.1); EM=.6; return true; }
 return false; }
float hoja(vec3 q,float w,float h){ q.z+=.30*q.x*q.x-.12*q.y*q.y; float y=q.y/h; float a=w*(1.-.35*y); return max(eli(q,vec3(a,h,.30)),abs(q.z)-.055)*.62; }
// pared de hojas: una por celda
float follaje(vec3 p,float z,float c,float se,int mt){ if(p.z>z+.9) return p.z-z-.5; vec2 id=floor(p.xy/c+.5); float r=h1(vec3(id,se)),r2=h1(vec3(id.yx,se+3.)); vec3 q=p-vec3(id*c,z)-vec3((r-.5)*.3,(r2-.5)*.3,0.); q.xy=R((r-.5)*2.6+.10*sin(t*1.6+r*9.))*q.xy; q.yz=R(.45*(r2-.2))*q.yz; float d=hoja(q,c*.36,c*.56); L=q; M=mt; return d*.8; }
float flor(vec3 p,vec3 c,float e,int mt,float g){ p-=c; float B=length(p)-1.15*e; if(B>.4) return B; p/=e; float a=atan(p.x,p.y)+g; float n=floor(a*6./6.28318+.5)*6.28318/6.; vec3 q=p; q.xy=vec2(length(p.xy)*sin(a-n),length(p.xy)*cos(a-n)); float d=9.; q.z-=.25*q.y*q.y; u(d,eli(q-vec3(0,.58,0),vec3(.29,.46,.11))*.8,mt,p); u(d,eli(p-vec3(0,0,.12),vec3(.25,.25,.20)),mt==56?54:56,p); return d*e; }
float rama(vec3 p,vec3 a,vec3 b,float r){ vec3 q=p; q.y+=.05*sin(p.x*2.3); M=53; L=p; return (cap(q,a,b,r)-.03*vn(p*vec3(1.5,6.,6.)))*.85; }
float rayos(vec3 p,float z){ vec2 q=p.xy-a3.xy; float an=atan(q.x,q.y)*12./6.28318+a3.z; float s=abs(fract(an)-.5); float r=length(q); return (p.z-z-.22*smoothstep(.20,.30,s)*smoothstep(.2,1.5,r))*.7; }
float equis(vec3 q,float e,int mt){ q/=e; q.xy=R(.7854)*q.xy; q.xy=q.x*q.x>q.y*q.y?q.xy:q.yx; M=mt; L=q; return min(cap(q,vec3(-1.,0,0),vec3(1.,0,0),.17),cap(q.yxz,vec3(-1.,0,0),vec3(1.,0,0),.17))*e; }
#define INI float d=9e3; int m; vec3 l;
#define TER M=m;L=l; return d;
#define YA m=M;l=L;
