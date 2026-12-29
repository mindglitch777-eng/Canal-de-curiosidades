TEMPO=1.15
#---
#---
tic=lambda a,n,d=.5,g=.3:[add(a+d*k,click(),g) for k in range(n)]
alas=lambda a,n,d=.07,g=.12:[add(a+d*k,soplo(.09),g) for k in range(n)]
add(0,boom(.8),.3);[add(.3+.23*k,gota(900+500*rng.random()),.06) for k in range(12)];add(F[2]-.2,pop(300),.4);add(F[3]-.1,who(.9),.25);add(F[4]+.2,boom(.5),.25)
add(F[5],ding(660),.15);add(F[5],pop(330),.25);add(F[7],who(1.1),.3);add(F[8]-.05,pop(420),.3);add(F[9]+.35,boom(.5),.5);add(F[9]+.36,pop(160),.4)
for k in(10,12): add(F[k],pop(480),.35);add(F[k+1],pop(170),.45)
add(F[14]+.3,gota(420),.35);[add(F[14]+.4+.08*k,click(),.2) for k in range(9)];add(F[16],pop(380),.35);[add(F[17]+.07*k,gota(700+30*k),.08) for k in range(15)]
add(F[18]-.05,boom(),.5);alas(F[18],22,.07,.16);add(F[19]+.02,pop(300),.35);add(F[20],soplo(1.0),.25);[add(F[20]+.3*k,ding(1500+150*k),.05) for k in range(4)]
add(F[21]+.38,boom(.3),.45);tic(F[21]+.5,5,.24);add(F[22]-.05,rugido(1.5),.2);add(F[22]+.3,who(1.1),.25);add(F[23],pop(220),.45);alas(F[23],34,.075,.14)
add(F[25],who(.6),.2);tic(F[26],5,.2,.4);add(F[27]-.03,boom(1.2),.7);add(F[27],soplo(.9),.4)
add(F[28],pop(330),.3);add(F[28]+.05,ding(784),.12);add(F[29]+.9,rugido(.6),.12);alas(F[29]+1.4,24,.07,.16);add(F[31],pop(260),.4);tic(F[31]+.1,4,.2,.35)
add(F[32],who(.8),.2);tic(F[33],4,.35,.35);add(F[34]+.1,pop(170),.45);add(F[34]+.1,ding(400),.15);add(F[35]-.02,boom(1.2),.75);add(F[35],soplo(1.0),.4);add(F[36]+.13,boom(.9),.7);add(F[36]+.2,soplo(1.3),.35)
add(F[38],pop(420),.35);add(F[39],pop(300),.45);add(F[39]+.02,ding(988),.18);[add(F[40]+.06*k,click(),.2) for k in range(24)];add(F[40]+1.3,ding(1318),.18);add(F[41]+.45,boom(.6),.6);add(F[41]+.46,pop(150),.4)
[add(F[42]+.05+.09*k,ding([784,988,1175,1568][k%4]),.09) for k in range(12)];add(F[43],pop(420),.3);add(F[44],pop(170),.45);alas(F[44]+.2,12,.08,.1);add(DUR-.45,who(.42),.14)
