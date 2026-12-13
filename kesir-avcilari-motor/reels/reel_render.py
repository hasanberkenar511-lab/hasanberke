# Reels 3. adım: dikey (1080x1920, 30 fps) video.
# Kullanım: python reels/reel_render.py 5-1-1-dev-sayilar [kısım_no ...]
# Önce reel_extract.py ve reel_audio.py çalışmış olmalı.
import os, sys, json, subprocess, shutil, math
import numpy as np, cv2
from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUB = sys.argv[1]
ONLY = [int(x) for x in sys.argv[2:]]
OUT = os.path.join(BASE, "cikti", "reels", SUB)
CFG = json.load(open(os.path.join(BASE, "reels", "bolumler", SUB + ".json")))
MAN = json.load(open(os.path.join(OUT, "kareler.json")))
LINES = {L["id"]: L for L in json.load(open(os.path.join(OUT, "replikler.json")))}
SC = MAN["scale"]
FPS = 30; W, H = 1080, 1920
VX, VY, VW, VH = 60, 372, 960, 1090          # kare penceresi (platform düğmelerinden uzak)
CREAM = (236, 247, 255)                      # BGR  #FFF7EC
INK = (46, 27, 31)
FONTS = os.path.join(BASE, "fonts")
CHROME = {"executable_path": shutil.which("google-chrome")} if shutil.which("google-chrome") else {}
RENK = {"elif": "#EA580C", "deniz": "#4F46E5", "can": "#DC2626", "ayse": "#0F766E", "nene": "#7C3AED", "anlatici": "#475569", "ziyaretci": "#64748B"}
AD = {"elif": "Elif", "deniz": "Deniz", "can": "Can", "ayse": "Ayşe Öğretmen", "nene": "Nene", "anlatici": "Anlatıcı", "ziyaretci": "Ziyaretçi"}
N_KISIM = len(CFG["kisimlar"])
GR = os.path.join(OUT, "grafik"); os.makedirs(GR, exist_ok=True)

# ---------- sabit grafikler (HTML -> PNG) ----------
CSS = f"""@font-face{{font-family:'Nunito';src:url('file://{FONTS}/Nunito.ttf')}}
@font-face{{font-family:'Baloo 2';src:url('file://{FONTS}/Baloo2.ttf')}}
*{{box-sizing:border-box}} body{{margin:0;width:{W}px;height:{H}px;font-family:Nunito;color:#1F1B2E}}
.disp{{font-family:'Baloo 2';font-weight:800}}"""

