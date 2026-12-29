import io
import json
import math
import sys
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1080, 1350
FONT_DIR = "/usr/share/fonts/opentype/noto/"
ICON_DIRS = [
    Path(__file__).resolve().parent / "node_modules/lucide-static/icons",
    Path("/home/claude/assets/node_modules/lucide-static/icons"),
]
KR = 1
HANDLE = "@issue_share"
BG = (246, 243, 236)
INK = (20, 20, 22)
SUB = (110, 106, 98)
RED = (214, 40, 40)
FRAME = (233, 227, 214)
DOT = (216, 207, 189)
X = 72


def font(family, weight, size):
    name = "NotoSerifCJK" if family == "Serif" else "NotoSansCJK"
    return ImageFont.truetype(f"{FONT_DIR}{name}-{weight}.ttc", size, index=KR)


def wrap(draw, text, fnt, max_w):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for ch in para:
            if draw.textlength(cur + ch, font=fnt) <= max_w:
                cur += ch
            else:
                cut = cur.rfind(" ")
                if cut > 0:
                    lines.append(cur[:cut])
                    cur = cur[cut + 1:] + ch
                else:
                    lines.append(cur)
                    cur = ch
        lines.append(cur)
    return lines


def icon_image(name, size, color, stroke=1.4):
    for d in ICON_DIRS:
        p = d / f"{name}.svg"
        if p.exists():
            svg = p.read_text()
            break
    else:
        raise FileNotFoundError(name)
    hexc = "#%02x%02x%02x" % color
    svg = svg.replace('stroke="currentColor"', f'stroke="{hexc}"')
    svg = svg.replace('stroke-width="2"', f'stroke-width="{stroke}"')
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=size, output_height=size)
    return Image.open(io.BytesIO(png)).convert("RGBA")


