#!/usr/bin/env python3
"""Draw static/assets/contours.svg: the contour lines of an imaginary peak.

The hero's background is a topographic map of a summit. Pure Python
(marching squares on a height field, joined and simplified), so it needs no
packages. The output is committed; run this only to change the artwork.
"""
import math
from pathlib import Path

W, H = 1600, 900
NX, NY = 200, 113
LEVELS = 22
OUT = Path(__file__).resolve().parent.parent / 'static' / 'assets' / 'contours.svg'

PEAKS = [  # x, y, height, spread x, spread y
    (800, 560, 1.00, 300, 260),
    (430, 690, 0.55, 230, 200),
    (1210, 650, 0.62, 260, 210),
    (1010, 380, 0.30, 180, 150),
    (250, 300, 0.22, 240, 200),
    (1420, 250, 0.20, 220, 180),
]


def height(x, y):
    h = 0.0
    for px, py, ph, sx, sy in PEAKS:
        h += ph * math.exp(-(((x - px) / sx) ** 2 + ((y - py) / sy) ** 2))
    # Gentle ridges so the rings are not perfect ellipses.
    h += 0.035 * math.sin(x / 97.0 + y / 151.0) + 0.025 * math.sin(x / 53.0 - y / 71.0)
    return h


def grid():
    xs = [W * i / (NX - 1) for i in range(NX)]
    ys = [H * j / (NY - 1) for j in range(NY)]
    return xs, ys, [[height(x, y) for x in xs] for y in ys]


def segments(xs, ys, f, level):
    out = []

    def lerp(p, q, a, b):
        t = (level - a) / (b - a)
        return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)

    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            c = [(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])]
            v = [f[j][i], f[j][i + 1], f[j + 1][i + 1], f[j + 1][i]]
            pts = []
            for k in range(4):
                a, b = v[k], v[(k + 1) % 4]
                if (a < level) != (b < level):
                    pts.append(lerp(c[k], c[(k + 1) % 4], a, b))
            if len(pts) == 2:
                out.append((pts[0], pts[1]))
            elif len(pts) == 4:
                out.append((pts[0], pts[1]))
                out.append((pts[2], pts[3]))
    return out


def join(segs):
    key = lambda p: (round(p[0], 2), round(p[1], 2))
    ends = {}
    for n, (a, b) in enumerate(segs):
        ends.setdefault(key(a), []).append(n)
        ends.setdefault(key(b), []).append(n)
    used = [False] * len(segs)
    lines = []
    for n in range(len(segs)):
        if used[n]:
            continue
        used[n] = True
        line = [segs[n][0], segs[n][1]]
        for direction in (1, 0):
            while True:
                tip = line[-1] if direction else line[0]
                nxt = None
                for m in ends.get(key(tip), []):
                    if not used[m]:
                        nxt = m
                        break
                if nxt is None:
                    break
                used[nxt] = True
                a, b = segs[nxt]
                other = b if key(a) == key(tip) else a
                if direction:
                    line.append(other)
                else:
                    line.insert(0, other)
        lines.append(line)
    return lines


def simplify(pts, eps=1.2):
    if len(pts) < 3:
        return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    norm = math.hypot(dx, dy) or 1.0
    best, index = 0.0, 0
    for k in range(1, len(pts) - 1):
        d = abs(dy * pts[k][0] - dx * pts[k][1] + x2 * y1 - y2 * x1) / norm
        if d > best:
            best, index = d, k
    if best > eps:
        return simplify(pts[:index + 1], eps)[:-1] + simplify(pts[index:], eps)
    return [pts[0], pts[-1]]


def main():
    xs, ys, f = grid()
    lo = min(min(r) for r in f)
    hi = max(max(r) for r in f)
    paths = []
    for n in range(1, LEVELS + 1):
        level = lo + (hi - lo) * n / (LEVELS + 1)
        major = n % 5 == 0
        for line in join(segments(xs, ys, f, level)):
            pts = simplify(line)
            if len(pts) < 3:
                continue
            d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
            paths.append(f'<path d="{d}"{" class=\"major\"" if major else ""}/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice">'
           '<style>path{fill:none;stroke:#9fd0e8;stroke-opacity:.28;stroke-width:1;vector-effect:non-scaling-stroke}'
           '.major{stroke-opacity:.5;stroke-width:1.4}</style>' + ''.join(paths) + '</svg>\n')
    OUT.write_text(svg)
    print(f'{OUT}: {len(paths)} lines, {len(svg) // 1024} KB')


if __name__ == '__main__':
    main()
