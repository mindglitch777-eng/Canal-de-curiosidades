import json
import pytest
from conftest import lista, nodo, reel, video
from canal import aprender, investigar, medir, publicar, tareas, temas


def guardar(tmp, reels, envuelto=False):
    v = dict(json=dict(reels=reels)); f = tmp / "r.txt"
    f.write_text("ruido previo\n" + json.dumps([dict(type="text", text=json.dumps(v))] if envuelto else v), encoding="utf-8"); return str(f)


@pytest.mark.parametrize("envuelto", [False, True])
def test_importa_y_no_duplica(canal, tmp_path, envuelto):
    f = guardar(tmp_path, [reel(i) for i in range(5)] + [dict(reel(9), playsCount=None)], envuelto)
    assert investigar.importar(f)["nuevos"] == 5 and investigar.importar(f)["nuevos"] == 0


def test_respuesta_de_error_no_rompe_los_datos(canal, tmp_path):
    investigar.importar(guardar(tmp_path, [reel(1)]))
    f = tmp_path / "mal.txt"; f.write_text('HasData API error: 429 {"status":"error"}')
    with pytest.raises(ValueError): investigar.importar(f)
    assert len(canal.leer("virales.json", {})) == 1


def test_explota_se_mide_contra_la_propia_cuenta(canal, tmp_path):
    chica = [reel(i, "chica", 2000) for i in range(6)] + [reel(99, "chica", 90000, texto="Haz el reto")]
    grande = [reel(100 + i, "grande", 1_000_000) for i in range(6)]
    investigar.importar(guardar(tmp_path, chica + grande))
    r = {x["id"]: x for x in investigar.analizar()}
    assert r["99"]["explota"] and r["99"]["veces"] == 45 and not r["101"]["explota"]


def test_un_reel_recien_subido_no_baja_el_promedio(canal, tmp_path, monkeypatch):
    monkeypatch.setenv("CANAL_AHORA", "2026-12-31T12:00:00+00:00")
    investigar.importar(guardar(tmp_path, [reel(i, vistas=1000) for i in range(5)] + [reel(50 + i, vistas=1, dias=0) for i in range(9)]))
    assert next(x for x in investigar.analizar() if x["id"] == "0")["veces"] == 1


@pytest.mark.parametrize("t,m", [("Haz el reto: 30 segundos", "reto"), ("¿Alguna vez te has dado cuenta?", "te_pasa"), ("¿Por qué el cielo es azul?", "por_que"), ("Un gusano en el pescado", "asco"), ("La tele la inventó un señor", "dato")])
def test_motor(t, m): assert investigar.motor(t) == m


def test_un_caso_enorme_no_domina_el_peso():
    base = dict(motor="reto", maduro=True, explota=True)
    assert investigar.por_motor([dict(base, veces=5000)])["reto"]["peso"] < 2


def test_metricas_historia_sin_repetir(canal, tmp_path):
    canal.guardar("videos.json", {"1": video(1, redes=dict(instagram=dict(id="a", estado="publicado", fecha="2027-01-05T12:00:00Z")))})
    for _ in range(2): medir.importar(lista(tmp_path, nodo("a", vistas=500, shares=5, averageTimeWatched=15)))
    medir.importar(lista(tmp_path, nodo("a", vistas=900, medido="2027-01-11T00:00:00Z")))
    assert len(canal.leer("publicaciones.json", {})["a"]["historia"]) == 2


def test_retencion_y_compartidos(canal, tmp_path):
    canal.guardar("videos.json", {"1": video(1, redes=dict(instagram=dict(id="a")))})
    medir.importar(lista(tmp_path, nodo("a", vistas=1000, shares=12, averageTimeWatched=15)))
    x = medir.resultados()[0]
    assert (x["mirado"], x["compartidos_mil"], x["veredicto"]) == (.5, 12, "GANADOR: hacer otro igual")


def test_cero_vistas_no_rompe(canal, tmp_path):
    medir.importar(lista(tmp_path, nodo("a", vistas=0, shares=0, averageTimeWatched=0)))
    assert medir.resultados()[0]["veredicto"] == "no lo mostraron" and medir.informe()


def test_no_hay_ganador_antes_de_tiempo_ni_con_pocas_vistas(canal, tmp_path):
    medir.importar(lista(tmp_path, nodo("a", vistas=900), nodo("b", vistas=100), nodo("c", vistas=100), nodo("d", vistas=10, fecha="2027-01-09T20:00:00Z")))
    v = {x["id"]: x["veredicto"] for x in medir.resultados()}
    assert "GANADOR" not in v["a"] and v["d"] == "esperar 48 h"


