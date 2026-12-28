#!/usr/bin/env python3
"""Draws the popsicle of the empty library as dots, and puts it into tasteprint/art.blood.

It has the shape of `popsicle.py`. A dot is there where its place in a 4 by 4 pattern asks for less than the shade.
"""
import math, pathlib, re

WIDE, HIGH = 64, 56
ORDER = [0.5, 8.5, 2.5, 10.5, 12.5, 4.5, 14.5, 6.5, 3.5, 11.5, 1.5, 9.5, 15.5, 7.5, 13.5, 5.5]
L, R, T, B, CORNER, TURN, CELL = 222, 802, 74, 752, 86, math.radians(8), 17.2
BITE = [(626, 97), (664, 226), (740, 316), (802, 430)]
TEETH = [72, 78, 82]


def tooth(a, b, r):
    (x0, y0), (x1, y1) = a, b
    long = math.dist(a, b)
    out = math.sqrt(max(r * r - long * long / 4, 0)) / long
    return (x0 + x1) / 2 + (y1 - y0) * out, (y0 + y1) / 2 - (x1 - x0) * out, r


def inside(p, shape):
    hit, j = False, len(shape) - 1
    for i in range(len(shape)):
        (xi, yi), (xj, yj) = shape[i], shape[j]
        if (yi > p[1]) != (yj > p[1]) and p[0] < (xj - xi) * (p[1] - yi) / (yj - yi) + xi: hit = not hit
        j = i
    return hit


def candy(x, y):
    r = (R - L) / 2
    if not (L <= x <= R and T <= y <= B): return False
    if y < T + r and math.dist((x, y), (512, T + r)) > r: return False
    if y > B - CORNER:
        for c in (L + CORNER, R - CORNER):
            if (x < c) == (c < 512) and x != c and math.dist((x, y), (c, B - CORNER)) > CORNER: return False
    if inside((x, y), BITE + [(1200, 430), (1200, -100), (626, -100)]): return False
    return all(math.dist((x, y), (cx, cy)) > cr for cx, cy, cr in (tooth(BITE[i], BITE[i + 1], TEETH[i]) for i in range(3)))


def arc(cx, cy, r, a, b): return [(cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t))) for t in range(a, b, 4 if b > a else -4)]


RIDGES = [[(670, 454)] + arc(500, 518, 170, 0, 184) + arc(500, 366, 170, 180, 290), [(439, 552)] + arc(500, 390, 61, 180, 364) + [(561, 522)]]


def ridge(x, y):
    for line in RIDGES:
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            t = max(0, min(1, ((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2 or 1)))
            if math.dist((x, y), (x0 + t * (x1 - x0), y0 + t * (y1 - y0))) < 27: return True
    return False


def draw(dark):
    rows = []
    for row in range(HIGH):
        line = ""
        for col in range(WIDE):
            u, v = (col - WIDE / 2 + 0.5) * CELL, (row - HIGH / 2 + 0.5) * CELL
            x, y = 512 + u * math.cos(TURN) + v * math.sin(TURN), 523 - u * math.sin(TURN) + v * math.cos(TURN)
            away = ((x - L) / (R - L) + (y - T) / (B - T)) / 2
            # Lit from the upper left: on black light is where the dots are, on white it is where they are not.
            shade, dot = 0.0, "."
            if candy(x, y): shade, dot = 0 if ridge(x, y) else (1.12 - 0.62 * away if dark else 0.62 + 0.5 * away), "c"
            elif 444 <= x <= 580 and B < y < 972 and (y < 904 or math.dist((x, y), (512, 904)) < 68): shade, dot = 0.55, "x"
            line += dot if shade > ORDER[row % 4 * 4 + col % 4] / 16 else "."
        rows.append(line.rstrip("."))
    return "\n".join(rows)


if __name__ == "__main__":
    art = pathlib.Path(__file__).parents[2] / "tasteprint" / "art.blood"
    code = art.read_text()
    for name, dark in (("DARK", True), ("LIGHT", False)):
        code, found = re.subn(rf'const POPSICLE_{name}: str = r"[^"]*"', lambda _: f'const POPSICLE_{name}: str = r"{draw(dark)}"', code)
        assert found == 1
    art.write_text(code)
