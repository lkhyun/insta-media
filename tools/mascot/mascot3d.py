import math
import sys

import cairocffi as cairo

S = 800


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def radial(c, cx, cy, r, stops, fx=None, fy=None):
    g = cairo.RadialGradient(fx if fx is not None else cx, fy if fy is not None else cy, 0, cx, cy, r)
    for o, col in stops:
        g.add_color_stop_rgba(o, *col)
    return g


def ellipse(c, cx, cy, rx, ry):
    c.save()
    c.translate(cx, cy)
    c.scale(rx, ry)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()


def soft_shadow(c, cx, cy, rx, ry):
    for i in range(10, 0, -1):
        ellipse(c, cx, cy, rx * (1 + i * 0.04), ry * (1 + i * 0.06))
        c.set_source_rgba(0, 0, 0, 0.012 * (11 - i))
        c.fill()


def rounded_rect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def glossy_eye(c, x, y, r, look=(0, 0)):
    ellipse(c, x, y, r, r * 1.12)
    c.set_source(radial(c, x, y, r * 1.2, [(0, (*rgb("#2a2a33"), 1)), (1, (*rgb("#0c0c10"), 1))], x - r * 0.3, y - r * 0.4))
    c.fill()
    c.arc(x - r * 0.32 + look[0], y - r * 0.38 + look[1], r * 0.32, 0, 2 * math.pi)
    c.set_source_rgba(1, 1, 1, 0.95)
    c.fill()
    c.arc(x + r * 0.35 + look[0], y + r * 0.35 + look[1], r * 0.13, 0, 2 * math.pi)
    c.set_source_rgba(1, 1, 1, 0.7)
    c.fill()


def bot(c, mood):
    soft_shadow(c, 400, 705, 175, 26)
    for lx in (330, 470):
        rounded_rect(c, lx - 34, 590, 68, 105, 34)
        c.set_source(radial(c, lx, 640, 90, [(0, (*rgb("#ffffff"), 1)), (1, (*rgb("#d9d2c3"), 1))], lx - 20, 610))
        c.fill()
    ellipse(c, 400, 410, 245, 225)
    c.set_source(radial(c, 400, 410, 300, [(0, (*rgb("#ffffff"), 1)), (0.6, (*rgb("#f3eee4"), 1)), (1, (*rgb("#cfc6b4"), 1))], 330, 300))
    c.fill()
    ellipse(c, 400, 430, 180, 150)
    c.set_source(radial(c, 400, 430, 220, [(0, (*rgb("#30303a"), 1)), (1, (*rgb("#111116"), 1))], 360, 380))
    c.fill()
    c.save()
    ellipse(c, 400, 430, 180, 150)
    c.clip()
    c.move_to(240, 300)
    c.line_to(330, 300)
    c.line_to(250, 600)
    c.line_to(200, 600)
    c.close_path()
    c.set_source_rgba(1, 1, 1, 0.06)
    c.fill()
    c.restore()
    if mood == "happy":
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(22)
        for ex in (340, 460):
            c.arc(ex, 440, 34, math.radians(200), math.radians(340))
            c.set_source_rgb(*rgb("#ffd9a8"))
            c.stroke()
    elif mood == "surprised":
        for ex in (340, 460):
            ellipse(c, ex, 425, 30, 38)
            c.set_source_rgb(*rgb("#ffd9a8"))
            c.fill()
        ellipse(c, 400, 505, 16, 20)
        c.set_source_rgb(*rgb("#ffd9a8"))
        c.fill()
    else:
        for ex in (340, 460):
            rounded_rect(c, ex - 26, 395, 52, 70, 26)
            c.set_source_rgb(*rgb("#ffd9a8"))
            c.fill()
            c.arc(ex - 8, 412, 8, 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.9)
            c.fill()
    for cx in (275, 525):
        ellipse(c, cx, 500, 26, 14)
        c.set_source_rgba(*rgb("#ff7a6b"), 0.55)
        c.fill()
    ellipse(c, 330, 250, 90, 40)
    c.set_source(radial(c, 330, 250, 100, [(0, (1, 1, 1, 0.9)), (1, (1, 1, 1, 0))]))
    c.fill()
    c.set_line_width(14)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(400, 188)
    c.line_to(400, 120)
    c.set_source_rgb(*rgb("#cfc6b4"))
    c.stroke()
    c.arc(400, 105, 28, 0, 2 * math.pi)
    c.set_source(radial(c, 400, 105, 34, [(0, (*rgb("#ff6b5b"), 1)), (1, (*rgb("#c8231f"), 1))], 390, 95))
    c.fill()
    c.arc(392, 96, 8, 0, 2 * math.pi)
    c.set_source_rgba(1, 1, 1, 0.8)
    c.fill()


