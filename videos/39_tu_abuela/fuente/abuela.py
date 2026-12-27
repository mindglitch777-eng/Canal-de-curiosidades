"""Video 39: vos ya estuviste adentro de tu abuela. Uso y orden de trabajo: LEEME.md."""
from plm import *
VEL = 1.12
CORTES = json.load(open(f"{B}/cortes_abuela.json"))
def cadena(t0=.10, cola=.10):                            # cada frase con la pausa de la grabación, recortada
    V_, T, F, t = [], [], [], t0
    for i, (s, a, b) in enumerate(CORTES):
        if i: g = (a - CORTES[i - 1][2]) / VEL; t += 0 if g <= 0 else min(g, PAUSA.get(i, .13))
        T.append(round(t, 3)); t += (b - a) / VEL; F.append(round(t, 3)); V_.append((s, a, b, T[-1]))
    return V_, T, F, math.ceil((t + cola) * FPS) / FPS
PAUSA = {5: .26, 6: .2, 9: .22, 17: .26, 22: .2, 23: .26, 25: .26, 26: .26, 28: .26, 29: .2, 30: .26}
VOZ, T, F, FIN = cadena()
_med = open(AQ + "/medico.glsl").read()
COLORES = """
 if(m==103){ c=vec3(.93,.42,.36); return true; } if(m==106){ c=vec3(1.,.72,.14); EM=.85; return true; }
 if(m==115){ c=mix(vec3(.62,.88,1.),vec3(.14,.50,.92),smoothstep(0.,7.,l.y)); EM=.4; return true; }
 if(m==116){ c=vec3(.10,.012,.03); return true; } if(m==117){ c=vec3(.40,.78,1.); br=2.2; hu=.2; return true; }
 if(m==120){ c=mix(vec3(.99,.50,.42),vec3(1.,.76,.52),smoothstep(-.8,.7,l.y)); br=.8; return true; }              // óvulo
 if(m==121){ c=mix(vec3(.62,.07,.16),vec3(.90,.24,.28),vn(l*2.2)); EM=.38; br=.9; return true; }                      // por dentro
 if(m==122){ c=vec3(.62,.86,1.); EM=.45; return true; } if(m==123){ c=mix(vec3(.98,.80,.40),vec3(1.,.96,.86),smoothstep(-.3,.4,l.y+.3*vn(l*4.))); return true; }
 if(m==124){ c=mix(vec3(.98,.66,.03),vec3(1.,.82,.10),vn(l*2.)); return true; } if(m==125){ c=vec3(.20,.10,.03); return true; }
 if(m==126){ c=vec3(.05,.06,.20); vec2 k=l.xy*1.6; vec2 w=floor(k); float r=h1(vec3(w,3.)); float s=smoothstep(.13,.09,length(fract(k)-.5+.3*vec2(sin(r*40.),cos(r*70.))))*step(.45,r); c=mix(c,vec3(1.,.95,.7),s); EM=.25+s*.6; return true; }     // cielo de noche
 if(m==127){ c=vec3(.42,.66,.95); br=1.; return true; } if(m==128){ c=vec3(.42,.42,.50); return true; } if(m==129){ c=vec3(.13,.13,.24); return true; }
 if(m==130){ c=fract(l.x*1.3)<.5?vec3(.86,.78,.60):vec3(.95,.90,.78); return true; }
 if(m==131){ c=abs(l.x)<.52&&fract(l.y*3.2)<.28&&l.y>-9.?vec3(.25,.25,.32):vec3(.96,.93,.86); hu=.3; return true; }                    // cuenta
 return false; }"""
def cambia(s, a, b): assert a in s, a; return s.replace(a, b, 1)
_med = cambia(_med, " return false; }", COLORES)
_med = cambia(_med, "(tipo==1||tipo==4)?62:", "(tipo==1||tipo==4||tipo>=8)?62:")
_med = cambia(_med, " else if(tipo==2){ float g=smax", """ else if(tipo>=8){ int ph=tipo==8?62:35; float g=smax(eli(p-vec3(0,.12,-.14),vec3(1.10,1.13,1.0)),-(p.y-.50-fl),.08); if(tipo==8) g=smin(g,eli(p-vec3(0,1.42,-.05),vec3(.56,.46,.52)),.06); else for(int i=0;i<7;i++){ float a=float(i)*.52-1.56; g=smin(g,esf(p-vec3(sin(a)*1.12,cos(a)*1.08+.12,.10),.36),.06);} g=smin(g,cap(q,vec3(1.0,.5,-.05),vec3(1.02,-.05,-.05),.19),.1); u(d,g*.9,ph,l); if(tipo==8) u(d,tor(p-vec3(0,1.08,-.05),.46,.09),3,l); u(d,esf(q-vec3(1.02,-.36,.12),.11),30,l); u(d,cap(q,vec3(.52,-.12,.80),vec3(.70,-.02,.68),.022),13,l); }
 else if(tipo==2){ float g=smax""")
_med = cambia(_med, "if(tipo==1||tipo==4){ u(d,torz", "if(tipo==1||tipo==4||tipo==8){ u(d,torz")
_med = cambia(_med, "int ro=(tipo==0", "int ro=tipo==8?27:tipo==9?2:(tipo==0")
_med = cambia(_med, " if(tipo==2){ float r=mix", " if(tipo==2||tipo>=8){ float r=mix")
_med = cambia(_med, "tipo==2?12:tipo==1?27", "(tipo==2||tipo>=8)?12:tipo==1?27")
_med = cambia(_med, "if(tipo>2&&tipo!=4) u(d,caja", "if(tipo>2&&tipo!=4&&tipo<8) u(d,caja")
_med = cambia(_med, "+.045*sin(b.x*22.)", "+.045*sin(b.x*22.)*clamp(-pa.x*6.,0.,1.)")
LIB = _med + open(AQ + "/abuela.glsl").read()
S = lambda cuerpo: LIB + "float escena(vec3 p){ INI " + cuerpo + " FINN }"
PIBE = " J(gente(p,gp,ge,7,ga,gz,gr)) "
HERO = " J(ovulo(p,kp,ke,kg,ki,kd)) "
FETO = " J(feto(p,fp,fe,fg)) "
ABU = " J(panzona(p,8,27)) "
RAY = lambda piso, z=-3.: f"u(d,rayos(p,{z}),50,p); u(d,p.y+.04*vn(p*2.),{piso},p); YA"
PIEZA = " u(d,p.z+3.4-.05*vn(p*.9),16,p); u(d,p.y+.03*vn(p),15,p); u(d,caja(p-vec3(0,.35,-3.3),vec3(30,.40,.18),.08),17,p); YA "

