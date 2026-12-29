"""python alinea.py carpeta : corta la voz por silencios, la escucha con Whisper y le asigna las palabras del guion -> seg.json [[ini,fin,texto]]"""
import sherpa_onnx as s,wave,numpy as np,glob,re,sys,json,unicodedata,os
D=sys.argv[1];d=glob.glob('/tmp/w/asr/*')[0]
r=s.OfflineRecognizer.from_whisper(encoder=glob.glob(d+'/*encoder.int8.onnx')[0],decoder=glob.glob(d+'/*decoder.int8.onnx')[0],tokens=glob.glob(d+'/*tokens.txt')[0],language='es',num_threads=2)
w=wave.open(D+'/Iapetus.wav');R=w.getframerate();x=np.frombuffer(w.readframes(1<<30),np.int16)/32768.
h=int(.01*R);e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);on=e>10**(-38/20)
S=[];i=0
while i<len(on):
    if on[i]:
        j=i;gap=0;k=i
        while k<len(on) and gap<14:
            if on[k]: j=k;gap=0
            else: gap+=1
            k+=1
        S.append([i*.01,(j+1)*.01]);i=k
    else: i+=1
S=[a for a in S if a[1]-a[0]>.07]
nz=lambda t:re.sub('[^a-z0-9 ]','',''.join(c for c in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(c)!='Mn')).strip()
def asr(a,b):
    q=r.create_stream();q.accept_waveform(R,np.concatenate([np.zeros(R//4),x[int(max(0,a-.04)*R):int((b+.05)*R)],np.zeros(R//2)]).astype(np.float32));r.decode_stream(q);return nz(q.result.text)
H=[asr(*a) for a in S]
W=open(D+'/g.txt',encoding='utf-8').read().split();N=[nz(q) for q in W]
def lev(a,b):
    p=list(range(len(b)+1))
    for i,c in enumerate(a,1):
        q=[i]
        for j,f in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(c!=f)))
        p=q
    return p[-1]
n,m=len(S),len(W);tot=sum(b-a for a,b in S);cps=sum(len(q)+1 for q in N)/tot
C=np.full((n+1,m+1),1e9);C[0,0]=0;B={}
for i in range(n):
    for j in range(m):
        if C[i,j]>1e8: continue
        for k in range(j+1,min(m,j+16)+1):
            t=' '.join(N[j:k]);c=C[i,j]+lev(H[i],t)+1.2*abs(len(t)/cps-(S[i][1]-S[i][0]))*4-(1.5 if W[k-1][-1] in '.,?!:»' else 0)
            if c<C[i+1,k]: C[i+1,k]=c;B[i+1,k]=j
k=m;o=[]
for i in range(n,0,-1): j=B[i,k];o.append([round(max(0,S[i-1][0]-.04),2),round(S[i-1][1]+.06,2),' '.join(W[j:k]),H[i-1]]);k=j
o=o[::-1];json.dump(o,open(D+'/seg.json','w'),ensure_ascii=False,indent=0)
for q in o: print(q)
