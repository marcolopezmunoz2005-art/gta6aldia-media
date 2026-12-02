"""Renderiza tarjetas animadas (gfx/card.html) a vídeo con canal alfa (.mov qtrle) con Chrome headless.

gfx = {"type": "map"|"steps"|"reward"|"versus"|"list"|"alert", "pill": "...", "title": "...", ...}
"""
import json
import subprocess
import sys
import tempfile
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
FPS = 30


def render_gfx(gfx, duration, dest, browser=None):
    spec = dict(gfx, D=duration)
    url = (HERE / "gfx" / "card.html").as_uri() + "#" + urllib.parse.quote(json.dumps(spec))
    frames = max(1, round(duration * FPS))
    own = browser is None
    with tempfile.TemporaryDirectory() as td:
        pw = None
        if own:
            pw = sync_playwright().start()
            browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        page.goto(url)
        page.wait_for_function("window.READY === true")
        page.evaluate("document.fonts.ready")
        for i in range(frames):
            page.evaluate(f"window.render({i / FPS})")
            page.screenshot(path=f"{td}/f{i:04d}.png", omit_background=True)
        page.close()
        if own:
            browser.close(); pw.stop()
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{td}/f%04d.png",
                        "-c:v", "qtrle", "-pix_fmt", "argb", str(dest)], check=True)
    return dest


if __name__ == "__main__":
    render_gfx(json.loads(sys.argv[1]), float(sys.argv[2]), Path(sys.argv[3]))
