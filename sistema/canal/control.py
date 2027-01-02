"""Control de calidad del video terminado. Son dos barreras y hacen falta las dos:
  1. las pruebas automáticas de este archivo, sobre el mp4 que se va a publicar;
  2. el jurado: Claude mira la hoja de cuadros con cinco preguntas y deja escrito qué vio.
La aprobación queda atada a la huella del archivo: si el video cambia, se pierde.
"""
import hashlib, json, re, subprocess
from pathlib import Path
from . import datos as D, guion, producir, reglas

JURADO = {
    "primer_segundo": "Sin sonido, ¿el primer cuadro frena el dedo y se entiende de qué va?",
    "se_entiende_mudo": "Mirando solo la hoja, ¿se sigue la historia?",
    "dibujo": "¿Hay algo cortado, encimado, deforme, vacío o ilegible? Decir en qué cuadros se miró.",
    "datos": "Actuando como alguien que quiere desmentirlo: ¿alguna frase o imagen dice más de lo que dicen las fuentes?",
    "lo_mandaria": "¿A quién se lo mandaría alguien, y por qué hoy?",
}


def huella(f):
    return hashlib.sha256(Path(f).read_bytes()).hexdigest()


def _ff(*a):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *map(str, a)], capture_output=True, text=True).stderr


def tecnico(mp4, formato="largo", cfg=None):
    """Pruebas que solo necesitan el mp4."""
    cfg, P = cfg or D.config(), []
    def p(nombre, bien, dato="", nivel="falla"):
        P.append(dict(nivel="bien" if bien else nivel, prueba=nombre, dato=str(dato)))
    q = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(mp4)], capture_output=True, text=True)
    if q.returncode:
        return [dict(nivel="falla", prueba="el archivo se puede abrir", dato=q.stderr[-200:])]
    j = json.loads(q.stdout); v = next((s for s in j["streams"] if s["codec_type"] == "video"), None); a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    if not v or not a:
        return [dict(nivel="falla", prueba="tiene imagen y sonido", dato=f"video {bool(v)}, audio {bool(a)}")]
    d = float(j["format"]["duration"]); lo, hi = cfg["duracion"][formato]
    p("1080x1920", (v["width"], v["height"]) == (1080, 1920), f"{v['width']}x{v['height']}")
    p("30 cuadros por segundo", v["r_frame_rate"] == "30/1", v["r_frame_rate"])
    p("formato que aceptan las tres redes", (v["codec_name"], v["pix_fmt"], a["codec_name"]) in [("h264", "yuv420p", "aac"), ("h264", "yuvj420p", "aac")], f"{v['codec_name']} {v['pix_fmt']} {a['codec_name']}")
    p(f"dura entre {lo} y {hi} s", lo <= d <= hi, f"{d:.1f} s")
    p("imagen y sonido terminan juntos", abs(float(v.get("duration", d)) - float(a.get("duration", d))) < .25, f"{v.get('duration')} / {a.get('duration')}")
    p("pesa menos de 95 MB", Path(mp4).stat().st_size < 95e6, f"{Path(mp4).stat().st_size / 1e6:.0f} MB")
    e = _ff("-i", mp4, "-vf", "scale=270:-2,blackdetect=d=0.2:pix_th=0.06,freezedetect=n=0.0006:d=1.5", "-af", "ebur128=peak=true,silencedetect=n=-45dB:d=1.2", "-f", "null", "-")
    ln = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]); pk = float((re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e) or ["0"])[-1])
    p("volumen parejo con el resto (-14 LUFS)", -15.5 <= ln <= -12.5, f"{ln}")
    p("el sonido no satura", pk <= -.3, f"{pk} dB")
    p("sin silencios muertos", "silence_start" not in e, " ".join(re.findall(r"silence_start: [\d.]+", e)))
    p("sin cuadros negros", "black_start" not in e, " ".join(re.findall(r"black_start:[\d.]+", e)))
    p("nada queda congelado más de 1,5 s", "freeze_start" not in e, " ".join(re.findall(r"freeze_start: [\d.]+", e)))
    # primer segundo: ni vacío ni quieto
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-t", "1", "-vf", "fps=4,scale=108:192,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    import numpy as np
    g = np.frombuffer(raw, np.uint8).reshape(-1, 192, 108).astype(float)
    p("el primer cuadro tiene contenido", g[0].std() > 18, f"contraste {g[0].std():.0f}")
    mov = max(abs(x - g[0]).mean() for x in g[1:])
    p("algo se mueve en el primer segundo", mov > 3, f"{mov:.1f}")
    return P


