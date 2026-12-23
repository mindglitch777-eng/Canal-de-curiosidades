"""32. ¿Y si saltamos todos juntos? En plastilina. Uso: ver plm.py. Personitas, planeta y mapa: gente_glsl.py (del video 21)."""
from plm import *
from gente_glsl import BASE
VEL = 1.15; _V, T, F, FIN = motor.encadena("salto", VEL, .12, {2: .8})
# Dónde se corta cada frase adentro de la grabación, para que los subtítulos y los gags caigan justo
CORTES = {0: (2.19, 3.08), 1: (5.31, 5.75), 2: (7.27, 8.34, 9.24), 3: (12.65, 13.25, 13.86, 14.36), 4: (16.34,), 5: (21.92,), 6: (24.43, 26.04, 27.28), 7: (29.16, 29.54), 8: (35.3,), 9: (38.2,), 10: (41.07,), 11: (43.45, 45.53), 12: (48.88,), 13: (54.03,), 14: (56.69,), 15: (58.86, 59.72)}
PARTES = {0: ("¿Y si saltamos los ocho mil millones,", "todos juntos?", "¿Se mueve la Tierra?"), 1: ("Elegí.", "¿Sí,", "o no?"), 2: ("Primero,", "hay que juntarse.", "Apretaditos,", "entramos todos en un rincón de Tucumán."), 3: ("¿Listos?", "Tres...", "dos...", "uno...", "¡salten!"), 4: ("¿La Tierra?", "Se corre menos que el ancho de un átomo."), 5: ("Pesa diez billones de veces más que todos nosotros.", "Ni se enteró."), 6: ("Y caemos.", "Un trueno larguísimo,", "un temblorcito...", "y listo."), 7: ("¿Eso es todo?", "No.", "Ahora empieza el desastre."), 8: ("Porque ocho mil millones de personas...", "quieren volver a casa."), 9: ("Nadie tiene señal.", "Todos mandan: ¿dónde estás?"), 10: ("¿Hay baño?", "Hay cola."), 11: ("¿Y en avión?", "Con el aeropuerto más grande del mundo,", "tardamos setenta y cinco años."), 12: ("¿Comida?", "Se acabó en el almuerzo."), 13: ("O sea: el salto no rompe la Tierra.", "Nos rompe a nosotros."), 14: ("Y encima,", "siempre hay uno que dice:"), 15: ("Che,", "yo no salté.", "¿La hacemos de nuevo?")}
VOZ, Q = [], {}                    # Q[i][j]: cuándo empieza la parte j de la frase i
for i, (_, a, b, t0) in enumerate(_V):
    c = [a, *CORTES[i], b]; assert len(PARTES[i]) == len(c) - 1; Q[i] = [round(t0 + (x - a) / VEL, 3) for x in c[:-1]]
    VOZ += [(PARTES[i][j], c[j], c[j + 1], t0 + (c[j] - a) / VEL) for j in range(len(c) - 1)]
