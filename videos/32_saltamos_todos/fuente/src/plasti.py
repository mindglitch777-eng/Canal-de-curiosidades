"""Estilo A: plastilina. Escena por SDF y trazado de rayos en CPU (llvmpipe). python plasti.py prueba hoja.jpg t... | tramo sal.mp4 i n"""
import sys, os, math, numpy as np, moderngl, skia, subprocess
from scipy import ndimage
from coreo import *
W, H = 1080, 1920; RW, RH = (720, 1280) if sys.argv[1:2] != ["tramo"] else (1080, 1920); FPS = 12
AQ = os.path.dirname(os.path.abspath(__file__)); FU = skia.Typeface.MakeFromFile(AQ + "/../build/m.ttf")
ctx = moderngl.create_context(standalone=True, backend="egl")
VS = "#version 330\nin vec2 p; out vec2 uv; void main(){uv=p*.5+.5; gl_Position=vec4(p,0,1);}"
q = ctx.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, 1], "f4"))

def texto_sdf(s, w=768, h=256):
    f = skia.Font(FU, 190); an = f.measureText(s); f.setSize(min(190, 190 * (w - 70) / an)); an = f.measureText(s); su = skia.Surface(w, h); c = su.getCanvas(); c.clear(0xFF000000); c.drawString(s, (w - an) / 2, h / 2 + f.getSize() * .36, f, skia.Paint(Color=0xFFFFFFFF, AntiAlias=True)); a = su.toarray()[..., 0] > 127
    d = ndimage.distance_transform_edt(~a) - ndimage.distance_transform_edt(a); tx = ctx.texture((w, h), 1, (d[::-1] / 100.).astype("f4").tobytes(), dtype="f4"); tx.repeat_x = tx.repeat_y = False; return tx

FS = open(AQ + "/plasti.glsl").read()
P1 = ctx.program(vertex_shader=VS, fragment_shader=FS); V1 = ctx.vertex_array(P1, [(q, "2f", "p")])
P2 = ctx.program(vertex_shader=VS, fragment_shader="""#version 330
in vec2 uv; out vec4 o; uniform sampler2D a; uniform float foco,ab,seed; uniform vec2 px; uniform float esc; 
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+seed)*43758.5);}
void main(){ vec4 c0=texture(a,uv); float cc=clamp(abs(c0.a-foco)/c0.a*ab,0.,1.); vec3 s=vec3(0); float w=0.; float ro=h(gl_FragCoord.xy)*6.283;
 for(int i=0;i<72;i++){ float r=sqrt((float(i)+.5)/72.); float an=float(i)*2.39996+ro; vec2 d=vec2(cos(an),sin(an))*r; vec4 c=texture(a,uv+d*px*26.*esc); float k=clamp(abs(c.a-foco)/c.a*ab,0.,1.); if(c.a>c0.a+.3) k=min(k,cc*1.5); float m=smoothstep(r-.08,r+.04,k+.03); vec3 e=c.rgb*(1.+2.*smoothstep(.8,1.6,dot(c.rgb,vec3(.33)))); s+=e*m; w+=m*(1.+2.*smoothstep(.8,1.6,dot(c.rgb,vec3(.33)))); }
 vec3 c=mix(c0.rgb,s/max(w,1e-3),smoothstep(.02,.10,max(cc,w/72.*.6*step(.02,cc)))); 
 vec3 g=vec3(0); for(int i=0;i<16;i++){float an=float(i)*2.4; float r=sqrt((float(i)+.5)/16.)*70.; g+=max(texture(a,uv+vec2(cos(an),sin(an))*r*px*esc).rgb-.75,0.)/16.;} c+=g*.28;
 c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14); c=pow(c,vec3(1./2.2)); vec2 v=(uv-.5)*vec2(.8,1.); c*=1.-.55*dot(v,v); c+=(h(gl_FragCoord.xy+3.)-.5)*.025; c=mix(vec3(dot(c,vec3(.3,.6,.1))),c,1.10); o=vec4(c,1);}""")
V2 = ctx.vertex_array(P2, [(q, "2f", "p")])
T1 = ctx.texture((RW, RH), 4, dtype="f2"); T1.repeat_x = T1.repeat_y = False; F1 = ctx.framebuffer([T1]); T2 = ctx.texture((RW, RH), 3); F2 = ctx.framebuffer([T2])
TXT = {}
def pon(k, v):
    if k in P1: P1[k].value = v

