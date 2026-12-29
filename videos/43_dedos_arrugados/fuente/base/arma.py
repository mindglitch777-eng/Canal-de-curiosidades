"""python arma.py : base/base.js + NN/escena.js -> NN/p.html"""
import sys,re
src=open('/tmp/w/p.html',encoding='utf-8').read()
i=src.index('const ZA=.03');s=src[:i]
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
r("function sdf(P,x,y,z,k){","let EX=null;function sdf(P,x,y,z,k){const d=sdf0(P,x,y,z,k);return EX&&d<.03?d+EX(x,y,z):d}\nfunction sdf0(P,x,y,z,k){")
r("function mesh(P,b0,b1,s){","function mesh(P,b0,b1,s,geo=geo0,k=.06){")
r("const geo=new T.BufferGeometry();","const geo0=new T.BufferGeometry(),geo=geo0;")
r("F=new Float32Array(n).fill(9),k=.06,id","F=new Float32Array(n).fill(9),id")
r("tp:{value:V(0,0,0)}};","tp:{value:V(0,0,0)},op:{value:.62},tn:{value:new T.Color(1,1,1)}};")
r("uniform float g,cr;uniform vec3 tp;varying","uniform float g,cr,op;uniform vec3 tp,tn;varying")
r("gl_FragColor=vec4(c,mix(.62,.97,r));","gl_FragColor=vec4(c*tn,mix(op,.97,r));")
r("tn:{value:new T.Color(1,1,1)}}","tn:{value:new T.Color(1,1,1)},sk:{value:0}}")
r("vertexShader:`varying vec3 n,v,w;void main(){","vertexShader:`attribute vec3 ar;varying vec3 a3;varying vec3 n,v,w;void main(){a3=ar;")
r("uniform vec3 tp,tn;varying","uniform vec3 tp,tn;uniform float sk;varying vec3 a3;float hh(vec3 a){float q=a.x*230.+1.6*sin(a.y*34.+a.x*20.)+.9*sin(a.y*61.);return a.z*(.62*pow(.5+.5*sin(q),.6)+.38*pow(.5+.5*sin(q*.47+a.y*48.),.7));}varying")
r("vec3 N=normalize(n),E=normalize(v);","vec3 N=normalize(n),E=normalize(v);float H=hh(a3);if(a3.z>.01){vec3 sx=dFdx(-v),sy=dFdy(-v);vec3 r1=cross(sy,N),r2=cross(N,sx);float dt=dot(sx,r1);vec3 gg=sign(dt)*(dFdx(H)*r1+dFdy(H)*r2)*.0085;N=normalize(abs(dt)*N-gg);}")
r("gl_FragColor=vec4(c*tn,mix(op,.97,r));","if(sk>0.){float L=max(dot(N,normalize(vec3(-.75,.35,.5))),0.),L2=max(dot(N,normalize(vec3(.8,-.1,.35))),0.);vec3 h=vec3(.98,.62,.45)*(.16+.95*L)+vec3(.12,.42,.62)*L2*.7+vec3(.45,.8,.9)*pow(f,3.)*.5+vec3(1.,.9,.8)*pow(max(dot(N,normalize(vec3(-.4,.5,.75))),0.),24.)*.35;h*=1.-.38*a3.z*(1.-smoothstep(.1,.75,H/max(a3.z,.01)));c=mix(c,h,sk);}else c+=vec3(.2,.75,.85)*a3.z*H*.35;gl_FragColor=vec4(c*tn,mix(mix(op,.97,r),1.,sk));")
s+=open('base/comun.js',encoding='utf-8').read()
for d in sys.argv[1:]:
    open(d+'/p.html','w',encoding='utf-8').write(s+(open('base/comun2.js',encoding='utf-8').read() if int(d)>45 else '')+open(d+'/escena.js',encoding='utf-8').read()+"\nwindow.ready=1;\n</script>")
