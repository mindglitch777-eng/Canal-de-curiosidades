"""Videos rotos a propósito: cada defecto tiene que encender su alarma, y solo la suya."""
import json, subprocess
import pytest
from canal import control, producir, publicar

BASE = "testsrc2=s={s}:r={r}:d=4,scroll=h=0.02"
VOZ = "sine=f=440:d=4:r=48000"


def fabrica(f, video=None, audio=None, s="1080x1920", r=30, vf="null", af="volume=-14.5dB,alimiter=limit=0.8:level=disabled", extra=()):
    video = video or BASE.format(s=s, r=r)
    a = ["-f", "lavfi", "-i", audio or VOZ, "-af", af, "-c:a", "aac"] if audio != "" else []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", video, *a, "-vf", vf, "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", *extra, str(f)], check=True)
    return f


def malas(f, cfg):
    return [x["prueba"] for x in control.tecnico(f, "corto", cfg) if x["nivel"] == "falla"]


@pytest.fixture
def cfg(canal):
    return dict(canal.config(), duracion=dict(corto=[3, 5]))


@pytest.fixture(scope="session")
def nivel(tmp_path_factory):
    """Ajusta el ruido de prueba a -14 LUFS una sola vez."""
    import re
    e = subprocess.run(["ffmpeg", "-f", "lavfi", "-i", VOZ, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return f"volume={-14 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]):.1f}dB"


def test_uno_sano_pasa(tmp_path, cfg, nivel):
    assert malas(fabrica(tmp_path / "a.mp4", af=nivel), cfg) == []


@pytest.mark.parametrize("k,espera", [
    (dict(vf="drawbox=0:0:iw:ih:black:fill:enable='between(t,2,2.6)'"), ["sin cuadros negros"]),
    (dict(vf="loop=60:1:45,trim=duration=4"), ["nada queda congelado más de 1,5 s"]),
    (dict(s="1920x1080"), ["1080x1920"]),
    (dict(r=24), ["30 cuadros por segundo"]),
    (dict(af="{n},volume=0:enable='between(t,1,3)'"), ["sin silencios muertos"]),
    (dict(af="{n},volume=-9dB"), ["volumen parejo con el resto (-14 LUFS)"]),
    (dict(af="{n},volume=20dB"), ["volumen parejo con el resto (-14 LUFS)", "el sonido no satura"]),
    (dict(af="{n},atrim=0:3.5"), ["imagen y sonido terminan juntos"]),
    (dict(vf="drawbox=0:0:iw:ih:gray:fill:enable='lt(t,1)'"), ["el primer cuadro tiene contenido", "algo se mueve en el primer segundo"]),
    (dict(extra=("-t", "2")), ["dura entre 3 y 5 s"]),
])
def test_cada_rotura_se_detecta(tmp_path, cfg, nivel, k, espera):
    k = dict(k); k["af"] = k.get("af", "{n}").format(n=nivel)
    assert malas(fabrica(tmp_path / "a.mp4", **k), cfg) == espera


def test_sin_sonido_corrupto_o_vacio(tmp_path, cfg):
    assert malas(fabrica(tmp_path / "a.mp4", audio=""), cfg) == ["tiene imagen y sonido"]
    (tmp_path / "b.mp4").write_bytes(b"\0" * 5000); assert malas(tmp_path / "b.mp4", cfg) == ["el archivo se puede abrir"]


def test_rotulos_cortados_tapados_y_encimados():
    t = [f"{1 + i / 30:.2f}" for i in range(10)]
    ok = ["A", 100, 500, 400, 600]
    assert control.rotulos({x: [ok, ["B", 100, 700, 400, 800]] for x in t}) == ({}, {})
    fuera, _ = control.rotulos({x: [["CORTADO", -30, 500, 300, 600], ["TAPADO", 100, 1580, 400, 1700]] for x in t})
    assert set(fuera) == {"CORTADO", "TAPADO"}
    _, choque = control.rotulos({x: [ok, ["B", 300, 550, 700, 650]] for x in t})
    assert set(choque) == {"A / B"}
    dos = {f"{b + i / 30:.2f}": [["DOS PASADAS", -30, 500, 300, 600]] for b in (1, 5) for i in range(5)}
    assert control.rotulos(dos) == ({}, {})
    assert control.rotulos({x: [["PASA", -30, 500, 300, 600]] for x in t[:5]}) == ({}, {})     # transición


JURADO = {k: dict(bien=True, que_vi="miré los cuarenta cuadros de la hoja uno por uno") for k in [*control.JURADO, "sin_esquemas", "lugar_con_fondo", "objeto_personaje", "eventos_en_pantalla"]}
JURADO["eventos_en_pantalla"]["eventos"] = [[i * 3, f"pasa la cosa {i}"] for i in range(13)]


@pytest.fixture
def terminado(canal, tmp_path, monkeypatch, nivel):
    from canal import datos
    monkeypatch.setattr(datos, "RAIZ", tmp_path)
    c = tmp_path / "videos" / "90_prueba"; c.mkdir(parents=True)
    fabrica(c / "90_prueba.mp4", af=nivel)
    (c / "ficha.json").write_text(json.dumps(dict(numero=90, titulo="Prueba", motor="reto", formato="corto", textos=dict(youtube_titulo="T", youtube_descripcion="d", tiktok="t", instagram="i", comentario="c"))))
    monkeypatch.setattr(control, "completo", lambda c, cfg=None: [dict(nivel="bien", prueba="x", dato="")])
    return c


def test_sin_jurado_no_hay_aprobacion(terminado, canal):
    for r in ({}, dict(JURADO, datos=dict(bien=False, que_vi="una frase dice más de lo que dice la fuente citada")), dict(JURADO, dibujo=dict(bien=True, que_vi="ok"))):
        with pytest.raises(producir.Freno, match="jurado"):
            control.aprobar(terminado, r)
    assert canal.leer("videos.json", {}) == {}


def test_una_falla_tecnica_no_se_puede_aprobar(terminado, monkeypatch):
    monkeypatch.setattr(control, "completo", lambda c, cfg=None: [dict(nivel="falla", prueba="sin cuadros negros", dato="")])
    with pytest.raises(producir.Freno, match="negros"):
        control.aprobar(terminado, JURADO)


def test_si_el_video_cambia_pierde_la_aprobacion(terminado, canal):
    control.aprobar(terminado, JURADO)
    assert canal.leer("videos.json", {})["90"]["estado"] == "aprobado"
    with open(terminado / "90_prueba.mp4", "ab") as f:
        f.write(b"x")
    with pytest.raises(producir.Freno, match="cambió después del control"):
        publicar.enlazar(90)
