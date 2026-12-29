TEMPO=1.08
#---
add(0,rugido(1.3),.30);add(.12,who(.5),.08);add(F[1]+.1,pop(420),.15);add(F[2]-.1,boom(),.22);add(F[2]+.35,pop(200),.2);add(F[2]+.1,rugido(1.2),.12)
add(F[3]+.2,who(.5),.12);add(F[4],pop(300),.25);add(F[4]+.12,pop(110),.35)
add(F[5],pop(420),.15);add(F[6]-.42,pop(170),.35);add(F[6]+.1,pop(240),.2);add(F[6]+.35,rugido(1.3),.24)
[add(F[7]+.1+.07*k,gota(500+90*(k%7)),.07) for k in range(12)];add(F[9],who(1.2),.2);add(F[9]+.1,rugido(1.2),.12)
add(F[10],who(.9),.28);add(F[10]+.72,boom(),.3);add(F[11],who(1),.12);[add(F[12]+.1*k,gota(300+60*k),.07) for k in range(7)]
[add(F[13]+.07*k,pop(500+40*(k%9)),.07) for k in range(14)];[add(F[14]+.1+.12*k,pop(260+40*k),.16) for k in range(5)]
add(F[15]+.8,boom(1.2),.2);add(F[16],boom(1.4),.35);add(F[16],rugido(2.2),.14);add(F[18],rugido(1.3),.2);add(F[18],who(1.4),.2);add(F[19],who(1.6),.3);add(F[20],rugido(1.7),.15);[add(F[19]+.09*k,pop(300+rng.random()*500),.06) for k in range(22)]
add(F[22]-.15,pop(300),.35);add(F[22],boom(.7),.25);[add(F[22]+.24*k,barrer(.24),.16) for k in range(4)]
add(F[23],rugido(.9),.28);add(F[24]+.6,rugido(1.1),.2);add(F[25]+.4,rugido(1.3),.24);[add(F[24]+.11*k,gota(400+300*rng.random()),.05) for k in range(20)]
add(F[27]-.1,rugido(.95),.36);add(F[27]-.05,boom(),.2)
add(F[28],who(.4),.15);add(F[28]+.4,pop(300),.25);add(F[28]+.78,pop(140),.35);[add(F[29]+.15+.07*k,pop(200+rng.random()*200),.08) for k in range(10)];add(F[29]+.05,pop(110),.3)
[add(F[31]+.3*k,click(),.13) for k in range(5)];add(F[31]-.1,pop(150),.3)
add(F[32]+1.72,rugido(1.5),.38);add(F[34]+.05,ding(988),.14);[add(F[34]+.1+.22*k,barrer(.22),.11) for k in range(4)]
