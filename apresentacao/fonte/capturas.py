from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp("http://localhost:29229")
    ctx=b.new_context(viewport={"width":1440,"height":900},device_scale_factor=2)
    pg=ctx.new_page()
    pg.goto("https://rotaclima10.streamlit.app/~/+/",timeout=120000)
    pg.wait_for_timeout(12000)
    pg.get_by_text("Try RotaClima").first.click()
    pg.wait_for_timeout(15000)
    pg.screenshot(path="img/web/site_farm.png")
    labs=[l.inner_text() for l in pg.locator("label").all()]
    print(labs[:20])
    for name in ["What to plant","Farm climate","Report"]:
        pg.locator("label",has_text=name).first.click()
        pg.wait_for_timeout(20000)
        pg.screenshot(path=f"img/web/site_{name.split()[-1].lower()}.png")
        print(name,'ok')
    ctx.close()
