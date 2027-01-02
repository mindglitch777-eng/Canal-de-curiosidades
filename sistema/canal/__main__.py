"""python3 -m canal <orden>. Ver LEEME.md para la lista."""
import argparse, json, re, shutil, sys
from pathlib import Path
from . import aprender, control, datos as D, guion, investigar, medir, producir, publicar, reglas, tareas, temas

VIDEOS = D.RAIZ / "videos"


def carpeta(n):
    if Path(n).is_dir():
        return Path(n)
    r = [p for p in VIDEOS.iterdir() if re.match(rf"0*{int(n)}_", p.name)]
    if len(r) != 1:
        raise producir.Freno(f"no encuentro el video {n}")
    return r[0]


def ver(x):
    print(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, indent=1))


def principal(argv=None):
    a = argparse.ArgumentParser(prog="canal"); s = a.add_subparsers(dest="orden", required=True)
    s.add_parser("hoy"); s.add_parser("informe"); s.add_parser("reglas")
    s.add_parser("critica").add_argument("video"); s.add_parser("leccion").add_argument("json")
    for n in ("investigar", "medir"):
        s.add_parser(n).add_argument("archivos", nargs="*")
    q = s.add_parser("tema"); q.add_argument("json", nargs="?")
    q = s.add_parser("nuevo"); q.add_argument("numero", type=int); q.add_argument("nombre"); q.add_argument("--tema")
    for n in ("guion", "hoja", "exportar", "mirar", "control", "enlazar"):
        s.add_parser(n).add_argument("video")
    q = s.add_parser("aprobar"); q.add_argument("video"); q.add_argument("jurado", help="archivo json con las respuestas del jurado")
    s.add_parser("plan")
    q = s.add_parser("anotar"); q.add_argument("video"); q.add_argument("--red"); q.add_argument("--asset"); q.add_argument("--id"); q.add_argument("--fecha"); q.add_argument("--estado", default="programado")
    o = a.parse_args(argv)
    if o.orden == "hoy": ver(tareas.hoy())
    elif o.orden == "informe": ver(medir.informe() + "\n" + investigar.informe())
    elif o.orden == "reglas": ver(reglas.informe())
    elif o.orden == "critica":
        for k, (bien, dato) in reglas.critica(carpeta(o.video)).items(): ver(f"  {'?' if bien is None else 'bien' if bien else 'FALLA':<5}  {k}: {dato}")
    elif o.orden == "leccion": reglas.leccion(json.loads(Path(o.json).read_text(encoding="utf-8"))); ver(reglas.informe())
    elif o.orden == "investigar":
        for f in D.archivos(o.archivos): ver(investigar.importar(f))
        ver(investigar.informe())
    elif o.orden == "medir":
        for f in D.archivos(o.archivos):
            v = D.abrir_respuesta(f)
            if v.get("pageInfo", {}).get("hasNextPage"):
                raise producir.Freno("la lista de Buffer está incompleta: pedirla con first=100")
            publicar.conciliar([e["node"] for e in v["edges"]]); ver(medir.importar(f))
        ver(medir.informe())
    elif o.orden == "tema":
        ver(temas.agregar(json.loads(Path(o.json).read_text(encoding="utf-8"))) if o.json else temas.ranking())
    elif o.orden == "nuevo":
        c = VIDEOS / f"{o.numero:02d}_{o.nombre}"; vs = D.leer("videos.json", {})
        if str(o.numero) in vs or c.exists():
            raise producir.Freno(f"el número {o.numero} ya está usado")
        if reglas.pendientes():
            raise producir.Freno("antes de empezar otro, anotar la lección de: " + ", ".join(reglas.pendientes()))
        ver(reglas.informe())
        t = D.leer("temas.json", {}); m = t.get(o.tema or "", {})
        c.mkdir(parents=True)
        (c / "ficha.json").write_text(json.dumps(dict(numero=o.numero, nombre=o.nombre, titulo=m.get("titulo", ""), motor=m.get("motor", ""), formato=aprender.duracion_sugerida()[0], destinatario=m.get("destinatario", ""), respuesta="", giro="", vivido=m.get("vivido", 0), sucesos=[], fuentes=m.get("fuentes", []), afirmaciones=[], textos={k: "" for k in guion.TEXTOS}), ensure_ascii=False, indent=1), encoding="utf-8")
        vs[str(o.numero)] = dict(nombre=c.name, titulo=m.get("titulo", o.nombre), motor=m.get("motor", "dato"), estado="en_proceso", creado=D.ahora().isoformat(timespec="seconds"), redes={})
        D.guardar("videos.json", vs)
        if m: t[o.tema]["estado"] = f"video {o.numero}"; D.guardar("temas.json", t)
        ver(str(c))
    elif o.orden in ("guion", "control"):
        P = guion.revisar(carpeta(o.video)) if o.orden == "guion" else control.completo(carpeta(o.video))
        ver(guion.mostrar(P)); ver("PASA" if guion.aprobado(P) else "NO PASA"); return 0 if guion.aprobado(P) else 1
    elif o.orden in ("hoja", "exportar"):
        if not guion.aprobado(guion.revisar(carpeta(o.video))):
            raise producir.Freno("el guion no pasa el control: correr 'guion' y arreglarlo antes de producir")
        ver(str(getattr(producir, o.orden)(carpeta(o.video))))
    elif o.orden == "mirar": ver(str(producir.mirar(carpeta(o.video))))
    elif o.orden == "aprobar":
        control.aprobar(carpeta(o.video), json.loads(Path(o.jurado).read_text(encoding="utf-8"))); ver("aprobado")
    elif o.orden == "enlazar": ver(publicar.enlazar(int(o.video)))
    elif o.orden == "plan": ver(publicar.plan())
    elif o.orden == "anotar": publicar.anotar(int(o.video), o.red, o.asset, o.id, o.fecha, o.estado)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except (producir.Freno, ValueError, KeyError) as e:
        print("FRENO:", e, file=sys.stderr); sys.exit(2)
