"""Prueba voces de hombre con la misma frase; mide tono y claridad."""
import sherpa_onnx as so, numpy as np, wave, sys, difflib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voz
V = "vh/"; TX = ["Nunca escuchaste un rayo.", "Escuchaste otra cosa."]


class piper:
    """Mismo formato de salida que sherpa, con la librería de Piper."""
    def __init__(s, d, n):
        from piper import PiperVoice
        s.m = PiperVoice.load(f"{d}/{n}.onnx")

    def generate(s, t, sid=0, speed=1.):
        from piper import SynthesisConfig
        from types import SimpleNamespace as O
        c = list(s.m.synthesize(t, SynthesisConfig(length_scale=1 / speed, noise_scale=.6, noise_w_scale=.85))); return O(samples=np.concatenate([x.audio_float_array for x in c]), sample_rate=c[0].sample_rate)


def kokoro(d=V + "kokoro-multi-lang-v1_0/kokoro-multi-lang-v1_0"): return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=f"{d}/model.onnx", voices=f"{d}/voices.bin", tokens=f"{d}/tokens.txt", data_dir=f"{d}/espeak-ng-data", lang="es", lexicon="", dict_dir=f"{d}/dict"), num_threads=4)))
def tono(a, sr):
    f = []
    for i in range(0, len(a) - 2048, 1024):
        x = a[i:i + 2048]
        if x.std() < .03: continue
        c = np.correlate(x, x, "full")[2047:]; lo, hi = sr // 350, sr // 65; k = lo + c[lo:hi].argmax()
        if c[k] > .4 * c[0]: f.append(sr / k)
    return np.median(f) if f else 0
if __name__ == "__main__":
    R = voz.reconocedor(); C = {"ald": (piper(V + "vits-piper-es_MX-ald-medium/vits-piper-es_MX-ald-medium", "es_MX-ald-medium"), 0), "davefx": (piper(V + "vits-piper-es_ES-davefx-medium/vits-piper-es_ES-davefx-medium", "es_ES-davefx-medium"), 0), "claude": (piper("v_es_MX-claude-high/vits-piper-es_MX-claude-high", "es_MX-claude-high"), 0), "alex": (kokoro(), 29)}
    for n, (m, s) in C.items():
        for v in (.88, .95):
            for j, t in enumerate(TX):
                g = m.generate(t, sid=s, speed=v); a = np.array(g.samples, "f4"); a = a / abs(a).max(); st = R.create_stream(); st.accept_waveform(g.sample_rate, a); R.decode_stream(st)
                with wave.open(f"g/{n}_{v}_{j}.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(g.sample_rate); w.writeframes((a * 32000).astype("<i2").tobytes())
                print(n, v, j, f"{len(a)/g.sample_rate:.2f}s tono {tono(a, g.sample_rate):.0f} Hz |", st.result.text)
