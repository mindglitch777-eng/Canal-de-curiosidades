"""Pasa a cola.json los videos de la galería que todavía no estén.

    python3 publicar/sumar.py /mnt/project-files/galeria/videos.json [--aprobar 36 37]

Los nuevos entran al final y sin aprobar: no se suben hasta que la persona dé el
visto bueno (--aprobar). También actualiza textos y archivo de los que ya están.
"""
import argparse
import json
import re
from pathlib import Path

COLA = Path(__file__).resolve().parent / "cola.json"

p = argparse.ArgumentParser()
p.add_argument("galeria")
p.add_argument("--aprobar", nargs="*", type=int, default=[])
a = p.parse_args()

cola = json.loads(COLA.read_text(encoding="utf-8")) if COLA.exists() else []
por_numero = {v["n"]: v for v in cola}
for g in sorted(json.loads(Path(a.galeria).read_text(encoding="utf-8")), key=lambda g: g["n"]):
    if not re.search(r"/raw/[0-9a-f]{40}/", g["alta"]):
        raise SystemExit(f'Video {g["n"]}: el link tiene que llevar el commit de 40 letras.')
    v = por_numero.get(g["n"])
    if v is None:
        v = {"n": g["n"], "aprobado": False}
        cola.append(v)
        por_numero[g["n"]] = v
        print("Nuevo en la cola:", g["n"], g["titulo"])
    v.update(titulo=g["textos"]["titulo"], descripcion=g["textos"]["descripcion"], archivo=g["alta"])
for n in a.aprobar:
    por_numero[n]["aprobado"] = True
COLA.write_text(json.dumps(cola, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
