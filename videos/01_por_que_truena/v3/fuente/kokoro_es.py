"""Voz de hombre en rioplatense: Kokoro (em_alex, Apache-2.0) con fonemas propios: "ll/y" como "sh" y seseo."""
import numpy as np, onnxruntime as ort, re, os
D = os.environ.get("KOKORO", "vh/kokoro-multi-lang-v1_0/kokoro-multi-lang-v1_0")


class Voz:
    sr = 24000

    def __init__(s, hablante=29):
        s.o = ort.InferenceSession(D + "/model.onnx"); s.tok = {}
        for l in open(D + "/tokens.txt", encoding="utf8").read().split("\n"):
            if l: a, b = l.rsplit(" ", 1); s.tok[a or " "] = int(b)
        v = np.fromfile(D + "/voices.bin", "f4"); s.v = v.reshape(-1, 510, 256)[hablante] if v.size % (510 * 256) == 0 else v.reshape(-1, 511, 256)[hablante]
        from piper.phonemize_espeak import EspeakPhonemizer
        s.e = EspeakPhonemizer()

    def fonemas(s, t):
        p = " ".join("".join(x) for x in s.e.phonemize("es-419", t)); p = re.sub("[\u032a\u0361\u031e]", "", p)
        return p.replace("ʝ", "ʃ").replace("ɟ", "ʃ").replace("ʎ", "ʃ").replace("tʃ", "ʧ")

    def decir(s, t, vel=1.):
        p = s.fonemas(t); i = [s.tok[c] for c in p if c in s.tok]; falta = {c for c in p if c not in s.tok}
        if falta: print("sin token:", falta)
        n = [x.name for x in s.o.get_inputs()]; a = s.o.run(None, {n[0]: np.array([[0] + i + [0]], "i8"), n[1]: s.v[len(i)][None], n[2]: np.array([vel], "f4")})[0].ravel()
        k = np.where(abs(a) > .01)[0]; return a[max(0, k[0] - 600):k[-1] + 1500]


if __name__ == "__main__":
    import voz, voz_hombre as h, wave
    R = voz.reconocedor(); m = Voz()
    for t in ["Nunca escuchaste un rayo.", "Escuchaste otra cosa.", "Nunca, escuchaste, un rayo..."]:
        print(m.fonemas(t))
        for v in (.8, .9, 1.):
            a = m.decir(t, v); a = a / abs(a).max(); st = R.create_stream(); st.accept_waveform(m.sr, a); R.decode_stream(st); print(v, round(len(a) / m.sr, 2), round(h.tono(a, m.sr)), st.result.text)