_m = np.load(B + "/mapas_secreto.npz"); tapa = lambda a: np.dstack([a, a, a, np.full_like(a, 255)]).copy(); MUNDO, AR = tapa(_m["mundo"]), tapa(_m["ar"])
SALTO = BASE + """
uniform float al,ag,zl,b0,b1,b2,b3;    // al: altura del salto; ag: agachados; zl: hasta dónde llega la multitud adelante; b0..b3: libres
// multitud que salta toda junta. sb: con color
float masa(vec3 p,float s,float sb,float on){ float to=1.35*s+al*1.2; if(p.y>to+.3) return p.y-to; vec2 i=floor(p.xz/s+.5); i.y=min(i.y,zl); float h=h1(vec3(i,3.)); vec3 q=p/s; q.xz-=i; q.xz+=.10*(vec2(h,fract(h*7.3))-.5); q.y-=(al*(.8+.4*h)+on*.22*abs(sin(t*6.5+h*6.28)))/s; float k=1.-.30*ag; q.y/=k; q.xz=R((h-.5)*.9)*q.xz; return mini(q/.95,h*17.,sb)*.95*s*.72*k; }
// gente parada alrededor del planeta (a1: centro y radio)
float ronda(vec3 p,float n,float e,float tumba,vec4 pa,float br){ vec3 q=p-a1.xyz; float B=length(q); if(B<a1.w*.98) return a1.w*1.03-B+.05; if(B>a1.w+al+2.3*e+.3) return B-(a1.w+al+2.3*e); float w=6.28318/n; float an=atan(q.x,q.y)+b3; float i=floor(an/w+.5); float g=i*w-b3; q.xy=mat2(cos(g),sin(g),-sin(g),cos(g))*q.xy; float id=mod(i+n,6.); float h=h1(vec3(id,mod(i+n,n),2.)); q.y-=a1.w*1.02+al*(.85+.3*h); q.z+=.05; float k=1.-.25*ag; q.y/=k; if(tumba>.01){ q.y-=.45*e*tumba; q.xy=R((h>.5?1.:-1.)*1.45*tumba)*q.xy; q.y+=.9*e*tumba; } return gente(q,vec3(0),e,id,1.,pa,br,0.)*k*.85; }
float cartelito(vec3 q,int m0){ float d=9.; u(d,caja(q,vec3(.62,.44,.08),.10),m0,q); u(d,cap(q,vec3(0,-.4,-.05),vec3(0,-1.0,-.05),.05),15,vec3(.5,0,0)); return d; }
"""
RING = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-4.))) J(globo(p)) J(ronda(p,k1,k2,b0,vec4(b1,b2,.3*sin(t*3.),0.),k0))
 if(a2.w<-3.){ vec3 q=(p-a1.xyz)/a1.w; if(length(q)<1.7){ vec3 g=vec3(abs(q.x)-.30,q.y-.21,q.z-1.10); float v=min(caja(g,vec3(.27,.18,.06),.06),cap(vec3(abs(q.x),q.yz),vec3(0,.27,1.12),vec3(.5,.27,1.02),.045)); J((M=31,L=g,v*a1.w*.9)) } }
 FINI }"""
ELEGI = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.))) J((M=56,L=p,p.y+.03*vn(p*2.))) for(int i=0;i<2;i++){ float s=i==0?-1.:1.; float h=.16*abs(sin(t*8.+s)); J(gente(p,vec3(s*1.12,.10+h,.2),1.12,i==0?0.:5.,1.,vec4(.8*abs(sin(t*9.+s)),i==0?-.8:.3,-s*.7,0.),1.,0.)) J(cartelito(p-vec3(s*1.12,3.62+h,.35),i==0?33:3)) } FINI }"""
MAPA2 = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-2.2))) vec3 q=p-vec3(0,2.30,0); q.xz=R(k2)*q.xz; float B=caja(q,vec3(2.0,2.35,.4),.1); if(B>.4) d=min(d,B); else { float x=(texture(PZ,clamp(q.xy/4.4*vec2(.625,1.)+.5,.003,.997)).r-.5)*2.*32./640.*4.4; vec2 w=vec2(x,abs(q.z)-.20)+.07; float e=length(max(w,0.))+min(max(w.x,w.y),0.)-.07; J((M=52,L=q,e*.75))
  float g=9.; vec3 f=q-vec3(-.12,.42,.26); float s=sign(f.x); f.x=abs(f.x)-.30; u(g,eli(f,vec3(.24,.30,.12)),4,q); vec3 pu=vec3(-.06*s*k3,.13,.10); u(g,eli(f-pu,vec3(.10,.115,.04)),5,q); u(g,esf(f-pu-vec3(-.03*s,.04,.03),.028),4,q); vec3 b=q-vec3(-.14,-.18,.25); u(g,eli(b,vec3(.13+.10*k3,.045+.14*k3,.08)),5,q); u(g,eli(b-vec3(0,-.07*k3,.04),vec3(.02+.12*k3,.02+.06*k3,.055)),29,q); vec3 ce=f-vec3(0,.36,.02); ce.xy=R(.35)*ce.xy; u(g,cap(ce,vec3(-.15,0,0),vec3(.15,0,0),.05),5,q); J(g) }
 vec3 c=vec3(a0.xy,.30); float r=length(q-c);
 if(b0>.02){ if(r<b0*.62+.6){ for(int i=0;i<13;i++){ float f=float(i)+.5; float y=1.-f/13.; float a=f*2.4; vec3 n=vec3(sqrt(1.-y*y)*cos(a),sqrt(1.-y*y)*sin(a),y); vec3 z=q-c-n*b0*.52; float w=.30*b0; z.y-=.03*sin(t*11.+f*2.); if(length(z)<w*1.8) J(mini(z/w+vec3(0,.6,0),f*5.,1.)*w*.7) else d=min(d,length(z)-w*1.4); } } else d=min(d,r-b0*.62-.3); }
 if(k1>0.) for(int i=0;i<16;i++){ float f=float(i); float x=fract(D*.75+f*.381); float a=f*2.4; vec3 z0=vec3(cos(a)*3.3,sin(a)*3.9,1.7); vec3 z=q-mix(z0,c,x)-vec3(0,.7*sin(x*3.14),.9*sin(x*3.14)); float w=.42*(1.-.55*x); if(length(z)>w*2.) { d=min(d,length(z)-w*1.5); continue; } z.xy=R(D*5.+f*2.)*z.xy; J(mini(z/w+vec3(0,.6,0),f*5.,1.)*w*.8) }
 FINI }"""
APRETADOS = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,p.z+2.6)) for(int i=0;i<11;i++){ float f=float(i); float r=floor((f+1.)/4.); float n=f<3.?f:mod(f-3.,4.); bool a=f<3.; vec3 c=a?vec3((n-1.)*1.22,-.55,1.1):f<7.?vec3((n-1.5)*1.18,.62,.05):vec3((n-1.5)*1.22,1.85,-1.0); float o=sin(t*13.+f*1.9); c.x+=.05*o; c.y+=.05*sin(t*11.+f*2.7); vec3 q=p-c; q.xy=R(.10*o)*q.xy; float ap=.80+.04*o; q.x/=ap; J(gente(q,vec3(0),1.42,mod(f*5.+1.,6.),1.,vec4(mod(f,3.)<.5?.75:-1.3,mod(f,2.)<.5?-1.:.8,sin(t*3.+f*2.),mod(f,3.)<1.5?.7:-.3),.0,.12*o)*ap) } FINI }"""
PLAZA = SALTO + """
float escena(vec3 p){ INI J((M=55,L=p,p.z+17.)) J((M=56,L=p,p.y+.02*vn(p*2.)-.10*b0*sin(length(p.xz-vec2(0,4.))*3.-D*16.))) J(masa(p,1.,k0,k1)) FINI }"""
ATOMO = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.))) J((M=56,L=p,p.y+.03*vn(p*2.)))
 vec3 g=p-vec3(0,.10,.2); float k=k0; g.y/=k; g.xz/=1.+.75*(1.-k); J(gente(g,vec3(0),1.25,0.,1.,vec4(k<.6?-1.3:.9,-1.,0.,k<.6?1.:.8*b1),k<.6?.55:1.,0.)*k*.8)
 { vec3 q=p-a0.xyz; q.xy=R(a0.w)*q.xy; J(cartelito(q,33)) }
 vec3 a=p-a1.xyz; float B=length(a)-2.25; if(B>.4) d=min(d,B); else { float e=9.; float sq=a1.w; vec3 n=a; n.y/=sq; u(e,esf(n,.86)*.9,30,n); for(int i=0;i<7;i++){ float f=float(i)+.5; float y=1.-2.*f/7.; float w=f*2.4; vec3 v=vec3(sqrt(1.-y*y)*cos(w),y,sqrt(1.-y*y)*sin(w)); if(v.z>.55) v.z=-v.z; float o=9.; o=esf(n-v*.62,.42); u(e,smin(o,9.,.01),i%2==0?3:2,n); }
  vec3 f=vec3(abs(n.x)-.30,n.y-.18,n.z-.78); float s=sign(n.x); u(e,eli(f,vec3(.24,.28,.16)),4,n); u(e,eli(f-vec3(-.03*s,-.10,.13),vec3(.10,.12,.05)),5,n); vec3 ce=f-vec3(0,.36,.03); ce.xy=R(-.15)*ce.xy; u(e,cap(ce,vec3(-.17,0,0),vec3(.17,0,0),.055),5,n); vec3 b=n-vec3(0,-.30,.84); b.y-=.9*b.x*b.x; u(e,eli(b,vec3(.30,.10,.09)),5,n);
  for(int i=0;i<3;i++){ vec3 o=a; o.xy=R(float(i)*1.047+.3)*o.xy; o.yz=R(1.25)*o.yz; u(e,tor(o,1.72,.035),4,o); float w=t*5.+float(i)*2.1; u(e,esf(o-vec3(cos(w),0,sin(w))*1.72,.15),35,o); } J(e*.9) }
 FINI }"""
BALANZA = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.4))) J((M=56,L=p,p.y+.03*vn(p*2.))) float e=9e3; vec3 q=p-vec3(0,1.25,-.1); u(e,cap2(p,vec3(0,1.2,-.35),vec3(0,.1,-.35),.14,.42),7,p); q.xy=R(-k0)*q.xy; u(e,caja(q,vec3(2.25,.10,.42),.08),15,q.zyx*1.5); u(e,cilz(q-vec3(0,0,.42),.20,.08,.05),10,q); J(e)
 J(globo(p))
 if(k1>.5){ for(int i=0;i<2;i++){ vec3 c=(p-a1.xyz)/a1.w-vec3(i==0?-.27:.27,.19,.93); J((M=2,L=c,smax(eli(c,vec3(.235,.27,.17)),-(c.y+.12),.03)*a1.w)) } vec3 z=p-a1.xyz-vec3(.12,-.02,1.05)*a1.w; float r=.05+.30*(.5+.5*sin(D*5.)); J((M=8,L=z,esf(z-vec3(r*.7,-r*.35,r*.6),r))) }
 for(int i=0;i<9;i++){ float f=float(i); vec3 o; float r=f<4.?0.:f<7.?1.:2.; float n=f<4.?f-1.5:f<7.?f-5.:f-7.5; float x=1.35+n*.42,y=1.42+r*.52; vec3 c; vec3 z; if(b0<=0.){ c=vec3(x,y-.02-sin(k0)*x*1.0,.05+.1*n*n*0.); z=p-c; } else { float v=6.5+1.1*sin(f*2.3); c=vec3(x*cos(k0)-(1.4+.5*sin(f*4.))*b0*.9,y+.6+v*b0-6.*b0*b0,.2+.5*sin(f*3.)); z=p-c; z.xy=R(b0*(5.+f))*z.xy; } if(length(z-vec3(0,.3,0))>1.2){ d=min(d,length(z-vec3(0,.3,0))-.9); continue; } J(gente(z,vec3(0),.44,mod(f,6.),1.,vec4(b0>0.?1.:.6,-.8,-.6,0.),b0>0.?1.:.5+.5*sin(t*8.+f),0.)) }
 FINI }"""
