"""Prueba todo el recorrido contra un YouTube y un GitHub de mentira.

    python3 publicar/prueba.py
"""
import base64
import contextlib
import io
import json
import os
import threading
import unittest
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

import publicar

VIDEO = b"\0\0\0\x18ftypisom" + bytes(range(256)) * 4000


class Falso(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def responder(self, codigo, cuerpo=b"", **cabeceras):
        if not isinstance(cuerpo, bytes):
            cuerpo = json.dumps(cuerpo).encode()
        self.send_response(codigo)
        for k, v in cabeceras.items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def leer(self):
        return self.rfile.read(int(self.headers.get("Content-Length") or 0))

    def do_GET(self):
        s = self.server
        if self.path.endswith(".mp4"):
            return self.responder(200, VIDEO)
        self.responder(200, {"sha": str(s.version),
                             "content": base64.b64encode(json.dumps(s.estado).encode()).decode()})

    def do_POST(self):
        s, cuerpo = self.server, self.leer()
        if self.path == "/token":
            if s.token_malo:
                return self.responder(400, {"error": "invalid_grant"})
            return self.responder(200, {"access_token": "ACCESO", "scope": "x/youtube.upload"})
        if s.sin_cupo:
            return self.responder(400, {"error": {"message": "tope", "errors": [
                {"reason": "uploadLimitExceeded"}]}})
        s.fichas.append(json.loads(cuerpo))
        s.recibido = b""
        self.responder(200, Location=f"http://127.0.0.1:{s.server_port}/sesion")

    def do_PUT(self):
        s, cuerpo = self.server, self.leer()
        if self.path != "/sesion":
            dato = json.loads(cuerpo)
            if dato["sha"] != str(s.version):
                return self.responder(409)
            s.estado, s.version = json.loads(base64.b64decode(dato["content"])), s.version + 1
            s.historia.append(json.loads(json.dumps(s.estado)))
            return self.responder(200, {})
        if s.siempre_falla:
            return self.responder(503)
        if self.headers["Content-Range"].startswith("bytes */"):
            return self.responder(308, Range=f"bytes=0-{len(s.recibido) - 1}")
        if s.cortar:
            s.cortar, s.recibido = False, cuerpo[:300000]
            return self.responder(503)
        s.recibido += cuerpo
        assert s.recibido == VIDEO
        self.responder(200, {"id": f"id{len(s.fichas)}", "snippet": {"channelTitle": "Canal"}})


class Pruebas(unittest.TestCase):
    def setUp(self):
        self.s = s = ThreadingHTTPServer(("127.0.0.1", 0), Falso)
        s.estado, s.version, s.historia, s.fichas = {}, 1, [], []
        s.token_malo = s.sin_cupo = s.cortar = s.siempre_falla = False
        threading.Thread(target=s.serve_forever, daemon=True).start()
        self.addCleanup(s.server_close)
        self.addCleanup(s.shutdown)
        base = f"http://127.0.0.1:{s.server_port}"
        carpeta = TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.dir = Path(carpeta.name)
        self.config = {"activo": True, "zona": "America/Argentina/Buenos_Aires",
                       "horarios": ["12:30", "18:30", "21:30"], "adelanto_horas": 48,
                       "categoria": "27", "idioma": "es"}
        self.cola = [{"n": n, "aprobado": n != 2, "titulo": f"Título {n} 🐷", "descripcion": "Año",
                      "archivo": f"{base}/{n}.mp4"} for n in range(1, 12)]
        for p in (mock.patch.multiple(publicar, AQUI=self.dir, URL_TOKEN=base + "/token",
                                      URL_SUBIDA=base + "/subida", URL_GITHUB=base, ESPERA=0),
                  mock.patch.dict(os.environ, {
                      "YT_CLIENT_ID": "a", "YT_CLIENT_SECRET": "SECRETO", "YT_REFRESH_TOKEN": "REFRESCO",
                      "GITHUB_TOKEN": "t", "GITHUB_REPOSITORY": "d/r", "RAMA": "main",
                      "GITHUB_ACTIONS": "", "NUMERO": ""})):
            p.start()
            self.addCleanup(p.stop)

    def correr(self, accion, numero=""):
        for nombre, dato in (("config", self.config), ("cola", self.cola), ("estado", self.s.estado)):
            (self.dir / f"{nombre}.json").write_text(json.dumps(dato), encoding="utf-8")
        os.environ.update(ACCION=accion, NUMERO=numero)
        salida = io.StringIO()
        try:
            with contextlib.redirect_stdout(salida):
                publicar.main()
        finally:
            self.assertNotIn("SECRETO", salida.getvalue())
            self.assertNotIn("REFRESCO", salida.getvalue())
        return salida.getvalue()

    def test_apagado_no_sube(self):
        self.config["activo"] = False
        self.assertIn("apagada", self.correr("programar"))
        self.assertEqual(self.s.fichas, [])

    def test_programa_y_no_repite(self):
        self.correr("programar")
        self.assertEqual(len(self.s.fichas), 6)  # 48 horas a 3 por día
        self.assertNotIn("2", self.s.estado)     # sin aprobar
        fechas = [f["status"]["publishAt"] for f in self.s.fichas]
        self.assertEqual(fechas, sorted(set(fechas)))
        self.assertTrue(all(f["status"]["privacyStatus"] == "private" for f in self.s.fichas))
        self.assertEqual(self.s.historia[0]["1"]["estado"], "subiendo")
        self.assertEqual(self.s.estado["1"]["estado"], "programado")
        self.correr("programar")
        self.assertLessEqual(len(self.s.fichas), 7)  # sólo si se liberó un horario justo ahora

    def test_horarios_en_hora_argentina(self):
        libres = publicar.lugares_libres(
            self.config, {"1": {"publica": "2026-12-26T21:30:00Z"}},
            datetime(2026, 12, 26, 15, 10, tzinfo=timezone.utc))  # 12:10: 12:30 ya no llega
        self.assertEqual([publicar.a_texto(x) for x in libres][:2],
                         ["2026-12-27T00:30:00Z", "2026-12-27T15:30:00Z"])

    def test_corte_a_la_mitad_sigue_donde_quedo(self):
        self.s.cortar = True
        self.correr("publicar_ahora", "3")
        self.assertEqual(self.s.fichas[0]["status"]["privacyStatus"], "public")
        self.assertEqual(self.s.estado["3"]["estado"], "publicado")
        with self.assertRaisesRegex(publicar.Problema, "ya figura"):
            self.correr("publicar_ahora", "3")

    def test_subida_dudosa_queda_trabada_y_no_se_repite(self):
        self.s.siempre_falla = True
        with self.assertRaises(publicar.Problema):
            self.correr("publicar_ahora", "3")
        self.assertEqual(self.s.estado["3"]["estado"], "subiendo")
        self.s.siempre_falla = False
        with self.assertRaisesRegex(publicar.Problema, "a medio subir"):
            self.correr("programar")
        self.assertNotIn("Título 3 🐷", [f["snippet"]["title"] for f in self.s.fichas[1:]])

    def test_sin_cupo_vuelve_a_la_cola(self):
        self.s.sin_cupo = True
        with self.assertRaisesRegex(publicar.Problema, "uploadLimitExceeded"):
            self.correr("programar")
        self.assertEqual(self.s.estado, {})

    def test_claves(self):
        self.assertIn("funcionan", self.correr("revisar"))
        self.s.token_malo = True
        with self.assertRaisesRegex(publicar.Problema, "venció"):
            self.correr("revisar")
        os.environ["YT_CLIENT_ID"] = ""
        with self.assertRaisesRegex(publicar.Problema, "YT_CLIENT_ID"):
            self.correr("revisar")
        self.assertEqual(self.s.fichas, [])


if __name__ == "__main__":
    unittest.main()
