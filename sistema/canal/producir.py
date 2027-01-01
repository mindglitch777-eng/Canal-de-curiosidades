"""De guion a video: voz, tiempos, cuadros, sonido y mp4. Cada paso se saltea si ya está hecho."""
import difflib, json, os, re, shutil, subprocess, sys
from pathlib import Path
from . import datos as D

MOTOR = D.RAIZ / "motor"
TRABAJO = Path(os.environ.get("CANAL_TRABAJO", "/tmp/canal"))
ASR = Path("/tmp/w/asr/sherpa-onnx-whisper-base")


class Freno(Exception):
    """El video no puede seguir. El mensaje dice qué falta."""


def correr(*a, **k):
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True, **k)
    if r.returncode:
        raise Freno(f"{Path(str(a[1] if len(a) > 1 else a[0])).name}: {(r.stderr or r.stdout)[-700:]}")
    return r.stdout


def escuchar(archivo, tramo=None):
    """Transcribe para comprobar que la voz dice lo que dice el guion."""
    import numpy as np, sherpa_onnx as s
    if not ASR.exists():
        raise Freno("falta el oído del control: correr preparar.sh")
    m = lambda q: str(ASR / f"base-{q}")
    r = s.OfflineRecognizer.from_whisper(encoder=m("encoder.int8.onnx"), decoder=m("decoder.int8.onnx"), tokens=m("tokens.txt"), language="es", num_threads=2)
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(archivo), "-ar", "16000", "-ac", "1", "-f", "s16le", "-"]), np.int16) / 32768
    t = []
    for i in range(0, len(x), 16000 * 15):
        q = r.create_stream(); q.accept_waveform(16000, x[i:i + 16000 * 15].astype(np.float32)); r.decode_stream(q); t.append(q.result.text)
    return " ".join(t)


def igualdad(a, b):
    return difflib.SequenceMatcher(None, D.limpio(a).split(), D.limpio(b).split(), autojunk=False).ratio()


def voz(c, w, cfg):
    salida = w / "Iapetus.wav"
    guardada = c / "voz.mp3"
    if salida.exists():
        return
    if guardada.exists():
        correr("ffmpeg", "-v", "error", "-y", "-i", guardada, "-ar", "24000", "-ac", "1", salida); return
    if not os.environ.get("GEMINI_API_KEY"):
        raise Freno("falta la voz: no está la clave GEMINI_API_KEY en el entorno")
    guion, mejor = (c / "g.txt").read_text(encoding="utf-8"), (0, None)
    errores = []
    for i, modelo in enumerate(cfg["voz"]["modelos"] + cfg["voz"]["modelos"][-1:]):
        toma = w / f"toma{i}.wav"
        try:
            correr(sys.executable, MOTOR / "voz/v.py", cfg["voz"]["nombre"], modelo, c / "g.txt", toma)
        except Freno as e:
            errores.append(str(e)[:200]); continue
        if not toma.exists():
            errores.append(f"{modelo}: sin audio"); continue
        q = igualdad(escuchar(toma), guion)
        mejor = max(mejor, (q, toma), key=lambda z: z[0])
        if q >= .85:
            break
    if not mejor[1] or mejor[0] < .7:
        raise Freno(f"la voz no salió bien (coincide {mejor[0]:.0%}). " + " | ".join(errores))
    correr("ffmpeg", "-v", "error", "-y", "-i", mejor[1], "-ar", "24000", "-ac", "1", salida)
    correr("ffmpeg", "-v", "error", "-y", "-i", salida, "-b:a", "128k", guardada)


def preparar(c):
    """Voz y tiempos. Deja el video listo para dibujar y mirar."""
    c = Path(c).resolve(); w = TRABAJO / c.name; w.mkdir(parents=True, exist_ok=True)
    for f in ("g.txt", "cfg.json", "escena.js", "seg.json"):
        if (c / f).exists():
            shutil.copy(c / f, w / f)
    if (c / "voz_lista.mp3").exists():      # voz ya ubicada en sus tiempos: se usa tal cual
        shutil.copy(c / "w.json", w / "w.json")
        correr("ffmpeg", "-v", "error", "-y", "-i", c / "voz_lista.mp3", "-ar", "24000", "-ac", "1", w / "voz.wav")
        return w
    voz(c, w, D.config())
    if not (w / "seg.json").exists():
        correr(sys.executable, MOTOR / "voz/alinea.py", w)
        shutil.copy(w / "seg.json", c / "seg.json")
    correr(sys.executable, MOTOR / "tiempos.py", w)
    shutil.copy(w / "w.json", c / "w.json")
    return w


