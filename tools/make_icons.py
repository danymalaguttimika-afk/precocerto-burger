#!/usr/bin/env python3
"""Gera os ícones PNG do PreçoCerto Burger (logo: hambúrguer + etiqueta de preço)."""
import math
import os

from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "..", "icons")


def draw(size, maskable=False):
    s = size / 512.0
    img = Image.new("RGB", (size, size), (23, 19, 16))
    d = ImageDraw.Draw(img)
    pad = 52 if maskable else 0

    def X(v):
        return (pad + v * (512 - 2 * pad) / 512) * s

    def box(x0, y0, x1, y1):
        return [X(x0), X(y0), X(x1), X(y1)]

    if not maskable:
        d.rounded_rectangle([0, 0, size, size], radius=int(96 * s), fill=(36, 29, 24))
    # Pão de cima
    d.pieslice(box(92, 96, 420, 320), 180, 360, fill=(243, 194, 81))
    d.rectangle(box(92, 208, 420, 248), fill=(243, 194, 81))
    # Alface, carne, pão de baixo
    d.rounded_rectangle(box(92, 262, 420, 296), radius=max(1,int(16 * s)), fill=(63, 174, 106))
    d.rounded_rectangle(box(92, 308, 420, 350), radius=max(1,int(14 * s)), fill=(122, 59, 30))
    d.pieslice(box(100, 300, 412, 470), 0, 180, fill=(232, 163, 61))
    # Etiqueta de preço vermelha girada
    cx, cy, ang = X(398), X(158), math.radians(18)
    pts = []
    for px, py in [(330, 96), (434, 96), (486, 148), (382, 252), (330, 200)]:
        dx, dy = X(px) - cx, X(py) - cy
        pts.append((cx + dx * math.cos(ang) - dy * math.sin(ang),
                    cy + dx * math.sin(ang) + dy * math.cos(ang)))
    d.polygon(pts, fill=(201, 58, 34))
    hx, hy = X(362), X(128)
    dx, dy = hx - cx, hy - cy
    hx, hy = cx + dx * math.cos(ang) - dy * math.sin(ang), cy + dx * math.sin(ang) + dy * math.cos(ang)
    r = 13 * s
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=(250, 245, 237))
    check = []
    for px, py in [(372, 196), (394, 218), (438, 170)]:
        dx, dy = X(px) - cx, X(py) - cy
        check.append((cx + dx * math.cos(ang) - dy * math.sin(ang),
                      cy + dx * math.sin(ang) + dy * math.cos(ang)))
    d.line(check, fill=(255, 255, 255), width=max(2, int(18 * s)), joint="curve")
    return img


os.makedirs(OUT, exist_ok=True)
draw(192).save(os.path.join(OUT, "icon-192.png"))
draw(512).save(os.path.join(OUT, "icon-512.png"))
draw(512, maskable=True).save(os.path.join(OUT, "icon-maskable-512.png"))
print("icons ok")
