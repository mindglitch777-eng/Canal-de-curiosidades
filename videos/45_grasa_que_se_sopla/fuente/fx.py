#---
add(.3,who(1.1),.2);[add(.38+.07*k,pop(700-32*k),.10) for k in range(14)];add(1.38,ding(880),.12)
add(F[1],pop(220),.2);add(F[1]+.25,pop(330),.22);add(F[2]-.1,boom(),.22)
add(F[3],who(.6),.2);[add(F[3]+rng.random()*1.1,click(),.12) for k in range(30)];add(F[4]-.12,pop(170),.4);add(F[4]+.2,soplo(.7),.06)
add(F[5]+.55,pop(480),.4);add(F[5]+.57,boom(.6),.2);add(F[5]+1.15,pop(170),.35)
[add(F[6]+.09*k,gota(700+700*rng.random()),.09) for k in range(12)];[add(F[7]+.5+.11*k,gota(380+30*k),.14) for k in range(8)];add(F[9]+.12,pop(200),.3)
add(F[10],boom(),.35);add(F[10]+.05,pop(160),.35);add(F[11]+.25,pop(420),.35);add(F[12],who(.9),.18);add(F[13],who(1),.28);add(F[13]+.05,boom(.8),.18)
for k in range(12): add(F[13]+.2+k*.72,boom(.4),.10);add(F[13]+.36+k*.72,boom(.3),.07)
add(F[14]+.35,pop(300),.45);add(F[14]+.36,boom(.6),.25);[add(F[14]+.4+.05*k,pop(500+50*k),.08) for k in range(12)]
[add(F[15]+.6+.06*k,ding(600+45*k),.05) for k in range(16)];add(F[17]+.35,ding(1046),.14);add(F[18],who(.9),.25);add(F[19]-.1,soplo(1.1),.10)
add(F[20]-.12,soplo(1.6),.28);add(F[20]-.1,boom(),.28);add(F[21]+.4,soplo(1.8),.18);add(F[22]+.6,ding(988),.14);add(F[22]+.7,soplo(.9),.12)
[add(F[23]+.24*k,soplo(.2),.16) for k in range(7)];add(F[24]+.55,pop(170),.35);[add(F[25]+.16*k,ding(1300+200*(k%3)),.05) for k in range(8)]
[add(F[26]+.175*k,boom(.18),.13) for k in range(8)];add(F[27]+.7,pop(420),.22);add(F[29]-.15,soplo(1.5),.26);add(F[29]+.6,pop(150),.4);add(DUR-.5,who(.45),.14)
