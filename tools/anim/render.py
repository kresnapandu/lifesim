"""Render the README animations: tools/anim/scenes.html -> docs/anim/<scene>.webp (+ .png still for reduced motion).

  python tools/anim/extract.py                  # refresh tools/anim/data.js from the simulation results
  python tools/anim/render.py                   # all scenes, in parallel
  python tools/anim/render.py race what_if      # only these
  python tools/anim/render.py --check OUT race@3.5 worlds@9     # single PNG frames, to look at

Needs playwright (it drives the installed Microsoft Edge) and Pillow.
"""
import base64
import io
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "docs" / "anim"
FPS = 20
STILL = {"race": 17, "one_year": 12.3, "worlds": 13, "one_life": 13.5, "many_lives": 16.5, "what_if": 15}


def png(url):
    return Image.open(io.BytesIO(base64.b64decode(url.split(",", 1)[1]))).convert("RGB")


def with_page(fn):
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        page = b.new_page(viewport={"width": 1200, "height": 720})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto((HERE / "scenes.html").as_uri())
        durs = page.evaluate("ready()")
        res = fn(page, durs)
        b.close()
        if errors:
            raise RuntimeError(errors)
        return res


def render(name):
    def go(page, durs):
        page.evaluate("frame('race', 1)")
        frames = [png(page.evaluate(f"shot('{name}', {i / FPS})")) for i in range(int(durs[name] * FPS))]
        png(page.evaluate(f"shot('{name}', {STILL[name]})")).save(OUT / f"{name}.png", optimize=True)
        return frames
    frames = with_page(go)
    path = OUT / f"{name}.webp"
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=1000 // FPS, loop=0, quality=80, method=4,
                   minimize_size=False, kmin=40, kmax=120)
    return f"{path.name}: {len(frames)} frames, {path.stat().st_size / 1e6:.2f} MB"


def main():
    a = sys.argv[1:]
    if a and a[0] == "--check":
        out = Path(a[1])
        out.mkdir(parents=True, exist_ok=True)
        def go(page, durs):
            for s in a[2:]:
                n, t = s.split("@")
                png(page.evaluate(f"shot('{n}', {t})")).save(out / f"{n}_{float(t):05.2f}.png")
        with_page(go)
        return
    OUT.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(3) as ex:
        for line in ex.map(render, a or list(STILL)):
            print(line, flush=True)


if __name__ == "__main__":
    main()
