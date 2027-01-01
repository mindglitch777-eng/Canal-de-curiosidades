"""Voz que falla, dibujo que falla, y un video chico hecho de verdad con el motor."""
import json, shutil, subprocess
from pathlib import Path
import pytest
from canal import control, producir


@pytest.fixture
def trabajo(canal, tmp_path, monkeypatch):
    monkeypatch.setattr(producir, "TRABAJO", tmp_path / "trabajo"); monkeypatch.setenv("GEMINI_API_KEY", "x")
    c = tmp_path / "91_mini"; c.mkdir(); (c / "g.txt").write_text("hola mundo esto es una prueba"); w = tmp_path / "w"; w.mkdir()
    return c, w


def servicio(monkeypatch, respuestas):
    """Simula el servicio de voz: cada llamada devuelve lo que se escucha, o un error."""
    pedidos, dicho, real = [], {}, producir.correr
    def correr(*a, **k):
        if "v.py" in str(a[1]):
            pedidos.append(a[3]); r = respuestas[len(pedidos) - 1]
            if r is None: raise producir.Freno("HTTP 429")
            Path(a[5]).write_bytes(b"wav"); dicho[str(a[5])] = r; return ""
        Path(a[-1]).write_bytes(Path(a[a.index("-i") + 1]).read_bytes()); return ""
    monkeypatch.setattr(producir, "correr", correr); monkeypatch.setattr(producir, "escuchar", lambda f, tramo=None: dicho[str(f)])
    return pedidos


BIEN = "hola mundo esto es una prueba"


def test_si_un_modelo_se_queda_sin_cupo_usa_el_otro(trabajo, canal, monkeypatch):
    p = servicio(monkeypatch, [None, BIEN]); producir.voz(*trabajo, canal.config())
    assert p == canal.config()["voz"]["modelos"] and (trabajo[0] / "voz.mp3").exists()


def test_si_la_voz_dice_otra_cosa_frena(trabajo, canal, monkeypatch):
    servicio(monkeypatch, ["nada que ver", "tampoco", "ni así"])
    with pytest.raises(producir.Freno, match="la voz no salió bien"):
        producir.voz(*trabajo, canal.config())
    assert not (trabajo[0] / "voz.mp3").exists()


def test_la_voz_ya_hecha_no_se_vuelve_a_pedir(trabajo, canal, monkeypatch):
    p = servicio(monkeypatch, [BIEN]); producir.voz(*trabajo, canal.config()); producir.voz(*trabajo, canal.config())
    (trabajo[1] / "Iapetus.wav").unlink(); producir.voz(*trabajo, canal.config())
    assert len(p) == 1


def test_sin_clave_avisa_claro(trabajo, canal, monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY")
    with pytest.raises(producir.Freno, match="GEMINI_API_KEY"):
        producir.voz(*trabajo, canal.config())


ESCENA = "toma('',t=>{rayosFondo(TT,'#8a1f4a','#a02a5c');busto(PRO,{ab:1.2,ba:.3+.3*sen(t*9)},{s:1.7,x:540+60*sen(t*3),y:900});rotulo('PRUEBA',540,1900,.1,AMB)});toma('dos',t=>{rejilla(TT);persona({x:540+90*sen(t*4),y:1700,rx:1,org:()=>organos({cer:1})})},{tr:'flash'});"


@pytest.fixture
def mini(canal, tmp_path, monkeypatch):
    monkeypatch.setattr(producir, "TRABAJO", tmp_path / "trabajo")
    c = tmp_path / "91_mini"; c.mkdir(); W = [[.1, .8, "uno"], [1.1, 1.8, "dos"]]
    (c / "w.json").write_text(json.dumps(dict(w=W, f=[.1, 1.1], d=2, s=[W], cu=[]))); (c / "cfg.json").write_text("{}"); (c / "g.txt").write_text("uno dos"); (c / "escena.js").write_text(ESCENA)
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "anoisesrc=d=2:c=pink:a=0.3:r=24000", str(c / "voz_lista.mp3")], check=True)
    return c


def test_video_chico_de_verdad(mini, canal):
    f = producir.exportar(mini)
    P = control.tecnico(f, "corto", dict(canal.config(), duracion=dict(corto=[1, 3])))
    assert [x for x in P if x["nivel"] == "falla"] == []
    r = json.loads((producir.TRABAJO / "91_mini/rotulos.json").read_text())
    assert any(q[0] == "PRUEBA" for v in r.values() for q in v)
    assert control.rotulos(r) == ({}, {})      # pedido en y=1900: el motor lo sube a la zona visible


def test_un_error_de_dibujo_frena(mini):
    (mini / "escena.js").write_text("toma('',t=>{noExiste(1)});")
    with pytest.raises(producir.Freno, match="noExiste"):
        producir.hoja(mini, 2)
