"""python k/mezcla.py NN : voz + música + efectos sacados de lo que pasa en pantalla (ev.json, nt.json, cfg.fx) -> mix.wav"""
import wave,numpy as np,json,sys,os,re,unicodedata
D=sys.argv[1];J=json.load(open(D+'/w.json'));cfg=json.load(open(D+'/cfg.json')) if os.path.exists(D+'/cfg.json') else {}
w=wave.open(D+'/voz.wav');R=w.getframerate();y=np.frombuffer(w.readframes(1<<30),np.int16).astype(float)/32768;n=len(y);DUR=n/R;T=np.arange(n)/R
rng=np.random.default_rng(int(re.sub(r'\D','',D) or 1));fx=np.zeros(n)
def add(t,s,g):
    if t<0: s=s[int(-t*R):];t=0
    i=int(t*R)
    if i<n: s=s[:n-i];fx[i:i+len(s)]+=s*g
ax=lambda d:np.arange(int(d*R))/R
def lp(s,m): return np.convolve(s,np.ones(m)/m,'same')
def who(d=.4,m=5): k=int(d*R);s=rng.normal(size=k);s=lp(s,m)-lp(s,m*7);return s/abs(s).max()*np.sin(np.pi*np.linspace(0,1,k)**.7)**2
def pop(f=420): u=ax(.09);return np.sin(2*np.pi*(f*u+f*4*u*u))*np.exp(-u*42)
def boom(d=.9): u=ax(d);s=lp(rng.normal(size=len(u)),24);return (s/abs(s).max()*.5*np.exp(-u*14)+np.sin(2*np.pi*(46*u-3.2*np.exp(-u*16))))*np.exp(-u*4.6)*np.minimum(1,u*400)
def ding(f=880,d=.9): u=ax(d);return (np.sin(2*np.pi*f*u)+.45*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*9)+.2*np.sin(2*np.pi*f*5.4*u)*np.exp(-u*18))*np.exp(-u*6)
def tic(f=1500): u=ax(.05);return np.sin(2*np.pi*f*u)*np.exp(-u*110)+.3*rng.normal(size=len(u))*np.exp(-u*260)
def gota(f=700): u=ax(.14);return np.sin(2*np.pi*(f*u+f*3.4*u*u))*np.exp(-u*26)
def subida(d=.6): u=ax(d);k=u/d;s=lp(rng.normal(size=len(u)),4);return (s/abs(s).max()*.5+.4*np.sin(2*np.pi*(120*u+260*u*u/d)))*k**2.2
def crac(): u=ax(.12);s=rng.normal(size=len(u))*np.exp(-u*70);s[int(.028*R):]+=.8*rng.normal(size=len(u)-int(.028*R))*np.exp(-u[:len(u)-int(.028*R)]*90);return s
def rugido(d=1.4): u=ax(d);f=68+24*np.sin(2*np.pi*2.3*u)+12*np.sin(2*np.pi*5.1*u);s=np.sin(2*np.pi*np.cumsum(f)/R);return np.tanh(3*s*(.6+.4*np.sin(2*np.pi*17*u)))*np.sin(np.pi*u/d)**.6*(.6+.4*np.sin(2*np.pi*3.1*u+1))
def chispa(d=.3): u=ax(d);s=rng.normal(size=len(u));s-=lp(s,5);return s*np.exp(-u*16)*(np.sin(2*np.pi*70*u)>-.2)
def soplo(d=1): k=int(d*R);s=lp(rng.normal(size=k),6);return s/abs(s).max()*np.sin(np.pi*np.linspace(0,1,k))**.8
def lat(): u=ax(.5);return np.sin(2*np.pi*(52*u-1.5*np.exp(-u*30)))*np.exp(-u*16)+np.concatenate([np.zeros(int(.18*R)),.7*(np.sin(2*np.pi*48*u)*np.exp(-u*18))])[:len(u)]
def mal(): u=ax(.32);return np.tanh(3*np.sin(2*np.pi*(150-60*u)*u))*np.exp(-u*7)
def plop(): u=ax(.25);return np.sin(2*np.pi*(520*u-700*u*u))*np.exp(-u*18)
def barrer(d=.5): k=int(d*R);s=rng.normal(size=k);s-=lp(s,8);return s/abs(s).max()*np.sin(np.pi*np.linspace(0,1,k))**2
def acorde(*f): return sum(np.pad(ding(q,.8),(int(i*.07*R),int((3-i)*.07*R)))[:int(1.1*R)] for i,q in enumerate(f[:4]))
def bien(): return acorde(784,988,1175)
for t,tr,dn,_ in json.load(open(D+'/ev.json')):
    if t<.05: add(0,boom(.8),.20);add(0,who(.35),.13);continue
    if tr=='flash': add(t-.42,subida(.42),.10);add(t,boom(),.26)
    elif tr in('barrido','sube'): add(t-.06,who(.36,4),.20)
    elif tr=='corte': add(t-.05,who(.22,7),.10);add(t,pop(150),.12)
    if dn: 
        pass