# ---------------------------------------------------------------- decorados
GANCHO = S(RAY(27, -3.4) + ABU + " DENTRO(gente(p,gp,ge,7,ga,gz,gr)) " + """ if(a0.x>.02){ float x=9.; vec3 a=vec3(-1.40,4.25,1.7),b=vec3(-.80,3.12,2.35); vec3 w=normalize(b-a); b+=w*.14*sin(t*14.); a+=w*.14*sin(t*14.); u(x,cap(p,a,b-w*.3,.10*a0.x),32,p); vec3 q=p-b; float h=dot(q,w); u(x,max(length(q-w*h)+h*.75,-h-.55)*.75,32,p); J(x) } """)
CALLE = S("""u(d,p.z+7.,115,p); u(d,p.y+.04*vn(p*2.),abs(p.z)<2.4?17:14,p); { float s=p.x+a0.x; float i=floor(s/2.6); vec3 q=vec3(s-(i+.5)*2.6,p.y,p.z+4.6); float h=2.2+2.2*h1(vec3(i,2,7)); float x=caja(q-vec3(0,h,0),vec3(1.12,h,.8),.2); int k=int(mod(i,4.)); u(d,x*.8,k==0?19:k==1?22:k==2?35:33,q); if(x<.8){ vec3 w=q; w.y=mod(w.y,1.5)-.75; w.x=abs(w.x)-.5; u(d,max(caja(w-vec3(0,0,.80),vec3(.26,.38,.10),.05),q.y-2.*h+.4)*.8,q.y<1.5?9:4,w);} } YA""" + ABU + " DENTRO(gente(p,gp,ge,7,ga,gz,gr)) " + """ { float x=9.; vec3 q=p-a1.xyz; u(x,caja(q,vec3(.42,.46,.20),.12),33,q); u(x,torz(q-vec3(0,.5,0),.26,.05),9,q); u(x,cap2(q,vec3(.1,.3,0),vec3(.35,1.1,0),.13,.09),21,q); u(x,esf(q-vec3(-.2,.5,.05),.22),32,q); J(x) } """)
OTRA = S(RAY(33) + " J(gente(p,hp,he,9,ha,hl_,hr_)) for(int i=0;i<14;i++){ float f=float(i); float y=mod(7.-t*(2.2+fract(f*.37))+f*1.7,7.); vec3 q=p-vec3(sin(f*2.4)*2.4+.3*sin(t*5.+f),y,.9*cos(f*1.7)+.4); q.xy=R(t*5.+f)*q.xy; float x=9.; u(x,caja(q,vec3(.13,.07,.03),.02),i%3==0?22:i%3==1?32:4,q); J(x*.8) } ")
PARIO = S(PIEZA + " J(gente(p,hp,he,8,ha,hl_,hr_)) " + """ { float y=gente(p,gp,ge,7,ga,gz,gr); int m1=M; vec3 l1=L; y=max(y,gp.y-1.0*ge.x-p.y); M=m1;L=l1; if(y<d){d=y;m=M;l=L;} float x=9.; vec3 q=p-gp; q.xy=R(-ge.y)*q.xy; q/=ge.x; u(x,cap2(q,vec3(0,-1.35,-.05),vec3(0,-2.9,-.05),1.02,.62),35,q); u(x,torz((q-vec3(0,-1.75,.05)).xzy,1.0,.10),4,q); u(x,eli(q-vec3(0,-.62,.95),vec3(.36,.26,.08)),22,q); u(x,torz(q-vec3(0,-.72,1.10),.17,.05),32,q); u(x,smax(eli(q-vec3(0,.16,-.18),vec3(1.22,1.24,1.12)),-(q.y-.30-.45*max(q.z,0.)),.06),4,q); J(x*ge.x*.9) }
 if(a0.x>.02){ float x=9.; vec3 q=(p-vec3(0,2.7,2.2))/a0.x; if(length(q)<3.){ u(x,min(cap(q,vec3(-1.25,-1.35,0),vec3(1.25,1.35,0),.22),cap(q,vec3(-1.25,1.35,0),vec3(1.25,-1.35,0),.22)),32,q);} else x=length(q)-2.4; J(x*a0.x) } """)
TIEMPO = S(RAY(1) + " J(lavarropas(p,a1.xyz,a1.w,0.)) " + """ if(a0.y<.5){ float y=gente(p,gp,ge,7,ga,gz,gr); y=max(y,cilz(p-a1.xyz-vec3(0,-.30,.6),1.06,1.3,.1)); J(y) } else J(gente(p,gp,ge,7,ga,gz,gr)) J(humos(p,a1.xyz+vec3(0,0,1.2),a0.x,1.1))
 for(int i=0;i<9;i++){ float f=float(i); float an=t*2.2+f*.698; vec3 q=p-a1.xyz-vec3(cos(an)*2.35,sin(an)*2.7+.3,-.9+.6*sin(f*2.)); if(a0.y>.5) break; float x=9.; if(i%2==0){ u(x,cilz(q,.30,.08,.04),30,q); u(x,cilz(q-vec3(0,0,.05),.23,.06,.03),4,q); u(x,cap(q,vec3(0,0,.13),vec3(.15*sin(-t*20.),.15*cos(t*20.),.13),.03),5,q);} else u(x,esf(q,.17),117,q); J(x) } for(int i=0;i<6;i++){ float f=float(i); vec3 q=p-vec3(-1.5+.6*f,.18+.12*sin(f*2.),1.7+.3*cos(f*3.)); float x=9.; u(x,esf(q,.30),4,q); J(x) } """)
PUF = S(RAY(3) + PIBE + " if(he.x>.02) J(gente(p,hp,he,2,ha,hl_,hr_)) J(humos(p,a1.xyz,a0.x,1.0)) " + """ if(a0.y>.5) for(int i=0;i<2;i++){ float s=float(i)*2.-1.; float x=9.; vec3 q=p-vec3(a1.x+s*.32,.12,a1.z+.2); u(x,smin(eli(q,vec3(.21,.15,.32)),eli(q-vec3(0,.12,-.12),vec3(.16,.15,.16)),.06),3,q); J(x) } """)
ADENTRO = " u(d,p.z+3.2-.35*vn(p*.8)-.12*vn(p*2.2),121,p); u(d,p.y+.10-.25*vn(p*1.1),121,p); YA for(int i=0;i<9;i++){ float f=float(i); vec3 q=p-vec3(2.3*sin(f*2.4),mod(f*.83+t*.5,6.5),-1.2+.8*cos(f*1.9)); float x=9.; u(x,esf(q,.10+.07*fract(f*.37)),117,q); J(x) } "
BANANA = S(ADENTRO + FETO + " J(banana(p,a1.xyz,a1.w,a2.w)) " + """ { float x=9.; vec3 q=p-fp-vec3(-.55,-.75,-.25)*fe.x; vec3 r=p; u(x,cap(p,fp+vec3(-.5,-.75,-.1)*fe.x,vec3(-2.1,1.2+.1*sin(t*3.),-.6),.13),19,p); u(x,cap(p,vec3(-2.1,1.2+.1*sin(t*3.),-.6),vec3(-3.2,2.8,-1.5),.13),19,p); J(x*.9) }
 if(a0.y>.5) for(int i=0;i<2;i++){ float x=9.; float y=i==0?a0.z:a0.w; u(x,cap(p,vec3(-2.2,y,.75),vec3(2.2,y,.75),.035),4,p); J(x) }
 if(a0.x>0.) for(int i=0;i<22;i++){ float f=float(i); float r=fract(a0.x*.95+f*.0455); if(a0.x*.95+f*.0455<1.) continue; float an=f*2.4; vec3 o_=fp+vec3(0,-.62,.55)*fe.x; vec3 c=o_+vec3(cos(an)*1.5*r,sin(an)*1.7*r+.35*r,2.0*r); J(ovi(p,c,.05+.20*r,.4*sin(t*9.+f),0.)) } """)
SUBTE = S("""u(d,p.z+2.6,36,p); u(d,p.y+.02,128,p); YA { vec3 q=p; q.x=mod(q.x+1.5,3.)-1.5; float x=9.; u(x,caja(q-vec3(0,3.5,-2.45),vec3(1.22,1.10,.16),.2),30,q); u(x,caja(q-vec3(0,3.5,-2.36),vec3(1.05,.93,.16),.15),129,q); vec3 z=p-vec3(0,3.5,-2.22); z.x=mod(z.x+t*9.,2.2)-1.1; if(abs(q.x)<1.0) u(x,caja(z,vec3(.42,.06,.04),.03),106,z); J(x*.8) } { float x=9.; u(x,cap(p,vec3(-9,5.25,.3),vec3(9,5.25,.3),.09),10,p); vec3 q=p-vec3(0,5.25,.3); q.x=mod(q.x+.7,1.4)-.7; q.xy=R(.18*sin(t*8.))*q.xy; u(x,cap(q,vec3(0),vec3(0,-.5,0),.05),32,q); u(x,torz(q-vec3(0,-.72,0),.21,.055),32,q); u(x,cap(p,vec3(-2.05,0,.9),vec3(-2.05,5.3,.9),.08),30,p); u(x,cap(p,vec3(2.05,0,.9),vec3(2.05,5.3,.9),.08),30,p); J(x) }
 for(int i=0;i<24;i++){ float f=float(i); float k=floor(f/6.),j=mod(f,6.)-2.5; vec3 c=vec3(j*.86+.22*sin(k*3.1),.55+.95*k+.10*sin(t*11.+f*1.7),-.55+.35*sin(f*1.9)-.10*k); c.x+=.10*sin(t*8.); float h=.12+1.75*fract(f*.618),z=a0.x-h; if(z<0.) J(ovi(p,c,.54+(z>-.18?.12*sin(t*50.):0.),.16*sin(t*9.+f),a0.x>0.?1.:0.)) else { vec3 v=vec3(j*1.3,5.2+1.6*fract(f*.37),2.2*fract(f*.77)+.6); vec3 r=c+v*z-vec3(0,6.5,0)*z*z; float y0=.25+.45*fract(f*.53); r.y=max(r.y,y0); J(pocho(p,r,.50,f+z*7.*step(y0+.01,r.y))) } } """ + HERO)