def cuadro(t):
    p = pose(t); b = p["toma"] == 2; e = t - PAF; d = t - LENTA; g = exp(e, 7) * (not b)
    if not b: cam = (.55 - .35 * ss(0, 2.4, t) + .10 * sin(t * 40) * g, 2.35 + .25 * g * cos(t * 53), 11.4 - 1.3 * ss(0, 2.4, t)); z = pop(e - .26, 12); mir = (.10 + 1.25 * z, 1.95 + .35 * z, 0); foc = 2.55 - .62 * z; s, prog = ("¡PAF!", 1.)
    else: k = ss(0, 3.3, d); z = ss(1.7, 2.8, d); cam = (-1.5 + .7 * k + 2.0 * z, .62 + .5 * z, 6.7 + 2.3 * z); mir = (.1 + 1.35 * z, 2.05 - .05 * z, 0); foc = 1.75; n = min(9, int(max(0, t - 4.46) * 4.3) + 1); s, prog = ("P" + "A" * min(8, n) + ("F" if t > 6.45 else ""), 1.)
    if s not in TXT: TXT[s] = texto_sdf(s)
    TXT[s].use(3); pon("TX", 3)
    esc = (pop(e, 15) if not b else (pop(t - 4.46, 13) if t > 4.46 else 0.))
    pon("cam", cam); pon("mir", mir); pon("foc", foc); pon("toma", 2. if b else 1.); pon("t", t); pon("seed", float(int(t * FPS + .5) // 2 % 5) * 3.7)
    pon("mpos", (p["x"], p["y"], .5 if not (e > .3 and not b) else .9)); pon("mesc", p["esc"] * (0.001 if p["aplasta"] else 1.)); pon("mira", tuple(p["mira"])); pon("parp", p["parp"]); pon("ceja", p["ceja"]); pon("codo", p["codo"]); pon("inc", p["inc"]); pon("paso", p["paso"])
    pon("hpos", (-.05, p["mano_y"] + .50, .2)); pon("hcab", p["cabeceo"]); pon("habre", p["abre"]); pon("golpe", e if (e > 0 and not b) else -1.)
    if b: pon("tpos", (.1 + 1.45 * z, 4.75 + .2 * z, .3)); pon("tesc", max(.001, esc) * (.78 + .20 * z))
    else: pon("tpos", (.1 + 1.25 * z, 3.7 + .7 * z, 2.0)); pon("tesc", max(.001, esc) * (.62 + .28 * z))
    F1.use(); V1.render(moderngl.TRIANGLE_STRIP); T1.use(0); P2["a"].value = 0; P2["foco"].value = float(math.dist(cam, (p["x"] * .5, 1.2, 1.))); P2["ab"].value = 1.0 if not b else 1.05; P2["seed"].value = float(int(t * FPS)); P2["esc"].value = RW / 720; P2["px"].value = (1 / RW, 1 / RH); F2.use(); V2.render(moderngl.TRIANGLE_STRIP)
    a = np.frombuffer(F2.read(components=3), "u1").reshape(RH, RW, 3)[::-1]; im = np.dstack([a, np.full((RH, RW), 255, "u1")]).copy()
    su = skia.Surface(W, H); c = su.getCanvas(); c.drawImageRect(skia.Image.fromarray(im, skia.kRGBA_8888_ColorType), skia.Rect(W, H), skia.SamplingOptions(skia.CubicResampler.Mitchell())); subt(c, t); return su.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]

def subt(c, t, col=0xFFF4A940, base=0xFFF3F0E8, som=0xFF101B2B, y0=1500, tam=66):
    for a, b, s in SUBS:
        if a <= t < b:
            L = s.split("|"); w = s.replace("|", " ").split(); act = min(len(w) - 1, int((t - a) / (min(b, a + 1.6) - a) * len(w))); f = skia.Font(FU, tam); f.setSubpixel(True); j = 0
            for i, l in enumerate(L):
                x = W / 2 - f.measureText(l) / 2
                for z in l.split():
                    y = y0 + i * tam * 1.22; bl = skia.TextBlob(z, f); c.drawTextBlob(bl, x, y + 5, skia.Paint(Color=som, AntiAlias=True, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=15, StrokeJoin=skia.Paint.kRound_Join)); c.drawTextBlob(bl, x, y, skia.Paint(Color=col if j == act else base, AntiAlias=True)); x += f.measureText(z + " "); j += 1

def correr(cuadro, FPS):
    from PIL import Image; import time
    if sys.argv[1] == "prueba":
        T = [float(v) for v in sys.argv[3:]]; k = min(4, len(T)); h = Image.new("RGB", (500 * k, 889 * -(-len(T) // k))); z = time.time()
        for i, t in enumerate(T): h.paste(Image.fromarray(cuadro(t)).resize((496, 882)), (500 * (i % k), 889 * (i // k)))
        print((time.time() - z) / len(T), "s/cuadro"); h.save(sys.argv[2], quality=88); return
    i, n = int(sys.argv[3]), int(sys.argv[4]); N = round(FIN * FPS); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-r", "24" if FPS < 24 else str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "16M", "-bufsize", "32M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for f in range(N * i // n, N * (i + 1) // n): ff.stdin.write(np.ascontiguousarray(cuadro(f / FPS)).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
if __name__ == "__main__": correr(cuadro, FPS)