def rotulos(R, minimo=8):
    """R: {segundo: [[texto, x0, y0, x1, y1]]}. Menos de 'minimo' cuadros es una transición, no un error."""
    fuera, choque = {}, {}
    for tt in sorted(R, key=float):
        rs = R[tt]
        for i, (s, x0, y0, x1, y1) in enumerate(rs):
            if x0 < 0 or x1 > 1080 or y1 > 1610 or y0 < 0:
                fuera.setdefault(s, []).append(tt)
            for s2, a0, b0, a1, b1 in rs[i + 1:]:
                if s2 != s and min(x1, a1) - max(x0, a0) > 12 and min(y1, b1) - max(y0, b0) > 14:
                    choque.setdefault(f"{s} / {s2}", []).append(tt)
    def seguidos(v):      # la racha más larga: un mismo texto puede salir de cuadro en dos transiciones
        mejor, r = [], []
        for t in v:
            r = r + [t] if r and float(t) - float(r[-1]) < .05 else [t]
            mejor = max(mejor, r, key=len)
        return mejor
    return tuple({k: f"desde {q[0]} s" for k, v in d.items() for q in [seguidos(v)] if len(q) >= minimo} for d in (fuera, choque))


def completo(carpeta, cfg=None):
    """Guion + técnico + voz contra guion + rótulos + ritmo. Devuelve el informe."""
    c = Path(carpeta).resolve(); cfg = cfg or D.config(); mp4 = c / f"{c.name}.mp4"
    P = guion.revisar(c, cfg)
    if not mp4.exists():
        return P + [dict(nivel="falla", prueba="el video está exportado", dato=str(mp4))]
    f = json.loads((c / "ficha.json").read_text(encoding="utf-8"))
    P += tecnico(mp4, f["formato"], cfg)
    def p(nombre, bien, dato="", nivel="falla"):
        P.append(dict(nivel="bien" if bien else nivel, prueba=nombre, dato=str(dato)))
    texto = (c / "g.txt").read_text(encoding="utf-8")
    w = json.loads((c / "w.json").read_text(encoding="utf-8"))
    p("los subtítulos dicen exactamente el guion", [x[2] for x in w["w"]] == texto.split(), f"{len(w['w'])} palabras")
    cu = w.get("cu", [])
    huecos = [(round(a[1], 1), round(b[0] - a[1], 1)) for a, b in zip(w["w"], w["w"][1:]) if b[0] - a[1] > 1.6 and not any(x <= a[1] + .3 and b[0] <= y + .3 for x, y in cu)]
    p("sin baches en el relato", not huecos, huecos)
    t = producir.TRABAJO / c.name
    q = producir.igualdad(producir.escuchar(mp4), texto)
    sola = producir.igualdad(producir.escuchar(t / "voz.wav"), texto) if (t / "voz.wav").exists() else .85
    p("la voz se entiende con música y efectos", q >= .5 and q >= sola - .15, f"un oído automático reconoce el {q:.0%} (la voz sola, {sola:.0%})")
    if (t / "ev.json").exists():
        ts = sorted(x[0] for x in json.loads((t / "ev.json").read_text())); L = [b - a for a, b in zip(ts, ts[1:] + [w["d"]])]
        p("cambia de plano cada 5,5 s o menos en promedio", sum(L) / len(L) <= 5.5, f"{len(L)} planos, {sum(L) / len(L):.1f} s")
        p("ningún plano pasa de 9 s", max(L) <= 9, f"{max(L):.1f} s en el {ts[L.index(max(L))]:.1f}", "aviso")
    if (t / "rotulos.json").exists():
        fuera, choque = rotulos(json.loads((t / "rotulos.json").read_text()))
        p("ningún rótulo se corta ni queda debajo de los botones", not fuera, fuera)
        p("los rótulos no se enciman", not choque, choque)
    return P


def aprobar(carpeta, respuestas):
    """Cierra el control. Exige todas las pruebas en verde y las cinco respuestas del jurado."""
    c = Path(carpeta).resolve(); P = completo(c)
    malas = [x["prueba"] for x in P if x["nivel"] == "falla"]
    if malas:
        raise producir.Freno("no pasa el control: " + "; ".join(malas))
    falta = [k for k in JURADO if not (respuestas.get(k, {}).get("bien") is True and len(respuestas[k].get("que_vi", "").split()) >= 8)]
    f = json.loads((c / "ficha.json").read_text(encoding="utf-8")); mp4 = c / f"{c.name}.mp4"
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)], capture_output=True, text=True).stdout)
    falta += reglas.jurado_falta(f["numero"], respuestas, d)
    if falta:
        raise producir.Freno("el jurado no aprobó o no explicó: " + ", ".join(falta))
    (c / "control.json").write_text(json.dumps(dict(huella=huella(mp4), cuando=D.ahora().isoformat(timespec="seconds"), pruebas=P, jurado=respuestas), ensure_ascii=False, indent=1), encoding="utf-8")
    if reglas.rige(f["numero"]):      # qué reglas cumplió: con esto se compara después cómo le fue
        M = D.leer("auditoria.json", {}); M[str(f["numero"])] = {r["id"]: dict(bien=True, que_vi=respuestas.get(r["id"], {}).get("que_vi", "control automático")) for r in reglas.todas()["reglas"]}
        D.guardar("auditoria.json", M)
    vs = D.leer("videos.json", {}); k = str(f["numero"])
    vs[k] = dict(vs.get(k, {}), nombre=c.name, titulo=f["titulo"], motor=f["motor"], segundos=round(d, 1), estado="aprobado", huella=huella(mp4), textos=f["textos"], redes=vs.get(k, {}).get("redes", {}))
    vs[k].pop("url", None)
    D.guardar("videos.json", vs)
    return P
