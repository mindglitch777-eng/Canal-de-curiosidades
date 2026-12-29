"""python mezcla.py carpeta : ubica las frases, suma música y los efectos de NN/fx.py -> mix.wav y w.json"""
import wave,numpy as np,json,sys,os,subprocess
D=sys.argv[1];seg=json.load(open(D+'/seg.json'));cfg={}
exec(open(D+'/fx.py',encoding='utf-8').read().split('#---')[0],cfg)
tempo=cfg.get('TEMPO',1);src=D+'/Iapetus.wav'
if tempo!=1: subprocess.check_call(['ffmpeg','-v','error','-y','-i',src,'-af',f'atempo={tempo}',D+'/voz_t.wav']);src=D+'/voz_t.wav'
w=wave.open(src);R=w.getframerate();x=np.frombuffer(w.readframes(1<<30),np.int16).astype(float)/32768
F=[];W=[];t=0;parts=[];pausa=cfg.get('PAUSA',{})
rms=lambda c:np.sqrt(np.mean(c[np.abs(c)>.02]**2)) if (np.abs(c)>.02).any() else .1
G=rms(x)
for i,(a,b,s,_) in enumerate(seg):
    a/=tempo;b/=tempo
    if i:
        g=a-seg[i-1][1]/tempo;fin=seg[i-1][2][-1] in '.?!'and not seg[i-1][2].endswith('...')
        t+=pausa.get(i,min(max(g,0),.27 if fin else .16))
    c=x[int(a*R):int(b*R)].copy();c*=np.clip(G/rms(c),.75,1.4);f=int(.012*R);c[:f]*=np.linspace(0,1,f);c[-f:]*=np.linspace(1,0,f)
    parts.append((t,c));F.append(round(t,3));ws=s.split();L=[len(q)+1.5+2*(q[-1]==',') for q in ws];d=(b-a-.1)/sum(L);u=t+.04
    for q,l in zip(ws,L): W.append([round(u,3),round(u+l*d,3),q]);u+=l*d
    t+=b-a
DUR=round((t+cfg.get('COLA',.35))*30)/30;n=int(DUR*R);y=np.zeros(n)
for a,c in parts: i=int(a*R);c=c[:n-i];y[i:i+len(c)]+=c
T=np.arange(n)/R;rng=np.random.default_rng(3);fx=np.zeros(n)
def add(t,s,g):
    if t<0 or t>=DUR: return
    i=int(t*R);s=s[:n-i];fx[i:i+len(s)]+=s*g
ax=lambda d:np.arange(int(d*R))/R
def ruido(k,m=400): s=np.cumsum(rng.normal(size=k));s-=np.convolve(s,np.ones(m)/m,'same');return s/(abs(s).max()+1e-9)
def pop(f): u=ax(.07);return np.sin(2*np.pi*(f*u+f*5*u*u))*np.exp(-u*55)
def who(d): k=int(d*R);return ruido(k)*np.sin(np.pi*np.linspace(0,1,k))**2
def boom(d=1): u=ax(d);return (ruido(len(u),900)*1.1+np.sin(2*np.pi*(42*u-3*np.exp(-u*9))))*np.exp(-u*4)*np.minimum(1,u*200)
def ding(f): u=ax(.7);return (np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.76*u))*np.exp(-u*7)
def gota(f=900): u=ax(.12);return np.sin(2*np.pi*(f*u+f*4*u*u))*np.exp(-u*30)
def rugido(d): u=ax(d);f=70+25*np.sin(2*np.pi*2.3*u)+12*np.sin(2*np.pi*5.1*u);s=np.sin(2*np.pi*np.cumsum(f)/R);return np.tanh(3*s*(.6+.4*np.sin(2*np.pi*17*u)))*np.sin(np.pi*u/d)**.6*(.6+.4*np.sin(2*np.pi*3.1*u+1))
def soplo(d): k=int(d*R);s=rng.normal(size=k);s=np.convolve(s,np.ones(6)/6,'same');return s*np.sin(np.pi*np.linspace(0,1,k))**.8
def click(): u=ax(.03);return rng.normal(size=len(u))*np.exp(-u*200)
def barrer(d): k=int(d*R);s=rng.normal(size=k);s-=np.convolve(s,np.ones(8)/8,'same');return s*np.sin(np.pi*np.linspace(0,1,k))**2
exec(open(D+'/fx.py',encoding='utf-8').read())
lp=T*2*np.pi/DUR;q=lambda f:np.round(f*DUR)/DUR
pad=sum(np.sin(2*np.pi*q(f)*T+p)*(1+.4*np.sin(6*lp+p)) for f,p in((73.42,0),(110,1),(146.8,2),(174.6,3)))*.011
bt=np.zeros(n);sil=cfg.get('SILENCIO',[])
for k in range(int(DUR*2)):
    if any(F[a]-.05<=k*.5<F[b] for a,b in sil): continue
    i=int(k*.5*R);m=min(int(.2*R),n-i);u=np.arange(m)/R;bt[i:i+m]+=np.sin(2*np.pi*(52*u+3*np.exp(-u*30)*-.3))*np.exp(-u*18)*.10
    if k%2: m=min(int(.04*R),n-i);bt[i:i+m]+=rng.normal(size=m)*np.exp(-np.arange(m)/R*120)*.018
en=np.convolve(np.abs(y),np.ones(2400)/2400,'same');duck=1-.45*np.clip(en/.05,0,1)
z=np.tanh((y/abs(y).max()*.8+(fx+pad+bt)*duck)*1.1)*.9
o=wave.open(D+"/mix.wav","w");o.setnchannels(1);o.setsampwidth(2);o.setframerate(R);o.writeframes((z*32000).astype(np.int16).tobytes())
json.dump(dict(w=W,f=F,d=DUR),open(D+"/w.json","w"),ensure_ascii=False)
print(D,DUR);[print(i,f,s[2]) for i,(f,s) in enumerate(zip(F,seg))]
