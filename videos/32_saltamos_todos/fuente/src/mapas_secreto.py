"""Deja en build/mapas_secreto.npz el planisferio y la Argentina (con Malvinas) como campos de distancia. python mapas_secreto.py <carpeta con land-110m.json y countries-50m.json de world-atlas>
Los contornos son de Natural Earth (dominio público), empaquetados en world-atlas."""
import sys, os, json, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build"); W, H, K = 1024, 640, 3
def abre(f):
    o = json.load(open(f"{sys.argv[1]}/{f}")); s, tr = o["transform"]["scale"], o["transform"]["translate"]; A = [np.cumsum(np.array(a), 0) * s + tr for a in o["arcs"]]
    ani = lambda r: np.vstack([A[i] if i >= 0 else A[~i][::-1] for i in r])
    return o, lambda g: [[ani(r) for r in p] for p in ([g["arcs"]] if g["type"] == "Polygon" else g["arcs"])]
def campo(P, f, rango):
    im = Image.new("L", (W * K, H * K)); c = ImageDraw.Draw(im)
    for p in P:
        for i, r in enumerate(p): c.polygon([tuple(v) for v in f(r) * K], fill=0 if i else 255)
    m = np.array(im) > 0; d = (edt(~m) - edt(m)) / K; return np.clip(127.5 + d[K // 2::K, K // 2::K] * 127.5 / rango, 0, 255).astype("u1")   # fila 0 = sur
o, pol = abre("land-110m.json"); mundo = []
for g in o["objects"]["land"]["geometries"]:
    for p in pol(g):                                       # los que cruzan el meridiano 180 se desenrollan y se dibujan de los dos lados
        q = [np.stack([np.degrees(np.unwrap(np.radians(r[:, 0]))), r[:, 1]], 1) for r in p]
        if abs(q[0][0, 0] - q[0][-1, 0]) > 180: q = [np.vstack([q[0], [q[0][-1, 0], -90], [q[0][0, 0], -90]])]     # la Antártida, que da toda la vuelta
        mundo += [[r + [z, 0] for r in q] for z in (-360, 0, 360)]
m = campo(mundo, lambda r: np.stack([(r[:, 0] + 180) / 360 * W, (r[:, 1] + 90) / 180 * H], 1), 12)
o, pol = abre("countries-50m.json"); G = {g["properties"]["name"]: g for g in o["objects"]["countries"]["geometries"]}; ar = [p for n in ("Argentina", "Falkland Is.") for p in pol(G[n])]
km = lambda r: np.stack([(r[:, 0] + 64) * 111.32 * np.cos(np.radians(r[:, 1])), (r[:, 1] + 38.5) * 110.57], 1) * (600 / 3800) + [W / 2, H / 2]
a = campo(ar, km, 32); np.savez_compressed(f"{B}/mapas_secreto.npz", mundo=m, ar=a); print("Buenos Aires en", (km(np.array([[-58.4, -34.6]]))[0] - [W / 2, H / 2]) / H)
Image.fromarray(np.vstack([m, a])[::-1]).save("/tmp/mapas.png")