CIELO = S("""u(d,p.z+8.,126,p); u(d,p.y+.05-.12*vn(p*1.3),14,p); YA { vec3 q=p-vec3(1.35,5.3,-5.); float x=esf(q,.85); x=smax(x,-esf(q-vec3(.38,.2,.35),.75),.05); u(d,x,70,q); YA } for(int i=0;i<7;i++){ float f=float(i); vec3 q=p-vec3((f-3.)*1.05+.2*sin(f*4.),.0,-1.6+.8*mod(f,2.)); if(length(q)>1.5){ if(length(q)-1.2<d) d=max(.05,min(d,length(q)-1.2)); continue; } q.xy=R(.12*sin(f*3.))*q.xy; float x=9.; u(x,smin(caja(q-vec3(0,.35,0),vec3(.34,.45,.12),.08),cilz(q-vec3(0,.78,0),.34,.12,.08),.05),128,q); u(x,min(cap(q,vec3(0,.45,.14),vec3(0,.95,.14),.04),cap(q,vec3(-.16,.76,.14),vec3(.16,.76,.14),.04)),4,q); J(x) }
 for(int i=0;i<10;i++){ float f=float(i); float y=mod(f*.93+t*2.0,7.6)-.6; vec3 c=vec3(sin(f*2.4)*1.9+.25*sin(t*3.+f),y,-.6+1.1*cos(f*1.7)); J(fantasma(p,c,(.40+.12*fract(f*.3))*a0.x)) } """ + HERO)
VIENTO = S(RAY(116, -4.) + """ { float x=9.; u(x,cap(p,vec3(a1.x,-1.,a1.z),vec3(a1.x+.12*sin(t*21.),8.,a1.z),.15),15,p.xzy); J(x) } for(int i=0;i<9;i++){ float f=float(i); vec3 c=vec3(mod(f*1.31+t*11.,8.)-4.,.5+mod(f*1.93,5.6),-1.4+1.0*sin(f*2.)); if(i%3==0) J(pocho(p,c,.36,t*9.+f)) else { float x=9.; u(x,cap(p,c,c+vec3(1.1,.0,0),.035),4,p); J(x) } } """ + HERO)
CRECE = S(PIEZA + " if(fe.x>.02) J(feto(p,fp,fe,fg)) if(he.x>.02){ J(panzona(p,2,22)) DENTRO(ovulo(p,kp,ke,kg,ki,kd)) } else J(ovulo(p,kp,ke,kg,ki,kd)) if(ge.x>.02) J(gente(p,gp,ge,3,ga,gz,gr)) " + """ if(a1.w>.02){ float x=9.; vec3 q=p-a1.xyz; q.xy=R(t*14.)*q.xy; q/=a1.w; if(length(q)<1.2){ u(x,eli(q,vec3(.42,.30,.10)),35,q); u(x,torz(q-vec3(0,-.05,.15),.20,.05),22,q); u(x,esf(q-vec3(0,0,-.16),.15),21,q);} else x=length(q)-.8; J(x*a1.w) }
 if(a0.x>0.) for(int i=0;i<7;i++){ float f=float(i); float r=fract(t*.9+f*.143); J(corazon(p,vec3((f-3.)*.62+.15*sin(t*5.+f),2.6+3.2*r,.7+.3*sin(f*2.)),.34*sin(r*3.14)*a0.x)) } """)
ESPERA = S("""u(d,p.z+2.6-.35*vn(p*.8)-.12*vn(p*2.2),121,p); u(d,p.y+.10-.2*vn(p*1.1),121,p); YA { float x=9.; vec3 q=p-vec3(-.95,4.55,-1.7); u(x,cilz(q,.92,.16,.08),30,q); u(x,cilz(q-vec3(0,0,.10),.76,.12,.04),4,q); float a=a0.x; u(x,cap(q,vec3(0,0,.26),vec3(.55*sin(a),.55*cos(a),.26),.06),5,q); a/=12.; u(x,cap(q,vec3(0,0,.26),vec3(.38*sin(a),.38*cos(a),.26),.08),3,q); J(x) }
 { float x=9.; vec3 q=p-vec3(0,1.15,-.55); u(x,caja(q,vec3(1.35,.32,.75),.2),2,q); u(x,caja(q-vec3(0,.95,-.6),vec3(1.4,1.25,.25),.25),2,q); u(x,caja(vec3(abs(q.x)-1.45,q.y-.3,q.z-.05),vec3(.26,.65,.75),.2),35,q); J(x) }
 { float x=9.; vec3 q=p-vec3(2.45,5.9,-1.2); float r=length(q.xy),an=atan(q.y,q.x); float w=abs(fract(an*2.2)-.5)/2.2*r*2.; float te=min(abs(fract(r*1.6-.10*cos(an*13.8))-.5)/1.6,w); u(x,max(max(te-.022,abs(q.z)-.03),r-2.3)*.6,4,q); vec3 z=p-vec3(1.45,4.1+.45*sin(t*2.2),-1.0); u(x,cap(z,vec3(0,.2,0),vec3(0,3.,0),.018),4,z); u(x,esf(z,.22),5,z); u(x,esf(vec3(abs(z.x)-.08,z.y-.05,z.z-.18),.07),4,z); J(x) }
 for(int i=0;i<6;i++){ float f=float(i); float r=fract(t*.8+f*.167); vec3 q=p-vec3(1.1+.8*sin(f*2.)-1.6*r,5.8-6.*r,.9+.3*sin(f)); q.xy=R(3.*sin(r*7.+f))*q.xy; q.yz=R(2.*r+f)*q.yz; float x=9.; u(x,caja(q,vec3(.25,.29,.02),.02),4,q); u(x,caja(q-vec3(0,.20,0),vec3(.25,.08,.03),.02),32,q); J(x*.8) } """ + HERO)
MITAD = S(RAY(2, -3.4) + """ float cx=p.x-gp.x+.10*sin(p.y*9.)-a0.z; if(a0.x<.5) J(ovulo(p,kp,ke,kg,ki,kd)) else { float x=ovulo(p,kp,ke,kg,ki,kd); x=max(x,min(cx+a0.y,p.y>kp.y+.85?9.:1.10-length(p-kp))); J(x*.8) x=gente(p,gp,ge,7,ga,gz,gr); x=max(max(x,-cx+a0.y),gp.y-1.12*ge.x-p.y); J(x*.9) x=min(length(max(abs(p-gp-vec3(0,-.2,0)*ge.x)-vec3(9.,1.25,.80)*ge.x,0.)),9.); float z=max(abs(cx)-.07,max(length((p-gp)/vec3(1.,1.18,1.))-1.02*ge.x,-9.)); int k=M; vec3 v=L; M=22; L=p; J(z*.8) }
 for(int i=0;i<10;i++){ float an=float(i)*.628+t; float r=a0.w*4.; if(a0.w<=0.||a0.w>=1.) break; vec3 q=p-gp-vec3(cos(an)*(.8+r),sin(an)*(.8+r),.5); float x=9.; u(x,esf(q,.26*(1.-a0.w)),i%2==0?22:4,q); J(x) } """)