FLAN = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.4))) { float e=9e3; u(e,cil(p-vec3(0,.35+k1*.03*sin(t*60.),0),2.5,.10,.08),4,p); u(e,p.y+.03*vn(p*2.),15,p); J(e) }
 vec3 q=p-vec3(0,.50,0); float y=clamp(q.y/2.2,0.,1.3); q.x-=k0*y*y*.55; q.z-=k2*y*y*.3; if(length(q-vec3(0,1.1,0))<2.6){ float e=9.; float r=1.42-.22*q.y; float c=(cil(q-vec3(0,1.05,0),r,1.05,.28)-.05*cos(atan(q.x,q.z)*14.)*smoothstep(2.3,1.2,q.y))*.7; u(e,c,30,q); float go=.28+.22*sin(atan(q.x,q.z)*5.+1.); u(e,smax(c-.05,-(q.y-1.95+go*smoothstep(.6,1.1,length(q.xz))),.05),9,q);
  float s=sign(q.x); vec3 f=vec3(abs(q.x)-.42,q.y-1.18,q.z-1.10); u(e,eli(f,vec3(.27,.31,.18)),4,q); vec3 pu=vec3(k3*.10*s,.02,.14); u(e,eli(f-pu,vec3(.11,.13,.05)),5,q); u(e,esf(f-pu-vec3(-.035*s,.045,.04),.032),4,q); vec3 ce=f-vec3(0,.40,.0); ce.xy=R(.25)*ce.xy; u(e,cap(ce,vec3(-.18,0,0),vec3(.18,0,0),.055),5,q); vec3 b=q-vec3(0,.62,1.35); if(k1>.3){ b.y+=.045*sin(b.x*22.+t*30.); u(e,cap(b,vec3(-.26,0,0),vec3(.26,0,0),.045)*.7,5,q); } else u(e,cap(b,vec3(-.16,0,0),vec3(.16,0,0),.045),5,q); J(e*.8) } else d=min(d,length(q-vec3(0,1.1,0))-2.2);
 FINI }"""
PIBE = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.4))) J((M=56,L=p,p.y+.03*vn(p*2.))) J(persona(p,vec3(b2,2.75+b1,0),1.12,.04*sin(t*3.),0,a0,1.))
 if(k0>.5) for(int i=0;i<8;i++){ float f=float(i); float s=mod(f,2.)<.5?-1.:1.; float x=fract(D*.8+f*.29)*7.-3.5; float z=f<4.?1.75:-1.7; vec3 c=vec3(x*s,(f<4.?-.55:.3+.9*step(5.5,f))+.35*abs(sin(t*11.+f*2.)),z); J(gente(p,c,f<4.?.95:1.0,mod(f,6.),1.,vec4(1.,-1.,0.,0.),.7+.3*sin(t*17.+f*2.),-s*.9)) }
 FINI }"""
BONDI = SALTO + """
float escena(vec3 p){ INI J((M=55,L=p,p.z+17.)) J((M=57,L=p,p.y+.02*vn(p*3.))) float bo=.10*abs(sin(t*7.)); vec3 q=p-vec3(b0,.75+bo,0); q.xy=R(.05*sin(t*5.))*q.xy; q/=k0;
 if(length(q-vec3(0,1.4,0))<4.2){ float e=9e3; float hin=1.+.06*sin(t*11.); float cu=caja(q-vec3(0,1.35,0),vec3(2.12,1.15,.78)*vec3(hin,1,hin),.32); vec3 w=q-vec3(-.28,1.80,.8); float cel=clamp(floor(w.x/.78+.5),-1.,2.); w.x-=cel*.78; float hu=caja(w,vec3(.32,.36,.5),.10); vec3 pu=q-vec3(-1.62,1.42,.8); hu=min(hu,caja(pu,vec3(.26,.72,.5),.1)); u(e,smax(cu,-hu,.05),35,q); u(e,caja(q-vec3(0,1.35,0),vec3(1.95,1.0,.30),.1),57,q); u(e,caja(q-vec3(.27,1.08,.80*hin),vec3(1.80,.10,.06),.04),4,q); u(e,caja(q-vec3(0,2.52,0),vec3(1.9,.10,.62),.08),4,q); u(e,esf(q-vec3(2.10,.72,.55),.17),62,q);
 J(e*k0)
 for(int i=0;i<5;i++){ float f=float(i); vec3 c=i<4?vec3(-1.06+.78*f,.78+.10*abs(sin(t*9.+f*2.)),.42):vec3(-1.62,.16+.06*sin(t*13.),.42); J(gente(q,c,.62,mod(f*2.+1.,6.),1.,vec4(.9*abs(sin(t*7.+f)),-1.,.9*sin(t*5.+f*2.),.2),.9,0.)*k0) }
 for(int i=0;i<9;i++){ float f=float(i); float r=f<5.?0.:f<8.?1.:2.; float n=f<5.?f-2.:f<8.?(f-6.):0.; J(gente(q,vec3(n*.82,2.58+1.0*r+.12*abs(sin(t*8.+f*1.7)),-.05),.60,mod(f*5.+2.,6.),1.,vec4(1.,-.8,.6*sin(t*4.+f),0.),.6+.4*sin(t*12.+f*2.),0.)*k0) }
 } else d=min(d,max(.05,(length(q-vec3(0,1.4,0))-3.95)*k0));
 { vec3 z=p; float s=mod(floor(p.z+.5),2.)<.5?1.:-1.; z.x-=D*1.8*s; if(p.z>.95||p.z<-1.6) J(masa(z,1.,1.,1.)) else d=min(d,max(.06,min(abs(p.z-.95),abs(p.z+1.6))+.06)); }
 FINI }"""