def hoja(c, n=40):
    """Hoja de control: n cuadros repartidos, para mirarlos de un vistazo."""
    w = preparar(c); d = json.loads((w / "w.json").read_text())["d"]
    err = correr("node", MOTOR / "r.js", w, 4, f"0:{d}:{n}")
    correr("ffmpeg", "-v", "error", "-y", "-i", w / "t/%04d.jpg", "-vf", f"scale=216:-1,tile=10x{-(-n // 10)}", "-frames:v", 1, w / "hoja.jpg")
    if "ERR" in err or "cuadro" in err:
        raise Freno("el dibujo tiene errores: " + err[-600:])
    return w / "hoja.jpg"


def exportar(c):
    c = Path(c).resolve(); w = preparar(c)
    correr("node", MOTOR / "r.js", w, 4)
    sal = c / f"{c.name}.mp4"
    correr("ffmpeg", "-v", "error", "-y", "-framerate", 30, "-i", w / "f/%04d.jpg", "-c:v", "libx264", "-preset", "medium", "-crf", 23, "-maxrate", "4500k", "-bufsize", "9M",
           "-pix_fmt", "yuv420p", "-color_range", "tv", w / "mudo.mp4")
    shutil.rmtree(w / "f")
    return sonido(c)


def sonido(c):
    """Mezcla y suma el sonido. Sirve también para corregir sólo el audio, sin volver a dibujar."""
    c = Path(c).resolve(); w = TRABAJO / c.name; sal = c / f"{c.name}.mp4"
    if not (w / "mudo.mp4").exists():
        correr("ffmpeg", "-v", "error", "-y", "-i", sal, "-c:v", "copy", "-an", w / "mudo.mp4")
    correr(sys.executable, MOTOR / "mezcla.py", w)
    # se codifica, se mide lo que de verdad va a sonar y se corrige: todos los videos igual de fuertes y sin saturar
    sube, techo = 0.0, .7
    for _ in range(5):
        af = f"aresample=48000,volume={sube:.2f}dB,alimiter=limit={techo:.3f}:attack=2:level=disabled"
        correr("ffmpeg", "-v", "error", "-y", "-i", w / "mix.wav", "-af", af, "-c:a", "aac", "-b:a", "192k", w / "audio.m4a")
        x = subprocess.run(["ffmpeg", "-i", str(w / "audio.m4a"), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        lufs, pico = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", x)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", x)[-1])
        if abs(lufs + 14) <= .7 and pico <= -.8:
            break
        sube += -14 - lufs
        if pico > -.8:
            techo *= 10 ** ((-1.2 - pico) / 20)
    correr("ffmpeg", "-v", "error", "-y", "-i", w / "mudo.mp4", "-i", w / "audio.m4a", "-map", "0:v", "-map", "1:a", "-c", "copy", "-shortest", "-movflags", "+faststart", sal)
    return sal


def mirar(c, n=40):
    """La hoja del video YA exportado, con los segundos anotados: es la que mira el jurado."""
    c = Path(c).resolve(); mp4 = c / f"{c.name}.mp4"; w = TRABAJO / c.name; w.mkdir(parents=True, exist_ok=True)
    d = float(correr("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4))
    correr("ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", f"select='isnan(prev_selected_t)+gte(t-prev_selected_t,{d / n:.4f})',scale=216:-1,drawtext=text='%{{pts\\:flt}}':x=4:y=h-24:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6,tile=10x{-(-n // 10)}", "-fps_mode", "vfr", "-frames:v", 1, w / "final.jpg")
    return w / "final.jpg"
