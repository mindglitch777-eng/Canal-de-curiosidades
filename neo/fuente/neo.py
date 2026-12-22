"""NEO, mascota de FUERA DE ESCALA. Modelo 3D fijo hecho por código (Blender/bpy).

Uso:
    import neo
    n = neo.build()                      # crea malla, materiales y rig en la escena
    n.expresion("sorpresa")              # aplica una de neo.EXPRESIONES
    n.expresion("neutral", frame=1); n.expresion("sorpresa", frame=12)   # animar
    n.ojos({"mirar_izq": .6, "parpadeo": 1}, frame=20)
    n.mano("L", pos, dedos, palma, curl) # IK: la muñeca va a `pos`

Unidades: 1 = 1 unidad Blender; NEO mira hacia -Y, apoya en z=0 y mide ~2.5 con antenas.
"L" es la izquierda de NEO (x positivo, derecha de la pantalla).
No cambiar proporciones, colores ni geometría sin autorización (Brand Bible, sección 3).
"""
import bpy, math
from mathutils import Vector as V, Matrix, Euler
from math import sin, cos, pi

NOCHE, AMBAR, TURQ, MARFIL = "#101B2B", "#F4A940", "#42D6D0", "#F3F0E8"


def rgb(h, k=1.0):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) * k) for x in c) + (1,)


def ss(a, b, x):
    t = max(0, min(1, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- superficies
HC, HR, HN = V((0, 0, 1.56)), (.80, .69, .635), 2.35      # cabeza
BC, BR, BN = V((0, 0, .69)), (.43, .36, .40), 2.3         # cuerpo


def _sup(d, r, n):
    return d * (sum(abs(d[i] / r[i]) ** n for i in range(3)) ** (-1 / n))


def cabeza(d, off=0):
    p = _sup(d.normalized(), HR, HN)
    p *= 1 + off / p.length
    p.x *= 1 - .10 * p.z                     # mejillas apenas más anchas que la coronilla
    return HC + p


def cuerpo(d, off=0):
    p = _sup(d.normalized(), BR, BN)
    p *= 1 + off / p.length
    k = 1 - .30 * p.z                        # forma de pera
    p.x *= k; p.y *= k
    return BC + p


def az(a, e):
    return V((sin(a) * cos(e), -cos(a) * cos(e), sin(e)))


# ---------------------------------------------------------------- mallas
def sphere_vf(f, nu=96, nv=56):
    v = [f(V((0, 0, -1)))]
    for j in range(1, nv):
        e = -pi / 2 + pi * j / nv
        v += [f(az(2 * pi * i / nu, e)) for i in range(nu)]
    v.append(f(V((0, 0, 1))))
    q = []
    for i in range(nu):
        k = (i + 1) % nu
        q.append((0, 1 + k, 1 + i))
        for j in range(nv - 2):
            a = 1 + j * nu
            q.append((a + i, a + k, a + nu + k, a + nu + i))
        a = 1 + (nv - 2) * nu
        q.append((a + i, a + k, len(v) - 1))
    return v, q


def tube_vf(path, rad, seg=28, closed=False):
    """Tubo por una curva; rad(t) radio. Abierto lleva tapas semiesféricas."""
    P = [V(p) for p in path]
    n = len(P)
    T = [(P[(i + 1) % n if closed else min(i + 1, n - 1)] - P[(i - 1) % n if closed else max(i - 1, 0)]).normalized() for i in range(n)]
    u = T[0].orthogonal().normalized()
    rings = []
    for i in range(n):
        u = (u - T[i] * u.dot(T[i])).normalized()
        rings.append((P[i], u.copy(), T[i].cross(u), rad(i / (n - 1))))
    if not closed:
        def cap(R, t, s):
            c, a, b, r = R
            return [(c + t * s * r * sin(k * pi / 16), a, b, r * cos(k * pi / 16)) for k in range(1, 8)] + [(c + t * s * r, a, b, r * .02)]
        rings = cap(rings[0], T[0], -1)[::-1] + rings + cap(rings[-1], T[-1], 1)
    v = [c + (a * cos(2 * pi * j / seg) + b * sin(2 * pi * j / seg)) * r for c, a, b, r in rings for j in range(seg)]
    m = len(rings)
    q = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) % m * seg + (j + 1) % seg, (i + 1) % m * seg + j)
         for i in range(m if closed else m - 1) for j in range(seg)]
    if not closed:
        q += [tuple(range(seg))[::-1], tuple(range((m - 1) * seg, m * seg))]
    return v, q


def disc_vf(f, nr=20, ns=96):
    v = [f(0, 0)] + [f(i / nr * cos(2 * pi * j / ns), i / nr * sin(2 * pi * j / ns)) for i in range(1, nr + 1) for j in range(ns)]
    q = [(0, 1 + j, 1 + (j + 1) % ns) for j in range(ns)]
    for i in range(nr - 1):
        a = 1 + i * ns
        q += [(a + j, a + ns + j, a + ns + (j + 1) % ns, a + (j + 1) % ns) for j in range(ns)]
    return v, q


