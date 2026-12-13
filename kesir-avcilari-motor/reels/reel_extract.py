# Reels 1. adım: bir bölümün karelerini katman katman yakalar ve replik listesini çıkarır.
# Kullanım: python reels/reel_extract.py 5-1-1-dev-sayilar
# Çıktı: cikti/reels/<klasör>/kareler/<kare>_<n>.png  (n = o ana kadar görünen öğe sayısı)
#        cikti/reels/<klasör>/kareler.json            (kareler, öğeler, konuşmacılar, konumlar)
import os, re, sys, json, shutil
from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUB = sys.argv[1]
SCALE = float(os.environ.get("REEL_SCALE", "3"))
SRC = os.path.join(BASE, "cikti", "tuval", SUB)
OUT = os.path.join(BASE, "cikti", "reels", SUB)
KD = os.path.join(OUT, "kareler"); os.makedirs(KD, exist_ok=True)
_c = os.environ.get("CHROME_PATH") or shutil.which("google-chrome")
CHROME = {"executable_path": _c} if _c else {}
FONTS = os.path.join(BASE, "fonts")
FONT_CSS = (f"@font-face{{font-family:'Nunito';src:url('file://{FONTS}/Nunito.ttf')}}"
            f"@font-face{{font-family:'Baloo 2';src:url('file://{FONTS}/Baloo2.ttf')}}")

files = sorted([f[:-8] for f in os.listdir(SRC) if f.endswith(".dc.html")], key=lambda f: (f != "Main", len(f), f))

JS_ITEMS = """p => {
  const r = p.getBoundingClientRect();
  const els = [...p.querySelectorAll('.cap,.bub,.tag')];
  // sıra: anlatıcı kutusu(ları) önce, balonlar sırayla, kavram notu en sonda
  const rank = e => e.classList.contains('cap') ? 0 : e.classList.contains('bub') ? 1 : 2;
  els.sort((a, b) => rank(a) - rank(b));
  return {num: p.querySelector('.pnum').textContent.trim(), W: r.width, H: r.height,
    items: els.map(e => { const b = e.getBoundingClientRect();
      const tl = e.dataset.k ? p.querySelector(`[data-tk="${e.dataset.k}"]`) : null;
      const tb = tl ? tl.getBoundingClientRect() : null;
      return {kind: e.classList.contains('cap') ? 'cap' : e.classList.contains('bub') ? 'bub' : 'tag',
              key: e.dataset.k || '', who: e.dataset.who || '', html: e.innerHTML, text: e.textContent.trim(),
              x: b.x - r.x, y: b.y - r.y, w: b.width, h: b.height,
              tail: tb ? {x: tb.x - r.x, y: tb.y - r.y, w: tb.width, h: tb.height} : null}; })};
}"""

JS_SHOW = """([p, n]) => {
  const els = [...p.querySelectorAll('.cap,.bub,.tag')];
  const rank = e => e.classList.contains('cap') ? 0 : e.classList.contains('bub') ? 1 : 2;
  els.sort((a, b) => rank(a) - rank(b));
  // anlatıcı kutusu ve kavram notu videoda büyük yazıyla ayrıca gösterilir, karede gizlenir
  els.forEach((e, i) => { e.style.visibility = (i < n && e.classList.contains('bub')) ? 'visible' : 'hidden';
    if (e.dataset.k) p.querySelectorAll(`[data-tk="${e.dataset.k}"]`).forEach(t => t.style.visibility = i < n ? 'visible' : 'hidden'); });
  const pn = p.querySelector('.pnum'); if (pn) pn.style.visibility = 'hidden';
}"""

manifest = {"bolum": SUB, "scale": SCALE, "kareler": []}
with sync_playwright() as pw:
    br = pw.chromium.launch(**CHROME)
    for f in files:
        s = open(os.path.join(SRC, f + ".dc.html")).read()
        helm = re.sub(r"<link[^>]*>", "", re.search(r"<helmet>(.*?)</helmet>", s, re.S).group(1))
        body = re.search(r"</helmet>(.*?)</x-dc>", s, re.S).group(1)
        tmp = os.path.join(OUT, f"_{f}.html")
        open(tmp, "w").write(f"<html><head><meta charset='utf-8'><style>{FONT_CSS}</style>{helm}</head><body>{body}</body></html>")
        pg = br.new_page(viewport={"width": 900, "height": 1272}, device_scale_factor=SCALE)
        pg.goto("file://" + tmp); pg.wait_for_timeout(500)
        pg.evaluate("document.fonts.ready")
        series = pg.evaluate("() => (document.body.innerText.split('\\n')[0] || '').trim()")
        for p in pg.query_selector_all(".pn"):
            info = p.evaluate(JS_ITEMS)
            kid = f"k{int(info['num']):02d}"
            for n in range(len(info["items"]) + 1):
                pg.evaluate(JS_SHOW, [p, n])
                p.screenshot(path=os.path.join(KD, f"{kid}_{n}.png"))
            pg.evaluate(JS_SHOW, [p, 99])
            info.update(id=kid, sayfa=f)
            manifest["kareler"].append(info)
        pg.close(); os.remove(tmp)
    br.close()
manifest["kareler"].sort(key=lambda k: int(k["num"]))
manifest["seri"] = series
json.dump(manifest, open(os.path.join(OUT, "kareler.json"), "w"), ensure_ascii=False, indent=1)
print(len(manifest["kareler"]), "kare ->", OUT)