def halftone(d, box):
    x0, y0, x1, y1 = box
    step = 22
    for yy in range(y0 + step // 2, y1, step):
        for xx in range(x0 + step // 2, x1, step):
            t = ((xx - x0) / (x1 - x0) + (y1 - yy) / (y1 - y0)) / 2
            r = 1 + 6 * max(0.0, t - 0.25)
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=DOT)


def photo_in(img, path, box):
    x0, y0, x1, y1 = box
    ph = Image.open(path).convert("L")
    ph = ImageOps.fit(ph, (x1 - x0, y1 - y0), centering=(0.5, 0.25))
    ph = ImageOps.autocontrast(ph, cutoff=1)
    ph = ImageOps.colorize(ph, black=(34, 30, 26), white=(244, 238, 226))
    img.paste(ph, (x0, y0))


def visual(img, d, spec, box, icon_size):
    x0, y0, x1, y1 = box
    if spec.get("image"):
        photo_in(img, spec["image"], box)
    else:
        d.rectangle(box, fill=FRAME)
        halftone(d, box)
        if spec.get("icon"):
            cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
            r = int(icon_size * 0.42)
            d.ellipse([cx + r * 0.15 - r, cy - r * 0.1 - r, cx + r * 0.15 + r, cy - r * 0.1 + r], fill=RED)
            ic = icon_image(spec["icon"], icon_size, INK)
            img.paste(ic, (cx - icon_size // 2, cy - icon_size // 2), ic)
    d.rectangle(box, outline=INK, width=3)
    if spec.get("credit"):
        d.text((x1, y1 + 14), spec["credit"], font=font("Sans", "Regular", 24), fill=SUB, anchor="ra")


MASCOT_DIR = Path(__file__).resolve().parent / "mascot"


def mascot(img, mood, x, y, size):
    p = MASCOT_DIR / f"lensbot_{mood}.png"
    if not p.exists():
        return
    m = Image.open(p).convert("RGBA").resize((size, size), Image.LANCZOS)
    img.paste(m, (int(x), int(y)), m)


def masthead(d, date, page=None, total=None):
    d.text((X, 72), "ISSUE SHARE", font=font("Sans", "Black", 34), fill=INK)
    right = date if page is None else f"{date}  ·  {page:02d}/{total:02d}"
    d.text((W - X, 72), right, font=font("Sans", "Medium", 30), fill=SUB, anchor="ra")
    d.rectangle([X, 128, W - X, 133], fill=INK)
    d.rectangle([X, 141, W - X, 142], fill=INK)


def foot(d):
    d.rectangle([X, H - 120, W - X, H - 119], fill=INK)
    d.text((X, H - 72), HANDLE, font=font("Sans", "Bold", 30), fill=INK, anchor="ls")
    d.text((W - X, H - 72), "오늘의 이슈, 사실만", font=font("Sans", "Medium", 30), fill=SUB, anchor="rs")


def cover(spec, date):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    masthead(d, date)
    visual(img, d, spec, (X, 180, W - X, 640), 300)
    y = 690
    lab = font("Sans", "Bold", 38)
    d.ellipse([X, y + 8, X + 24, y + 32], fill=RED)
    d.text((X + 40, y + 20), spec["label"], font=lab, fill=INK, anchor="lm")
    y += 80
    big = font("Serif", "Black", 96)
    for line in spec["lines"]:
        d.text((X, y), line, font=big, fill=INK)
        y += 124
    d.text((W - X, H - 160), "넘겨서 보기 →", font=font("Sans", "Bold", 32), fill=INK, anchor="rs")
    if spec.get("sub"):
        d.text((X, H - 160), spec["sub"], font=font("Sans", "Medium", 34), fill=SUB, anchor="ls")
    mascot(img, "normal", W - X - 175, 640 - 168, 165)
    foot(d)
    return img


def content(spec, date, page, total):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    masthead(d, date, page, total)
    y = 190
    if spec.get("icon") or spec.get("image"):
        visual(img, d, spec, (X, y, W - X, y + 300), 220)
        y += 340
    else:
        y += 20
    d.text((X, y), spec.get("tag", ""), font=font("Sans", "Bold", 36), fill=RED)
    y += 66
    title = font("Serif", "Black", 70)
    for line in wrap(d, spec["title"], title, W - 2 * X):
        d.text((X, y), line, font=title, fill=INK)
        y += 96
    y += 20
    d.rectangle([X, y, W - X, y + 2], fill=INK)
    y += 44
    body = font("Sans", "Medium", 42)
    num = font("Sans", "Black", 42)
    n = 0
    for item in spec["body"]:
        bullet = item.startswith("- ")
        text = item[2:] if bullet else item
        indent = 72 if bullet else 0
        if bullet:
            n += 1
            d.text((X, y), f"{n:02d}", font=num, fill=RED)
        for line in wrap(d, text, body, W - 2 * X - indent):
            d.text((X + indent, y), line, font=body, fill=INK)
            y += 62
        y += 26
    if y > H - 150:
        print(f"WARNING overflow page {page}: {y}", file=sys.stderr)
    if spec.get("note"):
        d.text((X, H - 150), spec["note"], font=font("Sans", "Bold", 32), fill=SUB, anchor="ls")
    foot(d)
    return img


def versus(spec, date, page, total):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    masthead(d, date, page, total)
    y = 210
    d.text((X, y), spec.get("tag", ""), font=font("Sans", "Bold", 36), fill=RED)
    y += 66
    title = font("Serif", "Black", 66)
    for line in wrap(d, spec["title"], title, W - 2 * X):
        d.text((X, y), line, font=title, fill=INK)
        y += 90
    y += 24
    gap = 36
    col_w = (W - 2 * X - gap) // 2
    top = y
    bottom = H - 190
    body = font("Sans", "Medium", 36)
    head = font("Sans", "Black", 38)
    for i, side in enumerate(spec["sides"]):
        x0 = X + i * (col_w + gap)
        d.rectangle([x0, top, x0 + col_w, bottom], outline=INK, width=3)
        d.rectangle([x0, top, x0 + col_w, top + 78], fill=INK)
        d.text((x0 + col_w / 2, top + 39), side["label"], font=head, fill=BG, anchor="mm")
        yy = top + 110
        for item in side["points"]:
            lines = wrap(d, item, body, col_w - 60)
            d.text((x0 + 22, yy), "·", font=body, fill=RED)
            for line in lines:
                d.text((x0 + 46, yy), line, font=body, fill=INK)
                yy += 54
            yy += 22
        if yy > bottom - 10:
            print(f"WARNING overflow page {page} column {i + 1}: {yy}", file=sys.stderr)
    if spec.get("note"):
        d.text((X, H - 150), spec["note"], font=font("Sans", "Bold", 30), fill=SUB, anchor="ls")
    foot(d)
    return img


def twist(spec, date, page, total):
    bg, ink, sub = INK, BG, (170, 165, 155)
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    d.text((X, 72), "ISSUE SHARE", font=font("Sans", "Black", 34), fill=ink)
    d.text((W - X, 72), f"{date}  ·  {page:02d}/{total:02d}", font=font("Sans", "Medium", 30), fill=sub, anchor="ra")
    d.rectangle([X, 128, W - X, 133], fill=ink)
    d.rectangle([X, 141, W - X, 142], fill=ink)
    y = 230
    tag = spec.get("tag", "반전 포인트")
    tf = font("Sans", "Black", 40)
    tw = d.textlength(tag, font=tf)
    d.rectangle([X, y, X + tw + 40, y + 70], fill=RED)
    d.text((X + 20, y + 35), tag, font=tf, fill=(255, 255, 255), anchor="lm")
    y += 120
    if spec.get("lead"):
        for line in wrap(d, spec["lead"], font("Sans", "Medium", 40), W - 2 * X):
            d.text((X, y), line, font=font("Sans", "Medium", 40), fill=sub)
            y += 58
        y += 20
    title = font("Serif", "Black", 80)
    for line in wrap(d, spec["title"], title, W - 2 * X):
        d.text((X, y), line, font=title, fill=ink)
        y += 108
    y += 30
    d.rectangle([X, y, X + 160, y + 8], fill=RED)
    y += 60
    body = font("Sans", "Medium", 42)
    for item in spec.get("body", []):
        text = item[2:] if item.startswith("- ") else item
        d.text((X, y), "—", font=body, fill=RED)
        for line in wrap(d, text, body, W - 2 * X - 72):
            d.text((X + 72, y), line, font=body, fill=ink)
            y += 62
        y += 26
    if y > H - 150:
        print(f"WARNING overflow page {page}: {y}", file=sys.stderr)
    if spec.get("note"):
        d.text((X, H - 150), spec["note"], font=font("Sans", "Bold", 30), fill=sub, anchor="ls")
    mascot(img, "surprised", W - X - 170, 200, 170)
    d.rectangle([X, H - 120, W - X, H - 119], fill=ink)
    d.text((X, H - 72), HANDLE, font=font("Sans", "Bold", 30), fill=ink, anchor="ls")
    d.text((W - X, H - 72), "오늘의 이슈, 사실만", font=font("Sans", "Medium", 30), fill=sub, anchor="rs")
    return img


def mirror(spec, date, page, total):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    masthead(d, date, page, total)
    y = 200
    d.text((X, y), spec.get("tag", "처음 질문의 답"), font=font("Sans", "Bold", 36), fill=RED)
    y += 70
    q = font("Serif", "Bold", 46)
    qlines = wrap(d, "“" + spec["question"] + "”", q, W - 2 * X - 40)
    qh = len(qlines) * 64 + 40
    d.rectangle([X, y, X + 8, y + qh], fill=SUB)
    yy = y + 20
    for line in qlines:
        d.text((X + 40, yy), line, font=q, fill=SUB)
        yy += 64
    y += qh + 50
    title = font("Serif", "Black", 72)
    for line in wrap(d, spec["answer"], title, W - 2 * X):
        d.text((X, y), line, font=title, fill=INK)
        y += 98
    y += 20
    body = font("Sans", "Medium", 40)
    for item in spec.get("body", []):
        text = item[2:] if item.startswith("- ") else item
        d.text((X, y), "·", font=body, fill=RED)
        for line in wrap(d, text, body, W - 2 * X - 40):
            d.text((X + 40, y), line, font=body, fill=INK)
            y += 58
        y += 18
    if spec.get("next"):
        box_top = max(y + 30, H - 420)
        mascot(img, spec.get("mascot", "happy"), W - X - 200, box_top - 175, 190)
        d.rectangle([X, box_top, W - X, H - 190], outline=INK, width=3)
        d.text((X + 30, box_top + 30), spec.get("next_label", "다음 체크포인트"), font=font("Sans", "Black", 34), fill=RED)
        ny = box_top + 90
        for line in wrap(d, spec["next"], font("Sans", "Bold", 38), W - 2 * X - 60):
            d.text((X + 30, ny), line, font=font("Sans", "Bold", 38), fill=INK)
            ny += 54
        if ny > H - 200:
            print(f"WARNING overflow page {page} next box: {ny}", file=sys.stderr)
    elif y > H - 150:
        print(f"WARNING overflow page {page}: {y}", file=sys.stderr)
    if spec.get("note"):
        d.text((X, H - 150), spec["note"], font=font("Sans", "Bold", 30), fill=SUB, anchor="ls")
    foot(d)
    return img


def main():
    spec_path = Path(sys.argv[1])
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    date = spec.get("date", "")
    for s in spec["slides"]:
        if s.get("image") and not Path(s["image"]).is_absolute():
            s["image"] = str(spec_path.parent / s["image"])
    out.mkdir(parents=True, exist_ok=True)
    slides = spec["slides"]
    total = len(slides)
    for i, s in enumerate(slides, 1):
        if s["type"] == "cover":
            img = cover(s, date)
        elif s["type"] == "versus":
            img = versus(s, date, i, total)
        elif s["type"] == "twist":
            img = twist(s, date, i, total)
        elif s["type"] == "mirror":
            img = mirror(s, date, i, total)
        else:
            img = content(s, date, i, total)
        path = out / f"{i:02d}.jpg"
        img.save(path, "JPEG", quality=90, optimize=True)
        print(path)


if __name__ == "__main__":
    main()
