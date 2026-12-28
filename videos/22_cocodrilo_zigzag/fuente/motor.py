"""Motor común de los cortos 07 a 18. Cada video es una carpeta de código con <nombre>.py, que declara FIN, VEL, VOZ y los planos, y termina en motor.correr(...).
VOZ: lista de (texto, desde, hasta, momento): desde y hasta son segundos de la grabación; momento, segundos del corto.
python <nombre>.py voz | prueba <carpeta> t... | hacer <salida.mp4>"""
import sys, os, math, json, subprocess, wave, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(AQ, "..", "build"); FPS = 30
_num = lambda w: 6 * (any(q.isdigit() for q in w))


def voz(nom, FIN, VEL, VOZ, sr=24000):
    """Acomoda la narración en el tiempo del corto, empareja el volumen de cada frase y deja los subtítulos."""
    g = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/nar_{nom}.wav", "-af", f"atempo={VEL}", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); x = np.zeros(int(FIN * sr)); out = []; ant = 0
    for i, (s, a, b, t) in enumerate(VOZ):
        pega = i + 1 < len(VOZ) and VOZ[i + 1][1] == b; sigue = i > 0 and VOZ[i - 1][2] == a; a, b = a / VEL, b / VEL
        if t < ant - .02: print(f"!! se pisa: {s!r} empieza en {t:.2f} y la anterior termina en {ant:.2f}")
        ant = t + b - a; i0 = int((a - (0 if sigue else .05)) * sr); q = g[max(0, i0):int((b + (0 if pega else .12)) * sr)].copy(); n = len(q); q *= np.clip(10 ** (-17 / 20) / np.sqrt((q ** 2).mean()), .5, 2.8)
        q *= np.minimum(1, np.arange(n) / (40 if sigue else 300)) * np.minimum(1, np.arange(n)[::-1] / (40 if pega else 1500)); j = int((t - (0 if sigue or i0 < 0 else .05)) * sr); j = max(j, 0); x[j:j + n] += q[:len(x) - j]; p = s.split(); l = np.cumsum([0] + [len(w) + 1 + _num(w) for w in p]); l = l / l[-1] * (b - a); c = []
        for k, w in enumerate(p):
            if c and (len(" ".join(v[0] for v in c) + " " + w) > 29 or c[-1][0].endswith(("...", ".", "?", "!"))): out.append(c); c = []
            c.append((w, t + l[k], t + l[k + 1]))
        out.append(c)
    json.dump(out, open(f"{B}/{nom}_tiempos.json", "w"), ensure_ascii=False); x /= abs(x).max() / .95
    with wave.open(f"{B}/{nom}_voz.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32000).astype("<i2").tobytes())
    print(f"voz hasta {ant:.2f} de {FIN}")


def sonido(nom, FIN, efectos, musica, calla=(), vmus=.62):
    """efectos(p, r, R) escribe sobre p con las herramientas de ruiditos (R). musica(nota, no) o None para la de siempre."""
    import ritmo; ritmo.FIN = FIN
    import ruiditos as R; S = R.S; N, SR = S.N, S.SR
    v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/{nom}_voz.wav", "-af", f"highpass=f=70,equalizer=f=130:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,aresample={SR}", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); v = np.pad(v, (0, N))[:N]; v = v / abs(v).max() * .85; vo = S.eco(np.stack([v, v], 1), .04)
    p = np.zeros((N, 2)); efectos(p, np.random.default_rng(6), R); fx = S.eco(p, .10); mu = (musica or R.musiquita)(FIN, calla)
    e = np.minimum(1, np.sqrt(np.maximum(S.fil(v ** 2, 5, o=1), 0)) / .1); k = int(.09 * SR); e = np.maximum(e, np.pad(e[k:], (0, k)))        # los efectos bajan un instante antes de la palabra
    x = np.tanh(fx * .85) * (1 - .82 * e)[:, None] * .82 + mu * (1 - .58 * e)[:, None] * vmus; m = np.tanh((vo + x) * .9) * np.minimum(1, (FIN - S.T) / .02)[:, None]; S.guardar(f"{nom}_crudo", m)
    mide = lambda f: float(subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split("LUFS")[0]); gan = -14 - mide(f"{B}/{nom}_crudo.wav")
    for _ in range(3): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/{nom}_crudo.wav", "-af", f"volume={gan:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample=48000", f"{B}/{nom}_mezcla.wav"], check=True); q = mide(f"{B}/{nom}_mezcla.wav"); gan += -14 - q
    print("LUFS", q)


def correr(archivo, nom, FIN, VEL, VOZ, planos, efectos, musica=None, calla=(), crf=20):
    """planos: función que devuelve [(comienzo, plano(t)), ...]; se llama recién al dibujar."""
    a = sys.argv[1]
    if a == "voz": return voz(nom, FIN, VEL, VOZ)
    if a == "sonido": return sonido(nom, FIN, efectos, musica, calla)
    if a == "hacer":
        n = os.cpu_count() or 4; yo = [sys.executable, os.path.abspath(archivo)]; ps = [subprocess.Popen(yo + ["sonido"])] + [subprocess.Popen(yo + ["tramo", f"{B}/{nom}{i}.mp4", str(FIN * i / n), str(FIN * (i + 1) / n)]) for i in range(n)]; assert not any([p.wait() for p in ps])
        open(f"{B}/{nom}.txt", "w").write("".join(f"file '{nom}{i}.mp4'\n" for i in range(n))); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{B}/{nom}.txt", "-i", f"{B}/{nom}_mezcla.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", sys.argv[2]], check=True); return
    import escenas as E; from gl import W, H; from PIL import Image
    E.SUB[:] = [[tuple(w) for w in g] for g in json.load(open(f"{B}/{nom}_tiempos.json"))]; E._sub.clear(); PL = planos()
    def cuadro(t): [p for q, p in PL if t >= q - 1e-6][-1](t); E.subtitulo(t); return np.frombuffer(E.sal.read(components=3), "u1").reshape(H, W, 3)[::-1]
    if a == "prueba":                      # hoja de capturas: una sola imagen
        T = [float(v) for v in sys.argv[3:]]; k = min(6, len(T)); h = Image.new("RGB", (330 * k, 587 * -(-len(T) // k)))
        for i, t in enumerate(T): h.paste(Image.fromarray(cuadro(t)).resize((326, 580)), (330 * (i % k), 587 * (i // k)))
        h.save(sys.argv[2], quality=85); return
    q0, q1 = (round(float(v) * FPS) for v in sys.argv[3:5]); ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", str(crf), "-maxrate", "14M", "-bufsize", "28M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[2]], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(cuadro(q / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0


def encadena(nom, VEL, pausa=.16, extra={}, t0=.15, saca=(), cola=.25):
    """Arma VOZ desde build/cortes_<nom>.json, frase tras frase. extra: {índice: segundos de más antes de esa frase}; saca: índices que no van.
    Devuelve VOZ, T (momento en que arranca cada frase, por índice original), F (momento en que termina) y FIN."""
    C = json.load(open(f"{B}/cortes_{nom}.json")); t = t0; V_, T, F = [], {}, {}
    for i, (s, a, b, *_) in enumerate(C):
        if i in saca: continue
        t += extra.get(i, 0.); T[i] = round(t, 3); F[i] = round(t + (b - a) / VEL, 3); V_.append((s, a, b, T[i])); t = F[i] + pausa
    return V_, T, F, round((t - pausa + cola) * 10) / 10
