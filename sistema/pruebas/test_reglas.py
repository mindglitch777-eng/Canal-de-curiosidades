"""Las reglas frenan, se corrigen con evidencia y nadie empieza otro video sin anotar lo aprendido."""
import json, shutil
import pytest
from pathlib import Path
from conftest import lista, nodo, video
from canal import __main__ as orden, control, guion, medir, producir, reglas, tareas

V = Path(__file__).resolve().parent.parent / "videos"


@pytest.fixture
def nuevo(canal, tmp_path, monkeypatch):
    monkeypatch.setattr(reglas, "ARCHIVO", Path(shutil.copy(reglas.ARCHIVO, tmp_path / "reglas.json")))
    c = tmp_path / "52_menique_y_sigues"; c.mkdir()
    for f in ("ficha.json", "g.txt"):
        shutil.copy(V / c.name / f, c / f)
    return c


def rotas(c):
    return {x["prueba"].split(":")[0][6:] for x in guion.revisar(c) if x["nivel"] == "falla" and x["prueba"].startswith("regla")}


def ficha(c, cambio):
    f = json.loads((c / "ficha.json").read_text(encoding="utf-8")); cambio(f); (c / "ficha.json").write_text(json.dumps(f), encoding="utf-8")


def test_los_guiones_nuevos_pasan_y_los_viejos_no_las_llevan(nuevo):
    assert rotas(nuevo) == set() and rotas(V / "50_brazo_que_sube") == set()
    assert not reglas.critica(V / "50_brazo_que_sube")["pocos_carteles"][0]


@pytest.mark.parametrize("cambio,regla", [
    (lambda f: f["sucesos"][0].update(tipo="pregunta"), "acto_primero"),
    (lambda f: f["sucesos"][1].update(tipo="pregunta"), "acto_primero"),
    (lambda f: [f["sucesos"][i].update(tipo="explica") for i in (4, 5)], "sin_explicar"),
    (lambda f: [f["sucesos"][i].update(tipo="pregunta") for i in (4, 5)], "siempre_pasa_algo"),
    (lambda f: f.update(giro=f["sucesos"][1]["dice"]), "lo_peor_se_ve"),
    (lambda f: [x.pop("revela", 0) for x in f["sucesos"]], "corte_final"),
    (lambda f: [x.pop("revela", 0) for x in f["sucesos"][-3:]], "corte_final"),
    (lambda f: f.update(vivido=1), "tema_cotidiano"),
    (lambda f: f.update(sucesos=[]), "acto_primero"),
    (lambda f: f["sucesos"].pop(3), "siempre_pasa_algo"),
    (lambda f: f["sucesos"][3].update(se_ve=f["sucesos"][2]["se_ve"]), "siempre_pasa_algo"),
])
def test_cada_error_viejo_frena(nuevo, cambio, regla):
    ficha(nuevo, cambio)
    assert regla in rotas(nuevo)


def test_los_carteles_frenan(nuevo):
    limpia = "toma('a',t=>{cama()});\n" * 7 + "toma('b',t=>{rotulo('¡EPA!',540,900,K('dedo'),ROJ)});\n"
    (nuevo / "escena.js").write_text(limpia); assert rotas(nuevo) == set()
    (nuevo / "escena.js").write_text(limpia.replace("¡EPA!", "MORADO")); assert rotas(nuevo) == {"cartel_que_repite"}
    (nuevo / "escena.js").write_text("toma('b',t=>{grande('¡EPA!',540,900,90)});\n" + limpia); assert "arranque_sin_cartel" in rotas(nuevo)
    (nuevo / "escena.js").write_text(limpia.replace("cama()", "rotulo(k?'¡EPA!':'¡UY!',540,900,1)")); assert {"pocos_carteles", "arranque_sin_cartel"} <= rotas(nuevo)


def test_el_jurado_tiene_que_contar_que_pasa_segundo_a_segundo(nuevo):
    bien = dict(bien=True, que_vi="miré los cuarenta cuadros de la hoja uno por uno")
    r = {k: dict(bien) for k in ("sin_esquemas", "lugar_con_fondo", "objeto_personaje")}
    E = [[i * 3.5 + (.3 if not i else 0), f"pasa la cosa {i}"] for i in range(9)]
    falta = lambda ev: reglas.jurado_falta(52, dict(r, eventos_en_pantalla=dict(bien, eventos=ev)), 31)
    assert falta(E) == [] and reglas.jurado_falta(50, {}) == []
    assert falta([]) == falta(E[1:]) == falta(E[:3] + E[5:]) == falta(E[:6]) == ["eventos_en_pantalla"]
    assert "sin_esquemas" in reglas.jurado_falta(52, dict(r, sin_esquemas=dict(bien, bien=False)))


def medido(canal, tmp_path, *ns, vistas=1000):
    canal.guardar("videos.json", {str(n): video(n, redes=dict(instagram=dict(id=f"p{n}"))) for n in ns})
    medir.importar(lista(tmp_path, *[nodo(f"p{n}", vistas=vistas if n % 2 else vistas * 3) for n in ns]))


def test_sin_leccion_no_se_empieza_otro_y_la_leccion_crea_una_regla_que_frena(nuevo, canal, tmp_path, monkeypatch):
    monkeypatch.setattr(orden, "VIDEOS", tmp_path / "v"); medido(canal, tmp_path, 60)
    assert any(t["hacer"] == "aprender" and t["videos"] == ["60"] for t in tareas.hoy())
    with pytest.raises(producir.Freno, match="lección"):
        orden.principal(["nuevo", "61", "x"])
    with pytest.raises(ValueError):
        reglas.leccion(dict(video=60, que_paso="la gente se fue en el segundo cinco", regla="no_existe"))
    reglas.leccion(dict(video=60, que_paso="la gente se fue en el segundo cinco", nueva=dict(id="sin_pausas", tipo="prohibido", texto="Pausas largas al empezar")))
    assert reglas.pendientes() == [] and "sin_pausas" in reglas.jurado_falta(61, {})
    assert "segundo cinco" not in reglas.ARCHIVO.read_text(encoding="utf-8")      # lo nuestro no va al repositorio público
    assert orden.principal(["nuevo", "61", "x"]) == 0


def test_nuestros_numeros_ponen_en_duda_una_regla(nuevo, canal, tmp_path):
    ns = range(70, 80); medido(canal, tmp_path, *ns)                                # los pares rinden el triple
    canal.guardar("auditoria.json", {str(n): dict(sin_esquemas=dict(bien=n % 2 == 1), lugar_con_fondo=dict(bien=n % 2 == 0)) for n in ns})
    b = reglas.balance()
    assert (b["sin_esquemas"]["dice"], b["lugar_con_fondo"]["dice"], b["acto_primero"]["dice"]) == ("en duda", "confirmada", "faltan datos")
    assert any(t["hacer"] == "revisar_reglas" and t["reglas"] == ["sin_esquemas"] for t in tareas.hoy())
