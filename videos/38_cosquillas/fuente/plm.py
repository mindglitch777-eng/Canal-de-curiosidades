"""Motor de los videos en plastilina. Leer LEEME.md. Un video = src/<nombre>.py con cuadro(t) y efectos(p, r, R), que termina en plm.correr(...).
python <nombre>.py prueba hoja.jpg t1 t2 ...   hoja de capturas (rápido, mitad de tamaño)
python <nombre>.py voz | sonido                 voz acomodada y subtítulos | mezcla final
python <nombre>.py cuadros desde hasta          dibuja esos cuadros en build/cu_<nombre>/ (saltea los que ya están; borrarlos para rehacerlos)
python <nombre>.py arma salida.mp4              junta cuadros, subtítulos y mezcla"""
import sys, os, math, json, subprocess, time, numpy as np, skia
MODO = sys.argv[1] if len(sys.argv) > 1 else "prueba"
import plasti as P, motor; from plasti import ctx, q, VS, moderngl, texto_sdf, V2, P2, W, H
from coreo import ss, mez, pop, exp, sin, cos, pi
FPS = 12; RW, RH = (1080, 1920) if MODO == "cuadros" else (540, 960)
AQ = os.path.dirname(os.path.abspath(__file__)); B = AQ + "/../build"
LIB = open(AQ + "/arcilla.glsl").read(); NOP = "bool pinta(int m,vec3 l,vec3 p,inout float br,inout float hu,inout vec3 c){return false;}\n"
ESC, TXT = {}, {}
t1 = ctx.texture((RW, RH), 4, dtype="f2"); t1.repeat_x = t1.repeat_y = False; f1 = ctx.framebuffer([t1]); t2 = ctx.texture((RW, RH), 3); f2 = ctx.framebuffer([t2]); TP = ctx.texture((1024, 640), 4)
def norm(v): v = np.array(v, float); return tuple(v / np.linalg.norm(v))
DIA = dict(kl=norm((.62, .85, .62)), kc=(1.72, 1.27, .84), fc=(.17, .23, .40), rl=norm((-.75, .5, -.55)), rc=(1.4, .95, .6))
NOCHE = dict(kl=norm((-.55, .75, .45)), kc=(.90, .95, 1.57), fc=(.30, .16, .50), rl=norm((.75, .35, -.65)), rc=(2.2, 1.05, .35))
TARDE = dict(kl=norm((-.6, .7, .6)), kc=(1.9, 1.05, .62), fc=(.30, .20, .46), rl=norm((.8, .3, -.5)), rc=(1.8, .5, .7))
AMAR, VIOL, VERD, ROSA, AZUL = [((a), (b)) for a, b in (((.86, .40, .10), (.95, .62, .26)), ((.22, .20, .55), (.34, .30, .72)), ((.08, .50, .38), (.20, .68, .52)), ((.85, .22, .30), (.95, .42, .45)), ((.10, .22, .60), (.18, .34, .76)))]
def rx(a): c, s = cos(a), sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(a): c, s = cos(a), sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(a): c, s = cos(a), sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def mosca(x=0, y=0, z=.5, e=1., rot=None, mira=(0, 0), parp=.8, ceja=.3, codo=0., paso=0., vuela=0., boca=0., lentes=0., casco=0., zapas=0., mate=0.):
    return dict(mpos=(x, y, z), mesc=max(.001, e), mrot=np.eye(3) if rot is None else rot, mira=mira, parp=parp, ceja=ceja, codo=codo, paso=paso, vuela=vuela, mboca=boca, lentes=lentes, casco=casco, zapas=zapas, mate=mate)
