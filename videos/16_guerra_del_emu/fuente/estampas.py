"""Estampas: dibuja algo una sola vez, lo guarda como textura y lo repite cientos de veces casi gratis (manadas, trigales, gotitas)."""
import numpy as np
from PIL import Image
from piezas import *


def estampa(dibuja, x0, y0, x1, y1, z=1.):
    """dibuja(c): en coordenadas del dibujo; el rectángulo (x0, y0)-(x1, y1) queda como textura. La transparencia sale de dibujar sobre negro y sobre blanco."""
    c = Cam((x0 + x1) / 2, (y0 + y1) / 2, z); I = []
    for q in ((0, 0, 0), (1, 1, 1)):
        fondo(lz, c1=q, c2=q, c3=q, t=0., modo=0., giro=0., ce=(0, 0)); dibuja(c)
        I.append(np.frombuffer(lz.read(components=3, dtype="f4"), "f4").reshape(H, W, 3)[::-1])
    a = np.clip(1 - (I[1] - I[0]).mean(2), 0, 1); col = np.clip(I[0] / np.maximum(a, 1e-3)[..., None], 0, 1); m = np.dstack([col, a]); w, h = (x1 - x0) * z / 2, (y1 - y0) * z / 2
    m = m[max(0, int(960 - h)):int(960 + h), max(0, int(540 - w)):int(540 + w)]; return gl.textura(Image.fromarray((m * 255 + .5).astype("u1"), "RGBA")), (x0, y0, x1, y1)


def pega(c, est, x, y, e=1., lado=1, giro=0., al=1., sy=1.):
    """Pone la estampa con su origen (0, 0) en (x, y), a escala e."""
    T, (x0, y0, x1, y1) = est; k = e * c.z; g = giro + c.g; mx, my = (x0 + x1) / 2 * k * lado, (y0 + y1) / 2 * k * sy; q = c([(x, y)])[0]; gx, gy = q[0] + mx * cos(g) - my * sen(g), q[1] + mx * sen(g) + my * cos(g); w, h = (x1 - x0) * k, (y1 - y0) * k * sy; m = max(abs(w), abs(h))
    if -m < gx < W + m and -m < gy < H + m: gl.sprite(lz, T, gx, gy, w * lado, h, al, giro=g)
