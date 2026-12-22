import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

from reel import music

ANIM = Path(__file__).resolve().parent / "anim"
FPS = 30


def open_page(p, scenes):
    page = p.chromium.launch().new_page(viewport={"width": 1080, "height": 1920})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((ANIM / "page.html").as_uri())
    page.add_script_tag(path=str(ANIM / "lib.js"))
    page.add_script_tag(path=str(scenes))
    if errors:
        raise SystemExit("\n".join(errors))
    return page


def durations(scenes):
    with sync_playwright() as p:
        return open_page(p, scenes).evaluate("D")


def sheet(scenes, out):
    with sync_playwright() as p:
        page = open_page(p, scenes)
        durs = page.evaluate("D")
        img = Image.new("RGB", (540 * len(durs), 1920), "white")
        tmp = out.with_suffix(".tmp.png")
        for i, d in enumerate(durs):
            for row, at in enumerate((0.5, 0.92)):
                page.evaluate(f"render({sum(durs[:i]) + d * at})")
                page.screenshot(path=str(tmp))
                img.paste(Image.open(tmp).convert("RGB").resize((540, 960)), (i * 540, row * 960))
        tmp.unlink()
        img.save(out, quality=88)


def scene(args):
    scenes, work, i, durs = args
    start, count = round(sum(durs[:i]) * FPS), round(sum(durs[:i + 1]) * FPS) - round(sum(durs[:i]) * FPS)
    tmp, final = work / f"tmp{i}.mp4", work / f"s{i}.mp4"
    with sync_playwright() as p:
        page = open_page(p, scenes)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg",
                               "-framerate", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                               "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
        for k in range(count):
            page.evaluate(f"render({(start + k) / FPS + 0.0005})")
            ff.stdin.write(page.screenshot(type="jpeg", quality=92))
        ff.stdin.close()
        if ff.wait():
            raise RuntimeError(f"scene {i}")
    tmp.rename(final)
    return final


def main():
    if sys.argv[1] == "sheet":
        sheet(Path(sys.argv[2]).resolve(), Path(sys.argv[3]))
        return
    scenes, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    cover_at = float(sys.argv[3]) if len(sys.argv) > 3 else 2.6
    work = out.parent / "anim_work"
    work.mkdir(parents=True, exist_ok=True)
    durs = durations(scenes)
    with ProcessPoolExecutor(4) as ex:
        files = list(ex.map(scene, [(scenes, work, i, durs) for i in range(len(durs))]))
    (work / "list.txt").write_text("".join(f"file '{f}'\n" for f in files))
    music(work / "bgm.wav", sum(durs))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "bgm.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(cover_at), "-i", str(out), "-frames:v", "1",
                    "-q:v", "2", str(out.parent / "reel_cover.jpg")], check=True)
    print(out, f"{sum(durs):.1f}s")


if __name__ == "__main__":
    main()
