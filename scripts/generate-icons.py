#!/usr/bin/env python3
"""Generate crisp PNG PWA icons (180, 192, 512) with zero external dependencies."""
import math
import os
import struct
import zlib

BG = (11, 17, 32)       # #0b1120
GRAD_A = (56, 189, 248) # #38bdf8
GRAD_B = (129, 140, 248)# #818cf8


def point_in_poly(x, y, poly):
    inside = False
    n = len(poly)
    px, py = poly[-1]
    for qx, qy in poly:
        if ((qy > y) != (py > y)) and (x < (px - qx) * (y - qy) / (py - qy + 1e-12) + qx):
            inside = not inside
        px, py = qx, qy
    return inside


OUTER_A = [
    (230, 148), (282, 148), (356, 364), (306, 364),
    (289, 314), (223, 314), (206, 364), (156, 364),
]
INNER_A = [(256, 198), (235, 274), (277, 274)]


def sample_color(u, v):
    # u, v in 0..512 coordinate space
    cx = min(max(u, 160.0), 352.0)
    cy = min(max(v, 160.0), 352.0)
    dist = math.hypot(u - cx, v - cy)
    in_card = dist <= 96.0
    if not in_card:
        return BG

    in_a = point_in_poly(u, v, OUTER_A) and not point_in_poly(u, v, INNER_A)
    if in_a:
        return BG

    t = min(max(((u - 64.0) + (v - 64.0)) / 768.0, 0.0), 1.0)
    return (
        GRAD_A[0] + (GRAD_B[0] - GRAD_A[0]) * t,
        GRAD_A[1] + (GRAD_B[1] - GRAD_A[1]) * t,
        GRAD_A[2] + (GRAD_B[2] - GRAD_A[2]) * t,
    )


def write_png(path, size):
    scale = 512.0 / size
    offsets = (0.25, 0.75)  # 2x2 supersampling for crisp anti-aliased edges
    rows = bytearray()

    for y in range(size):
        rows.append(0)  # PNG filter type 0
        for x in range(size):
            r = g = b = 0.0
            for oy in offsets:
                v = (y + oy) * scale
                for ox in offsets:
                    u = (x + ox) * scale
                    sr, sg, sb = sample_color(u, v)
                    r += sr
                    g += sg
                    b += sb
            rows.append(int(round(r * 0.25)))
            rows.append(int(round(g * 0.25)))
            rows.append(int(round(b * 0.25)))

    def chunk(tag, data):
        return (
            struct.pack('>I', len(data))
            + tag
            + data
            + struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    ihdr = struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0)
    idat = zlib.compress(bytes(rows), 9)
    png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', idat) + chunk(b'IEND', b'')

    with open(path, 'wb') as f:
        f.write(png)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    icons_dir = os.path.join(root, 'icons')
    os.makedirs(icons_dir, exist_ok=True)
    targets = [
        ('apple-touch-icon.png', 180),
        ('icon-192.png', 192),
        ('icon-512.png', 512),
    ]
    for filename, size in targets:
        out = os.path.join(icons_dir, filename)
        write_png(out, size)
        print(f'Generated {out} ({size}x{size})')


if __name__ == '__main__':
    main()