E2=json.load(open(D+'/ev.json'))
for i,q in enumerate(E2):
    if q[2] and i+1<len(E2): add(E2[i+1][0]-.5,subida(.5),.13);add(E2[i+1][0],boom(.6),.13)
if os.path.exists(D+'/nt.json'):
    for k,g in json.load(open(D+'/nt.json')).items():
        q,t=k.split('|');t=float(t);add(t,{'pop':lambda:pop(rng.choice([360,430,520])),'sello':lambda:boom(.35)+np.pad(tic(300),(0,int(.35*R)-len(tic(300)))),'mal':mal,'bien':bien,'aro':lambda:who(.3,3),'crac':crac,'chispa':chispa,'gota':gota,'plop':plop,'latido':lat,'boom':boom}[q](),{'pop':.17,'sello':.26,'mal':.13,'bien':.07,'aro':.11,'crac':.4,'chispa':.28,'gota':.13,'plop':.3,'latido':.35,'boom':.3}[q]*g)
lim=lambda s:re.sub('[^a-z0-9 ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).strip()
LW=[lim(q[2]) for q in J['w']]
for s,nom,g,*r in cfg.get('fx',[]):
    q=lim(s).split();i=next((i for i in range(len(LW)) if LW[i:i+len(q)]==q),None);assert i is not None,s
    add(J['w'][i][0]+(r[0] if r else 0),globals()[nom](*r[1:]),g)
for a,b in J.get('cu',[]):
    N=round(b-a)
    for k in range(N): add(b-N+k,tic(1500 if N-k>3 else 2100),.10 if N-k>3 else .20);add(b-N+k,lat(),.10 if N-k>3 else .22)
    add(b,ding(1175),.13);add(b,boom(),.2)
# música: arpegio en re menor con bajo que late; sube en la segunda mitad
bt=60/104;mus=np.zeros(n);PR=[(146.83,174.61,220,293.66),(116.54,146.83,174.61,233.08),(130.81,164.81,196,261.63),(110,146.83,164.81,220)];k=0;t=0
while t<DUR:
    ac=PR[(k//16)%4];q=[0,2,1,3,2,1,3,2][k%8];f=ac[q]*2;u=ax(.34);i=int(t*R);niv=mix=.6+.4*min(1,max(0,(t/DUR-.55)*6))
    s=(np.sin(2*np.pi*f*u)+.35*np.sin(4*np.pi*f*u)+.12*np.sin(6*np.pi*f*u))*np.exp(-u*11)*.030*niv;s=s[:n-i];mus[i:i+len(s)]+=s
    if k%4==0: u=ax(.3);s=np.sin(2*np.pi*(50*u-2.2*np.exp(-u*32)))*np.exp(-u*11)*.12;s=s[:n-i];mus[i:i+len(s)]+=s
    if k%4==2: u=ax(.06);s=rng.normal(size=len(u))*np.exp(-u*90)*.016*niv;s=s[:n-i];mus[i:i+len(s)]+=s
    if k%16==0:
        u=ax(bt*8.2);e=np.sin(np.pi*np.clip(u/u[-1],0,1))**.5;s=sum(np.sin(2*np.pi*f*u*d+p) for f in ac[:3] for d,p in((1,0),(1.004,1)))*e*.0075;s=s[:n-i];mus[i:i+len(s)]+=s
    k+=1;t+=bt/2
en=lp(np.abs(y),2400);duck=1-.5*np.clip(en/.05,0,1)
z=np.tanh((y/abs(y).max()*.82+fx*(1-.35*np.clip(en/.05,0,1))+mus*duck)*1.1)*.9
f=int(.25*R);z[-f:]*=np.linspace(1,0,f)
o=wave.open(D+'/mix.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(R);o.writeframes((z*32000).astype(np.int16).tobytes());print(D,'mezcla',round(DUR,2))
