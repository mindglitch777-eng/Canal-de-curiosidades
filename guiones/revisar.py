"""Revisa un guion contra las reglas de ESTRUCTURA_VIRAL.md.  python3 revisar.py guiones/33_cucaracha.txt ...
Un renglón por frase. "P:" marca el gancho que abre la pregunta grande y "R:" el renglón que la contesta."""
import re, sys

PPM = 190                                                    # palabras por minuto de la voz
PLANTILLA = r"eleg[íi]\b|tres\W+dos\W+uno|sab[íi]as que|hola|bienvenid|hoy te"
TIBIAS = r"en realidad|muchas veces|generalmente|algunos expertos|seg[úu]n estudios|resulta que|curiosamente|se cree que|es importante|lo m[áa]s bien"

def revisar(archivo):
    crudo = [r.strip() for r in open(archivo, encoding="utf-8") if r.strip()]
    lineas = [re.sub(r"^[PR]:\s*", "", r) for r in crudo]
    palabras = [len(re.findall(r"\w+", r)) for r in lineas]
    total, todo = sum(palabras), " ".join(lineas).lower()
    giros = len(re.findall(r"\b(pero|entonces)\b", todo))
    resp = next((i for i, r in enumerate(crudo) if r.startswith("R:")), None)
    donde = sum(palabras[:resp]) / total if resp is not None else 0
    gritos = sum("!" in r for r in lineas)
    pruebas = [
        ("gancho marcado y de 12 palabras o menos", crudo[0].startswith("P:") and palabras[0] <= 12, f"{palabras[0]} palabras"),
        ("sin arranque de plantilla (elegí, 3-2-1, sabías que)", not re.search(PLANTILLA, todo), ""),
        ("entre 90 y 150 palabras", 90 <= total <= 150, f"{total} palabras, unos {total / PPM * 60:.0f} s"),
        ("5 giros o más (pero / entonces)", giros >= 5, f"{giros}"),
        ("la respuesta grande llega pasado el 65 %", donde >= .65, f"{donde:.0%}"),
        ("ningún renglón pasa de 24 palabras", max(palabras) <= 24, f"máximo {max(palabras)}"),
        ("intensidad: 8 de cada 10 renglones con una exclamación", gritos / len(lineas) >= .8, f"{gritos} de {len(lineas)}"),
        ("sin frases tibias de documental", not re.search(TIBIAS, todo), ""),
        ("sin años ni fechas en los dos primeros renglones", not re.search(r"\b(mil (sete|ocho|nove)|dos mil|\d{4})", " ".join(lineas[:2]).lower()), ""),
        ("el final queda abierto y engancha con el principio", lineas[-1].endswith("..."), ""),
    ]
    print(f"\n{archivo}")
    for nombre, bien, dato in pruebas: print(f"  {'bien ' if bien else 'FALLA'}  {nombre}{': ' + dato if dato else ''}")
    return all(p[1] for p in pruebas)

if __name__ == "__main__": sys.exit(0 if all([revisar(a) for a in sys.argv[1:]]) else 1)
