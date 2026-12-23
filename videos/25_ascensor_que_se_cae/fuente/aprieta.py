"""Acorta las pausas largas adentro de cada frase (las cuentas regresivas quedan más holgadas) y reescribe nar_ y cortes_.  python aprieta.py <nombre>..."""
import sys, os, json, re, subprocess, wave, numpy as np
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build"); SR = 24000
for nom in sys.argv[1:]:
    f = f"{B}/nar_{nom}.wav"; g = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout, "<i2")
    C = json.load(open(f"{B}/cortes_{nom}.json")); e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=n=-36dB:d=0.20", "-f", "null", "-"], capture_output=True, text=True).stderr
    S = list(zip(*[[float(v) for v in re.findall(rf"silence_{q}: ([\d.]+)", e)] for q in ("start", "end")])); sal, sil, t, D = [], np.zeros(int(.5 * SR), "<i2"), 0., []
    for s, a, b, q in C:
        tope = .42 if "uno..." in s else .26; p = []; x = max(0, a - .05)
        for i, j in S:
            if a + .05 < i and j < b - .05 and j - i > tope: p.append(g[int(x * SR):int((i + tope / 2) * SR)]); x = j - tope / 2
        p.append(g[int(x * SR):int((b + .12) * SR)]); y = np.concatenate(p); n0 = a - max(0, a - .05); D.append([s, round(t + n0, 3), round(t + len(y) / SR - .12, 3), q]); sal += [y, sil]; t += (len(y) + len(sil)) / SR
    with wave.open(f, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.concatenate(sal).tobytes())
    json.dump(D, open(f"{B}/cortes_{nom}.json", "w"), ensure_ascii=False, indent=0); print(nom, round(sum(b - a for _, a, b, _ in C), 1), "->", round(sum(b - a for _, a, b, _ in D), 1))
