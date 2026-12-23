// Piezas del video 31: el cuervo (actor completo y versión de reparto), las máscaras, el parque y la red. Va después de medico.glsl.
uniform vec3 kp; uniform vec4 ke,kg,kw;      // cuervo protagonista: patas; (escala, inclinación, giro del cuerpo, giro de la cabeza); (pico, enojo, mira x, mira y); (ala izq, ala der, tipo, párpado)
uniform vec4 mk;                             // máscara del científico: (0 ninguna 1 fea 2 político, cuánto le falta bajar, -, -)
// tipo: 0 común, 1 con gorro de cumpleaños, 2 angelito, 3 pichón
float cuervo(vec3 p,vec3 c,vec4 e,vec4 g,vec4 w){ if(e.x<.02) return 1e3; p-=c; float ab=max(w.x,w.y); float B=length(p-vec3(0,1.45,0)*e.x)-(2.0+.75*clamp(ab,0.,1.))*e.x; if(B>.35*e.x+.05) return B;
 p.xy=R(-e.y)*p.xy; p/=e.x; p.xz=R(e.z)*p.xz; vec3 l=p; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz); int P=w.z==2.?82:w.z==3.?83:80,Q=w.z==2.?4:w.z==3.?84:85;
 vec3 h=p-vec3(0,1.98,.10); h.xz=R(e.w)*h.xz; float hs=sign(h.x); vec3 k=vec3(abs(h.x),h.yz);
 float cu=smin(eli(p-vec3(0,.98,-.05),vec3(.72,.80,.68)),esf(h,.67),.38); vec3 co=p-vec3(0,.62,-.75); co.yz=R(-.45)*co.yz; cu=smin(cu,eli(co-vec3(0,0,-.35),vec3(.34,.12,.62)),.15);
 for(int i=0;i<3;i++){ float x=float(i)-1.; cu=smin(cu,cap2(h,vec3(x*.10,.55,.05),vec3(x*.30+.08,.98-.10*abs(x),-.10),.13,.03),.08); } u(d,cu,P,l);
 u(d,eli(p-vec3(0,.86,.20),vec3(.50,.58,.50)),Q,l);
 vec3 o_=k-vec3(.29,.15,.47); u(d,eli(o_,vec3(.29,.32,.19)),4,h); vec3 pu=vec3(g.z*.12*hs-.03,g.w*.12,.165); u(d,eli(o_-pu,vec3(.115,.13,.05)),5,h); u(d,esf(o_-pu-vec3(-.04*hs,.05,.045),.033),4,h);
 float pl=mix(mix(.34,.13,max(g.y,0.)),-.30,w.w),pe=.62*g.y; float li=eli(o_,vec3(.335,.365,.235)); li=smax(li,pl+pe*o_.x-o_.y,.03); u(d,li,86,h);
 if(g.y>.05){ vec3 ce=o_-vec3(0,pl+.05,.20); ce.xy=R(-atan(pe))*ce.xy; u(d,cap2(ce,vec3(-.28,0,0),vec3(.28,0,0),.075,.055),86,h); }
 vec3 bi=h-vec3(0,-.14,.50); vec3 up=bi; up.yz=R(.30*g.x)*up.yz; vec3 dn=bi; dn.yz=R(-.62*g.x)*dn.yz;
 u(d,smin(cap2(up*vec3(1.1,1,1),vec3(0,.02,0),vec3(0,-.02,.50),.215,.13),cap2(up,vec3(0,-.02,.50),vec3(0,-.13,.78),.13,.035),.08)*.9,81,h); u(d,cap2(dn,vec3(0,-.07,.0),vec3(0,-.06,.60),.165,.045),81,h);
 if(g.x>.12){ u(d,eli(bi-vec3(0,-.10*g.x,.16),vec3(.15,.13*g.x+.04,.22)),6,h); vec3 le=bi; le.yz=R(-.30*g.x)*le.yz; u(d,cap2(le,vec3(0,-.06,.1),vec3(0,-.02,.42),.085,.05),29,h); }
 { float a=s>0.?w.y:w.x; vec3 v=q-vec3(.60,1.38,-.06); v.xy=R(-.12-1.95*a)*v.xy; v.xz=R(1.35*clamp(a,0.,1.))*v.xz; float al=eli(v-vec3(.06,-.48,-.06),vec3(.17,.62,.42)); for(int i=0;i<4;i++){ float f=float(i); al=smin(al,cap2(v,vec3(.04,-.55,-.34+.18*f),vec3(.02,-1.22-.10*f*(3.-f)*.6+.10*f,-.60+.32*f),.13,.075),.07);} u(d,al*.85,w.z==2.?82:86,v); }
 for(int i=0;i<3;i++){ float f=float(i)-1.; u(d,cap(q,vec3(.27,.06,.02),vec3(.27+f*.16,.04,.34-.05*abs(f)),.045),81,l);} u(d,cap(q,vec3(.26,.35,-.02),vec3(.27,.05,.0),.055),81,l);
 if(w.z==1.){ vec3 z=h-vec3(.0,.62,-.02); u(d,max(length(z.xz)-.40*(1.-z.y/.95),-z.y)*.8,sin(z.y*22.+atan(z.x,z.z))>0.?19:22,z); u(d,esf(z-vec3(0,.95,0),.13),4,z); }
 if(w.z==2.) u(d,tor(h-vec3(0,1.18,0),.42,.065),87,h);
 return d*e.x*.9; }
