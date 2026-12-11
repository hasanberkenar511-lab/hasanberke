import os
BASE = os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
import shutil
_c = os.environ.get("CHROME_PATH") or shutil.which("google-chrome")
CHROME = {"executable_path": _c} if _c else {}
from pypdf import PdfWriter
parts=[]
with sync_playwright() as p:
    br=p.chromium.launch(**CHROME)
    for f in ["Main","Sayfa2","Sayfa3","Sayfa4"]:
        pg=br.new_page(viewport={"width":900,"height":1272})
        pg.goto("file://"+os.path.join(BASE,"cikti","onizleme",f"prev_{f}.html")); pg.wait_for_timeout(400)
        pg.add_style_tag(content="@page{size:170mm 240mm;margin:0} html,body{margin:0}")
        out=os.path.join(BASE,"cikti","pdf",f"_sayfa_{f}.pdf")
        pg.pdf(path=out,width="170mm",height="240mm",scale=0.7130,print_background=True,margin={"top":"0","bottom":"0","left":"0","right":"0"})
        parts.append(out)
    br.close()
w=PdfWriter()
for x in parts: w.append(x)
w.write(os.path.join(BASE,"cikti","pdf","Kermesteki Kesirler 17x24.pdf"))
for x in parts: os.remove(x)
