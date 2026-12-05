from pathlib import Path
import subprocess
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"qa"/"visuals"
OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch()
    for lang in ("fr","en","nl","de"):
        for width in (320,390,768,1440):
            page=browser.new_page(viewport={"width":width,"height":1000},device_scale_factor=1)
            errors=[]
            page.on("pageerror",lambda e: errors.append(str(e)))
            page.goto((ROOT/lang/"index.html").as_uri())
            page.wait_for_load_state("load")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"),(lang,width,"horizontal overflow")
            assert page.locator("input[type=range]").count()==0
            assert page.locator(".studio-service").count()==3
            if width>600:
                heights=page.locator(".studio-service").evaluate_all("(els)=>els.map(e=>e.getBoundingClientRect().height)")
                assert max(heights)-min(heights)<1, (lang,width,heights)
            assert page.locator("#novalis-os a[href='https://app.novalisai.com/os/']").count()==1
            assert page.locator("#contact form").count()==1
            assert not errors, errors
            if width in (390,1440):page.screenshot(path=str(OUT/f"{lang}-{width}.png"),full_page=True)
            page.close()
    page=browser.new_page(viewport={"width":1440,"height":1000})
    page.goto((ROOT/"blueprint-exemple.html").as_uri())
    page.screenshot(path=str(OUT/"blueprint-web.png"),full_page=True)
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
    page.screenshot(path=str(OUT/"blueprint-mobile.png"),full_page=True)
    page.goto((ROOT/"atlas.html").as_uri())
    assert page.locator("#atlas-npv").inner_text().replace("\u202f","").replace("\xa0","").replace(" ","").replace(",","").replace(".","").find("37460")>=0
    assert page.locator(".atlas-project.active").count()==4
    page.locator("#atlas-budget").fill("0")
    assert page.locator(".atlas-project.active").count()==0
    page.locator("#atlas-budget").fill("16000")
    page.locator("#atlas-adoption").fill("0")
    assert page.locator(".atlas-project.active").count()==0
    page.locator("#atlas-adoption").fill("60")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
    browser.close()
subprocess.run(["pdftoppm","-r","110","-png",str(ROOT/"assets/novalis-blueprint-exemple.pdf"),str(OUT/"blueprint-pdf")],check=True)
