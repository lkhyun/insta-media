import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BG = (246, 243, 236)
INK = (20, 20, 22)
SUB = (110, 106, 98)
RED = (214, 40, 40)
FONT_DIR = "/usr/share/fonts/opentype/noto/"
SR = 44100


def font(weight, size):
    return ImageFont.truetype(f"{FONT_DIR}NotoSansCJK-{weight}.ttc", size, index=1)


def frame(card_path, out_path, idx, total):
    img = Image.new("RGB", (W, H), BG)
    card = Image.open(card_path).convert("RGB")
    top = (H - card.height) // 2
    img.paste(card, (0, top))
    d = ImageDraw.Draw(img)
    d.text((W / 2, top / 2), "1분 이슈 요약", font=font("Black", 56), fill=INK, anchor="mm")
    bar_w = 600
    x0 = (W - bar_w) / 2
    y = top + card.height + (H - top - card.height) / 2
    d.rounded_rectangle([x0, y - 6, x0 + bar_w, y + 6], 6, fill=(225, 219, 205))
    d.rounded_rectangle([x0, y - 6, x0 + bar_w * idx / total, y + 6], 6, fill=RED)
    img.save(out_path, "PNG")


def note(freq, dur, amp, attack=0.4, release=1.2):
    t = np.linspace(0, dur, int(SR * dur), False)
    tone = (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2 * t) + 0.12 * np.sin(2 * np.pi * freq * 3 * t))
    env = np.minimum(1, t / attack) * np.minimum(1, np.maximum(0, (dur - t) / release))
    return tone * env * amp


def music(path, seconds):
    chords = [
        [220.0, 261.63, 329.63],
        [174.61, 220.0, 261.63],
        [130.81, 196.0, 261.63],
        [196.0, 246.94, 293.66],
    ]
    bar = 4.0
    n = int(SR * seconds)
    out = np.zeros(n + SR * 8)
    b = 0
    while b * bar < seconds:
        start = int(b * bar * SR)
        ch = chords[b % len(chords)]
        pad = sum(note(f, bar + 1.0, 0.09, attack=1.2, release=1.6) for f in ch)
        out[start:start + len(pad)] += pad
        bass = note(ch[0] / 2, bar, 0.12, attack=0.05, release=1.5)
        out[start:start + len(bass)] += bass
        for k, f in enumerate([ch[2] * 2, ch[1] * 2, ch[2] * 2, ch[0] * 2]):
            s = start + int(k * bar / 4 * SR)
            pl = note(f, 0.9, 0.05, attack=0.01, release=0.8)
            out[s:s + len(pl)] += pl
        b += 1
    out = out[:n]
    fade = int(SR * 1.5)
    out[:fade] *= np.linspace(0, 1, fade)
    out[-fade:] *= np.linspace(1, 0, fade)
    out = out / max(1e-9, np.abs(out).max()) * 0.6
    data = (out * 32767).astype(np.int16)
    with wave.open(str(path), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


def main():
    cards_dir = Path(sys.argv[1])
    out = Path(sys.argv[2])
    first = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
    rest = float(sys.argv[4]) if len(sys.argv) > 4 else 7.0
    cards = sorted(cards_dir.glob("*.jpg"))
    work = out.parent / "reel_work"
    work.mkdir(parents=True, exist_ok=True)
    frames = []
    for i, c in enumerate(cards, 1):
        p = work / f"f{i:02d}.png"
        frame(c, p, i, len(cards))
        frames.append(p)
    xf = 0.4
    durs = [first] + [rest] * (len(frames) - 1)
    total = sum(durs) - xf * (len(frames) - 1)
    music(work / "bgm.wav", total)
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for p, dsec in zip(frames, durs):
        cmd += ["-loop", "1", "-t", f"{dsec}", "-i", str(p)]
    cmd += ["-i", str(work / "bgm.wav")]
    chains = []
    n0 = int(durs[0] * 30)
    chains.append(
        f"[0:v]fps=30,scale=2160:3840,zoompan=z='1.15-0.15*min(on/{n0 * 0.6:.0f},1)':d=1"
        f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,format=yuv420p,setsar=1[v0]"
    )
    for i in range(1, len(frames)):
        chains.append(f"[{i}:v]fps=30,format=yuv420p,setsar=1[v{i}]")
    prev = "v0"
    offset = 0.0
    for i in range(1, len(frames)):
        offset += durs[i - 1] - xf
        nxt = f"x{i}"
        chains.append(f"[{prev}][v{i}]xfade=transition=fade:duration={xf}:offset={offset:.2f}[{nxt}]")
        prev = nxt
    fc = ";".join(chains)
    cmd += ["-filter_complex", fc, "-map", f"[{prev}]", "-map", f"{len(frames)}:a",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-r", "30", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print(out, f"{total:.1f}s")


if __name__ == "__main__":
    main()
