TEMPO=1.15
#---
#---
splat=lambda a,g=.4:(add(a,gota(190),g),add(a+.01,pop(150),g*.7))
add(0,soplo(1.0),.12);splat(.37,.5);[splat(.9+.27*k+.1*rng.random(),.13) for k in range(9)];add(F[3],pop(240),.35);add(F[4],boom(.5),.2);add(F[5]-.05,who(.7),.2);add(F[5]+.3,ding(1175),.16)
[add(F[6]+.13*k,gota(500+600*rng.random()),.09) for k in range(13)];splat(F[7]+.34,.6);add(F[7]+.36,boom(.6),.3)
add(F[8],pop(330),.25);add(F[9]-.15,who(1.1),.3);add(F[9]+.2,ding(660),.12);add(F[10],boom(1.4),.45);add(F[10]+.45,boom(1.0),.35);add(F[11]-.05,pop(170),.4);add(F[11]+.4,ding(1046),.16)
add(F[12],boom(.8),.18);add(F[13],pop(260),.2);add(F[14]+.28,gota(300),.45);[add(F[14]+.45+.19*k,click(),.3) for k in range(5)];add(F[16],pop(520),.35);add(F[17],pop(440),.35)
add(F[18]-.05,who(.7),.3);add(F[19],ding(988),.2);add(F[20],pop(360),.4);add(F[21],pop(420),.4);add(F[22],pop(500),.25);add(F[23]-.05,boom(),.4);add(F[23],pop(170),.4)
add(F[24]+.2,who(.8),.15);add(F[25]-.1,soplo(2.4),.35);[add(F[25]+.3*k,who(.4),.12) for k in range(8)]
add(F[27]-.05,boom(),.5);[add(F[27]+.3*k,soplo(.25),.25) for k in range(4)];add(F[28],ding(740),.14);[add(F[28]+.4*k,gota(240),.16) for k in range(3)]
[add(F[29]+.26*k,soplo(.22),.24) for k in range(10)];add(F[30]+.3,rugido(1.2),.30);add(F[31]-.03,pop(130),.5);[splat(F[31]+.07*k,.22) for k in range(12)];add(F[32]+.05,who(.4),.25)
[splat(F[33]+.1+.08*k,.2) for k in range(8)];[splat(F[34]+.10*k,.22) for k in range(10)];add(F[35],soplo(1.5),.3);[splat(F[36]+.13*k,.18) for k in range(6)]
add(F[37],boom(.5),.4);add(F[37]+.02,pop(150),.3);add(F[38]+.1,ding(880),.18);add(F[39]+.1,pop(460),.3);add(F[41]+.15,pop(170),.45);[add(F[41]+.4+.2*k,rugido(.4),.12) for k in range(3)]
add(F[42]-.03,boom(),.5);splat(F[42],.5);add(DUR-.55,who(.5),.14)
