 if(m>=100&&m<=105){ float rz_; if(l.z>5.) rz_=sin(l.y*8.5+.8*sin(l.x*3.)); else if(l.y>.25&&abs(l.x)<.55) rz_=sin(abs(l.x)*17.+1.4)*1.3; else rz_=(abs(l.x)>.75&&l.y>-.7&&l.y<.35)?sin(l.y*15.):(l.x>1.4||l.y<-1.)?sin((l.y+l.x*.6)*8.):-1.; float r_=smoothstep(.35,.55,rz_); vec3 a=vec3(.95,.40,.05),b=vec3(.60,.15,.015);
  if(m==101){ a=vec3(.62,.86,1.); b=vec3(.45,.72,.95); EM=.55; } if(m==102){ a=vec3(1.,.66,.06); b=vec3(.85,.42,.02); br=2.4; hu=.3; EM=.18; } if(m==103){ a=vec3(.40,.43,.52); b=vec3(.17,.19,.27); } if(m==104){ a=vec3(.36,.18,.55); b=vec3(.16,.07,.30); } if(m==105){ a=mix(vec3(.80,.42,.10),vec3(.50,.20,.04),vn(l*9.)); b=a; hu=.2; } c=mix(a,b,r_); return true; }
 if(m==110){ c=vec3(.80,.92,.18); br=1.2; hu=.1; EM=.15; return true; } if(m==111){ c=vec3(.98,.66,.36); return true; } if(m==112){ c=vec3(1.,.85,.25); EM=.85; return true; }
 if(m==120){ vec2 g=l.xy/vec2(1.55,2.6); vec2 q=abs(fract(g)-.5); float w=smoothstep(.015,-.015,max(q.x-.33,q.y-.30)); float h=h1(vec3(floor(g),7.)); vec3 v=h>.62?vec3(1.,.76,.28):h>.3?vec3(.10,.42,.60):vec3(.07,.22,.42); v*=(q.x<.02||q.y<.02)?.45:1.; c=mix(vec3(.26,.17,.50),v,w); if(w>.5&&h>.62) EM=.45; return true; }
 if(m==121){ vec2 g=l.xz/vec2(9.,7.); vec2 q=abs(fract(g)-.5); float ca=smoothstep(.36,.38,max(q.x,q.y)); float li=step(.485,max(q.x,q.y))*step(.5,fract((q.x>q.y?l.z:l.x)*.6)); c=mix(vec3(.30,.55,.25)*(.6+.8*h1(vec3(floor(l.xz/1.7),1.))),mix(vec3(.17,.17,.24),vec3(.95,.8,.3),li),ca); return true; }
 if(m==122){ c=mix(vec3(.42,.78,1.),vec3(.10,.36,.82),smoothstep(-1.,8.,l.y)); EM=.6; return true; }
 if(m==123){ c=vec3(.15,.15,.21); if(abs(l.z-.25)<.09&&fract(l.x*.33)<.55) c=vec3(.95,.82,.35); return true; }
 if(m==124){ c=mix(vec3(.96,.82,.42),vec3(.90,.70,.28),vn(l*3.)); hu=.6; br=.8; return true; }
 if(m==125){ c=mix(vec3(.10,.06,.26),vec3(.03,.03,.12),smoothstep(0.,7.,l.y)); EM=.6; vec2 g=l.xy*1.6; float h=h1(vec3(floor(g),3.)); if(h>.72&&length(fract(g)-.5)<.10) c=vec3(1.,.95,.7); return true; }
 if(m==126){ c=vec3(1.,.95,.72)*(.75+.25*vn(l*3.)); EM=.7; return true; }
 if(m==127){ c=mix(vec3(.96,.72,.12),vec3(.90,.58,.05),vn(l*3.)); return true; }
 if(m==128){ c=vec3(.40,.40,.48); if(fract(l.x*.55)<.03||fract(l.z*.55)<.03) c*=.45; return true; }
