"""Corto 22, "¿Derecho o en zigzag?", en plastilina. Uso: ver plm.py."""
from plm import *
VEL = 1.15; VOZ, T, F, FIN = motor.encadena("cocodrilo", VEL, .12)
TRES, DOS, UNO, NAM, ZAS, HOC, OJO = 3.62, 4.18, 4.80, 6.28, 27.45, 29.55, 30.15
SOL = dict(kl=norm((.55, .80, .65)), kc=(1.75, 1.35, .90), fc=(.16, .27, .38), rl=norm((-.75, .5, -.55)), rc=(1.3, 1.0, .6))
OCASO = dict(kl=norm((-.5, .62, .7)), kc=(1.85, 1.02, .62), fc=(.28, .20, .46), rl=norm((.8, .3, -.5)), rc=(1.8, .6, .6))
HONDO = dict(kl=norm((.2, .95, .55)), kc=(1.0, 1.45, 1.60), fc=(.10, .24, .42), rl=norm((-.7, .3, -.6)), rc=(.4, 1.2, 1.4))
LIB_C = RAYOS + """
bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){
 if(m==60){ float b=smoothstep(.55,.15,l.y)*step(l.z,3.); c=mix(vec3(.10,.40,.06),vec3(.17,.52,.09),vn(l*2.6)); return true; }
 if(m==61){ c=vec3(.62,.74,.26); return true; }
 if(m==62){ c=mix(vec3(.16,.50,.10),vec3(.26,.62,.12),vn(l*vec3(1.5,1,1.5))); return true; }
 if(m==63){ c=mix(vec3(.72,.46,.20),vec3(.84,.58,.28),vn(l*1.4)); return true; }
 if(m==64){ c=a3.w<.5?mix(vec3(.16,.60,.95),vec3(.62,.88,1.),smoothstep(7.,0.,l.y)):mix(vec3(.95,.42,.16),vec3(.60,.14,.40),smoothstep(1.,9.,l.y)); EM=.55; return true; }
 if(m==65){ c=mix(vec3(.02,.30,.50),vec3(.04,.48,.62),vn(l*vec3(1.2,1.,2.)+t*.4)); br=1.6; return true; }
 if(m==66){ vec2 q=p.xy-a3.xy; float s=abs(fract(atan(q.x,q.y)*12./6.28318+a3.z)-.5); float k=smoothstep(.24,.26,s); c=a3.w<.5?mix(vec3(.05,.42,.50),vec3(.12,.60,.42),k):mix(vec3(.60,.03,.08),vec3(.20,.03,.16),k); return true; }
 if(m==67){ c=mix(vec3(.01,.12,.30),vec3(.03,.42,.60),smoothstep(0.,4.,l.y)); if(l.y>a3.y) c=mix(vec3(.98,.55,.20),vec3(.85,.25,.35),smoothstep(a3.y,8.,l.y)); EM=.45; return true; }
 if(m==68){ c=vec3(.30,.02,.05); br=.9; return true; }
 return false; }
// ex: mira x, mira y, párpado (1 abierto), cuerpo (1 entero)
float coco(vec3 p,vec3 c,float e,float ya,float bo,float pa,vec4 ex){ p-=c; vec3 ce=vec3(sin(ya)*-1.6,.9,cos(ya)*-1.6)*e; float B=length(p-ce)-(ex.w>.5?4.9:3.9)*e; if(B>.8) return B; p.xz=R(-ya)*p.xz; p/=e; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); vec3 h=q-vec3(0,1.15,0);
 u(d,eli(h-vec3(0,.02,-.15),vec3(.84,.60,.85)),60,l);
 vec3 a=h-vec3(0,.02,.25); a.yz=R(bo*.50)*a.yz; vec3 k=a; k.x*=1.+.10*clamp(a.z,0.,2.); float su=smin(caja(k-vec3(0,.10,.85),vec3(.66,.24,1.05),.22),eli(a-vec3(.24,.32,1.62),vec3(.20,.16,.22)),.14); u(d,su*.9,60,l); u(d,esf(a-vec3(.24,.45,1.72),.065),5,l); u(d,caja(k-vec3(0,-.10,.85),vec3(.54,.06,.93),.05),68,l);
 vec3 b=h-vec3(0,-.20,.20); b.yz=R(-bo*.42)*b.yz; k=b; k.x*=1.+.10*clamp(b.z,0.,2.); u(d,caja(k-vec3(0,-.12,.85),vec3(.60,.17,1.0),.16)*.9,61,l); u(d,caja(k-vec3(0,.05,.85),vec3(.50,.05,.88),.05),68,l); if(bo>.15) u(d,eli(b-vec3(0,.10,.75),vec3(.32,.11,.72)),29,l);
 // dientes: hileras a los costados y adelante
 vec3 v=a-vec3(.55-.055*a.z,-.10,0); float z0=clamp(floor((v.z-.30)/.29+.5),0.,5.)*.29+.30; u(d,cap2(v,vec3(0,.02,z0),vec3(.0,-.24,z0),.095,.015)*.9,4,l); v=a-vec3(0,-.10,1.84); float x0=clamp(floor(v.x/.25+.5),0.,1.)*.25; u(d,cap2(v,vec3(x0,.02,0),vec3(x0,-.22,.0),.085,.015)*.9,4,l);
 v=b-vec3(.50-.05*b.z,.04,.14); z0=clamp(floor((v.z-.30)/.29+.5),0.,4.)*.29+.30; u(d,cap2(v,vec3(0,-.02,z0),vec3(0,.20,z0),.085,.015)*.9,4,l);
 // ojos saltones
 vec3 o=h-vec3(.40,.58,.02); u(d,smin(esf(o,.36),eli(o-vec3(0,-.25,-.1),vec3(.36,.3,.4)),.1),60,l); u(d,eli(o-vec3(.0,.04,.17),vec3(.27,.28,.24)),30,l); vec3 pu=vec3(ex.x*.12*s,.04+ex.y*.12,.385); u(d,eli(o-pu,vec3(.065,.16,.05)),5,l); u(d,esf(o-pu-vec3(-.03*s,.08,.035),.032),4,l);
 float ca=eli(o-vec3(0,.04,.15),vec3(.33,.34,.31)); ca=smax(ca,-(o.y-mix(-.28,.34,ex.z)+.22*o.x*(1.-ex.z)),.03); u(d,ca,60,l);
 // cuerpo, crestas, cola, patas
 vec3 g=p-vec3(0,.86+.05*sin(pa),-2.05); float cu=smin(eli(g,vec3(.98,.62,1.75)),cap2(p,vec3(0,1.0,-.4),vec3(0,.9,-1.2),.56,.62),.3); float w=.45*sin(pa*.5+1.),w2=.8*sin(pa*.5); if(ex.w>.5) cu=smin(cu,min(cap2(p,vec3(0,.80,-3.4),vec3(w,.62,-4.6),.52,.32),cap2(p,vec3(w,.62,-4.6),vec3(w2,.55,-5.8),.32,.07)),.25); u(d,cu*.95,60,l); u(d,eli(g-vec3(0,-.16,.0),vec3(.86,.53,1.62)),61,l);
 float zi=clamp(floor(g.z/.42+.5),-3.,3.); u(d,cap2(vec3(q.x-.30,g.yz),vec3(0,.50-.028*zi*zi,zi*.42),vec3(0,.80-.030*zi*zi,zi*.42-.06),.16,.02)*.9,2,l);
 for(int i=0;i<2;i++){ float f=pa+float(i)*3.14+s*.9; float zz=i==0?-1.05:-2.95; float li=pa==0.?0.:max(0.,sin(f))*.45,sw=pa==0.?0.:cos(f)*.55; vec3 r0=vec3(.72,.80,zz),r1=vec3(1.22,.62+li*.6,zz+sw*.4),r2=vec3(1.18,.16+li,zz+sw+.1); u(d,smin(cap2(q,r0,r1,.34,.25),cap2(q,r1,r2,.25,.19),.15),60,l); u(d,eli(q-r2-vec3(0,-.05,.16),vec3(.27,.13,.34)),60,l); for(int j=0;j<3;j++) u(d,esf(q-r2-vec3((float(j)-1.)*.17,-.07,.48),.065),4,l); }
 return d*e; }
float palma(vec3 p,float e){ p/=e; float B=length(p-vec3(0,2.2,0))-3.4; if(B>.6) return B*e; float d=9.; vec3 k=p; k.x-=.10*p.y*p.y*.35; float y=clamp(floor(p.y/.5+.5),0.,6.)*.5; u(d,max(length(k.xz)-.24-.06*cos((p.y-y)*6.),abs(p.y-1.6)-1.65)*.8,9,p); vec3 c=k-vec3(0,3.3,0); c.x-=.0; float a=atan(c.x,c.z); float n=floor(a*7./6.28318+.5)*6.28318/7.; c.xz=R(-n)*c.xz; c.xz=c.xz; float z=length(vec2(c.x*0.,c.z)); vec3 h=vec3(c.x,c.y+.32*c.z*c.z-.35*c.z,c.z-.95); u(d,eli(h,vec3(.34,.10,1.0))*.55,33,p); for(int i=0;i<3;i++){ float f=float(i)*2.1; u(d,esf(k-vec3(.26*cos(f),3.12,.26*sin(f)),.17),9,p);} return d*e; }
// campo que corre hacia la cámara: z0 = cuánto se avanzó
float SOLO=0.;   // 1: palmeras y yuyos sólo del lado izquierdo
float campo(vec3 p,float z0){ float d=9e3; u(d,p.z+13.,64,p); vec3 g=p; g.z-=z0; u(d,(p.y+.05*vn(g*1.3)+.10*smoothstep(1.7,2.3,abs(p.x)+.25*sin(g.z*.9))*-1.+.10)*.8,abs(p.x)+.25*sin(g.z*.9)<1.95?63:62,g);
 float n=floor(g.z/5.+.5); vec3 c=g-vec3(0,0,n*5.); float s=sign(p.x); int m=M; vec3 l=L; if(SOLO>0.&&p.x>0.) return min(d,max(1.5,p.x*.5+1.5)); float x=3.6+.9*h1(vec3(n,s,2.)); c.x-=s*x; J(palma(c-vec3(0,0,(h1(vec3(n,3.,s))-.5)*2.),1.15+.3*h1(vec3(s,n,5.)))) c=g; float n2=floor(g.z/1.7+.5); c.z-=n2*1.7; c.x-=s*(2.45+.5*h1(vec3(n2,s,9.))); float d2=9.; u(d2,min(esf(c-vec3(0,.10,0),.26),esf(c-vec3(.25*s,.05,.2),.20)),33,c); J(d2*.8) M=m;L=l; return d; }
#define INI float d=9e3; int m; vec3 l;
#define TER M=m;L=l; return d;
"""
CORRE = LIB_C + """float escena(vec3 p){ INI d=campo(p,a0.x); m=M;l=L; J(coco(p,vec3(a1.x,a1.y,a1.z),a1.w,a2.x,a2.y,a0.x*1.4+.01,vec4(a2.z,-.2,.72,1.))) PASO=a0.y; J(persona(p,vec3(a0.z,3.05+a0.w,1.2),.70,.06*sin(PASO),0,vec4(.95,-.3,.7*sin(t*3.),.1),1.)) TER }"""
ELEGI = LIB_C + """float escena(vec3 p){ INI u(d,rayos(p,-2.6),66,p); m=M;l=L; J(persona(p,vec3(0,2.05,0),.80,.06*sin(t*9.),0,vec4(-.6,-.3,a0.x,.35),1.))
 { float d2=9.; vec3 q=p-vec3(-1.30,3.0+.08*sin(t*5.),.5); u(d2,cap(q,vec3(0,-.8,0),vec3(0,.45,0),.17),33,q); vec3 k=vec3(abs(q.x),q.yz); u(d2,cap(k,vec3(0,.85,0),vec3(.48,.35,0),.17),33,q); u(d2,cap(q,vec3(0,-3.2,-.2),vec3(0,-.6,-.2),.10),9,q); J(d2) }
 { float d2=9.; vec3 q=p-vec3(1.30,3.0+.08*cos(t*5.),.5); u(d2,min(cap(q,vec3(-.25,-.85,0),vec3(.32,-.35,0),.17),min(cap(q,vec3(.32,-.35,0),vec3(-.25,.10,0),.17),cap(q,vec3(-.25,.10,0),vec3(.20,.62,0),.17))),7,q); u(d2,min(cap(q,vec3(.30,.92,0),vec3(-.25,.80,0),.17),cap(q,vec3(.30,.92,0),vec3(.42,.35,0),.17)),7,q); u(d2,cap(q,vec3(0,-3.2,-.2),vec3(-.2,-.9,-.2),.10),9,q); J(d2) }
 for(int i=0;i<2;i++){ float f=float(i); vec3 q=p-vec3(i==0?-.86:.88,2.9-1.6*fract(t*1.1+f*.4),.5); float d2=9.; u(d2,smin(esf(q,.12),cap2(q,vec3(0),vec3(0,.25,0),.08,.02),.05),35,q); J(d2) } TER }"""