MUNECA = S(RAY(27, -3.4) + ABU + " DENTRO(feto(p,fp,fe,fg)) DENTRO(ovulo(p,kp,ke,kg,ki,kd)) ")
PAPA = S(PIEZA + """ J(gente(p,gp,ge,3,ga,gz,gr)) { float x=9.; vec3 q=p-vec3(0,.72,1.25); u(x,caja(q-vec3(0,.42,0),vec3(2.0,.14,.62),.07),15,q.zyx); u(x,caja(vec3(abs(q.x)-1.75,q.y+.2,q.z),vec3(.13,.62,.4),.05),9,q); J(x) } if(a1.w>.02){ J(renac(p,a1.xyz,a1.w,.12*sin(t*30.))) J(mazo(p,a2.xyz,.52,a2.w)) }
 { float x=9.; vec3 q=p-vec3(1.45,4.6,-3.0); u(x,cilz(q,.82,.18,.08),32,q); u(x,cilz(q-vec3(0,0,.12),.66,.12,.04),4,q); float a=a0.x; u(x,cap(q,vec3(0,0,.27),vec3(.48*sin(a),.48*cos(a),.27),.05),5,q); a/=12.; u(x,cap(q,vec3(0,0,.27),vec3(.34*sin(a),.34*cos(a),.27),.07),5,q); J(x) } if(a0.y>.02){ float x=9.; vec3 q=(p-vec3(0,2.55,2.35))/a0.y; q.xy=R(.08*sin(t*9.))*q.xy; if(length(q)<3.){ u(x,caja(q,vec3(1.55,1.25,.10),.08),4,q); u(x,caja(q-vec3(0,1.05,.03),vec3(1.58,.32,.12),.08),32,q); for(int i=0;i<4;i++) u(x,torz((q-vec3((float(i)-1.5)*.7,1.42,.05)).zyx,.14,.035),10,q);} else x=length(q)-2.2; J(x*a0.y*.95) }
 if(a0.z>.5) for(int i=0;i<6;i++){ float f=float(i); float r=fract(t*2.6+f*.17); vec3 q=p-a1.xyz-vec3((f-2.5)*.7*r,1.2*r-1.4*r*r+.3,.3); float x=9.; u(x,esf(q,.09*(1.-r)),106,q); J(x) } """)
TEL = S(RAY(35) + PIBE + """ { float x=9.; vec3 q=p-a1.xyz; q.xy=R(.35)*q.xy; u(x,caja(q,vec3(.13,.42,.24),.07),5,q); J(x) } for(int i=0;i<3;i++){ float r=fract(t*2.6+float(i)/3.); float x=9.; vec3 q=p-gp-vec3(0,-.60,1.0)*ge.x; vec3 c=vec3(.0,-.35*r,1.3*r); u(x,torz(q-c,.35+1.1*r,.07*(1.-r)),22,q); J(x) } """)
CUENTA = S(PIEZA + " J(gente(p,hp,he,8,ha,hl_,hr_)) " + PIBE + """ { float x=9.; vec3 q=p-a1.xyz; float y=clamp(-q.y/4.,0.,1.); q.x-=.10*sin(q.y*2.6+t*5.)*y; q.z-=.16*sin(q.y*2.2+t*4.); float L_=a0.x; u(x,caja(q-vec3(0,-L_*.5,0),vec3(.72,L_*.5,.035),.03)*.8,131,q); if(a0.y>.02) u(x,cilz((q-vec3(0,-L_*.72,.06)),.42*a0.y,.05,.03),32,q); J(x) } """)

# ---------------------------------------------------------------- dirección
def lerp(a, b, k): return tuple(mez(x, y, k) for x, y in zip(a, b))
MI, MD = (-1.05, -2.45, .35), (1.05, -2.45, .35)
def pibe(x=0, y=2.7, z=0, e=.66, gi=0., paso=0., boca=.5, enojo=0., mx=0., my=0., mi=MI, md=MD): return dict(gp=(x, y, z), ge=(e, gi, paso, 0), ga=(boca, enojo, mx, my), gz=mi, gr=md)
def otro(x=0, y=2.7, z=0, e=.66, gi=0., paso=0., boca=.5, enojo=0., mx=0., my=0., mi=MI, md=MD): return dict(hp=(x, y, z), he=(e, gi, paso, 0), ha=(boca, enojo, mx, my), hl_=mi, hr_=md)
def ovu(x=0, y=2.7, z=0, e=1., gi=0., pelo=1., barba=0., boca=.5, enojo=0., mx=0., my=0., mi=(-1.15, -.45, .4), md=(1.15, -.45, .4)): return dict(kp=(x, y, z), ke=(e, gi, pelo, barba), kg=(boca, enojo, mx, my), ki=mi, kd=md)
def feto(x=0, y=2.7, z=0, e=1., gi=0., vent=0., chup=1., boca=0., cerr=0., mx=0., mueve=0.): return dict(fp=(x, y, z), fe=(e, gi, vent, chup), fg=(boca, cerr, mx, mueve))
def loc(c, e, w): return tuple((a - b) / e for a, b in zip(w, c))
FDO = lambda a, b: dict(f1=a, f2=b)
VERDE, MORA, FUEGO, CELE, ORO, ROJO, GRIS, ROSADO = FDO((.04, .42, .40), (.10, .62, .50)), FDO((.30, .14, .60), (.60, .24, .70)), FDO((.80, .16, .10), (.95, .45, .08)), FDO((.05, .30, .66), (.16, .52, .86)), FDO((.85, .38, .05), (.98, .66, .12)), FDO((.55, .04, .12), (.82, .14, .20)), FDO((.24, .27, .36), (.34, .38, .48)), FDO((.85, .16, .38), (.98, .42, .55))
CAM = lambda x=0., z=10.3, y=2.1: (x, y, z)
_dib = dibuja
def dibuja(gl, t, cam, mir, foc=2.45, **k): return _dib(gl, t, cam, mir, foc, **{**dict(a0=(0,) * 4, a1=(0,) * 4, a2=(0,) * 4, a3=(0, 2.6, t * .12, 0), verde=0., cana=0., ab=.7, ke=(0,) * 4, he=(0,) * 4, ge=(0,) * 4, fe=(0,) * 4, bp=(0, -50, 0, 1)), **MORA, **k})

DEN = 1.55 / VEL                                          # cuándo dice "adentro"
def panza(t, x=0., y=1.95, w=0.): return (x + .04 * sin(t * 17) * w, y + .06 * sin(t * 13) * w, .62, 1.52)
def adentro(t, b, e=.66, gol=1., boca=.8, enojo=-.6, mx=0., my=0., gi=None):          # vos, apretado contra la ventana de la panza b
    x, y, z, r = b; g = .10 * sin(t * 24) * gol; c = (x + .05 * sin(t * 19), y + .02, z + .10); f = lambda s, q: loc(c, e, (x + s * .78, y - .42 + q, z + .98))
    return pibe(*c, e, .10 * sin(t * 9) if gi is None else gi, boca=boca, enojo=enojo, mx=mx, my=my, mi=f(-1, g), md=f(1, -g))
