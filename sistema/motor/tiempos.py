"""python k/tiempos.py NN : ubica las frases (cfg.json: pausa, cuenta) -> w.json y voz.wav"""
import wave,numpy as np,json,sys,os,re
D=sys.argv[1];seg=json.load(open(D+'/seg.json'));cfg=json.load(open(D+'/cfg.json')) if os.path.exists(D+'/cfg.json') else {}
w=wave.open(D+'/Iapetus.wav');R=w.getframerate();x=np.frombuffer(w.readframes(1<<30),np.int16).astype(float)/32768
pau=cfg.get('pausa',{});cu=cfg.get('cuenta',[]);n=len(seg);G=[0]*n
for i in range(1,n):
    g=max(0,seg[i][0]-seg[i-1][1]);s=seg[i-1][2];fin=s[-1] in '.?!' and not s.endswith('...')
    G[i]=pau.get(seg[i][2],min(g,.26 if fin else .30 if s.endswith('...') else .12))
def idx(s,d=0): return next(i for i in range(d,n) if seg[i][2]==s)
CU=[]
for a,b,N in cu:
    i=idx(a);j=idx(b,i+1);hab=sum(seg[k][1]-seg[k][0] for k in range(i+1,j));falta=N-hab;base=sum(G[i+1:j+1]);assert falta>0,(a,b,hab)
    if j==i+1: G[j]=falta
    else:
        for k in range(i+1,j+1): G[k]=falta*(G[k]+.12)/(base+.12*(j-i))
    CU.append((i,j))
rms=lambda c:np.sqrt(np.mean(c[np.abs(c)>.02]**2)) if (np.abs(c)>.02).any() else .1
V=rms(x);t=0;W=[];F=[];parts=[];ini=[]
for i,(a,b,s,_) in enumerate(seg):
    t+=G[i];c=x[int(a*R):int(b*R)].copy();c*=np.clip(V/rms(c),.75,1.4);f=int(.012*R);c[:f]*=np.linspace(0,1,f);c[-f:]*=np.linspace(1,0,f)
    parts.append((t,c));F.append(round(t,3));ws=s.split();L=[len(q)+1.5+2*(q[-1]==',') for q in ws];d=(b-a-.1)/sum(L);u=t+.04
    for q,l in zip(ws,L): W.append([round(u,3),round(u+l*d,3),q]);u+=l*d
    t+=b-a;ini.append(t)
DUR=round((t+cfg.get('cola',.5))*30)/30;y=np.zeros(int(DUR*R)+1)
for a,c in parts: i=int(a*R);c=c[:len(y)-i];y[i:i+len(c)]+=c
# subtítulos: hasta 34 letras, cortando en puntuación
S=[];g=[]
for q in W:
    if g and (len(' '.join(z[2] for z in g))+len(q[2])>34 or q[0]-g[-1][1]>.5 or (g[-1][2][-1] in '.?!:' )): S.append(g);g=[]
    g.append(q)
S.append(g)
o=wave.open(D+'/voz.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(R);o.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes())
json.dump(dict(w=W,f=F,d=DUR,s=S,cu=[[ini[i],F[j]] for i,j in CU]),open(D+'/w.json','w'),ensure_ascii=False);print(D,DUR,'cuentas',[(round(ini[i],2),F[j]) for i,j in CU])
