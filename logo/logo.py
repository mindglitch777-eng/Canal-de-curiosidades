"""Logo FUERA DE ESCALA en SVG (texto convertido a curvas, Montserrat ExtraBold, licencia OFL).
python logo.py <montserrat-800.woff2> <carpeta_salida>"""
import sys, math, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F = TTFont(sys.argv[1]); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
GS, CM, UPM = F.getGlyphSet(), F.getBestCmap(), F["head"].unitsPerEm
NOCHE, AMBAR, TURQ, MARFIL = "#101B2B", "#F4A940", "#42D6D0", "#F3F0E8"


def kern(a, b):
    for lk in F["GPOS"].table.LookupList.Lookup if "GPOS" in F else []:
        for st in lk.SubTable:
            st = getattr(st, "ExtSubTable", st)
            if st.LookupType != 2 or a not in st.Coverage.glyphs: continue
            if st.Format == 1:
                for r in st.PairSet[st.Coverage.glyphs.index(a)].PairValueRecord:
                    if r.SecondGlyph == b: return r.Value1.XAdvance if r.Value1 else 0
            else:
                v = st.Class1Record[st.ClassDef1.classDefs.get(a, 0)].Class2Record[st.ClassDef2.classDefs.get(b, 0)].Value1
                if v and getattr(v, "XAdvance", 0): return v.XAdvance
    return 0


def texto(t, x, y, size, track=0):
    """Devuelve (path d, x_izq, x_der) con tinta desde x y línea de base y."""
    k = size / UPM; pen = SVGPathPen(GS, lambda v: f"{v:.2f}".rstrip("0").rstrip(".")); cx = None; prev = None
    for ch in t:
        g = CM[ord(ch)]; bp = BoundsPen(GS); GS[g].draw(bp)
        if cx is None: cx = x - (bp.bounds[0] * k)
        if prev: cx += kern(prev, g) * k
        GS[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        if bp.bounds: der = cx + bp.bounds[2] * k
        cx += F["hmtx"][g][0] * k + track; prev = g
    return pen.getCommands(), x, der


def orbita(cx, cy, rx, ry, rot, w, color, planeta, pr, a0, a1, ap):
    """Arco de elipse afinado en las puntas (de a0 a a1, grados) y planeta en ap."""
    r = math.radians(rot); N = 160
    def p(t, d=0):
        c, s = math.cos(t), math.sin(t); nx, ny = c / rx, s / ry; m = math.hypot(nx, ny)
        x, y = rx * c + d * nx / m, ry * s + d * ny / m
        return cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)
    ts = [math.radians(a0 + (a1 - a0) * i / N) for i in range(N + 1)]
    g = lambda i: w / 2 * min(1, .12 + 3.2 * min(i, N - i) / N)
    pts = [p(t, g(i)) for i, t in enumerate(ts)] + [p(t, -g(i)) for i, t in reversed(list(enumerate(ts)))]
    X, Y = p(math.radians(ap))
    return (f'<path fill="{color}" d="M' + "L".join(f"{a:.2f} {b:.2f}" for a, b in pts) + 'Z"/>'
            f'<circle cx="{X:.2f}" cy="{Y:.2f}" r="{pr}" fill="{planeta}"/>')


def svg(nombre, w, h, cuerpo, fondo=None, y0=0):
    b = f'<rect y="{y0}" width="{w}" height="{h}" fill="{fondo}"/>' if fondo else ""
    open(f"{OUT}/{nombre}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {w} {h}" width="{w}" height="{h}">{b}{cuerpo}</svg>')


def horizontal(c1, c2, orb, pl):
    S = 150; y = 292; x0 = 190
    a, _, xa = texto("FUERA", x0, y, S, -1); b, _, xb = texto("DE ESCALA", xa + 46, y, S, -1)
    W = round(xb + x0); m = (x0 + xb) / 2; cy = y - .35 * S
    return W, 396, orbita(m, cy, (xb - x0) / 2 + 138, 172, -2, 14, orb, pl, 21, 156, 384, 312) + f'<path fill="{c1}" d="{a}"/><path fill="{c2}" d="{b}"/>'


def compacta(c1, c2, orb, pl):
    W = 1000; ancho = 640; filas = []; y = 0
    # dos renglones justificados al mismo ancho
    for t, c in (("FUERA", c1), ("DE ESCALA", c2)):
        _, a, b = texto(t, 0, 0, 100, -.6); s = 100 * ancho / (b - a); filas.append((t, c, s))
    h1, h2 = filas[0][2] * .70, filas[1][2] * .70; gap = 38; top = (W - h1 - h2 - gap) / 2
    d = ""
    for (t, c, s), yb in zip(filas, (top + h1, top + h1 + gap + h2)):
        p, _, _ = texto(t, (W - ancho) / 2, yb, s, -.6 * s / 100); d += f'<path fill="{c}" d="{p}"/>'
    return W, W, orbita(W / 2, W / 2, 450, 352, -16, 25, orb, pl, 40, 146, 390, 318) + d


for n, f in (("horizontal", horizontal), ("compacto", compacta)):
    for suf, cols, fondo in (("", (MARFIL, AMBAR, AMBAR, TURQ), None), ("_fondo", (MARFIL, AMBAR, AMBAR, TURQ), NOCHE),
                             ("_mono_claro", (MARFIL,) * 4, None), ("_mono_oscuro", (NOCHE,) * 4, None)):
        W, H, c = f(*cols); svg(f"logo_{n}{suf}", W, H, c, fondo, -42 if n == "compacto" else 0)
