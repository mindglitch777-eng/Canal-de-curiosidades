// Personas del video 24 (acá se usan el 1 y el 4, los científicos, y el 3, el de la escopeta)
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