def test_lo_propio_mueve_los_pesos_de_a_poco(canal, tmp_path):
    antes = aprender.pesos()["asco"]
    vs = {str(i): video(i, motor="asco" if i > 5 else "dato", redes=dict(instagram=dict(id=str(i)))) for i in range(1, 9)}
    canal.guardar("videos.json", vs)
    medir.importar(lista(tmp_path, *[nodo(str(i), vistas=10000 if i > 5 else 1000) for i in range(1, 9)]))
    p = aprender.pesos()
    assert antes < p["asco"] < 5 and p["asco"] > p["dato"]


def test_duracion_se_decide_con_retencion(canal, tmp_path):
    assert aprender.duracion_sugerida()[0] == "corto"
    canal.guardar("videos.json", {str(i): video(i, redes=dict(instagram=dict(id=str(i)))) for i in range(1, 5)})
    medir.importar(lista(tmp_path, *[nodo(str(i), averageTimeWatched=24) for i in range(1, 5)]))
    assert aprender.duracion_sugerida()[0] == "largo"


T = dict(titulo="Tu pie dibuja al revés", gancho="g", motor="reto", destinatario="el amigo que se cree coordinado", sorpresa="el pie obedece a la mano sin permiso", fuentes=["https://a", "https://b"], pregunta="¿por qué el pie no me obedece?", vivido=3)


def test_temas_filtros(canal):
    i = temas.agregar(T)
    assert temas.ranking()[0]["id"] == i
    with pytest.raises(ValueError, match="parece"): temas.agregar(dict(T, titulo="El pie que dibuja al revés"))
    with pytest.raises(ValueError, match="fuentes"): temas.agregar(dict(T, titulo="Otra cosa", fuentes=["https://a"]))
    with pytest.raises(ValueError, match="faltan"): temas.agregar(dict(T, titulo="Otra", gancho=""))
    with pytest.raises(ValueError, match="faltan"): temas.agregar(dict(T, titulo="Otra", pregunta=""))
    with pytest.raises(ValueError, match="cotidiano"): temas.agregar(dict(T, titulo="Otra", vivido=1))
    with pytest.raises(ValueError, match="0 a 3"): temas.agregar(dict(T, titulo="Otra", vivido=9))


def test_lo_cotidiano_le_gana_al_truco_aunque_el_truco_tenga_mejor_motor(canal):
    truco = dict(T, motor="reto", vivido=1, referencia_veces=10, se_hace_con_el_cuerpo=True)
    assert temas.puntaje(dict(T, motor="dato", vivido=3, referencia_veces=10)) > temas.puntaje(truco)


def test_hacer_algo_con_culpa_suma_pero_no_le_gana_a_lo_cotidiano(canal):
    p = lambda **k: temas.puntaje(dict(T, referencia_veces=0, **k))
    assert p(vivido=3, acto=2) > p(vivido=3, acto=1) > p(vivido=3, acto=0) > p(vivido=2, acto=2)
    with pytest.raises(ValueError, match="acto"):
        temas.agregar(dict(T, vivido=3, acto=5))


def test_ganador_pide_secuela_una_sola_vez(canal, tmp_path):
    canal.guardar("videos.json", {"1": video(1, redes=dict(instagram=dict(id="a")))})
    medir.importar(lista(tmp_path, nodo("a", vistas=5000, shares=100)))
    assert any(t["hacer"] == "secuela" for t in tareas.hoy())
    temas.agregar(dict(T, viene_de="a"))
    assert not any(t["hacer"] == "secuela" for t in tareas.hoy())


def test_los_anuncios_no_cuentan_y_la_espera_de_creditos_se_respeta(canal):
    base = {str(i): dict(cuenta="ana", url="u", fecha="2026-12-01T00:00:00Z", vistas=1000, segundos=30, texto="", motor="dato", visto="2027-01-10T00:00:00Z") for i in range(6)}
    base["pago"] = dict(base["0"], vistas=9_000_000, anuncio=True)
    assert "pago" not in {r["id"] for r in investigar.analizar(base)}
    from canal import tareas
    assert any(t["hacer"] == "investigar" for t in tareas.hoy())
    canal.cfg_prueba(investigar_desde="2027-01-24")
    assert not any(t["hacer"] == "investigar" for t in tareas.hoy())
