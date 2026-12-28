"""Música y efectos sintetizados. Deja pistas separadas: voz, musica, efectos y mezcla.wav."""
import numpy as np, subprocess, wave, os, sys, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ritmo as R
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; N = int(R.FIN * SR); rng = np.random.default_rng(4); B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")
T = np.arange(N) / SR
LLEGAN = json.load(open(f"{B}/llegan.json"))


def fil(x, f, tipo="low", o=2): return sosfilt(butter(o, f, tipo, fs=SR, output="sos"), x, axis=0)
def ruido(d): return rng.normal(size=int(d * SR))
def tt(d): return np.arange(int(d * SR)) / SR


def pon(pista, x, t, g=1., pan=0.):
    x = np.asarray(x); x = np.stack([x * math.sqrt((1 - pan) / 2), x * math.sqrt((1 + pan) / 2)], 1) * 1.414 if x.ndim == 1 else x
    i = int(t * SR); 
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if n > 0: pista[i:i + n] += x[:n] * g


_ir = np.stack([ruido(2.6), ruido(2.6)], 1) * np.exp(-tt(2.6) * 2.4)[:, None]; _ir = fil(_ir, 3200) ; _ir /= np.sqrt((_ir ** 2).sum(0))
def eco(x, m=.3):
    y = np.stack([fftconvolve(x[:, c], _ir[:, c])[:len(x)] for c in (0, 1)], 1); return x + y * m


def trueno(dur, cerca=1., semilla=0, larga=1.):
    """Muchos tramos del canal, cada uno suena una sola vez: lo que cambia es cuándo llega (como en la realidad)."""
    r = np.random.default_rng(semilla); n = int(dur * SR); x = np.zeros(n)
    for i in range(170):
        d = min(dur - .3, r.exponential(dur / 4.2)) if i > 14 else r.uniform(0, .10); l = r.uniform(.006, .02) * (1 + 1.6 * d); m = int(l * SR); s = np.linspace(1, -1, m) * r.choice([1, .8]); j = int(d * SR); x[j:j + m] += (s * math.exp(-d * 2.6 / dur) * r.uniform(.3, 1))[:n - j]
    x = x + .55 * r.normal(size=n) * np.exp(-tt(dur)[:n] * 3.2 / dur) * .35; y = fil(x, 150 + 2300 * cerca) ; y += fil(r.normal(size=n), 110) * np.interp(np.arange(n), np.linspace(0, n, 14), np.abs(r.normal(size=14)) + .3) * np.exp(-tt(dur)[:n] * 2.6 / dur) * 2.6
    y *= np.minimum(1, tt(dur)[:n] / .004) * np.minimum(1, (dur - tt(dur)[:n]) / .4); return y / np.abs(y).max()


def bum(d=1.6, f0=95, f1=30): t = tt(d); f = f1 + (f0 - f1) * np.exp(-t * 9); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2) * np.minimum(1, t / .003)
def soplo(d, f0, f1, pico=.7):
    n = int(d * SR); x = ruido(d); y = np.zeros(n); K = 24
    for k in range(K):               # barrido de filtro por tramos
        a, b = int(n * k / K), int(n * (k + 1) / K); f = f0 * (f1 / f0) ** ((k + .5) / K); w = np.zeros(n); q = np.arange(n) / n * K - k - .5; w = np.clip(1 - abs(q), 0, 1); y += fil(x, [f * .6, min(f * 1.6, 20000)], "band", 1) * w
    e = np.arange(n) / n; return y * np.where(e < pico, (e / pico) ** 2, np.maximum(0, 1 - (e - pico) / (1 - pico)) ** 1.5) / (np.abs(y).max() + 1e-9)
def chispa(d=.5): t = tt(d); return fil(ruido(d) * (rng.random(len(t)) < .05) * 3 + ruido(d) * .25, 1800, "high") * np.exp(-t * 9) * (1 + .7 * np.sign(np.sin(2 * np.pi * 100 * t))) * .35
def campana(f, d=1.2): t = tt(d); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * q) for k, a, q in ((1, 1, 4), (2.01, .4, 6), (3.98, .18, 10))) * np.minimum(1, t / .002)
def tic(alto=False): t = tt(.12); return (np.sin(2 * np.pi * (1650 if alto else 1250) * t) * np.exp(-t * 60) + fil(ruido(.12), 4000, "high") * np.exp(-t * 220) * .4)


