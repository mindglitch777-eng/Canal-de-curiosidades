"""Avatar 3D: NEO dentro de la órbita del logo. Requiere neo.py y estudio.py."""
import bpy, math
from mathutils import Vector as V, Matrix
import neo, estudio


def orbita(centro=(0, 0, 1.50), R=1.13, incl=(27, -13), grosor=.042):
    """Aro ámbar (pasa por delante del cuello y por detrás de la cabeza) con un planeta turquesa."""
    M = Matrix.Rotation(math.radians(incl[1]), 3, "Y") @ Matrix.Rotation(math.radians(incl[0]), 3, "X")
    pt = lambda t: V(centro) + M @ V((R * math.cos(t), R * math.sin(t), 0))
    vf = [neo.tube_vf([pt(2 * math.pi * i / 200) for i in range(200)], lambda t: grosor, 24, True)]
    c = pt(math.radians(-42)); vf.append(neo.sphere_vf(lambda d: c + d.normalized() * .135))
    for n, (v, q), m in zip(("aro", "planeta"), vf, (neo.mat("aro", neo.AMBAR, .3, .6, emis=.55), neo.mat("planeta", neo.TURQ, .3, .6, emis=.75))):
        me = bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in v], [], q); me.shade_smooth(); me.materials.append(m)
        bpy.context.scene.collection.objects.link(bpy.data.objects.new(n, me))


def avatar(path, px=1024, samples=96):
    estudio.limpiar(); n = neo.build(); n.expresion("neutral")
    n.rotar("cabeza", (0, 4, 0)); n.ojos({"curiosidad": .0, "descubrimiento": .5})
    estudio.luces(); estudio.ciclorama("#22395C", .95); orbita()
    estudio.camara((0, -9, 1.8), (0, 0, 1.67), 86)
    estudio.render(path, px, px, samples)