# desde adentro de la boca: dos hileras de dientes que se cierran
BOCA = LIB_C + """float escena(vec3 p){ INI d=campo(p,a0.x); m=M;l=L; PASO=a0.y; J(persona(p,vec3(a0.z,3.0+a0.w,-3.2),.62,.12*sin(PASO*.5),0,vec4(1.,-.4,-.2,.3),1.))
 float ap=a1.x; for(int k=0;k<2;k++){ float sg=k==0?1.:-1.; vec3 q=p-vec3(0,2.2+sg*(.25+2.5*ap),2.6); q.y*=sg; float d2=9.; vec3 r=q; float ar=length(vec2(q.x*.85,q.z+1.2)); u(d2,max(abs(ar-2.35)-.42,abs(q.y-.55)-.55)*.7,68,q); float a=atan(q.x*.85,q.z+1.2); float n=clamp(floor(a/.30+.5),-5.,5.)*.30; vec3 c=vec3(sin(n)/.85,0,cos(n)-0.)*vec3(2.35,1,2.35)-vec3(0,0,1.2); u(d2,cap2(q,c+vec3(0,.25,0),c+vec3(0,-.95,0),.33,.05)*.8,4,q); u(d2,1.15-q.y,68,q); J(d2) }
 { float d2=9.; vec3 q=p-vec3(0,2.2-1.15-2.5*ap,3.6); u(d2,eli(q,vec3(1.0,.35,2.2))*.7,29,q); J(d2) } TER }"""