// versión liviana, para las multitudes
float cuervin(vec3 p,float pi_,float du,float vv){ float B=length(p-vec3(0,1.3,0))-1.75; if(B>.5) return B; float d=9.; vec3 q=vec3(abs(p.x),p.yz); float ha=.35*vv; vec3 h=p-vec3(0,1.98,.10); h.xz=R(vv*.6)*h.xz; vec3 k=vec3(abs(h.x),h.yz);
 u(d,smin(eli(p-vec3(0,.98,-.05),vec3(.74,.85,.66)),esf(h,.69),.35),80,p); u(d,eli(q-vec3(.70,.95+.25*pi_,-.1),vec3(.20,.62,.42)),86,p); vec3 o_=k-vec3(.30,.15,.47); u(d,eli(o_,vec3(.31,.33,.20)),4,h); u(d,eli(o_-vec3(-.03,0,.17),vec3(.13,.15,.06)),5,h);
 float pl=du>.5?-.28:.12,pe=du>.5?0.:.62; u(d,smax(eli(o_,vec3(.35,.38,.25)),pl+pe*o_.x-o_.y,.03),86,h); vec3 bi=h-vec3(0,-.14,.50),up=bi,dn=bi; up.yz=R(.45*pi_)*up.yz; dn.yz=R(-.75*pi_)*dn.yz; u(d,cap2(up,vec3(0),vec3(0,-.08,.72),.24,.06),81,h); u(d,cap2(dn,vec3(0,-.07,0),vec3(0,-.08,.58),.19,.05),81,h); if(pi_>.15) u(d,eli(bi-vec3(0,-.08,.20),vec3(.20,.24*pi_,.28)),32,h);
 u(d,cap(q,vec3(.27,.3,0),vec3(.27,0,.1),.07),81,p); return d*.9; }
// 1 fea, 2 político inventado
float mascara(vec3 p,vec3 c,float e,float gi,float ti){ if(ti<.5) return 1e3; p-=c; float B=length(p)-1.95*e; if(B>.4*e) return B; p.xy=R(-gi)*p.xy; p/=e; float d=9.; float s=sign(p.x); vec3 q=vec3(abs(p.x),p.yz),l=p;
 if(ti<1.5){ float f=smin(eli(p-vec3(0,.02,.08),vec3(1.05,1.12,1.0)),eli(p-vec3(0,-.62,.24),vec3(.92,.56,.80)),.2); f=smin(f,cap(q,vec3(.1,.40,.92),vec3(.62,.44,.72),.22),.12); f=smin(f,eli(q-vec3(1.10,-.02,.0),vec3(.20,.36,.22)),.08); u(d,f,88,l);
  vec3 o_=q-vec3(.37,.14,1.0); u(d,eli(o_,vec3(.25,.22,.12)),5,l); u(d,eli(o_-vec3(0,0,.05),vec3(.18,s>0.?.17:.12,.10)),22,l); u(d,esf(o_-vec3(.0,0,.13),.065),5,l);
  u(d,cap(q,vec3(0,.44,1.14),vec3(.70,.62,.84),.145)*.9,9,l); u(d,smin(eli(p-vec3(0,-.16,1.12),vec3(.24,.30,.26)),eli(q-vec3(.22,-.28,1.06),vec3(.17,.15,.17)),.08),89,l); u(d,esf(p-vec3(.60,-.22,.90),.10),89,l); u(d,esf(p-vec3(-.50,-.42,.96),.07),89,l);
  vec3 b=p-vec3(0,-.72,.98); b.y+=.25*b.x*b.x+.10*b.x; u(d,caja(b,vec3(.46,.15,.10),.09),5,l); u(d,caja(b-vec3(-.26,.04,.09),vec3(.09,.12,.05),.03),21,l); u(d,caja(b-vec3(.04,-.06,.09),vec3(.08,.10,.05),.03),21,l); u(d,caja(b-vec3(.28,.05,.08),vec3(.10,.10,.05),.03),21,l);
  float g=smax(eli(p-vec3(0,.16,-.14),vec3(1.12,1.12,1.02)),-(p.y-.62),.08); for(int i=0;i<7;i++){ float x=float(i)-3.; float a=x*.48+.12*sin(x*5.); vec3 u_=vec3(sin(a),cos(a),0); g=smin(g,cap2(p,u_*.95+vec3(0,.05,.1),u_*(1.55+.16*sin(x*3.))+vec3(0,.05,.15),.26,.05),.10);} u(d,g*.85,9,l); }
 else { u(d,smin(eli(p-vec3(0,.02,.08),vec3(1.04,1.12,1.0)),eli(p-vec3(0,-.60,.22),vec3(.80,.56,.80)),.2),90,l); u(d,esf(q-vec3(1.05,-.05,0),.22),90,l); vec3 o_=q-vec3(.37,.16,.98); o_.y+=1.2*o_.x*o_.x; u(d,cap(o_,vec3(-.17,0,0),vec3(.17,0,0),.065),5,l); u(d,cap2(q,vec3(.18,.46,1.0),vec3(.62,.50,.82),.11,.07),62,l);
  u(d,eli(p-vec3(0,-.14,1.12),vec3(.19,.24,.22)),91,l); u(d,eli(q-vec3(.66,-.28,.80),vec3(.20,.17,.12)),29,l); vec3 b=p-vec3(0,-.62,.98); b.y-=.45*b.x*b.x; u(d,caja(b,vec3(.50,.17,.10),.1),5,l); u(d,caja(b-vec3(0,.01,.07),vec3(.43,.115,.07),.05),4,l); for(int i=0;i<3;i++) u(d,caja(b-vec3(.2*(float(i)-1.),.01,.135),vec3(.012,.11,.02),.008),62,l);
  float g=smax(eli(p-vec3(0,.12,-.14),vec3(1.10,1.10,1.0)),-(p.y-.62),.08); vec3 k=p-vec3(-.10,.90,.34); k.xy=R(-.10)*k.xy; g=smin(g,eli(k,vec3(.90,.33,.62)),.16); k=p-vec3(.62,.84,.42); k.xy=R(.75)*k.xy; g=smin(g,eli(k,vec3(.40,.22,.42)),.1); g=smin(g,cap(q,vec3(1.0,.45,.0),vec3(1.0,.05,.05),.13),.1); u(d,g*.9,62,l); }
 return d*e*.9; }
