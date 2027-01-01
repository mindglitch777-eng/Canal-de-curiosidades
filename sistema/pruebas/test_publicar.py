import datetime as dt
import pytest
from conftest import lista, nodo, video
from canal import medir, publicar, tareas
from canal.__main__ import principal
from canal.producir import Freno


def listo(canal, n=3, **k):
    canal.guardar("videos.json", {str(i): video(i, **k) for i in range(1, n + 1)}); publicar.conciliar([])


def test_sin_permiso_no_hay_ningun_pedido(canal):
    listo(canal); canal.cfg_prueba(permiso=dict(modo="apagado", tanda=[]))
    with pytest.raises(Freno, match="permiso"): publicar.plan()
    assert any(t["hacer"] == "esperar_permiso" for t in tareas.hoy())


def test_la_configuracion_real_solo_usa_modos_conocidos():
    import json; from conftest import R
    c = json.loads((R / "config.json").read_text(encoding="utf-8"))
    assert c["permiso"]["modo"] in ("apagado", "borrador", "tanda", "todo") and set(c["buffer"]["canales"]) == set(publicar.REDES)


def test_pausa_frena_todo(canal):
    listo(canal); canal.cfg_prueba(pausado=True)
    with pytest.raises(Freno, match="pausa"): publicar.plan()
    assert tareas.hoy()[0]["hacer"] == "nada"


def test_tanda_solo_los_permitidos(canal):
    listo(canal); canal.cfg_prueba(permiso=dict(modo="tanda", tanda=[2]))
    assert {p["numero"] for p in publicar.plan()} == {2}


def test_borrador_nunca_sale(canal):
    listo(canal); canal.cfg_prueba(permiso=dict(modo="borrador", tanda=[]))
    assert all(p["pedido"]["saveToDraft"] for p in publicar.plan())


def test_exige_haber_leido_buffer(canal, monkeypatch):
    canal.guardar("videos.json", {"1": video(1)})
    with pytest.raises(Freno, match="leer Buffer"): publicar.plan()
    publicar.conciliar([]); assert publicar.plan()
    monkeypatch.setenv("CANAL_AHORA", "2027-01-10T16:00:00+00:00")
    with pytest.raises(Freno, match="leer Buffer"): publicar.plan()


def test_uno_por_dia_por_red_y_en_hora_argentina(canal):
    listo(canal, 4); canal.cfg_prueba(buffer=dict(canal.config()["buffer"], maximo_en_cola=10))
    for red, hora in (("youtube", "20:00"), ("instagram", "21:30")):
        c = [p["cuando"] for p in publicar.plan() if p["red"] == red]
        assert len({x[:10] for x in c}) == 4 and all(x[11:] == hora + "-03:00" for x in c) and c[0].startswith("2027-01-10")


def test_no_programa_para_ya_mismo(canal, monkeypatch):
    monkeypatch.setenv("CANAL_AHORA", "2027-01-10T22:30:00+00:00"); listo(canal, 1)      # 19:30 en Argentina
    assert next(p for p in publicar.plan() if p["red"] == "youtube")["cuando"].startswith("2027-01-11")


def test_tope_de_cola(canal):
    canal.cfg_prueba(buffer=dict(canal.config()["buffer"], maximo_en_cola=10)); listo(canal, 14); vs = canal.leer("videos.json", {})
    for i in range(1, 5): vs[str(i)]["redes"]["tiktok"] = dict(id=f"t{i}", estado="programado", fecha=f"2027-01-{10 + i}T23:00:00Z")
    canal.guardar("videos.json", vs); p = [x for x in publicar.plan() if x["red"] == "tiktok"]
    assert len(p) == 6 and not {x["cuando"][:10] for x in p} & {f"2027-01-{d}" for d in range(11, 15)}


def test_con_la_cola_llena_no_pide_programar(canal):
    canal.cfg_prueba(buffer=dict(canal.config()["buffer"], maximo_en_cola=1)); listo(canal, 3)
    assert any(t["hacer"] == "programar" for t in tareas.hoy())
    for p in publicar.plan(): publicar.anotar(p["numero"], p["red"], id=p["red"], fecha=p["cuando"])
    assert not publicar.plan() and not any(t["hacer"] == "programar" for t in tareas.hoy())