def blob(c, mood):
    soft_shadow(c, 400, 700, 190, 28)
    c.move_to(400, 170)
    c.curve_to(560, 170, 640, 300, 640, 450)
    c.curve_to(640, 610, 540, 690, 400, 690)
    c.curve_to(260, 690, 160, 610, 160, 450)
    c.curve_to(160, 300, 240, 170, 400, 170)
    c.close_path()
    c.set_source(radial(c, 400, 440, 330, [(0, (*rgb("#ff6a55"), 1)), (0.65, (*rgb("#e2382c"), 1)), (1, (*rgb("#a81d18"), 1))], 320, 320))
    c.fill()
    ellipse(c, 310, 270, 80, 42)
    c.set_source(radial(c, 310, 270, 90, [(0, (1, 1, 1, 0.75)), (1, (1, 1, 1, 0))]))
    c.fill()
    look = (6, 4) if mood != "surprised" else (0, -4)
    if mood == "happy":
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(24)
        c.set_source_rgb(*rgb("#141418"))
        for ex in (330, 470):
            c.arc(ex, 440, 36, math.radians(200), math.radians(340))
            c.stroke()
    else:
        r = 52 if mood == "surprised" else 46
        for ex in (330, 470):
            ellipse(c, ex, 430, r + 14, (r + 14) * 1.12)
            c.set_source_rgb(1, 1, 1)
            c.fill()
            glossy_eye(c, ex + look[0], 435 + look[1], r * 0.72)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(*rgb("#141418"))
    if mood == "surprised":
        ellipse(c, 400, 545, 18, 24)
        c.fill()
    else:
        c.set_line_width(10)
        c.arc(400, 520, 26, math.radians(30), math.radians(150))
        c.stroke()
    for cx in (262, 538):
        ellipse(c, cx, 515, 28, 15)
        c.set_source_rgba(*rgb("#ffb3a8"), 0.7)
        c.fill()
    c.set_line_width(26)
    c.set_source_rgb(*rgb("#141418"))
    c.move_to(585, 420)
    c.line_to(660, 330)
    c.stroke()
    c.arc(690, 290, 52, 0, 2 * math.pi)
    c.set_source(radial(c, 690, 290, 60, [(0, (1, 1, 1, 0.85)), (1, (*rgb("#e8f1f4"), 0.6))], 670, 270))
    c.fill_preserve()
    c.set_line_width(18)
    c.set_source_rgb(*rgb("#141418"))
    c.stroke()
    c.arc(674, 272, 12, 0, 2 * math.pi)
    c.set_source_rgba(1, 1, 1, 0.95)
    c.fill()


def main():
    kind, mood, out = sys.argv[1], sys.argv[2], sys.argv[3]
    bg = len(sys.argv) > 4 and sys.argv[4] == "bg"
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
    c = cairo.Context(surf)
    if bg:
        c.set_source_rgb(*rgb("#f6f3ec"))
        c.paint()
    {"bot": bot, "blob": blob}[kind](c, mood)
    surf.write_to_png(out)


if __name__ == "__main__":
    main()
