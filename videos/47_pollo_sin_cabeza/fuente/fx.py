TEMPO=1.2
#---
#---
paso=lambda a,n,d=.35,v=.12:[add(a+d*k,pop(260+60*(k%2)),v) for k in range(n)]
paso(.1,7);add(F[1],who(.7),.18);add(F[2]-.02,pop(700),.35);add(F[2]+.02,boom(),.3);add(F[3]+.1,ding(520),.1)
add(F[4]+.3,pop(500),.3);add(F[5],who(.5),.2);add(F[5]+.40,boom(.7),.5);add(F[5]+.41,pop(160),.5);[add(F[5]+.5+.09*k,pop(420+70*k),.12) for k in range(9)];paso(F[6]+.1,5)
add(F[7]+.2,ding(784),.12);add(F[7]+.5,ding(988),.10);add(F[8],pop(300),.3);[add(F[9]+.05+.571*k,click(),.35) for k in range(3)]
add(F[10],who(.8),.2);add(F[12],ding(1046),.2);add(F[12]+.02,pop(520),.3);paso(F[13]+.1,7,.3)
for k in range(3): add(F[16]-.3+.28*k,pop(230-30*k),.4);add(F[16]+.1+.28*k,soplo(.8),.10)
add(F[17]+.1,pop(380),.35);add(F[19]-.1,soplo(1.3),.25);add(F[19],boom(),.25);add(F[20]+.5,pop(520),.3);add(F[20]+1.6,pop(170),.4)
add(F[21]-.1,pop(440),.4);[add(F[21]+.2+.07*k,ding(700+40*k),.04) for k in range(12)];add(F[22]-.1,who(.5),.2);add(F[24]+.05,who(.45),.35);add(F[24]+.3,boom(.5),.35)
[add(F[25]+.33+.33*k,pop(620-60*k),.22) for k in range(6)];add(F[27]+.3,ding(880),.2);add(F[27]+.3,pop(400),.3)
[add(F[28]+.45*k,soplo(.4),.12) for k in range(3)];[add(F[29]+.35*k,boom(.25),.35) for k in range(8)];paso(F[30],8,.3,.14);add(F[31],ding(1175),.16)
[add(F[32]+.07*k,gota(500+500*rng.random()),.12) for k in range(14)];add(F[33]+.25,pop(190),.5);add(F[34]+.05,ding(1046),.18)
[add(F[35]+.1+.95*k,gota(620),.3) for k in range(3)];[add(F[35]+.45+.95*k,pop(210),.22) for k in range(3)]
add(F[37],click(),.4);[add(F[38]-.1+.07*k,pop(200+45*k),.15) for k in range(9)];add(F[38]+.45,boom(.6),.4)
[add(F[39]+.23*k,click(),.22) for k in range(9)];add(F[39],ding(988),.18);add(F[40],who(.8),.15);paso(F[41]+.1,5);add(F[43],pop(300),.25);add(F[44]-.05,pop(180),.45);add(DUR-.5,who(.45),.14)
