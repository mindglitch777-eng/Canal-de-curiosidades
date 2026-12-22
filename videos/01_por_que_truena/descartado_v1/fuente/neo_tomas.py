"""NEO animado, una capa PNG transparente por plano. python neo_tomas.py <toma> <salida> [cuadro ...]"""
import sys, os, math
sys.path.insert(0, os.environ.get("NEO", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../..", "neo/fuente"))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, neo, estudio, ritmo as R
from ritmo import ss, FPS

# toma: (desde, hasta, ancho, alto, cámara, mira a, lente)
TOMAS = {
    "A": (R.A, R.D, 330, 420, (0, -9, 2.2), (0, 0, 1.30), 62),
    "B": (R.B, R.C, 810, 900, (0, -7, 1.75), (0, 0, 1.52), 66),
    "H": (R.H_, R.I, 760, 900, (0, -7.5, 1.0), (0, 0, 1.40), 58),
    "I": (R.I, R.J, 300, 380, (0, -9, 1.9), (0, 0, 1.30), 62),
    "J": (R.J, R.FIN, 720, 860, (0, -8, 1.75), (0, 0, 1.38), 60),
}
f = lambda t: t * FPS


def pose(n, t, nombre, dur=.30, **mas):
    """Pasa de la pose anterior a `nombre` entre t y t+dur, con anticipación."""
    if n._ult: n.expresion(n._ult, f(t)); n.ojos(n._ojos, f(t))
    n.expresion(nombre, f(t + dur)); n._ult = nombre
    n._ojos = dict(neo.EXPRESIONES[nombre]["ojos"], **mas); n.ojos(n._ojos, f(t + dur))


def mirar(n, t, claves, dur=.14):
    n.ojos(n._ojos, f(t)); n._ojos = claves; n.ojos(claves, f(t + dur))


def parpadeo(n, t):
    n.ojos(n._ojos, f(t)); n.ojos({"parpadeo": 1}, f(t + .07)); n.ojos(n._ojos, f(t + .17))


def dedos(n, s, t, k):
    """Mano en alto con k dedos levantados."""
    c = [0 if i < k else 1 for i in range(3)] + [.9]
    m = dict(p=(.74, -.42, 1.02), d=(.18, -.10, 1), n=(-.15, -1, 0), c=c)
    if s == "R": m = {q: ((-v[0],) + tuple(v[1:]) if q != "c" else v) for q, v in m.items()}
    n.mano(s, frame=f(t), **m)


def actuar(n, toma):
    n._ult = None; n._ojos = {}
    if toma == "A":
        pose(n, -.3, "neutral"); pose(n, .10, "sorpresa", .16); pose(n, 1.2, "curiosidad", .5)
        pose(n, R.C, "entusiasmo", .35)
    if toma == "B":
        pose(n, R.B - .4, "curiosidad", .2); parpadeo(n, R.B + .7)
        pose(n, R.B + 1.35, "confusion", .35); parpadeo(n, R.B + 2.5)
    if toma == "H":
        pose(n, R.H_ - .4, "concentracion", .2); pose(n, R.CHOQUE, "sorpresa", .10)
        pose(n, R.CHOQUE + .75, "descubrimiento", .30); parpadeo(n, R.CHOQUE + 1.5)
    if toma == "I":
        der = {"curiosidad": .6, "mirar_izq": 1., "mirar_arriba": .5}
        pose(n, R.I - .4, "neutral", .2, mirar_izq=.8); pose(n, R.RAYO_I, "sorpresa", .12); pose(n, R.RAYO_I + .8, "curiosidad", .4)
        a, b = R.LLEGA_I; pose(n, a, "sorpresa", .10); pose(n, a + .8, "confusion", .4)
        pose(n, a + 3.0, "concentracion", .35); pose(n, b + .1, "entusiasmo", .3); pose(n, b + 1.6, "neutral", .4)
    if toma == "J":
        pose(n, R.J - .4, "neutral", .2, mirar_izq=.9, mirar_arriba=.4); pose(n, R.RAYO_J, "sorpresa", .10, mirar_izq=.5)
        pose(n, R.RAYO_J + .55, "neutral", .3); n._ojos = {"curiosidad": .5}
        for k in range(1, 7):        # un dedo por segundo: 3 en una mano y 3 en la otra
            t = R.RAYO_J + k - .12
            s, d = ("L", k) if k <= 3 else ("R", k - 3)
            if k in (1, 4): n.mano(s, frame=f(t - .28), **neo.EXPRESIONES["neutral"]["manos"][s])
            else: dedos(n, s, t - .10, d - 1)
            if k < 6 or True: dedos(n, s, t + .06, d)
            n.rotar("cabeza", (0, 0, 0), f(t - .12)); n.rotar("cabeza", (7, 5 * (-1) ** k, 0), f(t + .05)); n.rotar("cabeza", (0, 2 * (-1) ** k, 0), f(t + .3))
        dedos(n, "L", R.TRUENO_J - .1, 3)
        for t in (43.2, 45.35): parpadeo(n, t)
        n._ult = None
        n.expresion("entusiasmo", f(R.TRUENO_J + .42))


def cuerpo_vivo(n, toma, t):
    """Respiración, giro del cuerpo y empujones: movimiento del objeto entero."""
    r = n.rig; r.scale = (1, 1, 1 + .008 * math.sin(t * 2.6)); r.location = (0, 0, 0); g = {"A": 0, "B": 8, "H": -10, "I": 38, "J": 14}[toma]
    rx = ry = 0
    if toma == "A": g = 158
    if toma == "B": g = 8 - 14 * ss(R.B + 1.3, R.B + 1.7, t)
    if toma == "H":
        d = t - R.CHOQUE
        if d > 0: k = math.exp(-d * 3.2); rx = -15 * k * math.cos(d * 9); r.location = (0, .35 * k * ss(0, .1, d), 0)
    if toma == "I":
        for i in range(5):
            d = t - (R.LLEGA_I[0] + (R.LLEGA_I[1] - R.LLEGA_I[0]) * i / 4)
            if d > 0: ry += -9 * math.exp(-d * 5) * math.sin(d * 14)
    if toma == "J": g = 24 - 20 * ss(R.RAYO_J + .5, R.RAYO_J + .9, t)
    r.rotation_euler = [math.radians(x) for x in (rx, ry, g)]


def luces():
    a = estudio.area
    a("ambiente", (-3.5, -5, 5), (0, 0, 1.2), 4, 210, "#A9C6F2"); a("frente", (2.5, -6, 1.2), (0, 0, 1.2), 3, 60, "#DCEFFF").visible_glossy = False
    a("contra_t", (2.8, 2.6, 2.9), (0, 0, 1.3), 1.4, 260, "#59E3DD"); a("contra_a", (-3, 2.0, 1.2), (0, 0, 1.0), 1.2, 120, "#FFB455")
    b = bpy.context.scene.world.node_tree.nodes["Background"]; b.inputs[0].default_value = neo.rgb("#1D3050"); b.inputs[1].default_value = .8


if __name__ == "__main__":
    toma, out = sys.argv[1:3]; t0, t1, w, h, loc, tgt, lente = TOMAS[toma]; os.makedirs(out, exist_ok=True)
    s = estudio.limpiar(); n = neo.build(); luces(); estudio.camara(loc, tgt, lente)
    lado = (2.6, 3.2, 3.4) if toma == "A" else (3.6, -2.4, 3.6)
    fl = estudio.area("rayo", lado, (0, 0, 1.3), .7, 1, "#D6EEFF"); fl.visible_glossy = False
    actuar(n, toma)
    r = s.render; r.engine = "CYCLES"; s.cycles.samples = 14; s.cycles.use_denoising = True; s.cycles.max_bounces = 4
    s.cycles.caustics_reflective = s.cycles.caustics_refractive = False; r.use_persistent_data = True; r.film_transparent = True
    r.resolution_x, r.resolution_y = w, h; s.view_settings.view_transform = "Khronos PBR Neutral"
    r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.image_settings.compression = 15
    cuadros = [int(x) for x in sys.argv[3:]] or range(int(math.ceil(t0 * FPS)), int(math.ceil(t1 * FPS)))
    for q in cuadros:
        p = f"{out}/{toma}_{q:04d}.png"
        if os.path.exists(p) and len(sys.argv) < 4: continue
        t = q / FPS; s.frame_set(q); cuerpo_vivo(n, toma, t); fl.data.energy = 900 * R.destello(t) + .01
        r.filepath = p; bpy.ops.render.render(write_still=True); estudio.resplandor(p, .5)