def efectos():
    p = np.zeros((N, 2)); ext = np.interp(T, [0, R.D - .2, R.D, R.G - .05, R.G + .1, R.FIN - .5, R.FIN], [1, 1, .0, .0, 1, 1, .3]); llu = np.stack([fil(fil(ruido(R.FIN + .1)[:N], 7000), 700, "high") for _ in (0, 1)], 1)
    p += llu * ext[:, None] * .020; vi = np.stack([fil(ruido(R.FIN + .1)[:N], [120, 420], "band") for _ in (0, 1)], 1); p += vi * (ext * (.7 + .3 * np.sin(T * .9)))[:, None] * .035
    # la luz sola: descarga eléctrica, sin trueno
    pon(p, chispa(.7), .08, .55, .25); pon(p, bum(.7, 70, 38), .06, .35)
    for t in (R.B + .10, R.B + 1.75): pon(p, chispa(.3), t, .10, .4)
    pon(p, soplo(R.D - R.C + .35, 180, 5200, .84), R.C + .02, .62); pon(p, bum(1.2, 80, 34), R.D - .04, .55)
    t = tt(R.G - R.D); z = np.sin(2 * np.pi * 50 * t) * .5 + np.sin(2 * np.pi * 100 * t) * .3 + fil(ruido(R.G - R.D), 1500, "high") * .10; pl = T[int(R.D * SR):int(R.D * SR) + len(z)]
    pon(p, z[:len(pl)] * np.interp(pl, [R.D, R.D + .4, 11.3, 13, R.E, R.E + .05, R.F, R.ESTALLA, R.ESTALLA + .3], [0, .35, .35, 1, 1, .3, .7, 1.5, 0]), R.D, .060)
    pon(p, soplo(1.9, 200, 2600, .9), 11.25, .22); pon(p, chispa(.6), 11.35, .3)
    for i in range(5): pon(p, campana(330 * 2 ** ([0, 3, 5, 7, 10][i] / 12), .9), T5 + .05 + .2 * i, .13, -.4); pon(p, bum(.35, 120, 60), T5 + .05 + .2 * i, .22)
    pon(p, soplo(1.9, 150, 6500, .97), R.ESTALLA - 1.88, .42)          # subida
    pon(p, bum(2.4, 130, 26), R.ESTALLA, 1.25); pon(p, trueno(2.6, 1., 3), R.ESTALLA, .95); pon(p, trueno(2.6, 1., 4), R.ESTALLA + .01, .5, -.6)
    pon(p, chispa(.4), R.G, .25); pon(p, soplo(R.CHOQUE - R.G, 90, 900, .97), R.G, .42)
    pon(p, bum(1.8, 100, 28), R.CHOQUE, .95); pon(p, trueno(3.0, .75, 9), R.CHOQUE, .75)
    pon(p, chispa(.3), R.RAYO_I, .12, .4)
    for i, t in enumerate(LLEGAN): k = i / 4; pon(p, trueno(1.5 + .5 * i, .55 * (1 - k) ** 1.4 + .03, 20 + i), t, .62 - .20 * k, .5 * k); pon(p, bum(.9, 85 - 22 * k, 30), t, .50 - .15 * k)
    pon(p, chispa(.3), R.RAYO_J, .12, -.5)
    for k in range(1, 7): pon(p, tic(k == 6), R.RAYO_J + k, .20, -.2)
    pon(p, trueno(3.2, .5, 41), R.TRUENO_J, 1.0); pon(p, trueno(3.2, .35, 42), R.TRUENO_J + .05, .4, .6); pon(p, bum(1.8, 80, 27), R.TRUENO_J, .8)
    return eco(p, .16)


