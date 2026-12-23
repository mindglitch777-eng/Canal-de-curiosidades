"""Convierte las siluetas de Natural Earth (dominio público, 1:50 m) a kilómetros con una proyección que conserva las superficies y las deja en build/paises.json.
python paises_datos.py ne_50m_admin_0_countries.geojson"""
import sys, os, json, math, numpy as np
from shapely.geometry import Polygon
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")
N = dict(Argentina="AR", Spain="ES", France="FR", Germany="DE", Italy="IT", Portugal="PT", Greece="GR", Uruguay="UY", Switzerland="CH", Brazil="BR", Japan="JP"); N["United Kingdom"] = "UK"
# caja (oeste, sur, este, norte): deja afuera las islas lejanas; la superficie que se cuenta es la oficial, no la del dibujo
CAJA = dict(FR=(-6, 41, 10, 52), ES=(-10, 35.9, 5, 44.5), PT=(-10, 36, -6, 43), JP=(128, 30, 146, 46), BR=(-75, -35, -34, 6)); MIN = dict(GR=900, UK=600, JP=1500, IT=3000, FR=3000, ES=3000, BR=20000)
o = {}
for f in json.load(open(sys.argv[1]))["features"]:
    k = N.get(f["properties"]["ADMIN"])
    if not k: continue
    g = f["geometry"]; P = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]; c = CAJA.get(k); L = []
    for p in P:
        a = np.array(p[0]); m = a.mean(0)
        if c is None or (c[0] < m[0] < c[2] and c[1] < m[1] < c[3]): L.append(a)
    lo = np.vstack(L); lon0 = (lo[:, 0].min() + lo[:, 0].max()) / 2; S = [Polygon(np.stack([111.32 * (a[:, 0] - lon0) * np.cos(np.radians(a[:, 1])), -110.57 * a[:, 1]], 1)).buffer(0) for a in L]; S = [s for s in S if s.area > MIN.get(k, 300)]
    tol = 22 if k in ("AR", "BR") else 9; S = sorted([s.simplify(tol) for s in S], key=lambda s: -s.area); x0, y0, x1, y1 = np.vstack([np.array(s.exterior.coords) for s in S]).min(0).tolist() + np.vstack([np.array(s.exterior.coords) for s in S]).max(0).tolist()
    o[k] = [(np.array(s.exterior.coords)[:-1] - ((x0 + x1) / 2, (y0 + y1) / 2)).round(1).tolist() for s in S]; print(k, len(S), [len(q) for q in o[k]], "km2 dibujados", round(sum(s.area for s in S)), "caja km", round(x1 - x0), round(y1 - y0))
json.dump(o, open(f"{B}/paises.json", "w"))