def bez(p0, p1, p2, p3, n=20):
    p0, p1, p2, p3 = map(V, (p0, p1, p2, p3))
    return [p0 * (1 - t) ** 3 + p1 * 3 * t * (1 - t) ** 2 + p2 * 3 * t * t * (1 - t) + p3 * t ** 3 for t in [i / n for i in range(n + 1)]]


# ---------------------------------------------------------------- materiales
def mat(name, color, rough=.4, coat=0., metal=0., emis=0., k=1., **kw):
    m = bpy.data.materials.new("NEO_" + name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    s = lambda n, v: setattr(b.inputs[n], "default_value", v)
    s("Base Color", rgb(color, k)); s("Roughness", rough); s("Metallic", metal)
    s("Coat Weight", coat); s("Coat Roughness", .08)
    s("Emission Color", rgb(color)); s("Emission Strength", emis)
    for n, v in kw.items():
        s(n.replace("_", " "), v)
    m.diffuse_color = rgb(color)
    return m


def materiales():
    M = {
        "perla": mat("perla", "#F6F3EC", .38, .55, k=.93, Subsurface_Weight=.12, Subsurface_Scale=.05,
                     Thin_Film_Thickness=330., Thin_Film_IOR=1.25),
        "noche": mat("noche", "#1B2C47", .42, .35),
        "costura": mat("costura", "#24395A", .5),
        "ambar": mat("ambar", AMBAR, .28, .6, emis=.12),
        "rostro": mat("rostro", "#070C15", .16, 1., Coat_Roughness=.03),
        "punta": mat("punta", "#FFA01E", .35, .3, emis=1.0, Base_Color=rgb("#7A3C00")),
        "energia": mat("energia", TURQ, .3, .3, emis=1.6),
        "pupila": mat("pupila", "#06303A", .9, 0., Specular_IOR_Level=0., emis=.35),
        "brillo": mat("brillo", "#FFFFFF", .3, emis=4.),
    }
    e = mat("ojo", TURQ, .25, .6, emis=2.1)
    nt = e.node_tree; b = nt.nodes["Principled BSDF"]
    uv = nt.nodes.new("ShaderNodeUVMap"); ln = nt.nodes.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"
    cr = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(uv.outputs[0], ln.inputs[0]); nt.links.new(ln.outputs["Value"], cr.inputs[0])
    el = cr.color_ramp.elements
    el[0].position, el[0].color = .35, rgb("#7FF5EC")
    el[1].position, el[1].color = 1., rgb("#18A5AC")
    x = el.new(.72); x.color = rgb(TURQ)
    nt.links.new(cr.outputs[0], b.inputs["Emission Color"])
    b.inputs["Base Color"].default_value = rgb("#0E5F66")
    M["ojo"] = e
    return M


# ---------------------------------------------------------------- ojos
# cx, cz: corrimiento de la mirada; w, h: tamaño; sup/inf: párpados (1/-1 = abierto);
# inc: inclinación del párpado de arriba (+ = lado externo más alto); arco: curva del de abajo; pup: pupila
OJO = dict(cx=0., cz=0., w=.215, h=.285, sup=1.3, inc=0., inf=-1.3, arco=0., pup=.50, px=0., pz=0.)
EYE_AZ, EYE_EL = .385, -.035


def _lids(P, x):
    s = math.sqrt(max(0, 1 - x * x))
    top = P["sup"] + P["inc"] * x
    bot = P["inf"] - P["arco"] * x * x
    k = .10
    mn = lambda a, b: -k * math.log(math.exp(-a / k) + math.exp(-b / k))
    t = mn(s, top) if top < 1.25 else s
    bb = -mn(s, -bot) if bot > -1.25 else -s
    if t < bb:
        t = bb = (t + bb) / 2
    return bb, t


def ojo_pt(P, side, kind):
    sg = 1 if side == "L" else -1

    def f(u, v):
        if kind == "ojo":
            x = u; s = math.sqrt(max(1e-9, 1 - x * x)); lo, hi = _lids(P, x)
            y = lo + (v / s * .5 + .5) * (hi - lo); off = -.004 + .014 * (1 - u * u - v * v)
        else:
            if kind == "pupila":
                x, y = u * P["pup"] * 1.08 + P["px"] * sg, v * P["pup"] + P["pz"]
            elif kind == "brillo":   # los brillos quedan del mismo lado en ambos ojos (misma luz)
                x, y = u * .19 + (P["px"] * sg - .27 * sg), v * .16 + P["pz"] + .34
            else:
                x, y = u * .085 + (P["px"] * sg + .27 * sg), v * .07 + P["pz"] - .30
            lo, hi = _lids(P, max(-.98, min(.98, x)))
            # con el ojo casi cerrado se esconden; un brillo se esconde entero si lo toca un párpado
            c = {"pupila": 0, "brillo": .34, "brillo2": -.30}[kind] + P["pz"]
            cl, ch = _lids(P, P["px"] * sg + {"pupila": 0, "brillo": -.27 * sg, "brillo2": .27 * sg}[kind])
            if ch - cl < .30 or (kind != "pupila" and (c + .15 > ch or c - .10 < cl)):
                off = -.05
            else:
                off = None
            y = max(lo + .03, min(hi - .03, y))
            if off is None:              # pegado a la curva del ojo, apenas por encima
                q = max(-1, min(1, (y - lo) / max(1e-6, hi - lo) * 2 - 1)) ** 2 * max(0, 1 - x * x)
                off = -.004 + .014 * max(0, 1 - x * x - q) + (.0075 if kind == "pupila" else .010)
        a = sg * (EYE_AZ + x * P["w"]) + P["cx"]
        return cabeza(az(a, EYE_EL + P["cz"] + y * P["h"]), off + .022)
    return f


def O(**k):
    d = dict(OJO); d.update(k); return d


# Ojo: "mirar_*" sólo se combina con formas de ojo abierto; en las de párpado bajo la mirada ya va incluida.
# nombre: (ojo L, ojo R). px es hacia afuera del ojo; para mirar a un costado va con signo opuesto.
FORMAS = {
    "mirar_izq": (O(cx=.07, px=.24), O(cx=.07, px=-.24)),
    "mirar_der": (O(cx=-.07, px=-.24), O(cx=-.07, px=.24)),
    "mirar_arriba": (O(cz=.06, pz=.24), O(cz=.06, pz=.24)),
    "mirar_abajo": (O(cz=-.06, pz=-.24), O(cz=-.06, pz=-.24)),
    "parpadeo": (O(sup=-.02, inf=-.10, h=.25), O(sup=-.02, inf=-.10, h=.25)),
    "curiosidad": (O(w=.245, h=.335, pup=.56), O(w=.215, h=.27, sup=.80, inc=-.05)),
    "sorpresa": (O(w=.265, h=.365, pup=.34), O(w=.265, h=.365, pup=.34)),
    "confusion": (O(w=.235, h=.32, cz=.05, pup=.44, px=-.22, pz=.14, cx=-.03), O(sup=.36, inc=.06, inf=-.50, w=.225, h=.28, pup=.46, px=.22, pz=.06, cx=-.03)),
    "descubrimiento": (O(w=.255, h=.345, pup=.60), O(w=.255, h=.345, pup=.60)),
    "entusiasmo": (O(w=.25, h=.31, inf=.42, arco=1.25, cz=-.02), O(w=.25, h=.31, inf=.42, arco=1.25, cz=-.02)),
    "concentracion": (O(sup=.42, inc=.08, inf=-.74, w=.23, pup=.52, pz=-.10, px=-.12), O(sup=.42, inc=.08, inf=-.74, w=.23, pup=.52, pz=-.10, px=.12)),
}

# ---------------------------------------------------------------- expresiones
# rot = grados (x: + inclina hacia adelante, y: ladea, z: gira) en ejes del mundo. manos: pos muñeca, dedos, palma, curl(4: índice, medio, meñique, pulgar)
REL = dict(p=(.66, -.10, .50), d=(.22, -.12, -1), n=(-1, -.1, -.2), c=(.35, .42, .5, .3))


def manos(L=None, R=None):
    m = lambda h: dict(h, **{k: (-h[k][0],) + tuple(h[k][1:]) for k in "pdn"})
    return {"L": L or REL, "R": m(R or REL)}


EXPRESIONES = {
    "neutral": dict(ojos={}, manos=manos()),
    "curiosidad": dict(
        ojos={"curiosidad": 1, "mirar_izq": .75, "mirar_arriba": .15}, cuerpo=(10, 0, 6), cabeza=(6, 15, 12),
        ant=((22, 4), (30, -2)), luz=1.0,
        manos=manos(L=dict(p=(.50, -.56, .74), d=(-.45, -.15, 1), n=(-.5, .8, .2), c=(.25, .75, .85, .1)),
                    R=dict(p=(.60, .10, .52), d=(.35, .2, -1), n=(-1, 0, -.2), c=(.35, .42, .5, .3)))),
    "sorpresa": dict(
        ojos={"sorpresa": 1}, cuerpo=(-9, 0, 0), cabeza=(-5, 0, 0), ant=((-14, 14), (-14, 14)), luz=1.5, alto=.03,
        manos=manos(L=dict(p=(.80, -.26, .98), d=(.35, -.15, 1), n=(-.15, -1, 0), c=(0, 0, 0, -.2)),
                    R=dict(p=(.80, -.26, .98), d=(.35, -.15, 1), n=(-.15, -1, 0), c=(0, 0, 0, -.2)))),
    "confusion": dict(
        ojos={"confusion": 1}, cuerpo=(0, -4, 0), cabeza=(-2, -16, -6),
        ant=((6, 42), (0, -14)), luz=.55,
        manos=manos(L=dict(p=(.80, -.22, .72), d=(1, -.45, .15), n=(0, -.35, 1), c=(.12, .2, .28, 0)),
                    R=dict(p=(.80, -.22, .72), d=(1, -.45, .15), n=(0, -.35, 1), c=(.12, .2, .28, 0)))),
    "descubrimiento": dict(
        ojos={"descubrimiento": 1, "mirar_arriba": .25, "mirar_izq": .7}, cuerpo=(-4, 0, 4), cabeza=(-7, -8, 2),
        ant=((-4, -8), (-4, -8)), luz=2.2, alto=.02,
        manos=manos(L=dict(p=(.90, -.26, 1.10), d=(.20, -.10, 1), n=(-.25, -1, 0), c=(0, 1, 1, .9)),
                    R=dict(p=(.62, -.20, .60), d=(-.5, -.6, -.35), n=(-.4, .8, -.3), c=(.9, .95, 1, .8)))),
    "entusiasmo": dict(
        ojos={"entusiasmo": 1}, cuerpo=(-5, -4, 0), cabeza=(-6, -5, 0), ant=((-6, 20), (-6, 20)), luz=1.9, alto=.24,
        pies=((.27, .04, .17, 28), (-.23, .12, .06, 48)),
        manos=manos(L=dict(p=(.88, -.12, 1.10), d=(.35, -.1, 1), n=(-.1, -1, 0), c=(1, 1, 1, .9)),
                    R=dict(p=(.90, -.12, 1.04), d=(.45, -.1, 1), n=(-.1, -1, 0), c=(1, 1, 1, .9)))),
    "concentracion": dict(
        ojos={"concentracion": 1}, cuerpo=(5, 0, 0), cabeza=(5, 7, -6), ant=((34, -12), (34, -12)), luz=.9,
        manos=manos(L=dict(p=(.38, -.60, .76), d=(-.45, -.05, .9), n=(-.4, .9, .1), c=(.15, .8, .9, 0)),
                    R=dict(p=(.40, -.40, .60), d=(-1, -.25, .12), n=(0, 1, -.1), c=(.5, .55, .6, .3)))),
}


# ---------------------------------------------------------------- construcción
class Neo:
    def __init__(self):
        self.M = materiales(); self.objs = []; self.ojos_obj = []
        self.col = bpy.data.collections.new("NEO"); bpy.context.scene.collection.children.link(self.col)
        self._rig(); self._mallas()
        self.expresion("neutral")

    # rig -------------------------------------------------------
    def _rig(self):
        a = bpy.data.armatures.new("NEO_rig"); o = bpy.data.objects.new("NEO_rig", a)
        self.col.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True)
        bpy.ops.object.mode_set(mode="EDIT")
        eb = a.edit_bones

        def bone(n, h, t, par=None, z=None, deform=True):
            b = eb.new(n); b.head, b.tail = V(h), V(t); b.use_deform = deform
            if z: b.align_roll(V(z))
            if par: b.parent = eb[par]
            return b
        bone("raiz", (0, 0, 0), (0, .3, 0), deform=False)
        bone("cuerpo", (0, 0, .40), (0, 0, .95), "raiz")
        bone("cabeza", (0, 0, .98), (0, 0, 1.6), "cuerpo")
        self.H = {}
        for s, k in (("L", 1), ("R", -1)):
            m = lambda p: V((p[0] * k, p[1], p[2]))
            b0, b1, b2 = self.ant_pts(k)
            bone("antena1." + s, b0, b1, "cabeza"); bone("antena2." + s, b1, b2, "antena1." + s)
            sh, el, wr = m((.345, 0, .885)), m((.55, .045, .69)), m((.66, -.02, .46))
            bone("brazo." + s, sh, el, "cuerpo"); bone("antebrazo." + s, el, wr, "brazo." + s)
            d = (wr - el).normalized(); pal = V((-k, -.1, -.4)); pal = (pal - d * pal.dot(d)).normalized()
            bone("mano." + s, wr, wr + d * .12, "antebrazo." + s, z=pal)
            bone("ctrl_mano." + s, wr, wr + d * .12, "cuerpo", z=pal, deform=False)
            X = d.cross(pal); L = lambda x, y, z, wr=wr, X=X, d=d, pal=pal: wr + X * x + d * y + pal * z
            t = 1 if X.y < 0 else -1          # lado del pulgar: adelante
            self.H[s] = (L, t)
            for i, (x, y, ln) in enumerate(((.062, .125, .062), (0, .140, .066), (-.060, .122, .056))):
                x *= t
                bone(f"dedo{i}a.{s}", L(x, y, 0), L(x * 1.10, y + ln, .004), "mano." + s, z=pal)
                bone(f"dedo{i}b.{s}", L(x * 1.10, y + ln, .004), L(x * 1.15, y + ln * 1.85, .010), f"dedo{i}a.{s}", z=pal)
            bone("pulgar." + s, L(.060 * t, .045, .012), L(.128 * t, .110, .030), "mano." + s, z=pal)
            hp, kn, an = m((.185, 0, .42)), m((.195, -.03, .26)), m((.20, 0, .125))
            bone("muslo." + s, hp, kn, "cuerpo"); bone("pierna." + s, kn, an, "muslo." + s)
            bone("pie." + s, an, an + V((0, -.16, 0)), "pierna." + s)
            bone("ctrl_pie." + s, an, an + V((0, -.16, 0)), "raiz", deform=False)
            bone("polo_brazo." + s, m((.95, .75, .55)), m((.95, .85, .55)), "cuerpo", deform=False)
            bone("polo_pierna." + s, m((.24, -.9, .3)), m((.24, -1, .3)), "raiz", deform=False)
        bpy.ops.object.mode_set(mode="OBJECT")
        self.rig = o; pb = o.pose.bones
        for b in pb: b.rotation_mode = "QUATERNION"
        for s in "LR":
            for lo, ct, po, end in (("antebrazo.", "ctrl_mano.", "polo_brazo.", "mano."), ("pierna.", "ctrl_pie.", "polo_pierna.", "pie.")):
                c = pb[lo + s].constraints.new("IK"); c.target = o; c.subtarget = ct + s; c.chain_count = 2
                c.pole_target = o; c.pole_subtarget = po + s; c.pole_angle = self._pole(pb, lo + s, po + s)
                c = pb[end + s].constraints.new("COPY_ROTATION"); c.target = o; c.subtarget = ct + s
        self.rest = {b.name: b.bone.matrix_local.copy() for b in pb}

    @staticmethod
    def _pole(pb, low, pole):
        """Ángulo de polo que deja la pose de reposo sin girar."""
        up = pb[low].parent.bone; lo = pb[low].bone; P = pb[pole].bone.head_local
        ax = lo.tail_local - up.head_local
        n = ax.cross(P - up.head_local); proj = n.cross(up.tail_local - up.head_local)
        x = up.matrix_local.to_3x3().col[0]
        an = x.angle(proj)
        return -an if x.cross(proj).angle(up.tail_local - up.head_local) < pi / 2 else an

    @staticmethod
    def ant_pts(k):
        b0 = cabeza(V((.40 * k, -.05, 1)), -.01)
        return b0, b0 + V((.055 * k, 0, .13)), b0 + V((.135 * k, -.01, .245))

    # mallas ----------------------------------------------------
    def add(self, name, vf, material, w, mirror=False):
        """w: nombre de hueso, o función(v) -> {hueso: peso}"""
        v, q = vf
        me = bpy.data.meshes.new("NEO_" + name); me.from_pydata([tuple(p) for p in v], [], q); me.validate()
        import bmesh
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        me.shade_smooth(); me.materials.append(self.M[material])
        o = bpy.data.objects.new("NEO_" + name, me); self.col.objects.link(o)
        if isinstance(w, str):
            o.vertex_groups.new(name=w).add(range(len(v)), 1, "REPLACE")
        else:
            for i, p in enumerate(v):
                for b, x in w(p).items():
                    if x > 1e-4:
                        (o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add([i], x, "REPLACE")
        md = o.modifiers.new("rig", "ARMATURE"); md.object = self.rig
        o.parent = self.rig; self.objs.append(o)
        return o

    def _mallas(self):
        A = self.add
        # cabeza
        A("cabeza", sphere_vf(lambda d: cabeza(d), 128, 72), "perla", "cabeza")
        face = lambda u, v: (u * .985, -.055 + v * (.60 if v > 0 else .555))
        def sq(u, v):       # disco -> superelipse
            r = math.hypot(u, v)
            if r < 1e-6: return 0, 0
            c, s = u / r, v / r; k = (abs(c) ** 2.7 + abs(s) ** 2.7) ** (-1 / 2.7)
            return c * k * r, s * k * r
        def rostro(u, v):
            r = math.hypot(u, v); a, e = face(*sq(u, v))
            return cabeza(az(a, e), .022 * math.sqrt(max(0, 1 - max(0, (r - .86) / .14) ** 2)) - .004)
        A("rostro", disc_vf(rostro, 36, 160), "rostro", "cabeza")
        ring = lambda k, off: [cabeza(az(*face(*sq(k * cos(t), k * sin(t)))), off) for t in [2 * pi * i / 160 for i in range(160)]]
        A("marco", tube_vf(ring(1.012, .004), lambda t: .021, 16, True), "noche", "cabeza")
        # costura fina de la capucha, por detrás del marco
        A("costura_cabeza", tube_vf(ring(1.17, -.0015), lambda t: .0055, 8, True), "costura", "cabeza")
        for s, k in (("L", 1), ("R", -1)):
            c = cabeza(V((k, .06, -.05))); X = V((k, 0, 0))
            def disc(r, h, x0):
                prof = [(0, h), (r * .75, h), (r * .93, h * .86), (r, h * .5), (r, -.05)]
                def f(u, v):
                    q = math.hypot(u, v); i = min(int(q * 4), 3); t = q * 4 - i
                    R = prof[i][0] * (1 - t) + prof[i + 1][0] * t; H = prof[i][1] * (1 - t) + prof[i + 1][1] * t
                    n = (u / q, v / q) if q > 1e-6 else (0, 0)
                    return c + X * (H + x0) + V((0, n[0] * R, n[1] * R))
                return disc_vf(f, 20, 64)
            A("oreja_base." + s, disc(.155, .035, 0), "noche", "cabeza")
            A("oreja_centro." + s, disc(.092, .030, .03), "ambar", "cabeza")
            # antenas
            b0, b1, b2 = self.ant_pts(k)
            pth = bez(b0 - (b1 - b0) * .25, b0 + (b1 - b0) * .5, b1 + (b1 - b0) * .25, b2, 24)
            L = (b2 - b0).length
            wa = lambda p, b0=b0, b2=b2, s=s, L=L: (lambda t: {"cabeza": 1 - ss(-.02, .10, t), "antena1." + s: ss(-.02, .10, t) * (1 - ss(.30, .68, t)), "antena2." + s: ss(.30, .68, t)})((p - b0).dot((b2 - b0).normalized()) / L)
            A("antena." + s, tube_vf(pth, lambda t: .030 - .008 * t, 20), "noche", wa)
            n = (b1 - b0).normalized()
            u = n.orthogonal().normalized(); w = n.cross(u)
            A("antena_aro." + s, tube_vf([b0 + n * .012 + (u * cos(t) + w * sin(t)) * .046 for t in [2 * pi * i / 40 for i in range(40)]], lambda t: .017, 12, True), "ambar", "cabeza")
            A("antena_punta." + s, sphere_vf(lambda d, b2=b2: b2 + V((.010 * k, 0, .035)) + d.normalized() * .068, 40, 24), "punta", "antena2." + s)
        # ojos con shape keys
        for s in "LR":
            i = 0 if s == "L" else 1
            for kind, nr, ns in (("ojo", 24, 128), ("pupila", 14, 64), ("brillo", 6, 32), ("brillo2", 6, 32)):
                gen = lambda P: disc_vf(ojo_pt(P, s, kind), nr, ns)
                o = A(f"{kind}.{s}", gen(OJO), "brillo" if kind == "brillo2" else kind, "cabeza")
                if kind == "ojo":
                    uvs, _ = disc_vf(lambda u, v: V((u, v)), nr, ns)
                    l = o.data.uv_layers.new(name="uv")
                    for lp in o.data.loops: l.data[lp.index].uv = uvs[lp.vertex_index]
                o.shape_key_add(name="Basis")
                for nm, P in FORMAS.items():
                    kb = o.shape_key_add(name=nm)
                    for j, p in enumerate(gen(P[i])[0]): kb.data[j].co = p
                    kb.slider_min, kb.slider_max = -1, 1.5
                self.ojos_obj.append(o)
        # cuerpo
        A("cuerpo", sphere_vf(lambda d: cuerpo(d), 96, 56), "perla", "cuerpo")
        circ = lambda n=96: [2 * pi * i / n for i in range(n)]
        def at_z(a, z, off):           # punto del cuerpo a una altura dada
            lo, hi = -1.5, 1.5
            for _ in range(30):
                e = (lo + hi) / 2
                if cuerpo(az(a, e)).z < z: lo = e
                else: hi = e
            return cuerpo(az(a, lo), off)
        A("cuello", tube_vf([V((sin(t) * .235, -cos(t) * .205, 1.005)) for t in circ()], lambda t: .052, 20, True), "noche", "cuerpo")
        A("cuello_aro", tube_vf([V((sin(t) * .262, -cos(t) * .232, .955)) for t in circ()], lambda t: .013, 12, True), "ambar", "cuerpo")
        A("cinturon", tube_vf([at_z(t, .545, .002) for t in circ()], lambda t: .034, 16, True), "noche", "cuerpo")
        def placa(z, hw, hh, off, n):  # placa redondeada pegada al cuerpo
            def f(u, v):
                r = math.hypot(u, v)
                if r > 1e-6:
                    c, s = u / r, v / r; k = (abs(c) ** n + abs(s) ** n) ** (-1 / n); u, v = c * k * r, s * k * r
                return at_z(u * hw, z + v * hh, off * math.sqrt(max(0, 1 - max(0, (r - .75) / .25) ** 2)) - .004)
            return disc_vf(f, 16, 72)
        A("hebilla", placa(.545, .17, .044, .050, 4), "ambar", "cuerpo")
        # emblema: planeta con órbita (igual que el logo)
        A("emblema_base", placa(.760, .285, .092, .016, 2), "noche", "cuerpo")
        A("emblema_planeta", placa(.760, .115, .037, .030, 2), "energia", "cuerpo")
        ob = []
        for t in circ(72):
            x, y = .205 * cos(t), .030 * sin(t); r = math.radians(24)
            ob.append(at_z(x * cos(r) - y * sin(r) / .33, .760 + x * sin(r) * .33 + y * cos(r), .021 + (.016 if sin(t) < 0 else -.006)))
        A("emblema_orbita", tube_vf(ob, lambda t: .0075, 10, True), "ambar", "cuerpo")
        # mochila de explorador
        def caja(c, r, n):
            return sphere_vf(lambda d: V(c) + _sup(d.normalized(), r, n), 72, 44)
        A("mochila", caja((0, .385, .75), (.27, .15, .245), 4), "noche", "cuerpo")
        A("mochila_tapa", caja((0, .425, .875), (.235, .135, .105), 4), "perla", "cuerpo")
        A("mochila_luz", tube_vf([(-.11, .528, .665), (0, .533, .665), (.11, .528, .665)], lambda t: .022, 16), "ambar", "cuerpo")
        for s, k in (("L", 1), ("R", -1)):
            st = [at_z(k * a, z, .004) for a, z in ((.60, .585), (.60, .66), (.62, .74), (.68, .82), (.80, .90), (1.2, .955), (1.9, .945), (2.4, .90))]
            fine = []
            for i in range(len(st) - 1):     # Catmull-Rom
                p = [st[max(i - 1, 0)], st[i], st[i + 1], st[min(i + 2, len(st) - 1)]]
                for t in [j / 6 for j in range(6)]:
                    fine.append(.5 * (2 * p[1] + (p[2] - p[0]) * t + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * t * t + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * t ** 3))
            A("correa." + s, tube_vf(fine + [st[-1]], lambda t: .019, 14), "noche", "cuerpo")
            # brazos
            B = self.rig.data.bones
            sh, el, wr = [B[n + s].head_local.copy() for n in ("brazo.", "antebrazo.", "mano.")]
            pth = bez(sh - (el - sh) * .12, sh + (el - sh) * .85, el + (wr - el) * .15, wr, 36)
            def wb(p, sh=sh, el=el, wr=wr, s=s):
                a = (p - el).dot((wr - sh).normalized()); t = ss(-.085, .085, a)
                return {"brazo." + s: 1 - t, "antebrazo." + s: t}
            A("brazo." + s, tube_vf(pth, lambda t: .098 - .022 * t, 32), "perla", wb)
            d = (wr - el).normalized(); u = d.orthogonal().normalized(); w = d.cross(u)
            aro = lambda c, r: [c + (u * cos(t) + w * sin(t)) * r for t in circ(48)]
            A("puno." + s, tube_vf(aro(wr - d * .012, .066), lambda t: .026, 14, True), "noche", "antebrazo." + s)
            A("puno_aro." + s, tube_vf(aro(wr - d * .052, .076), lambda t: .010, 10, True), "ambar", "antebrazo." + s)
            # mano
            Lh, tt = self.H[s]
            A("palma." + s, sphere_vf(lambda q: (lambda e: Lh(e.x, .078 + e.y, e.z))(_sup(q.normalized(), (.098, .088, .056), 2.5)), 40, 26), "noche", "mano." + s)
            for i in range(3):
                a, b, c = B[f"dedo{i}a.{s}"].head_local, B[f"dedo{i}b.{s}"].head_local, B[f"dedo{i}b.{s}"].tail_local
                p = [a.lerp(b, t / 8) for t in range(8)] + [b.lerp(c, t / 8) for t in range(9)]
                wd = lambda q, b=b, d2=(c - a).normalized(), i=i: (lambda t: {f"dedo{i}a.{s}": 1 - t, f"dedo{i}b.{s}": t})(ss(-.02, .02, (q - b).dot(d2)))
                A(f"dedo{i}.{s}", tube_vf(p, lambda t: .036 - .003 * t, 20), "noche", wd)
            b = B["pulgar." + s]
            A("pulgar." + s, tube_vf([b.head_local.lerp(b.tail_local, t / 8) for t in range(9)], lambda t: .038 - .003 * t, 20), "noche", "pulgar." + s)
            # piernas y botas
            hp, kn, an = [B[n + s].head_local.copy() for n in ("muslo.", "pierna.", "pie.")]
            wl = lambda p, kn=kn, s=s: (lambda t: {"muslo." + s: 1 - t, "pierna." + s: t})(ss(-.07, .07, kn.z - p.z))
            A("pierna." + s, tube_vf(bez(hp, hp.lerp(kn, .7), kn.lerp(an, .3), an, 20), lambda t: .125 - .012 * t, 32), "perla", wl)
            A("bota_cana." + s, tube_vf([an + V((sin(t) * .106, -cos(t) * .106, .062)) for t in circ(48)], lambda t: .030, 14, True), "noche", "pierna." + s)
            def bota(q, z0, r, off):
                e = _sup(q.normalized(), r, 2.7); z = e.z + .02
                z = max(z, -.0) if z0 is None else z
                return V((an.x + e.x * (1 + .12 * (-e.y / r[1])), -.055 + e.y, max(.018, .035 + e.z)))
            A("bota." + s, sphere_vf(lambda q: bota(q, None, (.140, .215, .135), 0), 64, 40), "noche", "pie." + s)
            def suela(q):
                e = _sup(q.normalized(), (.150, .226, .026), 3.2)
                return V((an.x + e.x * (1 + .12 * (-e.y / .226)), -.055 + e.y, .026 + e.z))
            A("suela." + s, sphere_vf(suela, 64, 24), "ambar", "pie." + s)

    # control ---------------------------------------------------
    def _rot(self, bone, deg):
        R = self.rest[bone].to_3x3()
        return (R.inverted() @ Euler([math.radians(x) for x in deg], "XYZ").to_matrix() @ R).to_quaternion()

    def _set(self, bone, frame, loc=None, quat=None):
        b = self.rig.pose.bones[bone]
        if loc is not None: b.location = loc
        if quat is not None:
            if b.rotation_quaternion.dot(quat) < 0: quat = -quat
            b.rotation_quaternion = quat
        if frame is not None:
            if loc is not None: b.keyframe_insert("location", frame=frame)
            if quat is not None: b.keyframe_insert("rotation_quaternion", frame=frame)

    def rotar(self, bone, deg, frame=None):
        """deg: + x inclina adelante, + y ladea hacia su izquierda, + z gira hacia su izquierda."""
        self._set(bone, frame, quat=self._rot(bone, deg))

    def ojos(self, claves, frame=None):
        """claves: {forma: 0..1}; las que no se nombran vuelven a 0."""
        for o in self.ojos_obj:
            for kb in o.data.shape_keys.key_blocks[1:]:
                kb.value = claves.get(kb.name, 0)
                if frame is not None: kb.keyframe_insert("value", frame=frame)

    def mano(self, s, p, d, n, c, frame=None):
        """Muñeca en p (espacio del cuerpo sin inclinar), dedos hacia d, palma hacia n, c = flexión de 4 dedos."""
        d = V(d).normalized(); n = V(n); n = (n - d * n.dot(d)).normalized()
        T = Matrix((d.cross(n), d, n)).transposed()
        R = self.rest["ctrl_mano." + s]
        q = (R.to_3x3().inverted() @ T).to_quaternion()
        self._set("ctrl_mano." + s, frame, loc=R.to_3x3().inverted() @ (V(p) - R.translation), quat=q)
        for i in range(3):
            for seg, g in (("a", 88), ("b", 95)):
                self._set(f"dedo{i}{seg}.{s}", frame, quat=Euler((math.radians(g * c[i]), 0, 0)).to_quaternion())
        t = self.H[s][1]
        self._set("pulgar." + s, frame, quat=Euler((math.radians(35 * c[3]), 0, math.radians(55 * c[3] * t))).to_quaternion())

    def pie(self, s, x, y, z, punta=0, frame=None):
        """Tobillo relativo al reposo en z; punta: grados con la punta hacia abajo."""
        R = self.rest["ctrl_pie." + s]
        self._set("ctrl_pie." + s, frame, loc=R.to_3x3().inverted() @ (V((x, y, R.translation.z + z)) - R.translation), quat=self._rot("ctrl_pie." + s, (punta, 0, 0)))

    def luz_antenas(self, k=1., frame=None):
        i = self.M["punta"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        i.default_value = 1.0 * k
        if frame is not None: i.keyframe_insert("default_value", frame=frame)

    def expresion(self, nombre, frame=None):
        E = EXPRESIONES[nombre]
        self.ojos(E["ojos"], frame)
        self.rotar("cuerpo", E.get("cuerpo", (0, 0, 0)), frame)
        a = E.get("alto", 0)
        self._set("cuerpo", frame, loc=self.rest["cuerpo"].to_3x3().inverted() @ V((0, 0, a)))
        self.rotar("cabeza", E.get("cabeza", (0, 0, 0)), frame)
        for s, k, (fx, sp) in (("L", 1, E.get("ant", ((0, 0),) * 2)[0]), ("R", -1, E.get("ant", ((0, 0),) * 2)[1])):
            self.rotar("antena1." + s, (fx * .5, sp * .5 * k, 0), frame); self.rotar("antena2." + s, (fx * .8, sp * .8 * k, 0), frame)
        for s in "LR": self.mano(s, frame=frame, **E["manos"][s])
        for s, P in zip("LR", E.get("pies", ((.20, 0, 0, 0), (-.20, 0, 0, 0)))): self.pie(s, *P, frame=frame)
        self.luz_antenas(E.get("luz", 1), frame)


def build():
    return Neo()
