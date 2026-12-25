"""Encuentra cada renglón del guion en la grabación: corta por silencios, transcribe con Whisper y empareja.
python alinea.py <nombre> <carpeta de Whisper> [archivo de guiones]  ->  build/cortes_<nombre>.json: [[texto, desde, hasta, parecido], ...]"""
import sys, os, re, json, subprocess, unicodedata, difflib, importlib, numpy as np, sherpa_onnx as so
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); B = os.path.join(AQ, "..", "build")
nom, D = sys.argv[1], sys.argv[2] + "/small-"; L = importlib.import_module(sys.argv[3] if len(sys.argv) > 3 else "voces").TEXTO[nom]; f = f"{B}/nar_{nom}.wav"
r = so.OfflineRecognizer.from_whisper(encoder=D + "encoder.int8.onnx", decoder=D + "decoder.int8.onnx", tokens=D + "tokens.txt", language="es", num_threads=1)
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, "f4"); fin = len(x) / 16000
e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=n=-36dB:d=0.09", "-f", "null", "-"], capture_output=True, text=True).stderr
S, E = ([float(v) for v in re.findall(rf"silence_{q}: ([\d.]+)", e)] for q in ("start", "end")); E = E if S and S[0] < .05 else [0.] + E; S = S[1:] if S and S[0] < .05 else S; T = [(a, b) for a, b in zip(E, S + [fin]) if b - a > .10]
lim = lambda s: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def oye(a, b): s = r.create_stream(); s.accept_waveform(16000, np.concatenate([np.zeros(3000, "f4"), x[int(max(0, a - .05) * 16000):int((b + .1) * 16000)], np.zeros(8000, "f4")])); r.decode_stream(s); return s.result.text.strip()
W = [oye(a, b) for a, b in T]; n, m = len(T), len(L); par = lambda i, j, k: difflib.SequenceMatcher(None, lim(" ".join(W[i:j])), lim(L[k])).ratio() * (len(L[k]) + 8)
M = np.full((n + 1, m + 1), -1e9); M[0, 0] = 0; P = {}
for k in range(m):
    for i in range(n):
        if M[i, k] > -1e8:
            for j in range(i + 1, min(n, i + 14) + 1):
                v = M[i, k] + par(i, j, k)
                if v > M[j, k + 1]: M[j, k + 1] = v; P[j, k + 1] = i
j = n; out = []
for k in range(m, 0, -1): i = P[j, k]; out.append([L[k - 1], round(T[i][0], 2), round(T[j - 1][1], 2), round(par(i, j, k - 1) / (len(L[k - 1]) + 8), 2)]); print(end=""); j = i
out = out[::-1]; json.dump(out, open(f"{B}/cortes_{nom}.json", "w"), ensure_ascii=False, indent=0)
for (s, a, b, q) in out: print(f"{a:6.2f} {b:6.2f} {q:.2f} {s}" + ("" if q > .8 else "   <<< " + " ".join(w for w, t in zip(W, T) if a - .01 <= t[0] < b)))