MASTICA = LIB_C + """float escena(vec3 p){ INI u(d,rayos(p,-4.5),66,p); u(d,p.y+.05*vn(p*2.),62,p); m=M;l=L; J(coco(p,vec3(0,.35+a0.y,-.6),1.30,a0.z,a0.x,0.,vec4(a1.x,a1.y,a1.z,0.)))
 { float d2=9.; vec3 q=p-vec3(1.02,1.62+a0.y+.10*sin(t*20.),1.5); q.xy=R(-1.2+.15*sin(t*20.))*q.xy; u(d2,cap(q,vec3(0,-.5,-.1),vec3(0,.25,0),.17),1,q); u(d2,eli(q-vec3(.05,.42,.12),vec3(.22,.16,.36)),7,q); if(a1.w>.5) J(d2) } TER }"""
CARRERA = LIB_C + """float zig(float z){ return .58*(abs(fract(z*.42)-.5)*4.-1.); }
float escena(vec3 p){ INI u(d,p.y+.04*vn(p*1.6),abs(p.x)<.10?4:(abs(abs(p.x)-1.25)<1.0?63:62),p); m=M;l=L; { float d2=9.; u(d2,max(caja(vec3(p.x,p.y,p.z+3.4),vec3(2.6,.08,.32),.04),-9.),(mod(floor(p.x/.32)+floor((p.z+3.4)/.32),2.)<.5)?4:5,p); u(d2,min(cap(p,vec3(-2.6,0,-3.4),vec3(-2.6,2.6,-3.4),.12),cap(p,vec3(2.6,0,-3.4),vec3(2.6,2.6,-3.4),.12)),4,p); u(d2,caja(p-vec3(0,2.45,-3.4),vec3(2.6,.35,.1),.08),3,p); J(d2) }
 for(int i=0;i<22;i++){ float z=3.6-float(i)*.32; float d2=9.; if(z>a0.x) u(d2,esf(p-vec3(-1.25+zig(3.6-z),.10,z),.10),7,p); if(z>a0.y) u(d2,esf(p-vec3(1.25,.10,z),.10),33,p); J(d2) }
 PASO=a0.z; J(persona(vec3(p.x,p.y,p.z),vec3(-1.25+zig(3.6-a0.x),1.62,a0.x),.36,0.,0,vec4(.9,.2,.6*sin(t*9.),0.),1.)) PASO=a0.z+1.; J(persona(p,vec3(1.25,1.62,a0.y),.36,0.,0,vec4(.5,-.6,0.,0.),1.)) TER }"""
