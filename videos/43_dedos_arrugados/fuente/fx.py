PAUSA={3:.45,8:.35,14:.4}
#---
for t in (0,.12,.3,.45,.7,.95): add(t+.02,gota(700+900*rng.random()),.12)
add(0,soplo(.5),.05);add(F[2]-.1,boom(),.22)
add(F[3]+.2,who(.5),.12);add(F[5]+.55,pop(180),.35);add(F[5]+.6,boom(.6),.12)
for k in range(12): add(F[6]+.4+k*.3,click(),.09)
add(F[8]-.3,soplo(.5),.06);[add(F[8]+.1*k,gota(700+900*rng.random()),.09) for k in range(6)]
add(F[9],ding(1046),.10);add(F[12]-.1,boom(),.2);add(F[13],who(.7),.18);add(F[14],who(1),.14);add(F[15],who(.8),.12)
add(F[16]+.5,ding(660),.09);add(F[19]-.03,click(),.5);add(F[19],boom(),.35);[add(F[19]+.05+.06*k,pop(500+60*k),.10) for k in range(14)]
add(F[20]+.2,who(.9),.16);[add(F[20]+.1*k,pop(700-30*k),.06) for k in range(9)];add(F[23]-.1,who(.6),.2);add(F[23]+.15,pop(140),.35)
add(F[25],pop(160),.4);add(F[25]+.02,boom(.6),.18);[add(F[26]+.1*k,pop(260),.07) for k in range(4)]
add(F[28]+.2,soplo(.5),.07);[add(F[28]+.5+k*.3,click(),.09) for k in range(8)]
[add(F[30]+.18*k,gota(800+800*rng.random()),.05) for k in range(16)];[add(F[31]+.02+.11*k,ding(f),.12) for k,f in enumerate((784,988,1175))]
add(DUR-.7,who(.5),.12)
