"""La vuelta completa, con un Buffer de mentira y el reloj acelerado: investigar, elegir tema, crear, controlar, programar, medir, aprender y repetir."""
import datetime as dt, json, random
import pytest
from conftest import lista, nodo, reel
from canal import aprender, medir, publicar, tareas, temas
from canal.__main__ import principal

MOTORES = ["reto", "miedo", "dato", "asco"]


def tema(i, motor):
    p = ["lengua", "rodilla", "pestaña", "ombligo", "codo", "muela", "talón", "nuca", "uña", "ceja", "pulgar", "hombro", "axila", "encía", "cadera", "mejilla", "pupila", "costilla", "tobillo", "nariz", "oreja", "labio", "espalda", "muñeca", "frente", "barbilla", "párpado", "cuello", "vejiga", "hígado"][i % 30]
    return dict(titulo=f"{p} {motor} extraordinario", gancho="x", motor=motor, destinatario="el amigo que nunca se ríe", sorpresa="algo que nadie espera que pase ahora", fuentes=["https://a", "https://b"], pregunta="¿por qué pasa?", vivido=3)


class Buffer:
    """Se comporta como el real: programa, publica a su hora, suma vistas. Rechaza si la cola está llena."""
    def __init__(self): self.p = {}
    def crear(self, q):
        cola = [x for x in self.p.values() if x["canal"] == q["channelId"] and x["estado"] == "scheduled"]
        assert len(cola) < 10, "cola llena"
        i = f"b{len(self.p)}"; self.p[i] = dict(canal=q["channelId"], texto=q["text"], cuando=dt.datetime.fromisoformat(q["dueAt"]), estado="scheduled"); return i
    def lista(self, ahora, canal, tmp):
        n = []
        red = {i: r for r, i in canal.config()["buffer"]["canales"].items()}
        for i, x in self.p.items():
            if x["cuando"] <= ahora: x["estado"] = "sent"
            h = (ahora - x["cuando"]).total_seconds() / 3600
            v = int((9000 if "reto" in x["texto"] else 1000) * min(1, max(0, h) / 48))
            n.append(nodo(i, red[x["canal"]], x["estado"], v, x["texto"], x["cuando"].isoformat(), ahora.isoformat(), averageTimeWatched=9, shares=1))
        return lista(tmp, *n)


@pytest.mark.parametrize("semilla", range(5))
def test_seis_semanas_solas_con_cortes(canal, tmp_path, monkeypatch, semilla):
    azar, B, t0 = random.Random(semilla), Buffer(), dt.datetime(2027, 1, 1, 15, tzinfo=dt.timezone.utc)
    canal.cfg_prueba(cuentas=["ana"]); canal.guardar("virales.json", {})
    num = ntema = cortes = secuelas = 0
    for dia in range(42):
        ahora = t0 + dt.timedelta(days=dia); monkeypatch.setenv("CANAL_AHORA", ahora.isoformat())
        for vuelta in range(25):
            T = [t for t in tareas.hoy() if t["hacer"] not in ("nada", "esperar_permiso")]
            if not T: break
            t = T[0]; h = t["hacer"]
            if h == "medir": principal(["medir", B.lista(ahora, canal, tmp_path)])
            elif h == "investigar":
                f = tmp_path / "r.json"; f.write_text(json.dumps([dict(type="text", text=json.dumps(dict(reels=[reel(k) for k in range(6)])))])); principal(["investigar", str(f)])
                v = canal.leer("virales.json", {}); [x.update(visto=ahora.isoformat()) for x in v.values()]; canal.guardar("virales.json", v)
            elif h in ("temas", "secuela"):
                for _ in range(6 if h == "temas" else 1):
                    m = "reto" if h == "secuela" else MOTORES[ntema % 4]; x = tema(ntema, m); x["titulo"] += f" parte{ntema}{'abcdefg'[ntema % 7] * 6}"; x["version_nueva"] = True
                    if h == "secuela": x["viene_de"] = t["publicacion"]; secuelas += 1
                    temas.agregar(x); ntema += 1
            elif h == "crear":
                num += 1; principal(["nuevo", str(num), "v", "--tema", t["tema"]["id"]])
            elif h == "terminar":
                vs = canal.leer("videos.json", {})
                for v in vs.values():
                    if v["estado"] == "en_proceso":
                        n = v["titulo"]; v.update(estado="aprobado", segundos=30, asset="a", textos=dict(youtube_titulo=n, youtube_descripcion="y " + n, tiktok="t " + n, instagram="i " + n, comentario=n))
                canal.guardar("videos.json", vs)
            elif h == "programar":
                P = publicar.plan()
                if not P: break
                for p in P:
                    i = B.crear(p["pedido"])
                    if azar.random() < .15:           # se corta la luz justo después de enviar
                        cortes += 1; principal(["medir", B.lista(ahora, canal, tmp_path)]); break
                    publicar.anotar(p["numero"], p["red"], id=i, fecha=p["cuando"])
        else:
            pytest.fail(f"día {dia}: la rutina no termina, sigue pidiendo {T[0]}")
    claves = [(x["canal"], x["texto"]) for x in B.p.values()]
    dias = [(x["canal"], x["cuando"].astimezone(dt.timezone(dt.timedelta(hours=-3))).date()) for x in B.p.values()]
    assert cortes and len(claves) == len(set(claves)), "publicó algo dos veces"
    assert len(dias) == len(set(dias)), "dos el mismo día en la misma red"
    assert len(B.p) >= 60, len(B.p)
    w = aprender.pesos(); assert w["reto"] > w["dato"] and secuelas
    assert aprender.duracion_sugerida()[0] == "corto"      # miran 9 de 30 segundos


@pytest.fixture(autouse=True)
def carpeta_de_videos(tmp_path, monkeypatch):
    from canal import __main__ as m
    monkeypatch.setattr(m, "VIDEOS", tmp_path / "videos")