CANSA = LIB_C + """float escena(vec3 p){ INI SOLO=1.; d=campo(p.zyx*vec3(1,1,-1),-a0.x); m=M;l=L; if(m==64) d=min(d,9e3); { float d2=9.; u(d2,p.z+9.,64,p); J(d2) } J(coco(p,vec3(.55,a0.y,.1),.88,a0.w,a0.z,a0.x*2.6+.0001,vec4(a1.x,a1.y,a1.z,1.)))
 { float d2=9.; vec3 q=p-vec3(-1.35,3.55,-1.); u(d2,cilz(q,.95,.10,.06),4,q); u(d2,torz(q-vec3(0,0,.06),.84,.13),3,q); u(d2,cap(q,vec3(0,-3.5,-.1),vec3(0,-.9,-.1),.12),10,q); J(d2) }
 if(a1.w>0.) for(int i=0;i<4;i++){ float f=float(i); float k=fract(t*.9+f*.25); float d2=9.; u(d2,esf(p-vec3(1.2+1.0*(f-1.5)*.7,2.2+1.3*k,.8),.17*(1.-k)*a1.w),35,p); J(d2) } TER }"""
RIO = LIB_C + """float escena(vec3 p){ INI u(d,p.z+13.,64,p); { vec3 s=p-vec3(-1.3,4.6,-12.); u(d,esf(s,1.5),30,s); } float or=p.z+1.2*a2.w+.4*sin(p.x*.8); u(d,(p.y+.10-.09*sin(p.z*3.+t*2.+sin(p.x*1.4))*.5-.05*sin(p.x*2.6+t*1.6))*.75,65,p); if(a2.w>.0){ u(d,smax(p.y-.38-.05*vn(p*2.),-(p.z-1.9-.3*sin(p.x*1.3)),.3)*.8,63,p);} u(d,smax(p.y-.9-.3*sin(p.x*.7),p.z+9.5,.4)*.7,62,p); m=M;l=L;
 J(palma(p-vec3(3.1,.6,-10.),1.2)) J(palma(p-vec3(-3.9,.6,-10.3),1.5)) J(coco(p,a0.xyz,a0.w,a1.x,a1.y,a1.z,vec4(a2.xy,a2.z,1.)))
 if(a3.x>.02){ PASO=a3.z; J(persona(p,vec3(a3.y,a3.x,2.9),.48,.05*sin(t*7.),0,vec4(a1.w,-.2,-.5,-.3),1.)) }
 for(int i=0;i<4;i++){ float f=float(i); vec3 c=vec3(-1.9+1.25*f+.3*sin(f*7.),.0,-3.-.8*mod(f,2.)); float d2=9.; u(d2,cil(p-c,.42,.05,.04),33,p); J(d2) } TER }"""
BAJO = LIB_C + """float escena(vec3 p){ INI u(d,p.z+6.-.3*vn(p*.7),67,p); u(d,p.y+.12*sin(p.x*1.7)+.05*vn(p*3.),63,p); for(int k=0;k<3;k++){ float f=float(k); float w=a3.y+.13*sin(p.x*(2.6-.5*f)+t*(2.+f)+f*2.)-.10*f; vec3 q=vec3(p.x,p.y-w,p.z-(.95-1.7*f)); u(d,(length(max(abs(q.yz)-vec2(.05,.12),0.))-.09)*.7,k==1?4:35,p); } m=M;l=L;
 J(coco(p,vec3(a0.x,a0.y,a0.z),a0.w,a1.x,a1.y,.0,vec4(a2.xyz,1.)))
 for(int i=0;i<5;i++){ float f=float(i); vec3 b=vec3(-2.3+1.2*f+.3*sin(f*5.),0,-2.2-.5*mod(f,2.)); vec3 q=p-b; q.x-=.18*sin(q.y*2.+t*2.+f); float d2=9.; u(d2,max(length(q.xz*vec2(1.,1.6))-.17+.03*q.y,q.y-1.5-.5*sin(f*3.))*.6,33,p); J(d2) }
 for(int i=0;i<5;i++){ float f=float(i); float k=fract(t*.35+f*.2); float d2=9.; u(d2,esf(p-vec3(-1.6+.8*f+.12*sin(t*3.+f),.4+(a3.y-.6)*k,1.2),.07+.05*sin(f*4.)),35,p); J(d2) } TER }"""