def test_red_en_espera_no_recibe_pedidos(canal):
    listo(canal); canal.cfg_prueba(redes_en_espera=["youtube"])
    assert {p["red"] for p in publicar.plan()} == {"tiktok", "instagram"}


def test_tres_por_dia_en_instagram_sin_pisar_lo_ya_publicado(canal):
    canal.cfg_prueba(horarios=dict(youtube=["20:00"], tiktok=["20:00"], instagram=["12:00", "18:00", "21:30"]), buffer=dict(canal.config()["buffer"], dias_en_cola=2, maximo_en_cola=10))
    listo(canal, 9); vs = canal.leer("videos.json", {})
    vs["1"]["redes"]["instagram"] = dict(id="a", estado="publicado", fecha="2027-01-10T14:40:00Z")      # 11:40, a mano
    canal.guardar("videos.json", vs); P = publicar.plan()
    c = [p["cuando"][:16] for p in P if p["red"] == "instagram"]
    assert c == ["2027-01-10T18:00", "2027-01-10T21:30", "2027-01-11T12:00", "2027-01-11T18:00", "2027-01-11T21:30", "2027-01-12T12:00"]
    assert len([p for p in P if p["red"] == "tiktok"]) == 2


def test_corte_a_mitad_no_duplica(canal, tmp_path):
    """Se envió a Buffer pero la corrida murió antes de anotarlo: al releer Buffer, lo reconoce por el texto."""
    listo(canal, 2); p = next(x for x in publicar.plan() if x["red"] == "instagram")
    n = nodo("nuevo", "instagram", "scheduled", texto=p["pedido"]["text"], fecha=p["cuando"])
    principal(["medir", lista(tmp_path, n)])
    assert p["numero"] not in {x["numero"] for x in publicar.plan() if x["red"] == "instagram"}


def test_borrado_a_mano_vuelve_al_banco(canal):
    listo(canal, 1); publicar.anotar(1, "tiktok", id="z", fecha="2027-01-11T23:00:00Z"); publicar.conciliar([])
    assert publicar.banco("tiktok")


def test_lo_publicado_no_se_repite_aunque_falte_en_la_lista(canal):
    listo(canal, 1, redes=dict(tiktok=dict(id="z", estado="publicado", fecha="2026-01-01T00:00:00Z")))
    assert not publicar.banco("tiktok") and publicar.banco("youtube")


def test_lista_incompleta_se_rechaza(canal, tmp_path):
    with pytest.raises(Freno, match="incompleta"): principal(["medir", lista(tmp_path, nodo("a"), sigue=True)])


def test_no_pisa_una_publicacion(canal):
    listo(canal, 1); publicar.anotar(1, "youtube", id="a")
    with pytest.raises(Freno): publicar.anotar(1, "youtube", id="b")
    with pytest.raises(Freno): publicar.anotar(1, "facebook", id="b")


def test_alterna_motores(canal):
    canal.guardar("videos.json", {str(i): video(i, motor="reto" if i < 4 else "miedo") for i in range(1, 7)})
    m = [v["motor"] for v in publicar.banco("youtube")]
    assert all(a != b for a, b in zip(m, m[1:]))


def test_error_de_buffer_avisa(canal, tmp_path):
    medir.importar(lista(tmp_path, dict(nodo("a", estado="error"), error="token vencido")))
    assert any(t["hacer"] == "avisar" for t in tareas.hoy())


def test_pedidos_completos(canal):
    listo(canal, 1); P = {p["red"]: p["pedido"] for p in publicar.plan()}
    assert P["youtube"]["metadata"]["youtube"]["title"] == "T1" and P["instagram"]["metadata"]["instagram"]["type"] == "reel"
    assert all(p["schedulingType"] == "automatic" and p["mode"] == "customScheduled" and p["assets"][0]["video"]["id"] == "as1" for p in P.values())
