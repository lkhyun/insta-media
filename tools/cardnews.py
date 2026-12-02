import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1350
FONT_DIR = "/usr/share/fonts/opentype/noto/"
KR = 1
YELLOW = (255, 212, 59)
RED = (226, 50, 50)
WHITE = (255, 255, 255)
GRAY = (190, 190, 196)
HANDLE = "@issue_share"


def font(weight, size):
    return ImageFont.truetype(f"{FONT_DIR}NotoSansCJK-{weight}.ttc", size, index=KR)


def background(bg_path=None):
    if bg_path:
        img = Image.open(bg_path).convert("RGB")
        scale = max(W / img.width, H / img.height)
        img = img.resize((int(img.width * scale), int(img.height * scale)))
        left = (img.width - W) // 2
        top = (img.height - H) // 2
        img = img.crop((left, top, left + W, top + H)).filter(ImageFilter.GaussianBlur(18))
        shade = Image.new("RGB", (W, H), (0, 0, 0))
        return Image.blend(img, shade, 0.45)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        c = int(28 - 14 * t)
        d.line([(0, y), (W, y)], fill=(c, c, c + 6))
    return img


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


def shadow_text(draw, xy, text, fnt, fill, anchor="mm"):
    x, y = xy
    for dx, dy in ((3, 3), (2, 2)):
        draw.text((x + dx, y + dy), text, font=fnt, fill=(0, 0, 0), anchor=anchor)
    draw.text(xy, text, font=fnt, fill=fill, anchor=anchor)


def footer(draw):
    draw.text((W - 48, H - 48), HANDLE, font=font("Medium", 30), fill=(160, 160, 166), anchor="rs")


def cover(spec):
    img = background(spec.get("bg"))
    d = ImageDraw.Draw(img)
    big = font("Black", 92)
    label = font("Black", 54)
    lines = spec["lines"]
    line_h = 132
    total = 110 + line_h * len(lines)
    y = (H - total) // 2
    lw = d.textlength(spec["label"], font=label)
    d.rounded_rectangle([(W - lw) / 2 - 24, y - 8, (W + lw) / 2 + 24, y + 78], 10, fill=(0, 0, 0))
    d.text((W / 2, y + 35), spec["label"], font=label, fill=YELLOW, anchor="mm")
    y += 110 + line_h // 2
    for line in lines:
        shadow_text(d, (W / 2, y), line, big, WHITE)
        y += line_h
    footer(d)
    return img


def content(spec, page, total):
    img = background(spec.get("bg"))
    d = ImageDraw.Draw(img)
    x = 80
    y = 110
    tag = font("Bold", 34)
    d.text((x, y), spec.get("tag", ""), font=tag, fill=GRAY)
    d.text((W - 80, y), f"{page}/{total}", font=tag, fill=GRAY, anchor="ra")
    y += 80
    title = font("Black", 68)
    for line in wrap(d, spec["title"], title, W - 2 * x - 40):
        tw = d.textlength(line, font=title)
        d.rectangle([x - 12, y, x + tw + 12, y + 92], fill=RED)
        d.text((x, y + 46), line, font=title, fill=WHITE, anchor="lm")
        y += 108
    y += 40
    body = font("Medium", 44)
    for item in spec["body"]:
        bullet = item.startswith("- ")
        text = item[2:] if bullet else item
        indent = 44 if bullet else 0
        wrapped = wrap(d, text, body, W - 2 * x - indent)
        for i, line in enumerate(wrapped):
            if bullet and i == 0:
                d.text((x, y), "·", font=body, fill=YELLOW)
            d.text((x + indent, y), line, font=body, fill=WHITE)
            y += 66
        y += 22
    if spec.get("note"):
        note = font("Bold", 40)
        nh = 0
        for line in reversed(wrap(d, spec["note"], note, W - 2 * x)):
            d.text((x, H - 130 - nh), line, font=note, fill=YELLOW, anchor="ls")
            nh += 56
    footer(d)
    return img


def main():
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    slides = spec["slides"]
    total = len(slides)
    for i, s in enumerate(slides, 1):
        img = cover(s) if s["type"] == "cover" else content(s, i, total)
        path = out / f"{i:02d}.jpg"
        img.save(path, "JPEG", quality=90, optimize=True)
        print(path)


if __name__ == "__main__":
    main()