def html_png(name, body, transparent=True):
    path = os.path.join(GR, name + ".png")
    pages.append((path, f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body style='background:{'transparent' if transparent else '#FFF7EC'}'>{body}</body></html>", transparent))
    return path

pages = []
KARE_ITEMS = {k['id']: k['items'] for k in MAN['kareler']}
def header(k):
    dots = "radial-gradient(#F5DFC0 2.2px, transparent 2.6px)"
    return f"""<div style="position:absolute;inset:0;background:#FFF7EC;background-image:{dots};background-size:34px 34px"></div>
<div style="position:absolute;left:0;right:0;top:0;height:18px;background:#4F46E5"></div>
<div style="position:absolute;left:{VX}px;top:128px;display:flex;align-items:center;gap:14px">
  <span style="background:#4F46E5;color:#fff;font-weight:900;font-size:26px;letter-spacing:3px;padding:6px 18px;border-radius:999px;border:3px solid #1F1B2E">KESİR AVCILARI</span>
</div>
<div class="disp" style="position:absolute;left:{VX}px;top:176px;font-size:84px;line-height:1;color:#EA580C;text-shadow:4px 4px 0 #1F1B2E">{CFG['baslik']}</div>
<div style="position:absolute;left:{VX}px;top:284px;display:flex;gap:12px">
  <span style="background:#fff;border:3px solid #1F1B2E;border-radius:999px;padding:4px 18px;font-weight:900;font-size:26px">Bölüm {CFG['bolum_no']}</span>
  <span style="background:#FDBA74;border:3px solid #1F1B2E;border-radius:999px;padding:4px 18px;font-weight:900;font-size:26px">Kısım {k} / {N_KISIM}</span></div>
<div style="position:absolute;left:{VX-6}px;top:{VY-6}px;width:{VW+12}px;height:{VH+12}px;border:6px solid #1F1B2E;border-radius:14px"></div>"""

def chip(who):
    return f"""<div style="position:absolute;left:{VX}px;top:{VY+VH+26}px;display:flex;align-items:center;gap:12px;background:{RENK[who]};color:#fff;
font-weight:900;font-size:34px;padding:6px 24px 8px 14px;border-radius:999px;border:3px solid #1F1B2E">
<span style="width:22px;height:22px;border-radius:50%;background:#fff;border:3px solid #1F1B2E"></span>{AD[who]}</div>"""

def card(title, sub, top=True):
    return f"""<div style="position:absolute;left:{VX+30}px;width:{VW-60}px;top:{VY+(60 if top else VH-330)}px;background:#fff;border:5px solid #1F1B2E;border-radius:28px;
box-shadow:10px 10px 0 #1F1B2E;padding:34px 40px;text-align:center">
<div class="disp" style="font-size:60px;line-height:1.12;color:#1F1B2E">{title}</div>
<div style="margin-top:16px;font-weight:900;font-size:36px;color:#4F46E5">{sub}</div></div>"""

def endcard(p):
    k = p["kapanis"]; last = p["no"] == N_KISIM
    if "baslik" in k:                                   # heyecanlı kapanış: soru yok, merak bırakan cümle
        nxt = "" if last else f"""<div style="margin-top:30px;display:inline-block;background:#4F46E5;color:#fff;font-weight:900;font-size:38px;padding:10px 34px;border-radius:999px;border:4px solid #1F1B2E">Kısım {p['no']+1} ▶</div>"""
        return f"""<div style="position:absolute;left:{VX}px;top:{VY}px;width:{VW}px;height:{VH}px;background:rgba(31,27,46,.55);border-radius:10px"></div>
<div style="position:absolute;left:{VX+34}px;width:{VW-68}px;top:{VY+200}px;background:#FFF7ED;border:6px solid #1F1B2E;border-radius:32px;box-shadow:12px 12px 0 #EA580C;padding:50px 40px;text-align:center;transform:rotate(-2deg)">
<div class="disp" style="font-size:96px;line-height:1;color:#EA580C;text-shadow:5px 5px 0 #1F1B2E">{k['baslik']}</div>
<div class="disp" style="margin-top:22px;font-size:54px;line-height:1.12">{k['alt']}</div>{nxt}</div>"""
    nxt = "" if last else f"""<div style="margin-top:34px;display:inline-block;background:#EA580C;color:#fff;font-weight:900;font-size:40px;padding:10px 34px;border-radius:999px;border:4px solid #1F1B2E">Sıradaki: Kısım {p['no']+1} ▶</div>"""
    return f"""<div style="position:absolute;left:{VX}px;top:{VY}px;width:{VW}px;height:{VH}px;background:rgba(255,247,236,.82);border-radius:10px"></div>
<div style="position:absolute;left:{VX+40}px;width:{VW-80}px;top:{VY+170}px;background:#fff;border:6px solid #1F1B2E;border-radius:32px;box-shadow:12px 12px 0 #4F46E5;padding:54px 46px;text-align:center">
<div style="font-weight:900;font-size:32px;letter-spacing:3px;color:#EA580C">{'BÖLÜM SONU' if last else 'DÜŞÜN BAKALIM'}</div>
<div class="disp" style="margin-top:14px;font-size:70px;line-height:1.1">{k['soru']}</div>
<div style="margin-top:20px;font-weight:900;font-size:38px;color:#4F46E5">{k['alt']}</div>{nxt}</div>"""

for p in CFG["kisimlar"]:
    html_png(f"zemin_{p['no']}", header(p["no"]), transparent=False)
    html_png(f"son_{p['no']}", endcard(p))
    if p.get("acilis"):
        html_png(f"acilis_{p['no']}", card(p["acilis"]["metin"], f"Kısım {p['no']}"))
for w in RENK:
    html_png(f"cip_{w}", chip(w))

def capbox(text):
    return f"""<div style="position:absolute;left:{VX+24}px;width:{VW-48}px;top:{VY+24}px;background:#FEF3C7;border:4px solid #1F1B2E;border-radius:10px;
box-shadow:6px 6px 0 #1F1B2E;padding:16px 24px;font-style:italic;font-weight:800;font-size:40px;line-height:1.25">{text}</div>"""
def tagbox(text):
    return f"""<div style="position:absolute;left:{VX+24}px;width:{VW-48}px;bottom:{H-VY-VH+24}px;background:#EEF2FF;border:4px solid #4F46E5;border-radius:16px;
box-shadow:6px 6px 0 #1F1B2E;padding:18px 26px 20px;font-weight:800;font-size:38px;line-height:1.28">
<div style="font-weight:900;font-size:26px;letter-spacing:2px;color:#4F46E5;margin-bottom:6px">KAVRAM NOTU</div>{text}</div>"""
for L in LINES.values():
    if L["kare"] and L["id"].split("-")[1] in ("cap", "tag"):
        it = next((i for i in KARE_ITEMS.get(L["kare"], []) if i["kind"] == L["id"].split("-")[1]), None)
        if not KARE_ITEMS.get(L["kare"]) and L["id"].endswith("-cap"):      # etkinlik karesi: metin büyük kutuda
            metin = CFG.get("gosterim", {}).get(L["id"], L["metin"])
            html_png("kutu_" + L["id"], f"""<div style="position:absolute;left:{VX+24}px;width:{VW-48}px;top:{VY+24}px;background:#FFF7ED;border:5px solid #EA580C;
border-radius:22px;box-shadow:8px 8px 0 #1F1B2E;padding:26px 30px;font-weight:800;font-size:40px;line-height:1.3">
<div class="disp" style="font-size:58px;color:#EA580C;line-height:1">SIRA SENDE!</div><div style="margin-top:12px">{metin}</div></div>""")
        if it:
            html_png("kutu_" + L["id"], capbox(it["html"]) if it["kind"] == "cap" else tagbox(it["html"]))

with sync_playwright() as pw:
    br = pw.chromium.launch(**CHROME)
    pg = br.new_page(viewport={"width": W, "height": H})
    for path, html, tr in pages:
        tmp = path[:-4] + ".html"; open(tmp, "w").write(html)
        pg.goto("file://" + tmp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(120)
        pg.screenshot(path=path, omit_background=tr); os.remove(tmp)
    br.close()

def rgba(path):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 3: im = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA)
    return im

def over(dst, ov, alpha=1.0):
    a = (ov[:, :, 3:4].astype(np.uint16) * int(alpha * 256)) >> 8
    dst[:] = ((ov[:, :, :3].astype(np.uint16) * a + dst.astype(np.uint16) * (255 - a)) // 255).astype(np.uint8)

KARE = {k["id"]: k for k in MAN["kareler"]}
_img = {}
def state_img(kid, n):
    while n > 0 and not os.path.exists(os.path.join(OUT, "kareler", f"{kid}_{n}.png")): n -= 1
    key = (kid, n)
    if key not in _img:
        _img.clear() if len(_img) > 12 else None
        _img[key] = cv2.imread(os.path.join(OUT, "kareler", f"{kid}_{n}.png"))
    return _img[key]

# ---------- kamera ----------
def cam_for(kid, n, dur=0):
    """n. öğe söylenirken kamera: (başlangıç, bitiş) — her biri (merkez x, merkez y, ölçek), css biriminde."""
    k = KARE[kid]; pw_, ph = k["W"], k["H"]
    fit = min(VW / pw_, VH / ph)
    cover = max(VW / pw_, VH / ph)
    whole = (pw_ / 2, ph / 2, fit)
    if not k["items"] or (pw_ * fit) * (ph * fit) >= 0.78 * VW * VH:   # etkinlik karesi ya da pencereye oturan kare: sabit      # kare pencereye yeterince oturuyor: sabit
        return whole, whole
    s = min(cover, SC * 0.95)
    half = VW / (2 * s)
    lo, hi = half, pw_ - half
    items = k["items"]
    it = items[n - 1] if 0 < n <= len(items) else None
    if it is None or it["kind"] in ("cap", "tag"):       # anlatım: kare boyunca yavaş kaydırma
        return (lo, ph / 2, s), (hi, ph / 2, s)
    x0, x1 = it["x"], it["x"] + it["w"]
    if it.get("tail"):                                     # konuşanı da kadraja al (kuyruk ucunun ötesindeki baş)
        tb = it["tail"]; tip = tb["x"] if tb["x"] + tb["w"] / 2 < it["x"] + it["w"] / 2 else tb["x"] + tb["w"]
        tip = tb["x"] + tb["w"] / 2 if tb["w"] < 30 else tip
        x0, x1 = min(x0, tip - 70), max(x1, tip + 70)
    s = max(min(s, VW / (x1 - x0 + 50)), fit)
    half = VW / (2 * s)
    cx = min(max((x0 + x1) / 2, half), pw_ - half)
    return (cx, ph / 2, s), (cx, ph / 2, s)

def ease(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)

def view(img, cam, zoom=1.0):
    cx, cy, s = cam; s *= zoom
    k = s / SC
    M = np.float32([[k, 0, VW / 2 - cx * s], [0, k, VH / 2 - cy * s]])
    return cv2.warpAffine(img, M, (VW, VH), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR, borderValue=CREAM)

# ---------- zaman çizelgesi ----------
LEAD, GAP, TRANS, POP, MOVE = 0.15, 0.38, 0.30, 0.14, 0.55
def build_timeline(p):
    a, b = p["kareler"]
    kids = [k for k in KARE if a <= k <= b]
    ev, t = [], 0.0            # (başlangıç, bitiş, kare, durum, replik id, konuşan)
    if p.get("acilis"):
        L = LINES[f"kisim{p['no']}-acilis"]
        ev.append(dict(t0=0, t1=LEAD + L["sure"] + GAP, kare=kids[0], n=0, lid=L["id"], who=L["kim"], kart="acilis"))
        t = ev[-1]["t1"]
    for kid in kids:
        ls = [L for L in LINES.values() if L["kare"] == kid]
        ls.sort(key=lambda L: L["durum"])
        if not ls:
            ev.append(dict(t0=t, t1=t + 2.0, kare=kid, n=0, lid=None, who=None)); t += 2.0
        tasinan = None
        for L in ls:
            if L["kim"] == "sessiz":                      # yazı kutusu: kısa bekleme, sonraki replikte de görünür
                d = L["sure"]
                ev.append(dict(t0=t, t1=t + d, kare=kid, n=L["durum"], lid=L["id"], who=None, sessiz=True)); t += d
                tasinan = L["id"]; continue
            d = LEAD + L["sure"] + GAP
            ev.append(dict(t0=t, t1=t + d, kare=kid, n=L["durum"], lid=L["id"], who=L["kim"], ek_kutu=tasinan)); t += d
            tasinan = None
        ev[-1]["t1"] += TRANS; t += TRANS
    L = LINES[f"kisim{p['no']}-kapanis"]
    if "baslik" in p["kapanis"]:                         # önce karakter konuşur, kart repliğin sonunda patlar
        ev.append(dict(t0=t, t1=t + 0.3 + L["sure"] + 2.2, kare=kids[-1], n=99, lid=L["id"], who=L["kim"], kart="son", lead=0.3,
                       kart_t=0.3 + L["sure"] - 0.15))
    else:
        ev.append(dict(t0=t, t1=t + 0.5 + L["sure"] + 1.2, kare=kids[-1], n=99, lid=L["id"], who=L["kim"], kart="son", lead=0.5, kart_t=0))
    return ev

def chime():
    """Kapanış kartı için kısa, parlak bir 'ta-da' sesi (sentez)."""
    path = os.path.join(GR, "kapanis_sesi.wav")
    if os.path.exists(path): return path
    import wave
    sr = 48000; out = np.zeros(int(sr * 1.6))
    for j, f0 in enumerate([523.25, 659.25, 783.99, 1046.5]):
        st = int(sr * 0.07 * j); n = len(out) - st; tt = np.arange(n) / sr
        tone = sum(a * np.sin(2 * np.pi * f0 * h * tt) for h, a in ((1, 1), (2, .35), (3, .12)))
        out[st:] += tone * np.exp(-tt * (3.2 if j < 3 else 2.2)) * (0.9 if j < 3 else 1.1)
    out *= 0.8 / np.abs(out).max()
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out * 32767).astype(np.int16).tobytes())
    return path

def render(p):
    ev = build_timeline(p)
    total = ev[-1]["t1"]
    nf = int(math.ceil(total * FPS))
    zemin = cv2.imread(os.path.join(GR, f"zemin_{p['no']}.png"))
    cips = {w: rgba(os.path.join(GR, f"cip_{w}.png")) for w in RENK}
    son = rgba(os.path.join(GR, f"son_{p['no']}.png"))
    acilis = rgba(os.path.join(GR, f"acilis_{p['no']}.png")) if p.get("acilis") else None
    tmp = os.path.join(OUT, f"_kisim{p['no']}_v.mp4")
    stills = [float(x) for x in os.environ.get("REEL_STILLS", "").split(",") if x]
    if stills:
        frames = sorted(int(x * FPS) for x in stills)
    else:
        frames = range(nf)
    ff = None if stills else subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    cams = [cam_for(e["kare"], min(e["n"], len(KARE[e["kare"]]["items"]))) for e in ev]
    for i, e in enumerate(ev):
        its = KARE[e["kare"]]["items"]
        is_tag = 0 < e["n"] <= len(its) and its[e["n"] - 1]["kind"] == "tag"
        if e["n"] == 99 or (is_tag and i and ev[i - 1]["kare"] == e["kare"]):
            cams[i] = (cams[i - 1][1], cams[i - 1][1])
    def cam_at(i, lt):
        a, b = cams[i]; d = ev[i]["t1"] - ev[i]["t0"]
        u = min(max(lt / d, 0), 1); u = u * u * (3 - 2 * u) if a != b else 0
        return tuple(a[j] + (b[j] - a[j]) * u for j in range(3))
    kutular = {}
    def kutu(lid):
        if lid not in kutular:
            pth = os.path.join(GR, "kutu_" + lid + ".png")
            kutular[lid] = rgba(pth) if os.path.exists(pth) else None
        return kutular[lid]
    ei = 0
    for f in frames:
        t = f / FPS
        while ei < len(ev) - 1 and t >= ev[ei]["t1"]: ei += 1
        e = ev[ei]; prev = ev[ei - 1] if ei else None
        lt = t - e["t0"]
        frame = zemin.copy()
        n = min(e["n"], 99)
        img = state_img(e["kare"], n)
        # kamera: önceki replikten yumuşak geçiş (aynı karede)
        cam = cam_at(ei, lt)
        if prev and prev["kare"] == e["kare"] and cams[ei - 1][1] != cams[ei][0]:
            u = ease(lt / MOVE); pc = cam_at(ei - 1, prev["t1"] - prev["t0"])
            cam = tuple(pc[j] + (cam[j] - pc[j]) * u for j in range(3))
        # karede yavaş yaklaşma
        kstart = next(x["t0"] for x in ev if x["kare"] == e["kare"])
        kend = max(x["t1"] for x in ev if x["kare"] == e["kare"])
        zoom = 1.0 + 0.035 * (t - kstart) / max(kend - kstart, 0.1)
        v = view(img, cam, zoom)
        # balon belirme
        if prev and prev["kare"] == e["kare"] and lt < POP and prev["n"] != e["n"]:
            pv_ = view(state_img(e["kare"], prev["n"]), cam, zoom)
            if pv_.tobytes() != v.tobytes():
                v = cv2.addWeighted(v, ease(lt / POP), pv_, 1 - ease(lt / POP), 0)
        # kare geçişi
        if prev and prev["kare"] != e["kare"] and lt < TRANS:
            u = ease(lt / TRANS)
            pv = view(state_img(prev["kare"], prev["n"]), cams[ei - 1][1], 1.035)
            shift = int((1 - u) * 90)
            nv = np.full_like(v, CREAM[0]); nv[:] = CREAM
            nv[:, :VW - shift] = v[:, shift:] if shift else v
            v = cv2.addWeighted(nv, u, pv, 1 - u, 0)
        frame[VY:VY + VH, VX:VX + VW] = v
        if e.get("ek_kutu") and kutu(e["ek_kutu"]) is not None:
            over(frame, kutu(e["ek_kutu"]), 1.0)
        if e["lid"] and kutu(e["lid"]) is not None:
            a = ease(lt / 0.2)
            if prev and prev["lid"] and prev["kare"] == e["kare"] and kutu(prev["lid"]) is not None and lt < 0.2:
                over(frame, kutu(prev["lid"]), 1 - a)
            over(frame, kutu(e["lid"]), a)
        if e.get("kart") == "acilis" and acilis is not None:
            over(frame, acilis, ease(lt / 0.25) * (1 - ease((lt - (e["t1"] - e["t0"] - 0.25)) / 0.25)))
        if e.get("kart") == "son" and lt >= e.get("kart_t", 0):
            u = (lt - e.get("kart_t", 0)) / 0.3
            if "baslik" in p["kapanis"] and u < 1:          # kart küçükten büyüyerek gelir
                sc = 0.6 + 0.4 * ease(u) + 0.06 * math.sin(math.pi * min(u, 1))
                M = cv2.getRotationMatrix2D((W / 2, VY + 520), 0, sc)
                over(frame, cv2.warpAffine(son, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)), ease(u))
            else:
                over(frame, son, ease(u))
        elif e["who"] and e["who"] in cips:
            a = ease(lt / 0.15)
            if prev and prev.get("who") == e["who"]: a = 1.0
            over(frame, cips[e["who"]], a)
        # ilerleme çubuğu
        x1 = VX + int(VW * t / total)
        cv2.rectangle(frame, (VX, VY - 34), (VX + VW, VY - 24), (205, 225, 240), -1)
        cv2.rectangle(frame, (VX, VY - 34), (x1, VY - 24), (12, 88, 234), -1)
        if ff is None:
            cv2.imwrite(os.path.join(OUT, f"_still_{p['no']}_{t:.2f}.jpg"), frame, [cv2.IMWRITE_JPEG_QUALITY, 90]); continue
        ff.stdin.write(frame.tobytes())
    if ff is None:
        print("toplam", total); return
    ff.stdin.close(); ff.wait()
    # ses: her replik kendi başlangıcına
    inputs, filt = [], []
    for i, e in enumerate([e for e in ev if e["lid"] and not e.get("sessiz")]):
        inputs += ["-i", os.path.join(OUT, "ses", e["lid"] + ".wav")]
        d = int((e["t0"] + e.get("lead", LEAD)) * 1000)
        filt.append(f"[{i+1}:a]adelay={d}|{d}[a{i}]")
    if "baslik" in p["kapanis"]:
        e = ev[-1]; i = len(filt)
        inputs += ["-i", chime()]
        d = int((e["t0"] + e["kart_t"]) * 1000)
        filt.append(f"[{i+1}:a]adelay={d}|{d},volume=0.55[a{i}]")
    na = len(filt)
    filt.append("".join(f"[a{i}]" for i in range(na)) + f"amix=inputs={na}:normalize=0,apad,atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5[aout]")
    final = os.path.join(OUT, f"{SUB} kisim {p['no']}.mp4")
    tmpf = final[:-4] + "_tmp.mp4"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp] + inputs + ["-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[aout]",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", tmpf])
    if r.returncode == 0:
        os.replace(tmpf, final); os.remove(tmp)
    json.dump(ev, open(os.path.join(OUT, f"zaman_kisim{p['no']}.json"), "w"), ensure_ascii=False, indent=0)
    print(f"Kısım {p['no']}: {total:.1f} sn -> {final}")

if __name__ == "__main__":
    for p in CFG["kisimlar"]:
        if not ONLY or p["no"] in ONLY:
            render(p)
