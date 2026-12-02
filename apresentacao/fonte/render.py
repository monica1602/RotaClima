"""Gera png/sNN.png de cada slide (requer Chrome com CDP em localhost:29229)."""
import pathlib, sys
from playwright.sync_api import sync_playwright

d = pathlib.Path(__file__).parent
scale = float(sys.argv[1]) if len(sys.argv) > 1 else 1
(d / "png").mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp("http://localhost:29229")
    ctx = b.new_context(viewport={"width": 1330, "height": 800}, device_scale_factor=scale)
    pg = ctx.new_page()
    pg.goto((d.parent / "RotaClima_apresentacao.html").resolve().as_uri())
    pg.wait_for_timeout(1500)
    for i, s in enumerate(pg.query_selector_all(".slide")):
        s.screenshot(path=str(d / "png" / f"s{i+1:02d}.png"))
    ctx.close()
print("done")