def mano(x, y, z, rot, e=1., abre=.2): return dict(hpos=(x, y, z), hrot=rot, hesc=e, habre=abre)
def dibuja(gl, t, cam, mir, foc=2.55, foco=None, ab=1., luz=DIA, tex=(), pared=AMAR, piz=None, mo=None, ma=None, **k):
    fl = ("#define MOSCA\n" if mo else "") + ("#define MANO\n" if ma else ""); key = (gl, fl)
    if key not in ESC:
        pr = ctx.program(vertex_shader=VS, fragment_shader=LIB.replace("in vec2 uv;", fl + "in vec2 uv;", 1).replace("//ESCENA", (gl if "bool pinta" in gl else NOP + gl))); ESC[key] = pr, ctx.vertex_array(pr, [(q, "2f", "p")])
    pr, va = ESC[key]; U = dict(cam=cam, mir=mir, foc=foc, t=t, seed=float(int(t * FPS + .5) // 2 % 5) * 3.7, cp1=pared[0], cp2=pared[1], tzpos=(-99, 0, 0), tzrota=0., golpe=-1., tc=(22, 22, 22), **luz); U.update(mo or {}); U.update(ma or {}); U.update(k); col = [22., 22., 22.]
    for i in range(3):
        U[f"tp{i}"] = (0, 0, 0, 0)
        if i < len(tex) and tex[i][4] > .02:
            s, x, y, z, e, *c = tex[i]; TXT.setdefault(s, None); TXT[s] = TXT[s] or texto_sdf(s); TXT[s].use(3 + i); U[f"tp{i}"] = (x, y, z, e); col[i] = float(c[0]) if c else 22.
        if f"TX{i}" in pr: pr[f"TX{i}"].value = 3 + i
    U["tc"] = tuple(col)
    if piz is not None: TP.write(piz.tobytes()); TP.use(6)
    if "PZ" in pr: pr["PZ"].value = 6
    for a, v in U.items():
        if a in pr:
            if isinstance(v, np.ndarray): pr[a].write(v.T.astype("f4").tobytes())
            else: pr[a].value = v
    f1.use(); va.render(moderngl.TRIANGLE_STRIP); t1.use(0); P2["a"].value = 0; P2["foco"].value = float(foco or math.dist(cam, (mir[0], 1.2, 1.))); P2["ab"].value = ab; P2["seed"].value = float(int(t * FPS)); P2["esc"].value = RW / 720; P2["px"].value = (1 / RW, 1 / RH); f2.use(); V2.render(moderngl.TRIANGLE_STRIP)
    return np.frombuffer(f2.read(components=3), "u1").reshape(RH, RW, 3)[::-1]
def sac(t, e, k=7, a=.12): g = a * exp(e, k); return g * sin(t * 71), g * cos(t * 59)

COCINA = "float escena(vec3 p){return cocina(p);}"
# fondo de rayos de plastilina, cada gajo con relieve
RAYOS = """
float rayos(vec3 p,float z){ vec2 q=p.xy-a3.xy; float an=atan(q.x,q.y)*12./6.28318+a3.z; float s=abs(fract(an)-.5); float r=length(q); return (p.z-z-.22*smoothstep(.20,.30,s)*smoothstep(.2,1.5,r))*.7; }
"""
G = []
def subs(t):
    for i, g in enumerate(G):
        a, b = g[0][1], g[-1][2]; b = min(b + .25, G[i + 1][0][1]) if i + 1 < len(G) else b + .2
        if a - .04 <= t < b: return g
def pinta_sub(c, t):
    g = subs(t)
    if not g: return
    f = skia.Font(P.FU, 66); f.setSubpixel(True); an = lambda z: f.measureText(" ".join(x[0] for x in z)); L = [list(g)]
    if len(g) > 1 and (an(g) > 900 or sum(len(x[0]) for x in g) > 15): k = min(range(1, len(g)), key=lambda k: max(an(g[:k]), an(g[k:]))); L = [g[:k], g[k:]]      # dos renglones parejos
    act = max([i for i, w in enumerate(g) if w[1] <= t + .04] or [0]); j = 0
    for i, l in enumerate(L):
        x = W / 2 - f.measureText(" ".join(z[0] for z in l)) / 2
        for z in l: y = 1500 + i * 80; bl = skia.TextBlob(z[0], f); c.drawTextBlob(bl, x, y + 5, skia.Paint(Color=0xFF101B2B, AntiAlias=True, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=15, StrokeJoin=skia.Paint.kRound_Join)); c.drawTextBlob(bl, x, y, skia.Paint(Color=0xFFF4A940 if j == act else 0xFFF3F0E8, AntiAlias=True)); x += f.measureText(z[0] + " "); j += 1
def img(a): return skia.Image.fromarray(np.ascontiguousarray(np.dstack([a, np.full(a.shape[:2], 255, "u1")])), skia.kRGBA_8888_ColorType)
def final(im, t): su = skia.Surface(W, H); c = su.getCanvas(); c.drawImageRect(im, skia.Rect(W, H), skia.SamplingOptions(skia.CubicResampler.Mitchell())); pinta_sub(c, t); return su.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]

def correr(nom, cuadro, FIN, VEL, VOZ, efectos, musica=None, calla=(), vmus=.62):
    N = round(FIN * FPS); CU = f"{B}/cu_{nom}"
    if MODO == "voz": return motor.voz(nom, FIN, VEL, VOZ)
    if MODO == "sonido": return motor.sonido(nom, FIN, efectos, musica, calla, vmus)
    G[:] = json.load(open(f"{B}/{nom}_tiempos.json"))
    if MODO == "prueba":
        from PIL import Image; TT = [float(x) for x in sys.argv[3:]]; k = min(6, len(TT)); h = Image.new("RGB", (333 * k, 592 * -(-len(TT) // k)))
        for i, t in enumerate(TT): h.paste(Image.fromarray(final(img(cuadro(t)), t)).resize((330, 587)), (333 * (i % k), 592 * (i // k)))
        h.save(sys.argv[2], quality=88)
    if MODO == "cuadros":
        os.makedirs(CU, exist_ok=True)
        for f in range(int(sys.argv[2]), min(N, int(sys.argv[3]))):
            r = f"{CU}/{f:04d}.jpg"
            if not os.path.exists(r): img(cuadro(f / FPS)).save(r + ".t", skia.kJPEG, 97); os.rename(r + ".t", r)
    if MODO == "arma":
        falta = [f for f in range(N) if not os.path.exists(f"{CU}/{f:04d}.jpg")]; assert not falta, f"faltan {len(falta)} cuadros, desde el {falta[0]}"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"{B}/{nom}_mezcla.wav", "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-r", "24", "-t", str(FIN), "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "8M", "-bufsize", "16M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N): ff.stdin.write(np.ascontiguousarray(final(skia.Image.open(f"{CU}/{f:04d}.jpg"), f / FPS)).tobytes())
        ff.stdin.close(); assert ff.wait() == 0
