"""Narración (Piper, voz es_AR daniela) -> build/voz.wav + build/tiempos.json (inicio de cada línea y palabra)."""
import json, sys, glob, numpy as np, wave
from piper import PiperVoice, SynthesisConfig
# (texto, pausa antes en s, ritmo; >1 = más lento)
GUION = [
 ("Este hilo de luz es más caliente que la superficie del Sol.", .25, 1.04),
 ("Pero la luz no hace ruido. Entonces, ¿qué es lo que truena?", .30, 1.04),
 ("Metámonos adentro.", .30, 1.05),
 ("El rayo es mucho más finito de lo que parece. Pero en un instante, el aire que atraviesa puede llegar a casi treinta mil grados. ¡Cinco veces la superficie del Sol!", .75, 1.02),
 ("Y el aire, cuando se calienta de golpe, necesita lugar. No llega a correrse: ¡estalla!", .40, 1.05),
 ("Empuja al aire de alrededor más rápido que el sonido, y nace una onda de choque.", .85, 1.02),
 ("Eso es el trueno: aire explotando.", .35, 1.10),
 ("¿Y por qué retumba tanto? Porque el rayo mide kilómetros. El sonido de la parte más cercana te llega primero; el de la más lejana, varios segundos después.", .55, 1.02),
 ("Es un solo estallido, pero te llega en cuotas.", .30, 1.06),
 ("La próxima vez, contá los segundos entre la luz y el trueno, y dividilos por tres. Esos son los kilómetros que te separan del rayo.", .55, 1.02),
]
TOMAS = 7


def norm(s):
    import re, unicodedata
    s = unicodedata.normalize("NFD", s.lower().replace("30.000", "treinta mil").replace("5 ", "cinco "))
    return re.sub("[^a-z ]", "", "".join(c for c in s if not unicodedata.combining(c))).split()


def reconocedor(d="asr/sherpa-onnx-whisper-small"):
    import sherpa_onnx
    return sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + "/small-encoder.int8.onnx", decoder=d + "/small-decoder.int8.onnx",
                                                      tokens=d + "/small-tokens.txt", language="es", num_threads=4)


REC = None


def mejor_toma(m, txt, ritmo):
    """Graba varias tomas y se queda con la que un reconocedor de voz entiende mejor."""
    import difflib
    global REC
    REC = REC or reconocedor(); best = (-1,)
    for i in range(TOMAS):
        c = list(m.synthesize(txt, SynthesisConfig(length_scale=ritmo * (1 + .012 * i), noise_scale=.55 + .04 * i, noise_w_scale=.7 + .04 * i), include_alignments=True))
        a = np.concatenate([np.concatenate([x.audio_float_array, np.zeros(3500)]) for x in c]); s = REC.create_stream()
        s.accept_waveform(22050, a.astype("f4")); REC.decode_stream(s)
        r = difflib.SequenceMatcher(None, " ".join(norm(txt)), " ".join(norm(s.result.text)), autojunk=False).ratio()
        if r > best[0]: best = (r, i, s.result.text, c)
        if r > .995: break
    print("toma", best[:3], flush=True); return best[3]


if __name__ == "__main__":
    m = PiperVoice.load(sys.argv[1]); sr = 22050; out = []; t = 0; T = []
    for txt, pausa, ritmo in GUION:
        out.append(np.zeros(int(pausa * sr))); t += len(out[-1])
        pal, ini = txt.split(), t; W = []; k = 0
        for ch in mejor_toma(m, txt, ritmo):
            a = ch.audio_float_array.astype(float); al = ch.phoneme_alignments
            ini_ch = t; pos = t; s = None; loc = []
            for p in al or []:
                if p.phoneme in (" ",):
                    if s is not None: loc.append((s, pos)); s = None
                elif p.phoneme not in "^$_" and s is None: s = pos
                pos += p.num_samples
            if s is not None: loc.append((s, pos))
            # palabras de esta oración
            n = 1
            while k + n <= len(pal) and not pal[k + n - 1].rstrip('"')[-1] in ".?!": n += 1
            ws = pal[k:k + n]
            if len(loc) != len(ws):
                print("aprox:", ws, len(loc)); L = np.cumsum([0] + [len(w) + 2 for w in ws]) / sum(len(w) + 2 for w in ws)
                loc = [(ini_ch + L[i] * len(a), ini_ch + L[i + 1] * len(a)) for i in range(len(ws))]
            W += [(w, round(x / sr, 3), round(y / sr, 3)) for w, (x, y) in zip(ws, loc)]; k += len(ws)
            out.append(a); t += len(a)
            sil = np.zeros(int(.16 * sr)); out.append(sil); t += len(sil)
        T.append(dict(texto=txt, ini=round(ini / sr, 3), fin=round((t - len(sil)) / sr, 3), palabras=W))
    x = np.concatenate(out); x = x / abs(x).max() * .9
    with wave.open("build/voz.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype("<i2").tobytes())
    json.dump(T, open("build/tiempos.json", "w"), ensure_ascii=False, indent=0)
    for l in T: print(l["ini"], l["fin"], l["texto"][:50], [(w[0], w[1]) for w in l["palabras"]][-4:])
