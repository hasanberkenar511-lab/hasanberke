import os
BASE = os.path.dirname(os.path.abspath(__file__))
import re, json, sys
from playwright.sync_api import sync_playwright
import shutil
_c = os.environ.get("CHROME_PATH") or shutil.which("google-chrome")
CHROME = {"executable_path": _c} if _c else {}
P=os.path.join(BASE,"cikti","tuval")+os.sep
files=["Main","Sayfa2","Sayfa3","Sayfa4"]
heights={}
with sync_playwright() as p:
    br=p.chromium.launch(**CHROME)
    for f in files:
        s=open(P+f+".dc.html").read()
        helm=re.search(r"<helmet>(.*?)</helmet>",s,re.S).group(1)
        helm=re.sub(r"<link[^>]*>","",helm)
        body=re.search(r"</helmet>(.*?)</x-dc>",s,re.S).group(1)
        html=f"<html><head><meta charset='utf-8'>{helm}</head><body>{body}</body></html>"
        open(os.path.join(BASE,"cikti","onizleme",f"prev_{f}.html"),"w").write(html)
        pg=br.new_page(viewport={"width":900,"height":1272})
        pg.goto("file://"+os.path.join(BASE,"cikti","onizleme","prev_"+f+".html")); pg.wait_for_timeout(300)
        for k,h in pg.eval_on_selector_all(".bub","els=>els.map(e=>[e.dataset.k,e.getBoundingClientRect().height])"):
            heights[k]=h
        pg.screenshot(path=os.path.join(BASE,"cikti","onizleme",f"prev_{f}.png"))
    br.close()
json.dump(heights,open(os.path.join(BASE, "heights.json"),"w"))
print(len(heights))
