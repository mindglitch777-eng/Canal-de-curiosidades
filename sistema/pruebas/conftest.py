import json, os, sys
from pathlib import Path
import pytest
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R))


@pytest.fixture
def canal(tmp_path, monkeypatch):
    """Sistema con datos vacíos, reloj fijo y permiso total: nada toca los datos reales."""
    cfg = json.loads((R / "config.json").read_text(encoding="utf-8")); cfg["permiso"] = dict(modo="todo", tanda=[]); cfg["redes_en_espera"] = []; cfg["investigar_desde"] = ""; cfg["buffer"]["dias_en_cola"] = 99; cfg["horarios"] = dict(youtube=["20:00"], tiktok=["20:00"], instagram=["21:30"]); cfg.update(banco_minimo=5, videos_nuevos_por_semana=4)
    f = tmp_path / "config.json"; f.write_text(json.dumps(cfg), encoding="utf-8")
    monkeypatch.setenv("CANAL_DATOS", str(tmp_path / "datos")); monkeypatch.setenv("CANAL_CONFIG", str(f)); monkeypatch.setenv("CANAL_AHORA", "2027-01-10T12:00:00+00:00")
    from canal import datos
    datos.cfg_prueba = lambda **k: f.write_text(json.dumps(dict(json.loads(f.read_text()), **k)))
    return datos


def reel(i, cuenta="ana", vistas=1000, dias=10, texto="un dato", seg=40):
    return dict(id=str(i), ownerUsername=cuenta, url=f"https://www.instagram.com/p/{i}/", timestamp=f"2026-12-{31 - dias:02d}T00:00:00Z", playsCount=vistas, likesCount=1, commentsCount=0, videoDuration=seg, caption=texto)


def nodo(i, red="instagram", estado="sent", vistas=1000, texto="hola", fecha="2027-01-05T12:00:00Z", medido="2027-01-10T00:00:00Z", **m):
    from canal import datos
    m = dict(views=vistas, reactions=1, comments=0, **m)
    return dict(id=i, status=estado, channelService=red, channelId=datos.config()["buffer"]["canales"][red], text=texto, sentAt=fecha if estado == "sent" else None, dueAt=fecha, metricsUpdatedAt=medido, metrics=[dict(type=k, value=v) for k, v in m.items()], error=None)


def video(n, titulo=None, motor="reto", **k):
    return dict(dict(nombre=f"{n:02d}_x", titulo=titulo or f"Título {n}", motor=motor, segundos=30, estado="aprobado", asset=f"as{n}", redes={}, textos=dict(youtube_titulo=f"T{n}", youtube_descripcion=f"yt {n}", tiktok=f"tk {n}", instagram=f"ig {n}", comentario="c")), **k)


def lista(tmp, *nodos, sigue=False):
    f = tmp / "buffer.json"
    f.write_text(json.dumps([dict(type="text", text=json.dumps(dict(edges=[dict(node=n) for n in nodos], pageInfo=dict(hasNextPage=sigue))))]), encoding="utf-8")
    return str(f)