def musica():
    p = np.zeros((N, 2)); nota = lambda m: 440 * 2 ** ((m - 69) / 12); C = {"Dm": (38, 50, 57, 62, 65), "Bb": (34, 53, 58, 62, 65), "F": (41, 53, 57, 60, 65), "C": (36, 52, 55, 60, 64), "Gm": (43, 50, 58, 62, 67), "A": (33, 52, 57, 61, 64), "D": (38, 54, 57, 62, 66)}
    prog = [(0, "Dm"), (R.B, "Bb"), (R.D, "Dm"), (12, "Gm"), (R.E, "Bb"), (R.F, "A"), (R.G, "Dm"), (R.H_, "F"), (R.I, "Dm"), (33, "Bb"), (36.2, "F"), (39, "C"), (R.J, "Gm"), (43.6, "A"), (45.6, "Bb"), (R.TRUENO_J, "D"), (R.FIN + 1.2, None)]
    vol = np.interp(T, [0, .5, R.C, R.D, R.F, R.ESTALLA - .05, R.ESTALLA, R.G + .3, R.H_, R.I, R.J, R.TRUENO_J, R.FIN - .45, R.FIN], [.3, .8, .9, .7, .8, 1.15, 0., .75, 1., .7, .75, 1.05, 1., 0])
    for (a, c), (b, _) in zip(prog, prog[1:]):
        d = b - a + .5; t = tt(d); env = np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5)
        for j, m in enumerate(C[c]):
            f = nota(m); x = np.zeros((len(t), 2))
            for ch, det in ((0, -.0022), (1, .0022)):
                for q in (det, det * -.4): ph = rng.random(); x[:, ch] += 2 * ((f * (1 + q) * t + ph) % 1) - 1
            x = fil(x, min(2600, 350 + f * 2.0)) * env[:, None]; pon(p, x, a, .030 if j else .055)
    bpm = 104; paso = 60 / bpm / 2; k = 0; t = 0.
    while t < R.FIN - 1:
        c = [c for a, c in prog if a <= t + .01][-1]; act = 1. if (R.D < t < R.ESTALLA or R.G + .3 < t < R.J) else (.55 if t < R.C else (.45 if t < R.TRUENO_J else 0))
        m = C[c][1:][[0, 2, 1, 3, 2, 3, 1, 2][k % 8]] + 12; x = campana(nota(m), .5) * np.exp(-tt(.5) * 5); pon(p, x, t, .050 * act * (1.2 if k % 4 == 0 else .8), .5 * math.sin(k * 1.3))
        if k % 4 == 0 and act > .5 and t > R.D: pon(p, bum(.4, 95, 46), t, .16 * act)
        t += paso; k += 1
    return eco(p, .45) * vol[:, None]


def guardar(n, x):
    with wave.open(f"{B}/{n}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    J = json.load(open(f"{B}/tiempos.json")); T5 = next(a for w, a, b in J[3]["palabras"] if w.startswith("¡Cinco")) / R.VEL
    cad = f"atempo={R.VEL},highpass=f=85,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3400:t=q:w=1.1:g=3,equalizer=f=8000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2,aresample={SR}"
    v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/voz.wav", "-af", cad, "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float)
    v = np.pad(v, (0, max(0, N - len(v))))[:N]; v = v / np.abs(v).max() * .82; voz = eco(np.stack([v, v], 1), .035)
    e = np.sqrt(np.maximum(fil(v ** 2, 5, o=1), 0)); e = np.minimum(1, e / .10); m, x = musica(), efectos(); m *= .80 / np.abs(m).max(); x = np.tanh(x * .85)
    m = m * (1 - .60 * e)[:, None] * .52; x = x * (1 - .72 * e)[:, None] * .80
    guardar("pista_voz", voz); guardar("pista_musica", m); guardar("pista_efectos", x); guardar("mezcla_cruda", np.tanh((voz + m + x) * .8) * .98)
    # ganancia fija a -14 LUFS y limitador: conserva el golpe del estallido
    o = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f"{B}/mezcla_cruda.wav", "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    g = -14 - float(o.split("I:")[-1].split("LUFS")[0]); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{B}/mezcla_cruda.wav", "-af", f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.82:attack=3:release=60:level=0,aresample={SR}", f"{B}/mezcla.wav"], check=True)
    r = lambda q, a, b: 20 * math.log10(np.sqrt((q[int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9)
    for l in J: a, b = l["ini"] / R.VEL, l["fin"] / R.VEL; print(f"{a:5.1f}-{b:5.1f} voz {r(voz,a,b):.1f} dB, música {r(m,a,b):.1f}, efectos {r(x,a,b):.1f}")