PEGA = LIB_C + """float escena(vec3 p){ INI u(d,rayos(p,-5.),66,p); u(d,p.y+.05*vn(p*2.),62,p); m=M;l=L; J(coco(p,vec3(a0.x,.30+a0.y,-1.),1.22,a0.z,a0.w,0.,vec4(a1.xyz,0.)))
 { float d2=9.; vec3 q=p-a2.xyz; q.xz=R(1.0)*q.xz; vec3 k=q; u(d2,smin(eli(k,vec3(.55,.50,.62)),esf(k-vec3(-.38,.12,-.25),.26),.12),3,q); u(d2,cil((k-vec3(0,0,.62)).xzy,.40,.16,.08),4,q); vec3 z=k-vec3(0,0,.8); float n=clamp(floor(z.z/.26+.5),0.,16.)*.26; u(d2,length(vec2(length(z.xy)-.27,z.z-n))-.07,10,q); if(a2.w>.5) J(d2) }
 for(int i=0;i<5;i++) if(a1.w>.02){ float f=float(i)*1.2566+t*4.; float d2=9.; vec3 q=p-vec3(a0.x+1.25*cos(f),3.75+a0.y+.15*sin(f*2.),-1.+1.1*sin(f)); u(d2,esf(q,.17*a1.w),30,q); J(d2) } TER }"""
ESCUPE = LIB_C + """float escena(vec3 p){ INI d=campo(p,2.); m=M;l=L; J(coco(p,vec3(-.6,0,-2.2),1.15,.25,a0.x,0.,vec4(a1.xyz,1.))) if(a0.w>.02){ vec3 q=p-a2.xyz; q.yz=R(a0.y)*q.yz; q.xy=R(a0.z)*q.xy; J(persona(q,vec3(0,.9,0)*a0.w*.0,.62*a0.w,0.,0,vec4(1.,-.5,.3*sin(t*9.),.3),0.)) float d2=9.; vec3 k=q/(.62*a0.w); vec3 r=vec3(abs(k.x),k.yz); u(d2,caja(k-vec3(0,-2.15,0),vec3(.80,.95,.52),.42),14,k); u(d2,cap(r,vec3(.62,-1.5,0),vec3(1.7,-1.0+.3*sin(t*20.),.2),.26),14,k); u(d2,esf(r-vec3(1.85,-.95+.3*sin(t*20.),.2),.27),12,k); u(d2,cap(r,vec3(.36,-3.,0),vec3(.75,-4.0,.2*sin(t*18.)),.26),1,k); u(d2,eli(r-vec3(.82,-4.15,.2),vec3(.3,.22,.46)),7,k); J(d2*.62*a0.w) } for(int i=0;i<7;i++) if(a1.w>0.){ float f=float(i); float g=a1.w; vec3 c=vec3(-.2,1.5,.3)+vec3(sin(f*2.4)*2.,2.5+sin(f*5.),3.)*g-vec3(0,6.,0)*g*g; float d2=9.; u(d2,esf(p-c,.13),35,p); J(d2) } TER }"""
LEJOS = LIB_C + """float escena(vec3 p){ INI d=campo(p,3.); m=M;l=L; J(coco(p,vec3(.05,.0,-8.),.75,.15,.05,0.,vec4(.2,0,.5,1.))) J(persona(p,vec3(.85,2.72+.05*abs(sin(t*7.)),1.6),.62,.05*sin(t*7.),0,vec4(.8,-.5,-.2,.0),1.))
 { float d2=9.; vec3 q=p-vec3(-1.0,.0,.9); u(d2,cap(q,vec3(0,0,0),vec3(0,1.5,0),.10),9,q); vec3 k=q-vec3(0,1.75,.1); u(d2,caja(k,vec3(.82,.46,.10),.08),21,k); vec3 e=k-vec3(-.55,.0,.16); u(d2,cap(k-vec3(0,0,.16),vec3(-.5,0,0),vec3(.5,0,0),.08),4,k); vec3 z=k-vec3(.5,0,.16); z.y=abs(z.y); u(d2,cap(z,vec3(0,0,0),vec3(-.24,.22,0),.08),4,k); J(d2) } TER }"""