def gancho(t, d):                                         # d negativo: el cierre, que vuelve a la primera imagen
    s = d - T[1]; z = ss(.0, 1.3, d) * (1 - ss(-.12, .1, s)); b = panza(t, w=1.); bo = pop(s, 11); sx, sy = sac(t, s, 5, .12); s0 = sac(t, d, 5, .08) if d >= 0 else (0, 0); e = .72
    va = 1 - ss(.40, .62, d); k = 1 + .10 * exp(s, 5) * sin(max(0, s) * 24); b = (*b[:3], b[3] * k); h = lambda q: loc((0, 4.35, 0), e, q)
    a = otro(0, 4.35 + .05 * sin(t * 13), 0, e, .05 * sin(t * 11), boca=.75 + .25 * sin(t * 21), enojo=-1., mx=.05 * sin(t * 25), my=-.9 if s < 0 else 0., mi=h((-1.75, 2.55 + .15 * sin(t * 18), .9)) if s < 0 else (-1.35, .35 + .2 * sin(t * 22), .5), md=h((1.75, 2.55 - .15 * sin(t * 18), .9)) if s < 0 else (1.35, .35 - .2 * sin(t * 22), .5))
    cam = lerp((0, 2.5, 10.4), (0, 2.1, 7.0), z); mir = lerp((0, 2.75, 0), (0, 2.25, 0), z); tx = [("VOS", -1.30, 4.78, 1.6, .33 * (1 + .05 * sin(t * 15)) * va, 32), ("¡POSTA!", 0, 6.22, .3, .52 * pop(s), 22)]
    return dibuja(GANCHO, t, (cam[0] + sx + s0[0], cam[1] + sy + s0[1], cam[2]), mir, foco=cam[2] - 1.9, a0=(va if va > .02 else 0, 0, 0, 0), bp=b, **(ORO if s < 0 else ROSADO), **a, **adentro(t, b), tex=tx)

