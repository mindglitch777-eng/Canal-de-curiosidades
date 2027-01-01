"""El control del guion: el video 49 pasa, y cada forma de arruinarlo se detecta."""
import json, shutil
import pytest
from pathlib import Path
from canal import guion

V = Path(__file__).resolve().parent.parent / "videos"


@pytest.fixture
def bueno(canal, tmp_path):
    c = tmp_path / "49_pie_y_seis"; c.mkdir()
    for f in ("ficha.json", "g.txt", "cfg.json"):
        shutil.copy(V / "49_pie_y_seis" / f, c / f)
    return c


def fallas(c):
    return [x["prueba"] for x in guion.revisar(c) if x["nivel"] == "falla"]


def cambiar(c, a, b):
    t = (c / "g.txt").read_text(encoding="utf-8"); assert a in t
    (c / "g.txt").write_text(t.replace(a, b), encoding="utf-8")


def ficha(c, **k):
    f = json.loads((c / "ficha.json").read_text(encoding="utf-8")); f.update(k)
    (c / "ficha.json").write_text(json.dumps(f), encoding="utf-8")


def test_el_bueno_pasa(bueno):
    assert fallas(bueno) == []


@pytest.mark.parametrize("de,a,espera", [
    ("Tu pie derecho te va a traicionar en quince segundos.", "Hola a todos, hoy vamos a ver por qué tu pie se mueve solo.", "sin arranque de plantilla"),
    ("Tu pie derecho te va a traicionar en quince segundos.", "Tu pie derecho, que parece muy obediente, en realidad te va a traicionar dentro de quince segundos.", "gancho de 14 palabras o menos"),
    ("Tu pie derecho te va a traicionar en quince segundos.", "El seis gira al revés que tu pie.", "el gancho no regala la respuesta"),
    ("El seis gira al revés que tu pie.", "Es un misterio.", "la respuesta está textual en el guion y no llega temprano"),
    ("Igual se te escapa.", "Sigue.", "hay un segundo gancho entre el 30 % y el 85 %"),
    ("¿Te costó menos?", "¿Vos podés?", "español neutro, sin voseo"),
    ("¿Te costó menos?", "Suscríbete.", "sin frases tibias ni pedidos de like"),
    ("prefiere mover", "suele mover", "cada afirmación está en el guion, con su fuente y la cita que la respalda"),
    ("Ahora hazlo con la mano izquierda.", "Ahora hazlo con la mano izquierda y también con el otro pie y con los ojos cerrados y con la cabeza inclinada hacia el costado.", "ninguna frase pasa de 20 palabras"),
    ("Ahora hazlo con la mano izquierda.", "Pruébalo tú. " * 40, "dura lo pedido (corto: 20 a 36 s)"),
])
def test_cada_defecto_frena(bueno, de, a, espera):
    cambiar(bueno, de, a)
    assert espera in fallas(bueno)


def test_una_sola_fuente_o_sin_cita_frena(bueno):
    ficha(bueno, fuentes=["https://pubmed.ncbi.nlm.nih.gov/7162702/"])
    assert "2 fuentes o más, todas con enlace" in fallas(bueno)
    f = json.loads((bueno / "ficha.json").read_text()); f["afirmaciones"][0]["cita"] = ""; ficha(bueno, **f)
    assert any("cita" in x for x in fallas(bueno))


def test_ficha_incompleta_rota_o_ausente(bueno):
    ficha(bueno, destinatario=""); assert fallas(bueno) == ["la ficha está completa"]
    (bueno / "ficha.json").write_text("{"); assert fallas(bueno) == ["ficha.json y g.txt se pueden leer"]
    (bueno / "g.txt").unlink(); assert not guion.aprobado(guion.revisar(bueno))


def test_textos_largos_y_tema_repetido(bueno, canal):
    f = json.loads((bueno / "ficha.json").read_text()); f["textos"]["youtube_titulo"] = "x" * 101; ficha(bueno, **f)
    canal.guardar("videos.json", {"7": dict(titulo=f["titulo"])})
    assert {"textos listos para las tres redes", "no repite un video hecho"} <= set(fallas(bueno))


def test_los_videos_heredados_siguen_pasando(canal):
    for c in sorted(V.iterdir()):
        assert fallas(c) == [], c.name


def test_los_indicios_avisan_pero_no_frenan(bueno):
    def avisos(): return {x["prueba"] for x in guion.revisar(bueno) if x["nivel"] == "aviso" and x["prueba"].startswith("indicio")}
    antes = avisos(); assert any("después de la respuesta" in a for a in antes) and any("mandárselo" in a for a in antes)
    cambiar(bueno, "Cuéntame qué hizo tu pie.", "Envíaselo a quien dice que controla su cuerpo.")
    assert not any("mandárselo" in a for a in avisos())
    ficha(bueno, giro="Ahora hazlo con la mano izquierda.")
    assert not any("después de la respuesta" in a for a in avisos()) and not fallas(bueno)