SENAL = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.2))) J((M=56,L=p,p.y+.03*vn(p*2.)))
 for(int i=0;i<5;i++){ float f=float(i); vec3 c=i<3?vec3((f-1.)*1.52,.0,.9):vec3((f-3.5)*1.7,.95,-1.); float h=.38*abs(sin(t*(k0>.5?5.:8.)+f*1.3)); c.y+=h; float e=i<3?1.0:1.0; J(gente(p,c,e,f<1.?1.:f<2.?4.:f<3.?5.:f<4.?0.:3.,1.,vec4(k0>.5?.7*abs(sin(t*12.+f)):-1.,k0>.5?-.6:.8,.6,.9),1.,0.))
  vec3 q=p-c-vec3(.78,1.86,.22)*e; q.xy=R(-.15+.2*sin(t*9.+f))*q.xy; float g=9.; u(g,caja(q,vec3(.20,.34,.05),.05),5,q); u(g,caja(q-vec3(0,0,.045),vec3(.16,.28,.03),.02),k0>.5?33:3,q); J(g)
  if(k0>.5) J(globito(p,c+vec3(-.40,2.62,.35),.62*pop(D-k1-.07*f),-1.)) }
 FINI }"""
BANO = SALTO + """
float escena(vec3 p){ INI J((M=55,L=p,p.z+30.)) J((M=56,L=p,p.y+.03*vn(p*2.)))
 { vec3 q=p-vec3(-1.02,1.72,-.2); q.xy=R(.03*sin(t*22.)*k0)*q.xy; float e=9.; u(e,caja(q,vec3(.98,1.72,.85),.10),35,q); u(e,caja(q-vec3(0,1.80,0),vec3(1.08,.14,.95),.10),4,q); u(e,caja(q-vec3(.0,-.22,.86),vec3(.74,1.34,.05),.05),2,q); vec3 z=q-vec3(0,.45,.93); float co=smin(eli(vec3(abs(z.x)-.10,z.y-.05,z.z),vec3(.15,.15,.05)),cap2(vec3(abs(z.x),z.yz),vec3(.08,0,0),vec3(0,-.22,0),.12,.02),.05); u(e,co,3,q); u(e,esf(q-vec3(.55,-.3,.95),.09),3,q); J(e*.95) }
 { float f0=t*13.; vec3 c=vec3(1.05,.05+.14*abs(sin(f0)),1.35); vec3 q=p-c; q.xy=R(.10*sin(f0*.5))*q.xy; J(gente(q,vec3(0),1.22,2.,1.,vec4(-1.2,-1.,-.9,.3),.10,.25)) }
 { vec3 q=p; float z=max(0.,-(q.z-.1)); q.x-=1.25+(.9+.16*z)*sin(z*.40)*smoothstep(0.,2.,z); float s=.86; float i=floor(q.z/s+.5); i=min(i,-0.); float h=h1(vec3(i,1.,4.)); vec3 c=vec3(0,.10*abs(sin(t*9.+h*6.3)),i*s); q-=c; q.xz=R(.3*(h-.5))*q.xz; float b=length(q.xy-vec2(0,.7))-1.05; if(b>.3) d=min(d,b); else J(mini(q/1.35,h*17.+i,1.)*1.35*.48) }
 FINI }"""
AVION = SALTO + """
float nube(vec3 q){ float d=smin(eli(q,vec3(.75,.34,.4)),min(eli(q-vec3(.35,.25,0),vec3(.42,.36,.35)),eli(q-vec3(-.3,.18,0),vec3(.4,.3,.35))),.15); M=4; L=q; return d; }
float escena(vec3 p){ INI J((M=55,L=p,p.z+9.)) for(int i=0;i<5;i++){ float f=float(i); vec3 q=p-vec3(5.-mod(D*(3.+f)+f*2.3,10.),.2+1.35*f,-2.6-.4*f); float b=length(q)-1.5; if(b>.3) d=min(d,b); else J(nube(q)) }
 vec3 q=p-vec3(0,2.35+.14*sin(t*5.),0); q.xy=R(-.14+.07*sin(t*3.))*q.xy; q/=.92; if(length(q)<4.6){ float e=9.; float cu=smin(eli(q,vec3(2.25,.78,.76)),eli(q-vec3(1.2,-.05,0),vec3(1.05,.70,.70)),.2); u(e,cu*.85,4,q); vec3 v=q; v.x-=clamp(floor(v.x/.52+.5),-2.,1.)*.52; u(e,eli(v-vec3(0,.16,.72),vec3(.17,.19,.12)),5,q); u(e,cap2(q,vec3(-1.75,.2,0),vec3(-2.35,1.35,0),.30,.16)*.8,3,q); u(e,eli(q-vec3(-2.0,.25,0),vec3(.35,.09,1.0)),3,q); u(e,eli(q-vec3(-.15,-.28,1.05),vec3(.55,.10,1.35)),35,q); vec3 mo=q-vec3(.10,-.55,1.55); u(e,eli(mo,vec3(.42,.22,.22)),3,q); vec3 h=mo-vec3(.46,0,0); h.yz=R(t*31.)*h.yz; u(e,eli(h,vec3(.04,.42,.07)),10,q);
  float s=sign(q.z); vec3 f=q-vec3(1.45,.22,.60); for(int i=0;i<2;i++){ vec3 g=f-vec3(i==0?-.05:.48,0,i==0?.04:-.14); u(e,eli(g,vec3(.23,.27,.14)),4,q); u(e,eli(g-vec3(.04,-.05,.12),vec3(.10,.12,.05)),5,q); } vec3 b=q-vec3(1.62,-.25,.55); b.y+=.045*sin(b.x*22.+t*20.); u(e,cap(b,vec3(-.25,0,.03),vec3(.25,0,-.06),.045)*.7,5,q); J(e*.85)
  for(int i=0;i<5;i++){ float g=float(i); J(gente(q,vec3(-1.30+.62*g,.72-.05*abs(g-2.)*abs(g-2.)*.6+.12*abs(sin(t*9.+g*2.)),0.),.58,mod(g*5.+1.,6.),1.,vec4(1.,-1.,0.,0.),.6+.4*sin(t*13.+g*2.),0.)*.92) }
  for(int i=0;i<2;i++){ float g=float(i); vec3 z=q-vec3(-.55+.95*g,-.45,1.75); z.xy=R(.5*sin(t*7.+g*2.)+.35)*z.xy; J(gente(z,vec3(0,-1.05,0),.60,g<.5?3.:0.,1.,vec4(1.,-1.,0.,.6),1.,0.)*.92) } } else d=min(d,(length(q)-4.3)*.92);
 FINI }"""
ESPERA = SALTO + """
float valija(vec3 q,int m0){ float d=9.; u(d,caja(q,vec3(.42,.34,.18),.10),m0,q); u(d,caja(vec3(abs(q.x)-.20,q.yz),vec3(.05,.36,.20),.03),9,q); u(d,torz(q-vec3(0,.36,0),.14,.035),10,q); return d; }
float escena(vec3 p){ INI { float e=9e3; u(e,p.y+.02*vn(p*2.),56,p); u(e,p.z+3.2-.05*vn(p*.8),16,p); vec3 v=p-vec3(0,4.15,-3.1); u(e,caja(v,vec3(1.35,.78,.16),.10),5,p); J(e) }
 for(int i=0;i<3;i++){ float f=float(i); float s=f-1.; vec3 c=vec3(s*1.45,.05+(1.-k0)*.08*abs(sin(t*7.+f)),f==1.?.75:-.35); vec3 q=p-c; q.xy=R(k0*.05*sin(t*3.+f)*1.)*q.xy; float e=f==1.?1.22:1.08; J(gente(q,vec3(0,-.10*k0,0),e,f<.5?1.:f<1.5?0.:4.,1.,vec4(mix(.6,-1.3,k0),mix(-.4,.35,k0),mix(.6*sin(t*2.+f),0.,k0),mix(.3,-.5,k0)),mix(.25+.2*sin(t*8.+f),.0,k0),0.))
  q/=e; q.y+=.10*k0/e; if(k0>.03&&length(q-vec3(0,1.2,0))<1.9){ float g=9.; float lar=k0*.95; float ba=smin(eli(vec3(abs(q.x)-.12,q.y-1.33,q.z-.50),vec3(.22,.09,.10)),cap2(q,vec3(0,1.12,.40),vec3(.04*sin(t*3.+f),1.10-lar,.56),.30*min(1.,k0*2.),.07),.08); ba=smax(ba,-eli(q-vec3(0,1.215,.60),vec3(.15,.045,.14)),.03); u(g,ba*.85,4,q); vec3 h=q-vec3(0,1.52,-.03); u(g,smax(eli(h,vec3(.64,.70,.62)),-(q.y-1.74-.35*max(q.z,0.)),.05)*.9+(1.-smoothstep(.35,.5,k0))*.3,4,q); vec3 ce=vec3(abs(q.x)-.20,q.y-1.86,q.z-.50); u(g,eli(ce,vec3(.17,.075,.08)),4,q); J(g*e*.9) }
  J(valija(p-c-vec3(f==1.?-1.02:s*.35,.40,.55),f<.5?30:f<1.5?33:3)) }
 FINI }"""
COMIDA = SALTO + """
float empanada(vec3 q,float ca){ float d=9.; if(length(q)>1.3) return length(q)-1.; float r=length(q.xy); float a=atan(q.x,q.y); float cu=smax(eli(q,vec3(.72,.72,.30)),-(q.y+.02),.10); float bo=smax(length(vec2(r-.70,q.z))-.09-.035*sin(a*26.),-(q.y+.02),.05); u(d,smin(cu,bo,.05)*.85,21,q); if(ca>.5){ vec3 f=vec3(abs(q.x)-.19,q.y-.32,q.z-.25); u(d,eli(f,vec3(.15,.17,.09)),4,q); u(d,eli(f-vec3(0,.02,.075),vec3(.065,.08,.03)),5,q); u(d,eli(q-vec3(0,.10,.30),vec3(.07,.055+.03*sin(t*20.),.05)),5,q); } return d; }
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.4))) { float e=9e3; u(e,p.y+.03*vn(p*2.),56,p); u(e,caja(p-vec3(0,.42,.7),vec3(2.35,.42,.85),.12),17,p); u(e,cil(p-vec3(0,.92,.75),1.45,.06,.05),2,p); J(e) }
 for(int i=0;i<4;i++){ float f=float(i); float s=f-1.5; float co=k0>.5?1.:0.; vec3 c=vec3(s*1.12,.62+.12*abs(sin(t*(8.+4.*co)+f*1.4)),-.75-.25*mod(f,2.)); J(gente(p,c,1.18,f<1.?1.:f<2.?2.:f<3.?0.:5.,1.,k1>.5?vec4(-1.2,-1.,-s*.4,-.9):vec4(.4+.6*abs(sin(t*14.+f*2.)),-.7,-s*.5,-1.),k1>.5?.0:1.,0.)) }
 for(int i=0;i<6;i++){ float f=float(i); float r=f<3.?0.:f<5.?1.:2.; float n=f<3.?f-1.:f<5.?f-3.5:0.; float x=clamp((D-b0-.13*(5.-f))/.22,0.,1.); if(x>=1.) continue; vec3 c=vec3(n*.92,1.02+.62*r,.85-.12*r); float s=mod(f,4.)-1.5; c=mix(c,vec3(s*1.12,2.2,-.1),x)+vec3(0,.7*sin(x*3.14),0); vec3 q=p-c; q.xy=R(.06*sin(t*9.+f)+x*4.)*q.xy; J(empanada(q/(1.-.5*x),1.)*(1.-.5*x)) }
 if(k1>.5) for(int i=0;i<9;i++){ float f=float(i); vec3 q=p-vec3(cos(f*2.4)*.13*f,1.02,.75+sin(f*2.4)*.09*f); J((M=21,L=q,esf(q,.05+.03*fract(f*.37)))) }
 FINI }"""
ROTOS = SALTO + """
float escena(vec3 p){ INI J((M=50,L=p,rayos(p,-3.))) J((M=56,L=p,p.y+.03*vn(p*2.)))
 for(int i=0;i<5;i++){ float f=float(i); vec3 c=i<3?vec3((f-1.)*1.42,.0,.75):vec3((f-3.5)*1.55,.75,-.9); float g=i==0?-.20:i==2?.22:i==3?.16:i==4?-.18:.05; g+=.05*sin(t*4.+f*2.); float e=1.12; vec3 q=p-c; q.xy=R(-g)*q.xy; float ca=smoothstep(0.,.35,D-.08*f); q.y+=(1.-ca)*-2.2*0.; J(gente(q,vec3(0,2.4*(1.-ca),0),e,mod(f*5.+1.,6.),1.,vec4(-1.2,-1.,.9*sin(t*5.+f*2.),.9*cos(t*5.+f*2.)),.0,0.)) q.y-=2.4*(1.-ca); q/=e; if(length(q-vec3(0,1.6,0))<1.3){ float h=9.; vec3 v=q-vec3(0,1.95,0); v.xy=R(.25*(mod(f,2.)<.5?1.:-1.))*v.xy; float an=smax(eli(q-vec3(0,1.52,0),vec3(.68,.72,.66)),abs(v.y)-.10,.04); u(h,an*.9,4,q); u(h,eli(v-vec3(.33,0,.52),vec3(.10,.11,.06)),3,q); vec3 z=q-vec3(-.34,1.33,.46); z.xy=R(.7)*z.xy; u(h,caja(z,vec3(.15,.045,.05),.03),4,q); z.xy=R(1.57)*z.xy; u(h,caja(z,vec3(.13,.045,.05),.03),4,q); J(h*e) } }
 for(int i=0;i<9;i++){ float f=float(i); float a=t*4.+f*2.094; float k=floor(f/3.); vec3 c=vec3((k-1.)*1.42+.55*cos(a),2.75+.08*sin(a*2.),.75+.35*sin(a)); J((M=22,L=p-c,esf(p-c,.10))) }
 FINI }"""
UNO = SALTO + """
float escena(vec3 p){ INI J((M=55,L=p,p.z+17.)) J((M=56,L=p,p.y+.02*vn(p*2.))) vec3 g=p-vec3(0,0,-1.6); 
 { float e=9.; vec3 q=g; u(e,caja(q-vec3(0,.42,.0),vec3(.95,.12,.70),.08),3,q); vec3 r=q-vec3(0,1.15,-.62); r.yz=R(.25)*r.yz; u(e,caja(r,vec3(.95,.95,.09),.08),3,q); vec3 z=vec3(abs(q.x)-.98,q.yz); u(e,cap(z,vec3(0,0,.6),vec3(0,.95,-.3),.06),10,q); u(e,cap(z,vec3(0,0,-.5),vec3(0,.95,.5),.06),10,q); u(e,cap(z,vec3(0,.95,-.6),vec3(0,.95,.6),.075),4,q); J(e) }
 J(gente(p,vec3(0,.52+.04*sin(t*5.),-1.55),1.15,1.,1.,vec4(k1,-.7,.5*sin(t*3.),.1),b0,0.)) 
 { vec3 q=p-vec3(-.78,mix(1.15,2.20,b0),-1.05); float e=9.; u(e,smin(eli(q,vec3(.22)),cil(q-vec3(0,.16,0),.15,.08,.03),.1),9,q); u(e,cap(q,vec3(.02,.2,0),vec3(.12,.58,.02),.028),10,q); u(e,tor(q-vec3(0,.24,0),.14,.033),10,q); J(e) }
 if(length(g.xz)>1.55) { vec3 q=p; J(masa(q,1.,0.,k2)) } else d=min(d,max(.05,1.62-length(g.xz)));
 FINI }"""
CIELO = ((1., .60, .25), (.35, .18, .62)); CELES = ((.98, .80, .55), (.16, .55, .85)); GRIS = ((.30, .28, .46), (.40, .38, .58)); FUEGO = ((.95, .30, .12), (.98, .62, .10)); AGUA = ((.03, .42, .55), (.06, .58, .62)); UVA = ((.22, .12, .52), (.42, .16, .62)); FRUTI = ((.80, .12, .36), (.95, .32, .42)); PASTO = ((.06, .44, .30), (.16, .60, .34)); PELIGRO = ((.70, .04, .08), (.95, .22, .10))
TUC = (-.0318 * 4.4, .3164 * 4.4, 0, 0); C0 = dict(a0=(0, 0, 0, 0), a1=(0, 0, 0, 1), a2=(0, 1, 0, -2), a3=(0, 2.3, 0, 0), D=0., k0=0., k1=0., k2=0., k3=0., al=0., ag=0., zl=50., b0=0., b1=0., b2=0., b3=0.)
def di(gl, t, cam, mir, foc=2.45, **k): return dibuja(gl, t, cam, mir, foc, **{**C0, **k})
def salto(d, dur=.72, alto=.8): x = d / dur; return 4 * alto * x * (1 - x) if 0 < x < 1 else 0.
def agacha(d, a=.22): return sin(pi * d / a) if 0 < d < a else 0.
def caida(d): return exp(d, 9) * cos(d * 26) if d >= 0 else 0.       # rebote al caer
def anillo(t, d, h, ag, tex, sh=0., boca=.6, ceja=-.7, mx=0., my=0., pared=AZUL, r=1.18, z=11.3, n=10., cara=(1., -.8), br=1., tumba=0., lentes=False, cx=0., gira=0., rayo=.15):
    sx, sy = sac(t, sh, 6, .11) if sh >= 0 else (0, 0)
    return di(RING, t, (.3 * sin(t * .8) + sx, 2.3 + sy, z), (0, 2.25, 0), foco=z - 1.2, ab=.45, pared=pared, piz=MUNDO, a0=(.95 + gira, boca, ceja, my), a1=(cx, 2.0, 0, r), a2=(0, 1, 0, -4 if lentes else -2), a3=(0, 2., t * rayo, 0), D=d, k0=br, k1=n, k2=.50, k3=mx, al=h, ag=ag, b0=tumba, b1=cara[0], b2=cara[1], b3=t * .12, tex=tex)
def cuadro(t):
    E = lambda i: T[i] - .06
    if t < E(1):                                                        # saltan alrededor del planeta
        d = t + .02; P1, P2_ = .80, 1.90; h = salto(d, .78, 1.0) + salto(d - 1.05, .78, 1.0) + salto(d - 2.1, .78, 1.0); ca = min([d - q for q in (.78, 1.83, 2.88) if d >= q] or [-1]); ag = max(agacha(d - .80, .25), agacha(d - 1.85, .25)); v = d - (Q[0][2])
        ap = 1 - .10 * caida(ca) if ca >= 0 else 1 + .03 * sin(d * 9)
        return anillo(t, d, h, ag, [("8.000", 0, 5.45, .5, .84 * pop(d + .12) * (d < .98)), ("MILLONES", 0, 5.45, .5, .74 * pop(d - .98) * (d < Q[0][1] - .05)), ("¡JUNTOS!", 0, 5.45, .5, .76 * pop(d - Q[0][1] + .05))] if v < 0 else [("¿SE MUEVE?", 0, 5.45, .5, .62 * pop(v + .04), 4)], sh=ca if v < 0 else -1, boca=.9 if h > .1 else .35, ceja=-1., mx=.8 * sin(t * 6) * (v < 0), my=.7 if h > .2 else 0, r=1.18 * ap, cx=0 if v < 0 else .10 * sin(t * 24), z=11.2 - .15 * d, pared=UVA)
    if t < E(2):                                                        # elegí
        d = t - T[1]; tot = E(2) - T[1]; i = min(2, int(max(0, d) / tot * 3)); e = d - i * tot / 3
        return di(ELEGI, t, (.3 * sin(d * 2), 2.4, 10.4 - .3 * d), (0, 2.4, 0), foco=10., ab=.4, pared=[AGUA, UVA, PELIGRO][i], a3=(0, 3., t * .3, 0), D=d, tex=[(str(3 - i), 0, 5.28, .4, 1.25 * pop(e + .06), 4), ("SÍ", -1.12, 3.64 + .16 * abs(sin(t * 8 - 1)), .50, .42, 4), ("NO", 1.12, 3.64 + .16 * abs(sin(t * 8 + 1)), .50, .42, 4)])
    if t < E(3):
        d = t - T[2]; b, c = Q[2][2] - T[2] - .04, Q[2][3] - T[2] - .04
        if d < b: return di(MAPA2, t, (.5 * sin(d), 2.35, 10.4 - .3 * d), (0, 2.35, 0), foco=9.8, ab=.45, pared=FUEGO, piz=AR, a0=TUC, a3=(0, 2.4, d * .2, 0), D=d + 2, k0=9., b0=.35 + .25 * ss(0, b, d), k1=1., k2=.15 * sin(d * 2), k3=.5, tex=[("¡VENGAN!", 0, 5.55, .5, .72 * pop(d))])
        if d < c: e = d - b; return di(APRETADOS, t, (.0, 1.95, 8.6 - .9 * e), (0, 1.95, 0), 2.45, foco=7.4, ab=.6, pared=FRUTI, a3=(0, 2, 0, 0), D=e, tex=[("¡PERMISO!", 0, 4.45, 1., .46 * pop(e))])
        e = d - c; k = ss(0, .5, e); k2 = ss(1.2, 1.9, e); return di(MAPA2, t, (-.14 * (1 - k), mez(3.6, 2.35, k), mez(5.2, 10.4, k)), (-.14 * (1 - k), mez(3.6, 2.35, k), 0), foco=mez(4.9, 9.8, k), ab=.45, pared=AGUA, piz=AR, a0=TUC, a3=(0, 2.4, e * .2, 0), D=e, k0=9., b0=.66 + .06 * sin(t * 9), k1=0., k2=.14 * sin(e * 2.5), k3=1., tex=[("TUCUMÁN", 0, 5.55, .5, .76 * pop(e - .45))])
    if t < E(4):                                                        # cuenta y salto
        d = t - T[3]; q = [x - T[3] for x in Q[3]]; g = q[4] - .02
        if d < g:
            i = max(j for j in range(4) if d >= q[j] - .04 or j == 0); e = d - q[i]; return di(PLAZA, t, (.2 * sin(d), 2.7 - .25 * i, 7.6 - .45 * i), (0, 1.55, 0), 2.2, foco=6.6 - .4 * i, ab=.7, pared=CIELO, luz=TARDE, D=d, k0=1., k1=.7 if i == 0 else 0., ag=min(1., [0, .35, .7, 1.][i] * pop(e + .1)), tex=[(["¿LISTOS?", "3", "2", "1"][i], 0, 3.65, .4, [.52, .95, .95, .95][i] * pop(e + .06))])
        e = d - g; return di(PLAZA, t, (.0, 1.0, 7.6), (0, 2.1 + .3 * ss(0, .3, e), 0), 2.0, foco=6.6, ab=.6, pared=CIELO, luz=TARDE, D=e, k0=1., zl=1., al=2.6 * sin(min(1.45, e / .55 * 1.45)), tex=[("¡SALTEN!", 0, 3.55, 3., .38 * pop(e + .06))])
    if t < E(5):
        d = t - T[4]; b = Q[4][1] - T[4] - .03
        if d < b: return anillo(t, d, 1.05 + .06 * sin(d * 5), 0., [("¿Y?", 0, 5.65, .5, .78 * pop(d - .08), 4)], sh=-1, boca=-.2, ceja=.2, mx=.8 * sin(d * 7), my=.6, pared=PASTO)
        e = d - b; g = .62; f = max(0., e - g); y = 8. - 24. * max(0., e - .28) ** 2 if e < g else 0; ap = e >= g; y = max(y, 1.42) if not ap else 1.42 + .10 * abs(caida(f)); sx, sy = sac(t, f, 6, .14) if ap else (0, 0)
        ca = (1.05 + 1.0 * f, max(.6, 2.6 + 3.2 * f - 7 * f * f), .9, -4. * f if 2.6 + 3.2 * f - 7 * f * f > .6 else 1.2) if ap else (0, 3.72, .4, 0.)
        return di(ATOMO, t, (sx, 2.0 + sy, 10.4 - .3 * e), (0, 1.95, 0), foco=9.6, ab=.5, pared=AGUA if not ap else PELIGRO, a3=(0, 2.4, t * .2, 0), D=e, a0=ca, a1=(0, y, .1, 1 - .16 * caida(f) if ap else 1.08), k0=1. if not ap else .27, b1=1., tex=[("SÍ", 0, 3.72, .56, .42 * (not ap), 4), ("1 ÁTOMO", 0, 5.0, .5, .66 * pop(f - .08) * ap)])
    if t < E(6):
        d = t - T[5]; b = Q[5][1] - T[5] - .03; g = .42
        an = -.16 * ss(0, .1, d) if d < g else mez(-.16, .40, min(1, (d - g) / .09)) + .06 * caida(d - g - .09)
        if d < b: sx, sy = sac(t, d - g - .06, 5, .13); x, y = -1.30, 1.25 + 1.30 * sin(an) * -1 + 1.02; return di(BALANZA, t, (sx, 2.5 + sy, 10.6 - .2 * d), (0, 2.45, 0), foco=9.8, ab=.45, pared=FUEGO, piz=MUNDO, a0=(.95, -.2, .1, 0), a1=(x, y, .1, .93), a3=(0, 1.6, t * .2, 0), D=d, k0=an, b0=max(0., d - g), k3=.8 * sin(d * 5), tex=[("DIEZ", 0, 5.55, .5, .74 * pop(d - .55), 4), ("BILLONES", 0, 4.6, .5, .74 * pop(d - .72)), ("DE VECES", 0, 3.72, .5, .56 * pop(d - 1.35), 4)])
        e = d - b; an = .40; return di(BALANZA, t, (-1.30, 1.95, 6.6 - .4 * e), (-1.30, 1.95, 0), foco=5.6, ab=.6, pared=UVA, piz=MUNDO, a0=(.95, .12 + .10 * sin(e * 5), -.2, 0), a1=(-1.30, 1.25 - 1.3 * sin(an) + 1.02 + .03 * sin(e * 5), .1, .93), a3=(0, 1.6, t * .1, 0), D=e, k0=an, k1=1., b0=9., tex=[("ZZZ...", -1.30, 3.62, .5, .42 * pop(e))])
    if t < E(7):
        d = t - T[6]; q = [x - T[6] for x in Q[6]]; sx, sy = sac(t, d - .34, 5, .16)
        if d < q[2] - .04:
            r = d - q[1]; tr = .05 * max(0, 1 - max(0, r) / 1.5) if r > 0 else 0; return di(PLAZA, t, (sx + tr * sin(t * 60), 2.3 + .5 * ss(.4, 1.6, d) + sy + tr * cos(t * 53), 7.4 + 1.2 * ss(.4, 1.6, d)), (0, 1.6, 0), 2.1, foco=6.8, ab=.7, pared=CIELO, luz=TARDE, D=d, k0=1., k1=.0, zl=1. if d < .34 else 50., al=max(0., 2.6 - 24 * d * d), ag=max(0., caida(d - .34)) if d > .34 else 0., b0=1.2 * ss(.3, .4, d) * exp(max(0, d - .5), 1.1), tex=[("¡PUM!", 0, 4.25, .4, .95 * pop(d - .33) * (r < -.03)), ("BRRRUUUM", 0, 4.25, .4, .60 * pop(r) * (1 + .06 * sin(t * 40)), 19)])
        e = d - q[2]; am = .9 * max(0., 1 - ss(.55, 1.15, e)); return di(FLAN, t, (.2 * sin(e * 2), 2.4, 9.2 - .3 * e), (0, 1.95, 0), foco=8., ab=.6, pared=ROSA, a3=(0, 2, t * .1, 0), D=e, k0=am * sin(e * 25), k2=am * cos(e * 21), k1=am, k3=.8 * sin(e * 14) * am, tex=[("TEMBLORCITO", 0, 4.75, .3, .51 * pop(e) * (e < 1.0)), ("LISTO", 0, 4.75, .3, .62 * pop(e - 1.0), 4)])
    if t < E(8):
        d = t - T[7]; q = [x - T[7] for x in Q[7]]
        if d < q[1] - .02: return di(PIBE, t, (0, 2.35, 10.2 - .5 * d), (0, 2.35, 0), foco=9.4, ab=.5, pared=AGUA, a0=(-.4, .1, .5 * sin(t * 6), .6), a3=(0, 2.6, t * .1, 0), D=d, b1=.05 * sin(t * 8), tex=[("¿Y YA?", 0, 5.62, .3, .66 * pop(d), 4)])
        if d < q[2]: e = d - q[1]; sx, sy = sac(t, e, 6, .15); return di(PIBE, t, (sx, 2.6 + sy, 7.6), (0, 2.6, 0), foco=6.6, ab=.6, pared=PELIGRO, a0=(-.9, -1., 0, .2), a3=(0, 2.6, t * .2, 0), D=e, tex=[("NO", 0, 4.45, 1., .85 * pop(e + .07), 4)])
        e = d - q[2]; sx, sy = sac(t, e - .1, 1.2, .05); return di(PIBE, t, (sx, 2.35 + sy, 10.6 - .25 * e), (0, 2.35, 0), foco=9.8, ab=.45, pared=PELIGRO, a0=(1., -1., .9 * sin(t * 9), .3), a3=(0, 2.6, t * .5, 0), D=e, k0=1., b1=.12 * abs(sin(t * 12)), tex=[("¡DESASTRE!", 0, 5.62, .4, .63 * pop(e - .1) * (1 + .04 * sin(t * 30)))])
    if t < E(9):
        d = t - T[8]; b = Q[8][1] - T[8]; k = ss(0, 1.6, d); return di(BONDI, t, (.7 - .5 * k, 3.1 + .3 * k, 10.2 + .6 * k), (0, 2.35, 0), 2.35, foco=9.7, ab=.6, pared=CIELO, luz=TARDE, D=d, k0=.92, b0=.25 * sin(d * 1.5) + 2.5 * exp(d + .15, 5), tex=[("8.000 MILLONES", 0, 5.95, .2, .46 * pop(d - .2) * (d < b - .04), 4), ("¡A CASA!", 0, 5.95, .2, .74 * pop(d - b))])
    if t < E(10):
        d = t - T[9]; b = Q[9][1] - T[9]; v = d >= b; return di(SENAL, t, (.4 * sin(d * 1.4), 2.5, 10.6 - .2 * d), (0, 2.45, 0), foco=9.6, ab=.45, pared=GRIS if not v else PASTO, a3=(0, 2.4, t * .15, 0), D=d, k0=float(v), k1=b + .1, tex=[("SIN SEÑAL", 0, 5.55, .3, .66 * pop(d) * (not v), 19), ("¿DÓNDE ESTÁS?", 0, 5.55, .3, .50 * pop(d - b) * v)])
    if t < E(11):
        d = t - T[10]; b = Q[10][1] - T[10]; k = ss(b - .08, b + .3, d); return di(BANO, t, (mez(-.2, .9, k), mez(2.2, 7.0, k), mez(8.6, 10.4, k)), (mez(0, .2, k), mez(2.1, 1.75, k), mez(0, -2.4, k)), mez(2.45, 2.3, k), foco=mez(7.6, 9.8, k), ab=.5, pared=CELES, D=d, k0=1., tex=[("BAÑO", -1.02, 3.08, .74, .26, 4), ("¡COLA!", .2, mez(5.6, 5.15, k), mez(.3, -2.4, k), .86 * pop(d - b))])
    if t < E(12):
        d = t - T[11]; q = [x - T[11] for x in Q[11]]; b = q[1] + .55
        if d < b: return di(AVION, t, (.4 * sin(d * 2), 2.4, 10.6 - .2 * d), (0, 2.45, 0), foco=9.8, ab=.45, pared=CELES, D=d, tex=[("¿AVIÓN?", 0, 5.65, .3, .76 * pop(d))])
        e = d - b; k = ss(.55, q[2] + .75 - b, e); a = int(1 + 74 * k); return di(ESPERA, t, (.3 - .15 * e, 2.55, 10.6 - .3 * e), (0, 2.4, 0), foco=9.7, ab=.5, pared=AMAR if k < .5 else VIOL, D=e, k0=k, a3=(0, 2, 0, 0), tex=[(f"AÑO {a}", 0, 4.15, -2.75, .43, 22), ("75 AÑOS", 0, 5.62, .3, .76 * pop(d - q[2] - .75))])
    if t < E(13):
        d = t - T[12]; b = Q[12][1] - T[12]; fi = b + .05 + .13 * 6 + .2; v = d > fi - .15; return di(COMIDA, t, (.3 * sin(d * 1.5), 2.7, 10. - .25 * d), (0, 2.2, 0), foco=9.0, ab=.5, pared=FRUTI if not v else GRIS, a3=(0, 2.4, t * .15, 0), D=d, b0=b + .05, k0=float(d > b), k1=float(v), tex=[("¿COMIDA?", 0, 5.2, .3, .70 * pop(d) * (d < fi - .15), 4), ("SE ACABÓ", 0, 5.2, .3, .70 * pop(d - fi + .15))])
    if t < E(14):
        d = t - T[13]; b = Q[13][1] - T[13] - .03
        if d < b: return anillo(t, d, .12 * abs(sin(t * 7)), 0., [("INTACTA", 0, 5.5, .5, .78 * pop(d - .75))], sh=-1, boca=.55, ceja=-.6, pared=PASTO, lentes=True, cara=(.6, -.5), br=.5 + .5 * sin(t * 7), cx=.08 * sin(t * 7), rayo=.4)
        e = d - b; sx, sy = sac(t, e - .25, 6, .10); return di(ROTOS, t, (sx, 2.3 + sy, 10.4 - .5 * e), (0, 2.25, 0), foco=9.4, ab=.45, pared=GRIS, a3=(0, 2.4, t * .1, 0), D=e, tex=[("¿NOSOTROS?", 0, 5.3, .4, .60 * pop(e - .1), 19)])
    if t < Q[15][2] - .05:
        d = t - T[14]; e = t - T[15]; k = ss(.1, 1.45, d); v = pop(e + .1); return di(UNO, t, (.6 * (1 - k), mez(4.6, 2.35, k) - .15 * ss(0, .3, e), mez(9.6, 4.9, k) - .7 * ss(0, .3, e)), (0, mez(1.2, 1.55, k) + .25 * ss(0, .3, e), -1.6 * k), 2.25, foco=mez(9.5, 6.0, k), ab=.8, pared=CIELO, luz=TARDE, D=d, k1=.8 * abs(sin(t * 12)) if e > 0 else -.6, k2=0., ag=.55 + .10 * sin(t * 3), b0=max(0., min(1., v)) if e > -.1 else 0., tex=[("CHE...", 0, 3.45, -1.2, .50 * pop(e + .05) * (t < Q[15][1]), 4), ("¡YO NO SALTÉ!", 0, 3.45, -1.2, .36 * pop(t - Q[15][1]))])
    d = t - Q[15][2]; r = FIN - t                                        # todos se agachan: engancha con el primer cuadro
    return anillo(t, d, 0., ss(.5, 1.0, d), [("¿DE NUEVO?", 0, 5.45, .5, .62 * pop(d), 4)], sh=-1, boca=.2 + .1 * sin(t * 20), ceja=-1., mx=.9 * sin(d * 11), pared=UVA, z=11.4 - .2 * d, cara=(.7, -.5), br=ss(.0, .3, d) * .9)
def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt; n = R.nota; S = R.S
    def murmullo(a, b, m, g=.12): [pon(p, vocecita(r.uniform(240, 620), r.uniform(.10, .22), r, r.uniform(.8, 1.4)), r.uniform(a, max(a + .01, b - .2)), g, r.uniform(-.8, .8)) for _ in range(m)]
    def cartel(t, g=.4): pon(p, plop(360, .16), t, g)
    def retumba(t, d, g): x = tt(d); pon(p, S.fil(S.ruido(d), [28, 170], "band") * np.minimum(1, x / .15) * np.exp(-x * 1.6 / d) * 3, t, g)
    def aterriza(t, g=.8): pon(p, bum(.5, 110, 38), t, g); [pon(p, bum(.18, r.uniform(120, 190), 60), t + r.uniform(0, .10), g * .3, r.uniform(-.8, .8)) for _ in range(6)]
    for q in (0., 1.03, 2.08): pon(p, desliza(260, 720, .35), q + .02, .22); aterriza(q + .76, .7)
    murmullo(0, 2.6, 8, .10); pon(p, boing(150, .7), Q[0][2], .35); cartel(Q[0][1])
    a = T[1]; tot = T[2] - .06 - a; [(pon(p, campana(n(76), .5), a + i * tot / 3, .30), pon(p, tic(True), a + i * tot / 3, .5), pon(p, tic(), a + (i + .5) * tot / 3, .35)) for i in range(3)]
    a = T[2]; pon(p, soplo(.7, 300, 1800, .5), a, .4); [pon(p, plop(400 + 45 * i, .1), a + .12 * i, .22, (-1) ** i * .6) for i in range(12)]; [pon(p, boing(210 + 60 * i, .3), Q[2][2] + .22 * i, .28) for i in range(3)]; murmullo(Q[2][2], Q[2][3], 7, .14); pon(p, desliza(900, 200, .45), Q[2][3], .18); R.tada(p, Q[2][3] + .45, (72, 76, 79), .16)
    [(pon(p, campana(n(67 + 3 * i), .5), Q[3][1 + i], .32), pon(p, bum(.35, 120, 45), Q[3][1 + i], .7)) for i in range(3)]; g = Q[3][4]; pon(p, desliza(180, 1100, .6), g, .32); pon(p, soplo(.8, 300, 4500, .6), g, .7); murmullo(g, T[4], 9, .14)
    [pon(p, tic(i % 2), T[4] + .16 * i, .22) for i in range(4)]; e = Q[4][1] - .03; pon(p, desliza(1500, 260, .40), e + .24, .25); R.golpe(p, e + .62, 1.); pon(p, R.splat(260), e + .63, .7); pon(p, boing(130, .7), e + .68, .5); [pon(p, campana(1700 + 260 * i, .3), e + .8 + .09 * i, .09) for i in range(5)]
    a = T[5] + .47; R.golpe(p, a, 1.); pon(p, desliza(300, 1700, .6), a, .30); murmullo(a, a + .8, 8, .15); [pon(p, bum(.3, 140, 55), T[5] + z, .5) for z in (.55, .72, 1.35)]; b = Q[5][1]
    x = tt(.55); pon(p, S.fil(2 * ((np.cumsum(70 * (1 + .2 * np.sin(2 * np.pi * 24 * x))) / S.SR) % 1) - 1, [80, 700], "band") * np.sin(np.pi * x / .55), b + .1, .5); pon(p, desliza(1300, 700, .35), b + .72, .10)
    a = T[6]; pon(p, desliza(1200, 180, .33), a - .02, .25); aterriza(a + .33, 1.2); R.golpe(p, a + .33, 1.1); retumba(a + .4, 2.0, 1.0); c = Q[6][2]; x = tt(1.1); pon(p, sum(np.sin(2 * np.pi * f * x) for f in (2350, 3120)) * (np.sin(2 * np.pi * 12 * x) > 0) * np.exp(-x * 3), c, .05); pon(p, boing(190, .9), c, .4); pon(p, campana(n(84), .8), c + 1.0, .3)
    a = T[7]; [pon(p, tic(i % 2), a + .2 * i, .25) for i in range(3)]; R.golpe(p, Q[7][1], 1.); a = Q[7][2]; pon(p, R.sirena(F[7] - a), a, .10); murmullo(a, F[7], 18, .15); R.pasos(p, a, 16, .12, .3)
    a = T[8]; [pon(p, sum(np.sin(2 * np.pi * f * tt(.22)) for f in (392, 494)) * np.minimum(1, (.22 - tt(.22)) / .03), a + z, .13) for z in (.1, .42, 1.9, 2.15)]; murmullo(a, F[8], 24, .12); R.pasos(p, a, 20, .15, .2); cartel(Q[8][1])
    a = T[9]; [pon(p, desliza(f, f, .13), a + .15 * i, .14) for i, f in enumerate((880, 660, 880, 660))]; [(pon(p, campana(n(88), .35), Q[9][1] + .1 + .07 * i, .16, (i - 2) / 3), pon(p, campana(n(93), .35), Q[9][1] + .17 + .07 * i, .12, (i - 2) / 3)) for i in range(5)]
    a = T[10]; [pon(p, bum(.14, 320, 160), a + .12 * i, .5) for i in range(4)]; pon(p, vocecita(520, .4, r, 1.4), a + .3, .25); pon(p, desliza(300, 1000, .45), Q[10][1] - .08, .25); murmullo(Q[10][1], F[10], 9, .12)
    a = T[11]; b = Q[11][1] + .55 - a; x = tt(b); pon(p, S.fil(2 * ((np.cumsum(92 * (1 + .06 * np.sin(2 * np.pi * 5 * x))) / S.SR) % 1) - 1, [70, 800], "band") * np.minimum(1, x / .1) * np.minimum(1, (b - x) / .1), a, .35); murmullo(a, a + b, 7, .13); [pon(p, tic(i % 2), a + b + .10 * i, .28) for i in range(int((Q[11][2] + .75 - a - b) / .10))]; pon(p, campana(n(60), 1.4), Q[11][2] + .75, .45); pon(p, desliza(500, 180, .7), Q[11][2] + .8, .15)
    a = Q[12][1] + .05; cartel(T[12]); [(pon(p, R.crac(), a + .13 * i + .17, .45, (-1) ** i * .5), pon(p, plop(500 - 40 * i, .1), a + .13 * i, .3)) for i in range(6)]; pon(p, desliza(400, 130, .6), a + 1.0, .3)
    a = T[13]; [pon(p, plop(300 + 80 * (i % 3), .1), a + .22 * i, .25) for i in range(8)]; R.tada(p, a + .75, (72, 76, 79, 84), .16); b = Q[13][1]; R.golpe(p, b + .1, .9); pon(p, R.crac(), b + .15, .6); [pon(p, campana(1500 + 300 * (i % 3), .3), b + .3 + .12 * i, .10) for i in range(6)]
    a = T[14]; [pon(p, desliza(4200, 4200, .05), a + z, .05, .4) for z in (.1, .2, .75, .85)]; pon(p, soplo(1.2, 200, 1200, .7), a + .2, .3); x = tt(.45); pon(p, S.fil(S.ruido(.45), [700, 2600], "band") * np.sin(np.pi * x / .45) * (.6 + .4 * np.sin(2 * np.pi * 31 * x)), F[14] - .2, .35)
    pon(p, boing(230, .4), Q[15][1], .35); a = Q[15][2]; murmullo(a, FIN - .1, 10, .15); x = min(.45, FIN - a - .5); pon(p, desliza(420, 170, x), a + .5, .28)

if __name__ == "__main__": correr("salto", cuadro, FIN, VEL, VOZ, efectos, calla=[(Q[3][1] - .05, T[4]), (Q[6][2], F[6]), (Q[7][1] - .05, Q[7][2]), (T[14], Q[15][2])])