def cuadro(t):
    E = lambda i: T[i] - .04
    if t < E(2): return gancho(t, t)
    if t < E(3):                                          # paseando adentro de la abuela
        d = t - T[2]; pa = t * 11; b = (0 + .10 * sin(pa), 1.95 + .14 * abs(sin(pa)), .62, 1.45); e = .72; c = (0, 4.30 + .12 * abs(sin(pa)), 0); bol = (1.95, 1.55 + .25 * sin(pa * .5), .9); v = d - 1.05
        return dibuja(CALLE, t, CAM(.3 - .2 * d, 10.6 - .5 * d, 2.5), (0, 2.75, 0), foco=8.6, a0=(d * 3.4, 0, 0, 0), a1=(*bol, 0), bp=b, **otro(*c, e, .07 * sin(pa), pa, boca=.35, enojo=-.7, mx=.3, my=.1, mi=(-1.45, -2.0 + .3 * sin(pa), .6), md=loc(c, e, (bol[0], bol[1] + .72, bol[2]))), **adentro(t, b, gi=.35 * sin(pa), boca=.9 if v > 0 else .5, enojo=-1.), tex=[("¡A UPA!", 0, 6.38, .2, .46 * pop(d - .25), 22)])
    if t < E(4):                                          # la otra abuela
        d = t - T[3]; b = abs(sin(t * 12)); return dibuja(OTRA, t, CAM(0, 10.4 - .4 * d, 2.3), (0, 2.65, 0), foco=9.2, **VERDE, **otro(0, 2.95 + .25 * b, 0, .72, .14 * sin(t * 12), t * 12, boca=.95, enojo=-.8, my=.3, mi=(-1.45, .45 + .3 * sin(t * 20), .4), md=(1.45, .45 - .3 * sin(t * 20), .4)), tex=[("¡ZAFÓ!", 0, 5.45, .3, .66 * pop(d - .08), 4)])
    if t < E(6):                                          # ¿te parió ella?
        d, n = t - T[4], t - T[5]; x = pop(n, 14) if n > -.03 else 0; sx, sy = sac(t, n, 6, .12); c = (0, 4.0, -.4); y = 2.15 + .06 * sin(t * 14); gi = .16 * sin(t * 7)
        return dibuja(PARIO, t, CAM(sx, 10.2 - .4 * d, 2.4 + sy), (0, 2.75, 0), foco=8.4, pared=ROSA, a0=(x * .80, 0, 0, 0), **otro(*c, .74, .04 * sin(t * 7), boca=.7 if n < 0 else -.5, enojo=-.5 if n < 0 else 1., my=-.6 if n < 0 else 0., mi=loc(c, .74, (-.62, 1.35, 1.55)), md=loc(c, .74, (.62, 1.35, 1.55))), **pibe(0, y, .8, .60, gi, boca=-.02, enojo=.7, mx=.8 * sin(t * 6)), tex=[("¿PARTO?" if n < 0 else "¡NO!", 0, 5.85, .2, (.46 if n < 0 else .60) * pop(d - .1 if n < 0 else n), 4 if n < 0 else 32)])
    if t < E(8):                                          # lavarropas del tiempo
        d, n = t - T[6], t - T[7]; m = (.05 * sin(t * 43) * (n < 0), 2.05 + .05 * sin(t * 51) * (n < 0), 0, .05 * sin(t * 37) * (n < 0)); sx, sy = sac(t, n, 5, .16); u = ss(-.02, .22, n)
        g = pibe(m[0], m[1] - .28, .55, .70, t * 11, boca=.9, enojo=-1.) if n < 0 else pibe(0, mez(1.8, 2.35, u), mez(.6, 1.9, u), .74, .16 * sin(t * 5), boca=-.7, enojo=-.7, mx=.9 * sin(t * 13), my=.9 * cos(t * 13), mi=(-1.25, -1.6, .5), md=(1.25, -1.6, .5))
        return dibuja(TIEMPO, t, CAM(sx, 10.8 - .5 * d, 2.5 + sy), (0, 2.75, 0), foco=9.0, a0=(max(0, n) * 1.7, float(n >= 0), 0, 0), a1=m, **(MORA if n < 0 else GRIS), **g, tex=[("¿TIEMPO?" if n < 0 else "¡TAMPOCO!", 0, 6.12, .2, .50 * pop(d - .02 if n < 0 else n - .05), 4 if n < 0 else 32)])
    if t < E(9):                                          # se pone peor
        d = t - T[8]; k = ss(.2, 1.5, d); return dibuja(PUF, t, CAM(.05 * sin(t * 31) * k, mez(9.4, 5.6, k), 2.9), (0, 3.0, 0), foco=mez(8.6, 4.8, k), luz=NOCHE, **ROJO, **pibe(0, 2.95, 0, .80, .05 * sin(t * 23) * k, boca=mez(.1, .75, k), enojo=mez(.3, -1., k), mi=(-1.0, mez(-1.2, -.35, k), 1.0), md=(1.0, mez(-1.2, -.35, k), 1.0)), tex=[("PEOR", 0, 4.62, .5, .42 * pop(t - T[8] - 1.05), 32)])
    if t < E(10):                                         # tu mamá desaparece
        d = t - T[9]; p0 = .75; n = d - p0; m = (1.05, 2.95, 0); sx, sy = sac(t, n, 6, .10); g = pibe(-1.10, 2.75, .1, .64, .04 * sin(t * 9), boca=.3 if n < 0 else .95, enojo=0. if n < 0 else -1., mx=.9, my=0. if n < .3 else -.5, md=(1.25, -.9 + .1 * sin(t * 20), .7), mi=MI if n < 0 else (-1.4, .4 + .25 * sin(t * 24), .4))
        return dibuja(PUF, t, CAM(sx, 10.4 - .35 * d, 2.3 + sy), (0, 2.6, 0), foco=9.2, a0=(max(0, n) * 1.5, float(n > 0), 0, 0), a1=(m[0], 2.3, .1, 0), **CELE, **g, **(otro(*m, .68 * (1 + .05 * sin(t * 40) * (n > -.25)), .03 * sin(t * 8), boca=.6 if n < -.25 else .3, enojo=-.4 if n < -.25 else -1., mx=-.6, mi=(-1.2, -1.1 + .3 * sin(t * 16), .7)) if n < 0 else {}), tex=[("TU MAMÁ" if n < 0 else "¡PUF!", .0, 5.45, .3, (.54 if n < 0 else .72) * pop(d if n < 0 else n), 4 if n < 0 else 22)])
    if t < E(11):                                         # del tamaño de una banana
        d = t - T[10]; n = t - (T[10] + 1.42); k = pop(n, 12) if n > 0 else 0; f = (mez(0, -1.02, ss(-.1, .15, n)), 2.75 + .10 * sin(t * 3), 0); e = mez(1.25, 1.02, ss(-.1, .15, n))
        return dibuja(BANANA, t, CAM(.2 * sin(t), mez(7.8, 10.2, ss(-.1, .2, n)) - .2 * d, 2.5), (0, 2.75, 0), foco=9.3 if n > 0 else 7.0, a0=(0, float(n > .25), 4.23, 1.12), a1=(1.05, mez(8, 2.66, k), .1, 1.03), a2=(0, 0, 0, .06 * sin(t * 10)), **feto(*f, e, .07 * sin(t * 4), 0., 1., cerr=float(d < .5 or sin(t * 5) > .93), mx=1. if n > .2 else 0., mueve=1.), tex=[("TU MAMÁ", 0, 5.12, .3, .42 * pop(d - .1) * (n < 0), 4), ("¡BANANA!", 0, 5.35, .3, .56 * pop(n), 22)])
    if t < E(12):                                         # siete millones
        d = t - T[11]; k = ss(.0, 1.1, d); sx, sy = sac(t, d - .75, 4, .07); return dibuja(BANANA, t, CAM(sx, mez(9.2, 7.6, k), 2.6 + sy), (0, 2.6, 0), foco=mez(8.2, 6.0, k), a0=(max(.001, d - .25) * 1.15, 0, 0, 0), a1=(9, -9, 0, .1), **feto(0, 2.75, 0, 1.50, .05 * sin(t * 11), 1., 1. - pop(d - .5) if d < .9 else 0., boca=.9 * pop(d - .55), mx=0., mueve=1.), tex=[("7.000.000", 0, 4.86, .9, .42 * pop(d - .85) * (1 + .04 * sin(t * 30)), 22)])
    if t < E(15):                                         # el subte y la masacre
        d, a, m = t - T[12], t - T[13] - .35, t - T[14]; k = ss(.0, .6, a); sx, sy = sac(t, m, 4, .14); w = .05 * sin(t * 34)
        tx = [("SUBTE", 0, 5.75, 1.1, .48 * pop(d - .05), 22)] if t < T[13] else [("¡POP! ¡POP!", 0, 5.75, 1.1, .46 * pop(a) * (1 + .05 * sin(t * 40)), 4)] if m < 0 else [("¡MASACRE!", 0, 5.55, 1.3, .54 * pop(m), 32)]
        return dibuja(SUBTE, t, CAM(sx + w, 10.3 - .22 * d, 2.7 + sy), (0, 2.9, 0), foco=8.6, a0=(max(0, a * 1.15) if a > 0 else 0, 0, 0, 0), **ovu(.05 * sin(t * 8), 2.65 + .06 * sin(t * 12), 1.15, .82, .08 * sin(t * 10), boca=.1 if a < 0 else .9, enojo=.8 if a < 0 else -1., mx=.7 * sin(t * (5 if a < 0 else 17)), my=0, mi=(-1.05, -.2, .5) if a < 0 else (-1.0, .75 + .15 * sin(t * 25), .5), md=(1.0, 1.05 + .06 * sin(t * 8), .1) if a < 0 else (1.0, .75 - .15 * sin(t * 25), .5)), tex=tx)
    if t < E(17):                                         # cinco millones de fantasmas; uno quedó
        d, n = t - T[15], t - T[16]; k = ss(-.05, .25, n); sx, sy = sac(t, n, 7, .06); return dibuja(CIELO, t, CAM(sx, mez(10.6 - .3 * d, 7.6, k), mez(2.7, 2.0, k) + sy), (0, mez(2.95, 1.75, k), 0), foco=mez(9.2, 5.9, k), luz=NOCHE, a0=(min(1, pop(d + .1)), 0, 0, 0), **ovu(0, mez(-1.8, 1.45, pop(n + .06, 12) if n > -.06 else 0), 1.2, .80, .05 * sin(t * 20), boca=-.35, enojo=-1., mx=.9 * sin(t * 9), mi=(-.62, -.62, .9), md=(.62, -.62, .9)), tex=[("5.000.000", 0, 5.15, 1.7, .42 * pop(d - .15) * (n < 0), 22), ("¿UNO?", 0, 3.55, .8, .36 * pop(n - .1), 22)])
    if t < E(18):                                         # agarrado con uñas y dientes
        d = t - T[17]; sx, sy = .05 * sin(t * 47), .05 * cos(t * 41); q = -.70; gi = -1.12 + .22 * sin(t * 19); x, y = -.10 + .10 * sin(t * 23), 2.85 + .16 * sin(t * 17); s_ = lambda a, b, c: (lambda v: (v[0] * cos(gi) + v[1] * sin(gi), -v[0] * sin(gi) + v[1] * cos(gi), v[2]))(loc((x, y, .4), 1.25, (a, b, c)))
        return dibuja(VIENTO, t, CAM(sx + .2 - .2 * d, 9.8 - .5 * d, 2.7 + sy), (0, 2.85, 0), foco=8.6, luz=TARDE, a1=(q, 0, 1.32, 0), **FUEGO, **ovu(x, y, .4, 1.25, -gi * .0 + gi, boca=.8, enojo=1., mx=-.2, my=.8, mi=s_(q, 3.75, 1.42), md=s_(q, 1.62, 1.42)), tex=[("¡NI LOCO!", .0, 5.30, 1.7, .45 * pop(d - .25) * (1 + .04 * sin(t * 33)), 22)])
    if t < E(21):                                         # tu mamá crece y el terco sigue
        n, c, p_ = t - T[18], t - T[19] - .06, t - T[20] - .02; o = dict(pelo=1., boca=-.3, enojo=.9, mx=.6 * sin(t * 4), my=.1, mi=(-.35, -.42, .82), md=(.35, -.42, .82))
        if c < 0: return dibuja(CRECE, t, CAM(0, 9.6 - .5 * n, 2.4), (0, 2.65, 0), foco=8.0, pared=ROSA, a1=(0, 0, 0, 0), **feto(0, 2.55 + .10 * abs(sin(t * 14)), .3, 1.35, .09 * sin(t * 14), 1., 1., mueve=1.), **ovu(0, 2.55 + .10 * abs(sin(t * 14)) - .84, 1.02, .42, **o), tex=[("¡NACIÓ!", 0, 5.55, .3, .62 * pop(n - .1), 22)])
        g = p_ > 0; e = .60 if not g else .70; x = 0. if not g else -.95; y = 2.52 if not g else 2.95; y += .06 * abs(sin(t * 13)); pz = (x, y - 2.40 * e, .50 * e, .92 * e); q = ss(0, .55, c)
        return dibuja(CRECE, t, CAM(0, (9.4 if not g else 10.0) - .35 * (c if not g else p_), 2.3), (0, 2.5, 0), foco=8.3 if not g else 8.9, pared=AZUL if not g else VIOL, a1=(mez(0, 1.05, q), y - .4 + 2.6 * q - 2.2 * q * q, mez(.8, 2.4, q), 1.0 * (not g and c > .03)), a0=(1. if g else 0, 0, 0, 0), bp=pz, **otro(x, y, 0, e, .05 * sin(t * 13), boca=.95 if not g else .55, enojo=.3 if not g else -.5, mx=.0 if not g else .9, mi=(-1.3, -.2 + .2 * sin(t * 18), .5) if not g else MI, md=(1.3, -.2 - .2 * sin(t * 18), .5) if not g else (1.25, -1.6, .9)), **ovu(pz[0], pz[1], pz[2] + .16 * e, .56 * e, **o), **(pibe(1.0, 2.95 + .06 * abs(sin(t * 13 + 1)), 0, .70, -.05 * sin(t * 13), boca=.55, enojo=-.5, mx=-.9, mi=(-1.25, -1.6, .9)) if g else {}), tex=[("¡PTU!" if not g else "¡PAPÁ!", 0, 5.45, .3, .62 * pop(c if not g else p_), 4 if not g else 22)])
    if t < E(23):                                         # décadas esperando
        d, n = t - T[21], t - T[22]; b = ss(-.1, .7, n); sx, sy = sac(t, n, 6, .06); return dibuja(ESPERA, t, CAM(.15 - .1 * d + sx, 9.6 - .45 * d, 2.8 + sy), (0, 3.0, 0), foco=8.5, a0=(d * 9 + max(0, n) * 30, 0, 0, 0), **ovu(.05, 2.45 + .03 * sin(t * 5), .35, 1.10, .03 * sin(t * 5), barba=max(.0, b), boca=-.25, enojo=.95, mx=.9 * sin(t * 3.2), my=.3, mi=(-1.30, -.20 + .10 * max(0, sin(t * 19)), .55), md=(1.30, -.20 + .10 * max(0, sin(t * 19 + 2)), .55)), tex=[("¿Y? ¿Y?", .7, 5.75, .3, .44 * pop(d - .15) * (n < 0), 4), ("¡DÉCADAS!", 0, 5.85, .3, .54 * pop(n), 22)])
    R0 = T[23] + .98                                      # "la mitad de VOS"
    if t < E(24):
        d, n = t - T[23], t - R0; tem = .06 * ss(.2, .9, d) * sin(t * 55) * (n < 0); sx, sy = sac(t, n, 5, .16); y = 3.05; ab_ = .10 * pop(n) if n > 0 else 0
        v = (1.15, .35 + .15 * sin(t * 20), .5); return dibuja(MITAD, t, CAM(sx, mez(10.2, 8.2, ss(0, .9, d)) if n < 0 else 8.8 - .5 * n, 2.6 + sy), (0, 2.85, 0), foco=8.2, a0=(float(n >= 0), ab_ * .3, 0, max(0, n) * 1.8), **(CELE if n >= 0 else MORA), **ovu(tem, y, 0, 1.22 * (1 + .06 * sin(t * 30) * (n < 0) * ss(.4, .9, d)), 0, boca=.85 if n > 0 else .1, enojo=-.7 if n > 0 else .9, mi=(-1.15, .35 + .15 * sin(t * 20), .5), md=v), **pibe(0, y, 0, .98, 0, boca=.85, enojo=-.7, mi=MI, md=MD), tex=[("¡ERAS VOS!", 0, 5.35, .4, .52 * pop(n), 22)])
    if t < E(25):                                         # la muñeca rusa: vos, adentro de tu mamá, adentro de tu abuela
        d = t - T[24]; k = ss(.15, 1.15, d); b = (0, 1.95, .62, 1.60); fe_ = .86; f = (0, 2.12 + .03 * sin(t * 9), .75); o = (f[0], f[1] - .62 * fe_, f[2] + .50 * fe_); c = (0, 4.45, 0); zc = mez(o[2] + 1.45, 10.8, k ** 1.3); sx, sy = sac(t, d - 1.1, 5, .08)
        return dibuja(MUNECA, t, (sx, mez(o[1], 2.6, k) + sy, zc), lerp((0, o[1], 0), (0, 2.85, 0), k), foco=zc - o[2], bp=b, **FUEGO, **otro(*c, .74, .04 * sin(t * 9), boca=.9, enojo=-.9, my=-.4, mi=loc(c, .74, (-1.85, 2.7 + .1 * sin(t * 17), .8)), md=loc(c, .74, (1.85, 2.7 - .1 * sin(t * 17), .8))), **feto(*f, fe_, 0., 1., 1., mueve=1.), **ovu(*o, fe_ * .40, .10 * sin(t * 12), boca=.9, enojo=-.8, mi=(-.55, -.55 + .1 * sin(t * 22), .75), md=(.55, -.55 - .1 * sin(t * 22), .75)), tex=[("¡ADENTRO!", 0, 6.35, .3, .50 * pop(d - 1.1), 22)])
    if t < E(28):                                         # tu papá, a último momento
        d, h, n = t - T[25], t - T[26], t - T[27]; c = (-.35, 3.05, -.2); e = .74; gol = (t * 3.6) % 1; an = mez(1.75, 3.02, gol ** 2) if h > 0 else 1.9; mz = (-1.0 + .15, 2.05 + .05, 1.25); mz = (-.55, 1.62 + .55 * (1 - gol ** 2), 1.45)
        ma = (mz[0], mz[1], mz[2]); re = (.52, 1.62 - .10 * (gol > .9), 1.45); an = mez(-.95, .06, gol ** 2)
        g = pibe(*c, e, .05 * sin(t * (6 if h < 0 else 22)), boca=-.02 if h < 0 else .7, enojo=-.9 if h < 0 else -.3, mx=.0 if h < 0 else .4, my=0. if h < 0 else -.7, mi=(-1.45, -1.0, .6) if h < 0 else loc(c, e, ma), md=(1.45, -1.0, .6) if h < 0 else loc(c, e, (1.15, 1.75, 1.35)))
        return dibuja(PAPA, t, CAM(.2 - .1 * d + sac(t, n, 6, .10)[0], 10.4 - .25 * d, 2.5), (0, 2.75, 0), foco=8.8, pared=VERD, a0=(t * (3 if h < 0 else 22), pop(n) if n > 0 else 0, float(h > 0), 0), a1=(*re, .80 * (h > -.02)), a2=(*ma, -an), **g, tex=[("¿Y PAPÁ?", 0, 5.75, .3, .50 * pop(d), 4)] if h < 0 else [("¡YA CASI!", -.0, 5.85, .3, .46 * pop(h - .3), 22)] if n < 0 else [("2", 0, 2.62, 2.62, .62 * pop(n), 5), ("MESES", 0, 1.72, 2.62, .30 * pop(n), 32), ("¡TARDE!", 0, 5.65, .3, .56 * pop(n - .15), 22)])
    if t < E(29):                                         # llamá a tu abuela
        d = t - T[28]; k = .5 + .5 * sin(t * 30); c = (0, 2.95, 0); e = .92; w = (1.02, 2.85, .55); sx, sy = sac(t, d - .42, 5, .12); return dibuja(TEL, t, CAM(sx, 9.8 - .8 * d, 2.6 + sy), (0, 2.8, 0), foco=8.4, a1=(*w, 0), **ROSADO, **pibe(*c, e, .07 * sin(t * 24), boca=.8 + .2 * k, enojo=-1., my=.2, md=loc(c, e, (w[0] + .16, w[1] - .25, w[2])), mi=(-1.35, .4 + .3 * sin(t * 22), .4)), tex=[("¡ABUELAAA!", 0, 5.65, .3, .52 * pop(d - .1) * (1 + .05 * sin(t * 35)), 22)])
    if t < E(30):                                         # la cuenta
        d = t - T[29]; c = (-.75, 3.55, -.3); e = .74; w = (.62, 4.15, .9); la = 3.9 * ss(-.05, .45, d); sx, sy = sac(t, d - .62, 6, .10); return dibuja(CUENTA, t, CAM(sx, 10.4 - .4 * d, 2.5 + sy), (0, 2.75, 0), foco=9., pared=AMAR, a0=(max(.1, la), pop(d - .55), 0, 0), a1=(*w, 0), **otro(*c, e, .04 * sin(t * 9), boca=.7, enojo=1., mx=.6, my=-.4, md=loc(c, e, (w[0] - .5, w[1] - .05, w[2] + .08)), mi=(-1.3, -1.5, .6)), **pibe(1.72, 1.62, 1.2, .40, .08 * sin(t * 21), boca=.9, enojo=-1., mx=-.8, my=.8, mi=(-1.2, .5 + .2 * sin(t * 23), .4), md=(1.2, .5 - .2 * sin(t * 23), .4)), tex=[("¡5 MESES!", 0, 5.75, .3, .54 * pop(d - .2), 32)])
    return gancho(t, t - FIN)

