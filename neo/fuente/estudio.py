"""Estudio de presentación: luces, fondo, cámara y render (Cycles CPU). Paleta de la marca."""
import bpy, math
from mathutils import Vector as V
from neo import rgb


def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True
    return bpy.context.scene


def area(n, loc, tgt, size, power, color):
    l = bpy.data.lights.new(n, "AREA"); l.shape = "DISK"; l.size = size; l.energy = power; l.color = rgb(color)[:3]
    o = bpy.data.objects.new(n, l); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (V(tgt) - V(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def luces(k=1.):
    area("principal", (-3.9, -4.2, 5.7), (0, 0, 1.2), 2.3, 540 * k, "#FFF8EE")
    f = area("relleno", (3.4, -3.0, 1.6), (0, 0, 1.1), 3.0, 140 * k, "#DCEFFF")
    f.visible_glossy = False          # sin reflejo gris sobre los ojos
    area("contra_turq", (2.6, 2.6, 2.9), (0, 0, 1.3), 1.4, 150 * k, "#59E3DD")
    area("contra_ambar", (-2.8, 2.2, 2.0), (0, 0, 1.1), 1.2, 95 * k, "#FFB455")
    bpy.context.scene.world.node_tree.nodes["Background"].inputs[0].default_value = rgb("#22344F")
    bpy.context.scene.world.node_tree.nodes["Background"].inputs[1].default_value = .85


def ciclorama(color="#1A2C47", rug=.42):
    """Piso y pared continuos, para fondos de estudio."""
    prof = [(-9, 0), (2.2, 0)] + [(2.2 + 2 * math.sin(a), 2 - 2 * math.cos(a)) for a in [math.pi / 2 * i / 16 for i in range(1, 17)]] + [(4.2, 12)]
    v = [(x, y, z) for y, z in prof for x in (-14, 14)]
    me = bpy.data.meshes.new("ciclo"); me.from_pydata(v, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)]); me.shade_smooth()
    m = bpy.data.materials.new("ciclo"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = rgb(color); b.inputs["Roughness"].default_value = rug
    me.materials.append(m); o = bpy.data.objects.new("ciclo", me); bpy.context.scene.collection.objects.link(o)
    return o


def camara(loc, tgt, lens=70):
    s = bpy.context.scene
    c = s.camera or bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    if not s.camera: s.collection.objects.link(c); s.camera = c
    c.data.lens = lens; c.data.sensor_width = 36; c.data.sensor_fit = "VERTICAL"
    c.location = loc; c.rotation_euler = (V(tgt) - V(loc)).to_track_quat("-Z", "Y").to_euler()
    return c


def resplandor(path, fuerza=.5):
    """Bloom suave en ojos y antenas, sobre el PNG ya renderizado (el compositor de Blender pide GPU)."""
    import numpy as np
    from PIL import Image, ImageChops, ImageFilter
    im = Image.open(path); alfa = im.getchannel("A") if im.mode == "RGBA" else None; im = im.convert("RGB")
    ch = np.asarray(im.resize((im.width // 4, im.height // 4), Image.BOX)).astype("float32") / 255
    mx, mn = ch.max(2), ch.min(2)
    k = np.clip((mx - .78) / .15, 0, 1) * np.clip(((mx - mn) / (mx + 1e-4) - .42) / .2, 0, 1)
    em = Image.fromarray((ch * k[..., None] * 255).astype("uint8")); u = im.height / 1000
    g = ImageChops.add(em.filter(ImageFilter.GaussianBlur(3 * u)).point(lambda v: v * fuerza * .55),
                       em.filter(ImageFilter.GaussianBlur(11 * u)).point(lambda v: v * fuerza * .75))
    im = ImageChops.screen(im, g.resize(im.size, Image.BICUBIC))
    if alfa: im.putalpha(alfa)
    im.save(path)


def render(path, w, h, samples=96, transparente=False, umbral=.02, brillo=.5):
    s = bpy.context.scene; r = s.render
    r.engine = "CYCLES"; s.cycles.samples = samples; s.cycles.adaptive_threshold = umbral
    s.cycles.use_denoising = True; s.cycles.max_bounces = 6; s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False
    r.use_persistent_data = True; r.film_transparent = transparente
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    s.view_settings.view_transform = "Khronos PBR Neutral"
    r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA" if transparente else "RGB"
    r.filepath = path; bpy.ops.render.render(write_still=True)
    if brillo: resplandor(path, brillo)
