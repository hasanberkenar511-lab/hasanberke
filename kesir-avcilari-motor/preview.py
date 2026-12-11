import os
BASE = os.path.dirname(os.path.abspath(__file__))
import re, json, sys
from playwright.sync_api import sync_playwright
import shutil
_c = os.environ.get("CHROME_PATH") or shutil.which("google-chrome")
CHROME = {"executable_path": _c} if _c else {}
# Kullanım: python preview.py            -> pilot bölüm (cikti/tuval)
#          python preview.py 5-1-1-dev-sayilar -> cikti/tuval/<klasör>
SUB=sys.argv[1] if len(sys.argv)>1 else ""
P=os.path.join(BASE,"cikti","tuval",SUB)+os.sep
PRE=os.path.join(BASE,"cikti","onizleme",SUB); os.makedirs(PRE,exist_ok=True)
files=sorted([f[:-8] for f in os.listdir(P) if f.endswith(".dc.html")],key=lambda f:(f!="Main",len(f),f))
try: heights=json.load(open(os.path.join(BASE,"heights.json")))
except Exception: heights={}
with sync_playwright() as p:
    br=p.chromium.launch(**CHROME)
    for f in files:
        s=open(P+f+".dc.html").read()
        helm=re.search(r"<helmet>(.*?)</helmet>",s,re.S).group(1)
        helm=re.sub(r"<link[^>]*>","",helm)
        body=re.search(r"</helmet>(.*?)</x-dc>",s,re.S).group(1)
        html=f"<html><head><meta charset='utf-8'>{helm}</head><body>{body}</body></html>"
        open(os.path.join(PRE,f"prev_{f}.html"),"w").write(html)
        pg=br.new_page(viewport={"width":900,"height":1272})
        pg.goto("file://"+os.path.join(PRE,"prev_"+f+".html")); pg.wait_for_timeout(300)
        for k,h in pg.eval_on_selector_all(".bub","els=>els.map(e=>[e.dataset.k,e.getBoundingClientRect().height])"):
            heights[k]=h
        boxes=pg.eval_on_selector_all(".pn","ps=>ps.map(p=>{const r=p.getBoundingClientRect();return {n:p.querySelector('.pnum').textContent,W:r.width,H:r.height,items:[...p.querySelectorAll('.bub,.cap,.tag')].map(e=>{const b=e.getBoundingClientRect();return {c:e.className,t:e.textContent.slice(0,24),x:b.x-r.x,y:b.y-r.y,w:b.width,h:b.height}})}})")
        for pn in boxes:
            it=pn["items"]
            for i,a in enumerate(it):
                if a["x"]<0 or a["y"]<0 or a["x"]+a["w"]>pn["W"]+1 or a["y"]+a["h"]>pn["H"]+1:
                    print(f"[{f}] kare {pn['n']}: taşma -> {a['t']}")
                for b_ in it[i+1:]:
                    if a["x"]<b_["x"]+b_["w"]-2 and b_["x"]<a["x"]+a["w"]-2 and a["y"]<b_["y"]+b_["h"]-2 and b_["y"]<a["y"]+a["h"]-2:
                        print(f"[{f}] kare {pn['n']}: çakışma -> {a['t']} / {b_['t']}")
        pg.screenshot(path=os.path.join(PRE,f"prev_{f}.png"))
    br.close()
json.dump(heights,open(os.path.join(BASE, "heights.json"),"w"),ensure_ascii=False,indent=0)
print(len(heights))