def efectos(p, r, R):
    pon, bum, boing, plop, desliza, vocecita, campana, soplo, tic, tt = R.pon, R.bum, R.boing, R.plop, R.desliza, R.vocecita, R.campana, R.soplo, R.tic, R.tt; S_ = R.S
    def carcajada(t, f=230, n=6, g=.3): [pon(p, vocecita(f * (1.1 - .04 * k), .11, r, 1.15), t + .13 * k, g) for k in range(n)]
    def fsh(t, g=.6): pon(p, soplo(.22, 400, 3000, .5), t - .1, g)                                                                               # cambio de escena
    def nudillos(a, b, g=.4): [pon(p, plop(150 + 40 * (k % 2), .08), x, g, .3 * (-1) ** k) for k, x in enumerate(np.arange(a, b, .15))]              # golpes en la ventana
    def grito(t, f=500, d=.5, g=.3): x = tt(d); pon(p, desliza(f, f * 1.6, d) * (1 + .4 * np.sin(2 * np.pi * 14 * x)), t, g)
    R.golpe(p, .02, .9); nudillos(.05, T[1] - .1); pon(p, soplo(1.2, 200, 1800, .4), .2, .3); R.golpe(p, T[1], .9); pon(p, boing(150, .5), T[1], .4); grito(T[1] + .05, 700, .5, .2)
    a = T[2]; fsh(a); R.pasos(p, a, 7, .28, .3); [pon(p, boing(140 + 30 * (k % 2), .25), a + .285 * k, .25) for k in range(7)]; pon(p, campana(1400, .2), a + 1.1, .2)
    a = T[3]; R.tada(p, a, (72, 76, 79, 84), .28); carcajada(a + .1, 420, 6, .25)
    a = T[4]; fsh(a); [pon(p, vocecita(700 - 60 * k, .18, r, 1.3), a + .2 + .22 * k, .25) for k in range(4)]; R.golpe(p, T[5], 1.1); pon(p, desliza(300, 110, .3), T[5], .35)
    a = T[6]; fsh(a); [pon(p, tic(k % 2), a + .07 * k, .4) for k in range(10)]; pon(p, desliza(200, 1500, .75), a, .28); [pon(p, plop(110, .12), a + .15 * k, .5) for k in range(5)]
    a = T[7]; R.golpe(p, a, 1.2); pon(p, R.splat(220), a, .7); [pon(p, plop(400 + 90 * (k % 4), .06), a + .1 + .06 * k, .25, r.uniform(-.7, .7)) for k in range(10)]
    a = T[8]; fsh(a); pon(p, desliza(70, 190, 1.8), a + .1, .45); [R.golpe(p, a + .35 * k, .3 + .1 * k) for k in range(5)]
    a = T[9]; fsh(a); pon(p, campana(R.nota(76), .5), a + .1, .25); pon(p, plop(170, .3), a + .75, 1.); pon(p, soplo(.4, 500, 4000, .5), a + .75, .6); [pon(p, plop(260, .08), a + 1.1 + .13 * k, .5) for k in range(2)]
    a = T[10]; fsh(a); [R.golpe(p, a + .15 + .42 * k, .3) for k in range(3)]; pon(p, desliza(1200, 200, .25), a + 1.35, .35); R.golpe(p, a + 1.5, .8); pon(p, boing(210, .4), a + 1.5, .4)
    a = T[11]; fsh(a); grito(a + .5, 600, .5, .22); [pon(p, plop(r.uniform(400, 1100), .05), a + .25 + .045 * k, .3, r.uniform(-.8, .8)) for k in range(36)]; R.golpe(p, a + .85, .7)
    a = T[12]; fsh(a); [pon(p, S_.fil(S_.ruido(.08), [200, 1800], "band"), a + .12 + .3 * k + q, .5) for k in range(4) for q in (0, .1)]; [pon(p, vocecita(r.uniform(500, 900), .09, r, 1.2), a + .1 * k, .13, r.uniform(-.8, .8)) for k in range(12)]
    a = T[13] + .35; [pon(p, plop(r.uniform(300, 900), .07), a + .11 + 1.5 * ((k * .618) % 1), .75, r.uniform(-.8, .8)) for k in range(24)]; grito(a + .1, 550, .9, .18)
    a = T[14]; R.golpe(p, a, 1.2); pon(p, desliza(400, 80, .5), a, .4)
    a = T[15]; fsh(a); [pon(p, desliza(500 + 60 * k, 850 + 60 * k, .7), a + .2 * k, .10, (-1) ** k * .6) for k in range(8)]; [pon(p, campana(R.nota(m), .9), a + .3 * k, .16) for k, m in enumerate((69, 65, 62, 57, 53))]
    a = T[16]; pon(p, plop(300, .2), a, .9); pon(p, campana(R.nota(84), .8), a + .05, .25)
    a = T[17]; pon(p, soplo(2.1, 200, 2200, .5), a - .05, .75); grito(a + .1, 480, .9, .2); [pon(p, S_.fil(S_.ruido(.18), [900, 3500], "band"), a + .35 + .5 * k, .3) for k in range(4)]; R.golpe(p, a + .25, .7)
    a = T[18]; fsh(a); R.tada(p, a + .1, (67, 71, 74), .25); [pon(p, vocecita(850 - 40 * k, .2, r, 1.3), a + .2 + .25 * k, .22) for k in range(3)]; pon(p, plop(650, .15), T[19] + .06, 1.); pon(p, desliza(300, 1200, .4), T[19] + .08, .3)
    a = T[20]; [pon(p, campana(R.nota(m), .5), a + .09 * k, .22) for k, m in enumerate((72, 76, 79, 84, 88))]
    a = T[21]; fsh(a); [pon(p, tic(k % 2), a + .13 * k, .5) for k in range(9)]; [pon(p, tic(k % 2), T[22] + .06 * k, .5) for k in range(24)]; R.golpe(p, T[22], .7); pon(p, desliza(500, 90, 1.1), T[22], .3)
    a = T[23]; fsh(a); [pon(p, tic(True), a + .1 + .8 * (1 - (1 - k / 16) ** 1.6), .4) for k in range(16)]; pon(p, desliza(120, 900, .95), a, .35); a += .98; R.golpe(p, a, 1.3); R.tada(p, a, (72, 76, 79, 84, 88), .32); pon(p, plop(200, .3), a, .9)
    a = T[24]; pon(p, soplo(1.2, 3000, 300, .5), a + .1, .55); [pon(p, plop(700 - 170 * k, .15), a + .3 + .3 * k, .7) for k in range(3)]; R.golpe(p, a + 1.1, 1.)
    a = T[25]; fsh(a); pon(p, desliza(260, 120, .45), a + .1, .35); [pon(p, campana(900 + 60 * (k % 3), .12), t0, .45) for k, t0 in enumerate(x / 3.6 for x in range(math.ceil(T[26] * 3.6), int(T[27] * 3.6) + 1))]; [pon(p, plop(130, .1), t0, .8) for t0 in (x / 3.6 for x in range(math.ceil(T[26] * 3.6), int(T[27] * 3.6) + 1))]; [pon(p, tic(k % 2), T[26] + .09 * k, .3) for k in range(25)]
    a = T[27]; R.golpe(p, a, 1.1); pon(p, desliza(240, 90, .5), a + .3, .4)
    a = T[28]; fsh(a); [pon(p, campana(1700 if k % 2 else 1350, .06), a + .045 * k, .28) for k in range(14)]; grito(a + .3, 500, .4, .25)
    a = T[29]; [pon(p, tic(k % 2), a + .035 * k, .45) for k in range(14)]; R.golpe(p, a + .56, 1.); pon(p, campana(2100, .9), a + .6, .4); pon(p, campana(2600, .9), a + .66, .35)
    fsh(T[30]); nudillos(T[30] + .1, FIN - .03, .35)

if __name__ == "__main__": correr("abuela", cuadro, FIN, VEL, VOZ, efectos, calla=[(T[5] - .15, T[6] - .05), (T[9] + .72, T[9] + 1.2), (T[16] - .1, T[17] - .05), (T[23] + .8, T[23] + .98)])
