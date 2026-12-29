import wave,numpy as np,json
w=wave.open("Iapetus.wav");x=np.frombuffer(w.readframes(1<<30),np.int16).astype(float)/32768;R=24000;D=43.0
S=[(.24,1.95,0,"¿Por qué la puerta te da una patada?"),(2.70,3.66,1.95,"No es la puerta."),(4.12,4.73,3.05,"Eres tú."),(5.17,6.22,3.85,"Al caminar,"),(6.38,8.35,4.97,"tus zapatos le roban electrones al piso."),(8.82,10.32,7.1,"Miles de millones."),(10.41,11.42,8.8,"Y entre ellos..."),(11.76,12.51,9.95,"se odian."),(13.0,15.7,10.9,"Se empujan hasta tu piel, buscando por dónde escapar."),(16.17,17.88,13.8,"Pero el aire seco no los deja salir."),(18.31,18.66,15.7,"Y tú"),(18.97,19.84,16.15,"te sigues cargando."),(20.6,21.42,17.25,"Mil voltios."),(21.73,22.39,18.2,"Diez mil."),(22.56,23.24,18.98,"Veinte mil."),(23.44,25.32,19.8,"¡Cien veces más que un enchufe!"),(25.93,28.05,22.0,"Hasta que acercas el dedo a algo de metal."),(28.44,29.55,24.25,"Y saltan todos juntos."),(30.3,30.64,26.0,"Eso"),(31.16,31.77,26.5,"es un rayo."),(32.18,32.9,27.3,"En miniatura."),(33.15,33.87,28.2,"Y ese"),(34.11,34.51,29.0,"\"tac\"..."),(35.04,35.7,29.65,"es su trueno."),(36.37,37.02,30.75,"No te mata,"),(37.07,38.45,31.45,"porque trae poquísima energía."),(38.7,40.84,32.95,"Se acaba en una millonésima de segundo."),(41.58,42.35,35.4,"¿Quieres que no duela?"),(42.84,44.08,36.4,"Toca primero con una llave."),(44.44,44.92,37.85,"El rayo"),(44.95,45.7,38.36,"le cae a la llave,"),(45.92,46.52,39.2,"no a tu dedo."),(47.05,47.75,40.1,"Y recuerda:"),(48.17,48.68,40.95,"la patada..."),(49.17,50.18,41.65,"se la das tú a la puerta.")]
n=int(D*R);y=np.zeros(n);W=[]
g=np.sqrt(np.mean(x[np.abs(x)>.02]**2))
for a,b,t,s in S:
    c=x[int(a*R):int(b*R)].copy();q=np.sqrt(np.mean(c[np.abs(c)>.02]**2));c*=np.clip(g/q,.75,1.4)
    f=int(.012*R);c[:f]*=np.linspace(0,1,f);c[-f:]*=np.linspace(1,0,f);i=int(t*R);c=c[:n-i];y[i:i+len(c)]+=c
    ws=s.split();L=[len(q)+1.5+2*(q[-1]==',') for q in ws];d=(b-a-.1)/sum(L);u=t+.04
    for q,l in zip(ws,L): W.append([round(u,3),round(u+l*d,3),q]);u+=l*d
T=np.arange(n)/R;rng=np.random.default_rng(3);fx=np.zeros(n)
def add(t,s,g):
    i=int(t*R);s=s[:n-i];fx[i:i+len(s)]+=s*g
def zap(d):
    k=int(d*R);u=np.arange(k)/R;s=rng.normal(size=k)*(rng.random(k)>.55);s*=np.exp(-u*9)*(.5+.5*np.sign(np.sin(2*np.pi*(90+30*np.sin(60*u))*u)));return s+np.sin(2*np.pi*55*u)*np.exp(-u*10)*1.6
def pop(f):
    k=int(.07*R);u=np.arange(k)/R;return np.sin(2*np.pi*(f*u+f*5*u*u))*np.exp(-u*55)
def who(d):
    k=int(d*R);u=np.linspace(0,1,k);s=np.cumsum(rng.normal(size=k));s-=np.convolve(s,np.ones(400)/400,'same');s/=abs(s).max();return s*np.sin(np.pi*u)**2
def boom(d):
    k=int(d*R);u=np.arange(k)/R;s=np.cumsum(rng.normal(size=k));s-=np.convolve(s,np.ones(900)/900,'same');s/=abs(s).max();return (s*1.3+np.sin(2*np.pi*(38*u+2*np.exp(-u*9)*-1.5)))*np.exp(-u*3)*np.minimum(1,u*200)
def bzz(d):
    k=int(d*R);u=np.arange(k)/R;return np.sign(np.sin(2*np.pi*100*u))*(rng.random(k)>.4)*np.sin(np.pi*u/d)
def ding(f):
    k=int(.7*R);u=np.arange(k)/R;return (np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.76*u))*np.exp(-u*7)
add(.03,zap(.5),.22);add(25.35,zap(.6),.32);add(26.5,zap(.6),.2);add(28.98,zap(.12),.3);add(29.62,boom(1.1),.26);add(38.3,zap(.4),.24);add(41.95,zap(.3),.1)
add(3.05,pop(500),.2);add(38.62,ding(1900),.07);add(36.45,ding(2400),.05)
for t in (1.75,3.55,8.5,13.5,17.0,21.75,25.85,27.1,28.0,30.4,35.1,39.8): add(t,who(.4),.15)
for k in range(48): add(4.95+k*.07+rng.random()*.03,pop(600+16*k+rng.random()*200),.05)
for k in range(26): add(9.9+k*.14+rng.random()*.06,pop(300+rng.random()*250),.055)
for k in range(12): add(13.9+k*.25,pop(230),.07)
for t,f in((17.25,440),(18.2,660),(18.98,990)): add(t,pop(f),.16);add(t,bzz(.5),.012)
add(19.8,bzz(1.6),.022)
r=np.clip((T-22)/3.3,0,1)*(T<25.35);fx+=np.sin(2*np.pi*np.cumsum(80+420*r**2)/R)*r**2*.06
r=np.clip((T-17)/4.6,0,1)*(T<21.7);fx+=np.sin(2*np.pi*np.cumsum(110+300*r)/R)*r*.018
lp=T*2*np.pi/D
pad=sum(np.sin(2*np.pi*np.round(f*D)/D*T+p)*(1+.4*np.sin(6*lp+p)) for f,p in((73.42,0),(110,1),(146.8,2),(174.6,3)))*.011
bt=np.zeros(n)
for k in range(86):
    if 25.3<k*.5<30.6: continue
    i=int(k*.5*R);m=min(int(.2*R),n-i);u=np.arange(m)/R;bt[i:i+m]+=np.sin(2*np.pi*(52*u+3*np.exp(-u*30)*-.3))*np.exp(-u*18)*.10
    if k%2:
        m=min(int(.04*R),n-i);bt[i:i+m]+=rng.normal(size=m)*np.exp(-np.arange(m)/R*120)*.018
en=np.convolve(np.abs(y),np.ones(2400)/2400,'same');duck=1-.45*np.clip(en/.05,0,1)
z=y/abs(y).max()*.8+(fx+pad+bt)*duck;z=np.tanh(z*1.1)*.9
o=wave.open("mix.wav","w");o.setnchannels(1);o.setsampwidth(2);o.setframerate(R);o.writeframes((z*32000).astype(np.int16).tobytes())
json.dump(W,open("w.json","w"),ensure_ascii=False)