def cuadro(t):
    E = lambda i: T[i] - .06; R0 = lambda **k: k
    if t < E(1) or t >= FIN - .10:      # corre hacia la cámara, con el cocodrilo atrás
        if t >= FIN - .10: t -= FIN
        g = abs(sin(t * 9)); return dibuja(CORRE, t, (.9 * sin(t * .9 + .4), 2.0 + .10 * sin(t * 18), 8.6), (0, 2.25, 0), 2.2, foco=7.4, ab=.8, luz=SOL, a0=(t * 7 + 20, t * 15 + .1, .72 + .15 * sin(t * 4), .16 * abs(sin(t * 15))), a1=(-.85 + .12 * sin(t * 3), .22 * g, -1.3 + .4 * sin(t * 2.2), 1.15), a2=(.18 + .06 * sin(t * 5), .25 + .75 * abs(sin(t * 7)), .2, 0),
            tex=[("¿DERECHO", 0, 5.55, .6, .62 * pop(t - 1.28), 33), ("O ZIGZAG?", 0, 4.62, .7, .60 * pop(t - 1.82))])
    if t < E(2):
        d = t - T[1]; n = ("3", TRES) if t < DOS else ("2", DOS) if t < UNO else ("1", UNO); k = pop(t - n[1], 14); sx, sy = sac(t, t - n[1], 9, .06); return dibuja(ELEGI, t, (sx, 2.2 + sy, 9.6 - .5 * d), (0, 2.45, 0), 2.45, foco=8.9, ab=.6, luz=SOL, a0=(sin(t * 5), 0, 0, 0), a3=(0, 2.4, t * .5, 0), tex=[("ELEGÍ", 0, 5.35, .5, .72 * pop(d) * (t < TRES)), (n[0], 0, 4.85, .9, 1.0 * k * (t >= TRES), {"3": 33, "2": 22, "1": 3}[n[0]])])
    if t < E(3):
        d = t - T[2]; e = t - NAM; ap = mez(1.0 - .25 * abs(sin(t * 8)), -.02, ss(-.10, .02, e)); sx, sy = sac(t, e, 7, .15); zz = d * 5; return dibuja(BOCA, t, (sx, 2.2 + sy, 7.0), (0, 2.25, 0), 1.75, foco=8.5 if e < 0 else 4.2, ab=.7, luz=SOL, a0=(-t * 6, t * 16, .9 * (abs((zz / 4 % 1) - .5) * 4 - 1), .15 * abs(sin(t * 16))), a1=(ap, 0, 0, 0), tex=[("¿ZIGZAG?", 0, 4.1, -1.2, .80 * pop(d) * (e < -.05)), ("¡ÑAM!", 0, 2.25, 4.1, .36 * pop(e + .02, 14))])
    if t < E(4):
        d = t - T[3]; e = t - 8.42; sx, sy = sac(t, e, 7, .10); return dibuja(MASTICA, t, (.8 * sin(d * .8 - .8) + sx, 2.3 + sy, 9.6 - .3 * d), (0, 2.5, 0), 2.35, foco=7.7, ab=.4, luz=SOL if e < 0 else OCASO, a0=(.10 + .10 * abs(sin(t * 10)) * (e < 0), .06 * abs(sin(t * 10)), .22 * sin(t * 2), 0), a1=(.6 * sin(t * 2), .5 if e < 0 else -.3, .62 if e < 0 else .85, 1.), a3=(0, 2.6, t * .15, 0. if e < 0 else 1.), tex=[("EL MÁS FAMOSO", 0, 5.1, 1.5, .56 * pop(d - .5) * (e < -.03), 4), ("¡MALÍSIMO!", 0, 5.1, 1.5, .62 * pop(e), 3)])
    if t < E(5):
        d = t - T[4]; v = max(0, d - .35) * 2.45; zr = max(-3.35, 3.6 - v); zz = 3.6 - v * .50; ll = zr <= -3.3; return dibuja(CARRERA, t, (.4 * sin(d), 7.6 - .3 * d, 8.4), (0, 1.15, .1), 2.35, foco=10.5, ab=.6, luz=SOL, a0=(zz, zr, t * 15 + .1, 0), tex=[("ZIGZAG", -1.28, 2.45, -3.22, .36 * pop(d - .1), 4), ("DERECHO", 1.28, 2.45, -3.22, .36 * pop(d - .2), 4), ("¡YA LLEGÓ!", .0, 3.95, -3.2, .72 * pop(d - 3.05), 4)])
    if t < E(6):
        d = t - T[5]; return dibuja(CORRE, t, (.5, 2.0, 8.2), (.05, 2.35, 0), 2.2, foco=7., ab=1., luz=SOL, a0=(t * 8, t * 16, .1 * sin(t * 6), .16 * abs(sin(t * 16))), a1=(-.9, 0, -4.5 - 2.6 * d, .95), a2=(.15, .5, .2, 0), tex=[("¡LE GANÁS!", 0, 5.1, .8, .62 * pop(d - .35))])
    if t < E(7):
        d = t - T[6]; c = ss(1.65, 2.15, d); sp = mez(1, 0, ss(1.2, 1.9, d)); x = 3.2 * min(d, 1.2) + 3.2 * (ss(1.2, 1.9, d) * .35); sx, sy = sac(t, d - 2.05, 7, .10); return dibuja(CANSA, t, (-.4 + .4 * d + sx, 2.0 + sy, 10.2), (0, 2.2, 0), 2.45, foco=9.6, ab=.7, luz=SOL, a0=(x + .01, .20 * abs(sin(x * 2.6)) * sp - .30 * c, mez(.25 + .3 * abs(sin(t * 8)), .55 + .25 * sin(t * 9), c), .75), a1=(0, .2 - .4 * c, mez(.75, .25, c), c), a3=(0, 0, 0, 0), tex=[("15", -1.35, 3.66, -.78, .62, 5), ("KM/H", -1.35, 3.12, -.78, .24, 5), ("PUF... PUF...", 0, 5.4, .6, .68 * pop(d - 2.0), 4)])
    if t < E(8):
        d = t - T[7]; e = t - 19.16
        if e < 0: return dibuja(ELEGI.replace("vec4(-.6,-.3,a0.x,.35)", "vec4(.75,-.6,.0,.0)").replace("for(int i=0;i<2;i++){ float f=float(i); vec3 q=p-vec3(i==0", "for(int i=0;i<0;i++){ float f=float(i); vec3 q=p-vec3(i==0"), t, (.3 - .4 * d, 2.3, 9.0 - .6 * d), (0, 2.5, 0), 2.45, foco=8.2, ab=.6, luz=SOL, a0=(0, 0, 0, 0), a3=(0, 2.4, t * .1, 0), tex=[("¿ENTONCES NO?", 0, 5.15, .8, .54 * pop(d - .1))])
        sx, sy = sac(t, e, 6, .14); return dibuja(MASTICA, t, (sx, 1.9 + sy, 8.8 - 1.3 * e), (0, 2.45, 0), 2.25, foco=6.6 - 1.2 * e, ab=.25, luz=OCASO, a0=(mez(.1, .9, ss(0, .25, e)), .05 * sin(t * 30), .08 * sin(t * 6), 0), a1=(0, -.25, .60, 0.), a3=(0, 2.6, t * .4, 1.), tex=[("¡PELIGROSÍSIMO!", 0, 4.65, 1.2, .46 * pop(e), 3)])
    if t < E(9):
        d = t - T[8]; e = t - 21.62; return dibuja(RIO, t, (.6 - .5 * d, 1.55, 9.4 - .8 * d), (0, 2.0, 0), 2.35, foco=8.3, ab=.7, luz=OCASO, a0=(0, -1.42 + .06 * sin(t * 2), -.3, 1.05), a1=(.05 * sin(t), 0, 0, 0), a2=(.6 * sin(t * 1.6) if e < 0 else 0, 0, .75 if e < 0 else .5, 0), a3=(0, 0, 0, 1), tex=[("NO TE CORRE", 0, 4.4, -.5, .72 * pop(d - .1) * (e < -.04), 4), ("TE ESPERA", 0, 4.4, -.5, .74 * pop(e))])
    if t < E(10):
        d = t - T[9]; e = t - 24.55; ab = 1. - .95 * (abs((d % 1.4) - 1.2) < .06); return dibuja(BAJO, t, (-.8 + .5 * d, 1.5 + .4 * d, 10.4), (.05, 2.45, 0), 2.45, foco=9.8, ab=.6, luz=HONDO, a0=(-.05, 1.85 + .07 * sin(t * 1.7), .3, .80), a1=(-.75, .0, 0, 0), a2=(-.5 * sin(t), .2, .72 * ab, 0), a3=(0, 2.98, 0, 0), tex=[("SHHH...", -.9, 4.9, .5, .50 * pop(d - 1.1) * (e < -.04), 4), ("1 HORA", 0, 5.15, .6, .74 * pop(e)), ("SIN RESPIRAR", 0, 4.38, .6, .50 * pop(e - .45), 4)])
    if t < E(11):
        d = t - T[10]; e = t - ZAS; k = ss(-.10, .10, e); sx, sy = sac(t, e, 6, .16); an = ss(0, 1.1, d); return dibuja(RIO, t, (.9 - .5 * d + sx, 2.4 + sy, 11.4 - .6 * d), (0, 2.25, 0), 2.45, foco=9.6, ab=.5, luz=OCASO, a0=(-.80, mez(-1.45, .15, k) + .25 * sin(max(0, e) * 9) * exp(e, 3), mez(-1.4, -.3, k), 1.12), a1=(.12, mez(0, 1.25, k), 6 * k * t, 1. if e > 0 else .1), a2=(.3, -.3, .7, 1.), a3=(2.50 + .06 * abs(sin(t * 8)) * (e < 0) + .5 * k, mez(2.1, .98, an), t * 11 if d < 1.1 else .0, 1), tex=[("LINDA TARDE...", 0, 5.3, -.4, .70 * pop(d) * (e < -.06), 4), ("¡ZAS!", .0, 5.2, .9, .90 * pop(e), 3)])
    if t < E(12):
        d = t - T[11]; e1, e2 = t - HOC, t - OJO; h = e1 if e2 < 0 else e2; g = max(ss(-.10, 0, e1) * (1 - ss(.10, .30, e1)), ss(-.10, 0, e2)); obj = (0, 2.0, 1.55) if e2 < -.12 else (.55, 2.75, .30); sx, sy = sac(t, h, 7, .15); rec_ = .5 * (exp(e1, 5) if e2 < 0 else exp(e2, 4))
        return dibuja(PEGA, t, (.5 * sin(d) + sx, 2.4 + sy, 10.2), (0, 2.55, 0), 2.4, foco=8., ab=.55, luz=SOL if e1 < 0 else OCASO, a0=(0, .05 * abs(sin(t * 9)), .10 * sin(t * 40) * (rec_ > .02) - .25 * rec_, .35 if e1 < 0 else .70 if e2 < 0 else .28), a1=(.9 * sin(t * 9) if e1 > 0 else 0, .2, .7 if e1 < 0 else 1., ss(.05, .3, e2)), a2=(*(np.array(obj) * g + np.array((4.6, 1.6, 3.6)) * (1 - g)), 1. if d > .75 else 0.), a3=(0, 2.6, t * .3, 0. if e1 < 0 else 1.), tex=[("¿Y SI TE AGARRA?", 0, 5.6, .6, .74 * pop(d) * (e1 < -.05), 4), ("¡HOCICO!", 0, 5.55, .8, .76 * pop(e1) * (e2 < -.03)), ("¡Y OJOS!", 0, 5.4, .8, .70 * pop(e2))])
    if t < E(13):
        d = t - T[12]; e = t - 32.52; k = max(0., e); u_ = min(k, 1.); x, y, z = -.35 + .55 * u_, 1.6 + 4.4 * u_ - 3.0 * u_ * u_, .6 + 1.9 * u_; sx, sy = sac(t, e, 7, .12)
        return dibuja(ESCUPE, t, (.5 + sx, 2.3 + sy, 10.6), (0, 2.5, 0), 2.45, foco=8.8, ab=.55, luz=SOL, a0=(.15 + .12 * sin(t * 22) if e < -.05 else 1.1 - .8 * ss(.3, .7, e), -6.28 * u_, .5 * u_, ss(-.02, .22, e)), a1=(.8 * sin(t * 12), .3, .9, k), a2=(x, y, z, 0), tex=[("¡PELEÁ!", 0, 5.6, .5, .74 * pop(d) * (1 + .06 * sin(t * 30)) * (e < -.04), 3), ("¡PTUÁ!", -.3, 5.6, .5, .78 * pop(e), 33)])
    if t < E(14):
        d = t - T[13]; e = t - 35.08; return dibuja(LEJOS, t, (-.5 + .3 * d, 2.1, 9.8 - .4 * d), (0, 2.3, 0), 2.45, foco=7.8, ab=1., luz=SOL, tex=[("EL MEJOR TRUCO:", 0, 5.35, .5, .72 * pop(d) * (e < -.04), 4), ("¡BIEN LEJOS!", 0, 5.2, .5, .60 * pop(e))])
    d = t - T[14]; e = t - 38.3; k = ss(0, 2.4, d); c = ss(-.1, .15, e)     # camina tranquilo; atrás, algo se acerca
    return dibuja(CORRE.replace("vec4(.95,-.3,.7*sin(t*3.),.1)", "vec4(a2.w>.5?.95:.25,-.4,a2.w>.5?.9*sin(t*12.):.3,.1)"), t, (.5 * (1 - k), 2.0, 8.6), (0, 2.25, 0), 2.2, foco=7.2, ab=1.0, luz=SOL, a0=(d * 2.4 + ss(38.3, FIN, t) * 4, d * 6 + 6 * max(0, e) + .1, .72 * k + .1 * sin(d * 3), .08 * abs(sin(d * 6))), a1=(-.9 + .05 * k, .1 * abs(sin(d * 7)), -9.5 + 8.1 * k, 1.15), a2=(.18, .05 + .6 * c, .2, float(e > 0)), tex=[("¿Y ESE RUIDO?", 0, 5.1, .6, .55 * pop(d - 1.3) * (e < 0), 4), ("¡CORRÉ!", 0, 5.1, .6, .68 * pop(e), 3)])

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt
    def gru(d=.5, f=70): x = tt(d); y = 2 * ((np.cumsum(f * (1 + .3 * np.sin(2 * np.pi * 21 * x))) / R.SR) % 1) - 1; return R.S.fil(y, [80, 900], "band") * np.sin(np.pi * x / d) * 1.6
    def ñam(t, g=1.): pon(p, R.crac(), t, .8 * g); pon(p, bum(.35, 140, 45), t, .9 * g)
    corre = lambda a, b, g=.28: R.pasos(p, a, int((b - a) / .20), .20, g)
    corre(0, T[1]); [ñam(.2 + .45 * i, .25) for i in range(5)]; pon(p, gru(.7), .1, .35); pon(p, plop(420, .2), 1.28, .5); pon(p, plop(560, .2), 1.82, .5)
    for i, q in enumerate((TRES, DOS, UNO)): pon(p, campana(R.nota(72 + 4 * i), .6), q, .3); pon(p, tic(True), q, .4)
    corre(T[2], NAM); ñam(NAM, 1.2); R.golpe(p, NAM, .5); [pon(p, plop(200 + 40 * (i % 2), .16), T[3] + .15 + .31 * i, .45) for i in range(5)]; pon(p, bum(.6, 110, 40), 8.42, .9); pon(p, desliza(500, 160, .5), 8.42, .2)
    [pon(p, tic(i % 2), T[4] + .35 + .11 * i, .28, .5 * (-1) ** i) for i in range(26)]; R.tada(p, T[4] + 3.05, (72, 76, 79, 84), .15); corre(T[5], F[5]); R.tada(p, T[5] + .35, (76, 79, 84), .14)
    corre(T[6], T[6] + 1.7, .35); pon(p, desliza(400, 90, .7), T[6] + 1.5, .22); pon(p, bum(.5, 100, 40), T[6] + 2.05, .8); [pon(p, soplo(.35, 300, 1500, .5), T[6] + 2.1 + .4 * i, .5) for i in range(2)]
    pon(p, boing(260, .4), T[7] + .1, .25); pon(p, gru(1.1, 60), 19.16, .7); pon(p, bum(.9, 90, 30), 19.16, 1.); pon(p, desliza(160, 90, 1.6), T[8], .16); [R.glu(p, T[9] + .3 + .8 * i, 4, r, .16) for i in range(4)]; [pon(p, tic(True), 24.55 + .25 * i, .25) for i in range(4)]; pon(p, campana(1320, .8), 24.55, .25)
    [pon(p, desliza(R.nota(84 + a), R.nota(84 + a), .14), T[10] + .15 * i, .07) for i, a in enumerate((0, 4, 7, 4, 0, 4, 7))]; pon(p, soplo(.6, 400, 6000, .4), ZAS - .08, 1.); ñam(ZAS + .02, 1.1); pon(p, gru(.6, 75), ZAS, .7); pon(p, vocecita(620, .5, r, 1.5), ZAS + .12, .35)
    for q in (HOC, OJO): R.golpe(p, q, .8); pon(p, boing(150, .6), q, .5); [pon(p, campana(1800 + 300 * i, .3), q + .08 * i, .10) for i in range(4)]
    [ñam(T[12] + .12 + .2 * i, .3) for i in range(5)]; pon(p, plop(180, .4), 32.52, 1.); pon(p, desliza(300, 1500, .7), 32.52, .25); pon(p, vocecita(560, .7, r, 1.4), 32.6, .3); R.tada(p, 35.08, (72, 76, 79, 84), .16)
    [pon(p, bum(.3, 80, 45), T[14] + .5 + .42 * i, .25 + .07 * i) for i in range(6)]; pon(p, gru(.8, 65), 38.0, .5); pon(p, vocecita(600, .5, r, 1.5), 38.35, .35); corre(38.4, FIN, .3)

if __name__ == "__main__": correr("cocodrilo", cuadro, FIN, VEL, VOZ, efectos, calla=[(TRES, UNO + .4), (NAM - .2, NAM + .5), (ZAS - 1., ZAS + .6), (37.4, 38.4)])