float arbol(vec3 p,float e){ p/=e; float B=length(p-vec3(0,2.2,0))-2.6; if(B>.5) return B*e; float d=9.; u(d,cap2(p,vec3(0,0,0),vec3(0,2.,0),.26,.18),9,p); float c=esf(p-vec3(0,2.9,0),1.0); c=smin(c,esf(p-vec3(-.75,2.4,.1),.70),.2); c=smin(c,esf(p-vec3(.75,2.45,.1),.72),.2); u(d,c,92,p); return d*e; }
// parque de Seattle, con la torre del platillo a lo lejos
float parque(vec3 p){ float d=9e3; u(d,p.z+9.-.10*sin(p.y*1.3+p.x),93,p); float lo=p.y+.05*vn(p*2.)-.25*sin(p.x*.6+1.)*smoothstep(-2.,-6.,p.z); u(d,lo*.9,94,p); int m=M; vec3 l=L;
 J(arbol(p-vec3(-3.2,0,-4.2),1.15)) J(arbol(p-vec3(3.7,0,-5.),1.35))
 { float x=9.; vec3 q=p-vec3(1.55,0,-7.4); if(length(q-vec3(0,3.,0))>4.2) x=length(q-vec3(0,3.,0))-3.7; else { vec3 k=vec3(abs(q.x),q.yz); float ag=mix(.55,.16,smoothstep(0.,3.2,q.y))+.10*smoothstep(3.2,4.7,q.y); u(x,max(length(vec2(k.x-ag,k.z))-.11,q.y-4.8)*.8,4,q); u(x,cil(q-vec3(0,4.8,0),.95,.09,.05),4,q); u(x,cil(q-vec3(0,5.02,0),.70,.14,.05),7,q); u(x,cap2(q,vec3(0,5.2,0),vec3(0,6.5,0),.20,.03),4,q);} J(x) }
 for(int i=0;i<3;i++){ float f=float(i); vec3 c=vec3(mod(-2.8+2.6*f+t*.15,8.)-4.,5.3+.5*sin(f*3.),-7.6); float x=9.; x=smin(eli(p-c,vec3(.8,.36,.3)),esf(p-c-vec3(.1,.22,0),.38),.2); if(x<d){d=x;m=4;l=p;} } M=m;L=l; return d; }
float cable(vec3 p,float y,float z){ return cap(p-vec3(0,y+.012*p.x*p.x,z),vec3(-9,0,0),vec3(9,0,0),.045); }
float red_(vec3 p,float r){ float n=length(p); if(abs(n-r)>.4) return abs(n-r)-.2; float ph=acos(clamp(p.y/n,-1.,1.)),th=atan(p.x,p.z); float a=length(vec2(n-r,(mod(th+.157,.314)-.157)*r*max(sin(ph),.05))),b=length(vec2(n-r,(mod(ph+.13,.26)-.13)*r)); float x=min(a,b)-.032; return max(x,-p.y)*.7; }
