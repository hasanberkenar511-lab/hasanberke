import os
BASE = os.path.dirname(os.path.abspath(__file__))
import json, sys, math
from chars import char, char_symbols, INK

ORANGE = "#EA580C"; ORANGE_L = "#FDBA74"; INDIGO = "#4F46E5"; INDIGO_D = "#3730A3"; INDIGO_L = "#C7D2FE"
FONT = "Nunito, 'Baloo 2', sans-serif"; DISP = "'Baloo 2', Nunito, sans-serif"
S = f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"'

# Baskı ölçüsü: 17 x 24 cm (900 px = 170 mm). 1 punto ≈ 1,87 px.
BUB_FS = 20.5      # balon yazısı ≈ 11 punto
CAP_FS = 17        # anlatıcı kutusu ≈ 9 punto
TAG_FS = 17        # kavram notu ≈ 9 punto
BUB_GROW = 1.0     # balon genişliği çarpanı

HEIGHTS = {}
try:
    HEIGHTS = json.load(open(os.path.join(BASE, "heights.json")))
except Exception:
    pass

def T(x, y, s, size=16, fill=INK, w=800, anchor="middle", fam=FONT, extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'

# ---------- ortamlar ----------
def sky(w, h):
    return (f'<rect width="{w}" height="{h}" fill="#DCEBFA"></rect>'
            f'<g fill="#FFFFFF"><ellipse cx="{w*0.18}" cy="60" rx="46" ry="16"></ellipse><ellipse cx="{w*0.18+30}" cy="50" rx="30" ry="16"></ellipse>'
            f'<ellipse cx="{w*0.72}" cy="44" rx="40" ry="13"></ellipse><ellipse cx="{w*0.72-24}" cy="36" rx="24" ry="13"></ellipse></g>')

def yard(w, h, gy):
    o = sky(w, h)
    o += f'<rect x="{w-360}" y="{gy-230}" width="330" height="230" fill="#F3D8B6" {S}></rect>'
    o += f'<path d="M{w-372} {gy-228} L{w-195} {gy-290} L{w-18} {gy-228} Z" fill="#C2410C" {S}></path>'
    for i in range(4):
        for j in range(2):
            o += f'<rect x="{w-338+i*78}" y="{gy-200+j*80}" width="50" height="50" fill="#BFD7F0" {S}></rect><path d="M{w-313+i*78} {gy-200+j*80} V{gy-150+j*80}" stroke="{INK}" stroke-width="1.6"></path>'
    o += f'<rect x="{w-225}" y="{gy-62}" width="60" height="62" fill="#9A6238" {S}></rect>'
    o += f'<rect y="{gy}" width="{w}" height="{h-gy}" fill="#CFE3AE"></rect><path d="M0 {gy} H{w}" stroke="{INK}" stroke-width="2"></path>'
    o += (f'<rect x="{w-405}" y="{gy-120}" width="16" height="120" fill="#8A5A34" {S}></rect>'
          f'<circle cx="{w-420}" cy="{gy-150}" r="42" fill="#7FB069" {S}></circle><circle cx="{w-380}" cy="{gy-170}" r="40" fill="#7FB069" {S}></circle><circle cx="{w-395}" cy="{gy-130}" r="34" fill="#5E9150" {S}></circle>')
    return o

def kitchen(w, h, cy, window_x=None):
    o = f'<rect width="{w}" height="{h}" fill="#FCEFD9"></rect>'
    o += f'<rect y="{cy-80}" width="{w}" height="80" fill="url(#tiles)"></rect><path d="M0 {cy-80} H{w}" stroke="{INK}" stroke-width="1.6"></path>'
    if window_x is not None:
        wx = window_x
        o += (f'<rect x="{wx}" y="40" width="130" height="{cy-150}" fill="#BFE3F5" {S}></rect><path d="M{wx+65} 40 V{cy-110} M{wx} {40+(cy-150)/2} H{wx+130}" stroke="{INK}" stroke-width="2"></path>'
              f'<path d="M{wx-14} 34 Q{wx+16} {cy/2} {wx-6} {cy-104} L{wx-20} {cy-104} L{wx-20} 34 Z" fill="{ORANGE_L}" {S}></path>'
              f'<path d="M{wx+144} 34 Q{wx+114} {cy/2} {wx+136} {cy-104} L{wx+150} {cy-104} L{wx+150} 34 Z" fill="{ORANGE_L}" {S}></path>'
              f'<rect x="{wx-26}" y="26" width="182" height="10" rx="4" fill="#9A6238" {S}></rect>')
    return o + counter(w, h, cy)

def counter(w, h, cy):
    o = f'<rect y="{cy}" width="{w}" height="14" fill="#B7794A" {S}></rect><rect y="{cy+14}" width="{w}" height="{h-cy}" fill="#E3B17E" {S}></rect>'
    for x in range(20, int(w), 120):
        o += f'<rect x="{x}" y="{cy+28}" width="100" height="{h}" rx="4" fill="none" stroke="#B7794A" stroke-width="2"></rect><rect x="{x+42}" y="{cy+40}" width="16" height="5" rx="2" fill="{INK}"></rect>'
    return o

def fair(w, h, ty):
    o = sky(w, h)
    o += f'<path d="M0 {ty-150} H{w}" stroke="#94A3B8" stroke-width="2"></path>'
    n = int(w // 52) + 1
    o += '<g>' + ''.join(f'<path d="M{i*52} 0 L{i*52+52} 0 L{i*52+52} 46 Q{i*52+39} 62 {i*52+26} 46 Q{i*52+13} 62 {i*52} 46 Z" fill="{ORANGE if i%2==0 else "#FFF7ED"}" {S}></path>' for i in range(n)) + '</g>'
    o += f'<path d="M0 82 Q{w/2} 112 {w} 82" fill="none" stroke="{INK}" stroke-width="1.6"></path>'
    cols = [INDIGO, "#FACC15", "#14B8A6", ORANGE, "#DC2626"]
    for i in range(int(w // 46)):
        x = 18 + i * 46; y = 82 + 30 * 4 * (x / w) * (1 - x / w)
        o += f'<path d="M{x} {y} L{x+22} {y+1} L{x+11} {y+22} Z" fill="{cols[i%5]}" stroke="{INK}" stroke-width="1.4"></path>'
    o += f'<rect y="{ty}" width="{w}" height="{h-ty}" fill="{INDIGO}" {S}></rect><rect y="{ty}" width="{w}" height="12" fill="#FFFFFF" {S}></rect>'
    o += ''.join(f'<circle cx="{x}" cy="{ty+40}" r="4" fill="#FFFFFF" opacity=".55"></circle>' for x in range(30, int(w), 60))
    return o

def front_table(w, h, ty):
    o = f'<rect y="{ty}" width="{w}" height="{h-ty}" fill="{INDIGO}" {S}></rect><rect y="{ty}" width="{w}" height="12" fill="#FFFFFF" {S}></rect>'
    o += ''.join(f'<circle cx="{x}" cy="{ty+40}" r="4" fill="#FFFFFF" opacity=".55"></circle>' for x in range(30, int(w), 60))
    return o

# ---------- nesneler ----------
def tray_persp(cx, ty, tw, th, by):
    x1, x2 = cx - tw/2, cx + tw/2; b1, b2 = cx - th/2, cx + th/2
    o = f'<path d="M{x1-8} {ty-6} L{x2+8} {ty-6} L{b2+10} {by+6} L{b1-10} {by+6} Z" fill="#CBD5E1" {S}></path>'
    o += f'<path d="M{x1} {ty} L{x2} {ty} L{b2} {by} L{b1} {by} Z" fill="#E9B95C" {S}></path>'
    my = (ty+by)/2; mx1 = (x1+b1)/2; mx2 = (x2+b2)/2
    o += f'<path d="M{cx} {ty} L{cx} {by} M{mx1} {my} L{mx2} {my}" stroke="#7A4A1E" stroke-width="3.5"></path>'
    o += ''.join(f'<circle cx="{cx+dx}" cy="{my+dy}" r="2.4" fill="#B97A2E"></circle>' for dx, dy in [(-30,-10),(26,-8),(-36,12),(30,13),(-12,-14),(12,16)])
    o += ''.join(f'<path d="M{cx+dx} {ty-12} q7 -12 0 -24 q-7 -12 0 -22" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".9"></path>' for dx in (-30, 0, 30))
    return o

def ribbon_line(x0, x1, y, parts, filled, color, light, labels=None, lsize=16, show_ends=True, thick=14):
    seg = (x1 - x0) / parts
    o = ''
    for i in range(parts):
        o += f'<rect x="{x0+i*seg:.1f}" y="{y-thick-10}" width="{seg:.1f}" height="{thick}" fill="{color if i < filled else light}" stroke="{INK}" stroke-width="1.8"></rect>'
    o += f'<path d="M{x0-14} {y} H{x1+14}" stroke="{INK}" stroke-width="3.2"></path>'
    for i in range(parts + 1):
        big = i in (0, parts)
        o += f'<path d="M{x0+i*seg:.1f} {y-(9 if big else 6)} V{y+(9 if big else 6)}" stroke="{INK}" stroke-width="{2.6 if big else 2}"></path>'
    if labels:
        for i, lab in labels.items():
            col = ORANGE if lab.startswith("*") else INK
            o += T(round(x0+i*seg, 1), y+28, lab.strip("*"), lsize, col)
    return o

def scissors(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-4 0 L22 -34 M4 0 L-22 -34" stroke="#94A3B8" stroke-width="6" stroke-linecap="round"></path>'
            f'<path d="M-4 0 L22 -34 M4 0 L-22 -34" stroke="{INK}" stroke-width="1.6" fill="none"></path>'
            f'<circle cx="-9" cy="12" r="9" fill="{ORANGE}" {S}></circle><circle cx="9" cy="12" r="9" fill="{ORANGE}" {S}></circle>'
            f'<circle cx="-9" cy="12" r="4" fill="#FFFFFF" {S}></circle><circle cx="9" cy="12" r="4" fill="#FFFFFF" {S}></circle></g>')

def cookie(x, y, r=17):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#D9A15B" {S}></circle>'
            + ''.join(f'<circle cx="{x+dx*r/17:.1f}" cy="{y+dy*r/17:.1f}" r="{2.6*r/17:.1f}" fill="#5A3317"></circle>' for dx, dy in [(-6,-5),(5,-7),(7,4),(-4,6),(0,0)]))

def cup(x, y, r=17):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" stroke="#C9B79C" stroke-width="2" stroke-dasharray="4 3"></circle><circle cx="{x}" cy="{y}" r="{r-6}" fill="none" stroke="#E7DCCB" stroke-width="1.5"></circle>'

def pitcher(x, by, w, h, frac):
    top = by - h
    o = f'<path d="M{x+w} {top+18} Q{x+w+24} {top+22} {x+w+22} {top+44} Q{x+w+20} {top+62} {x+w} {top+66}" fill="none" stroke="{INK}" stroke-width="5"></path>'
    o += f'<path d="M{x} {top} L{x+w} {top} L{x+w-4} {by} L{x+4} {by} Z" fill="#E0F2FE" {S}></path>'
    ly = by - (h - 8) * frac
    o += f'<path d="M{x+2.5} {ly} L{x+w-2.5} {ly} L{x+w-4} {by} L{x+4} {by} Z" fill="#FDE047" stroke="{INK}" stroke-width="1.6"></path>'
    o += f'<circle cx="{x+w*0.35}" cy="{by-18}" r="7" fill="#FEF08A" stroke="#CA8A04" stroke-width="1.6"></circle>'
    o += f'<path d="M{x-6} {top} L{x+w+6} {top}" stroke="{INK}" stroke-width="3"></path><path d="M{x} {top} L{x-8} {top-8}" stroke="{INK}" stroke-width="3"></path>'
    return o

# ---------- balonlar ----------
def est_h(text, w, fs=None):
    fs = fs or BUB_FS
    import re
    plain = re.sub(r"<[^>]+>", "", text)
    cpl = max(6, int((w - 32) / (fs * 0.56)))
    lines, cur = 1, 0
    for word in plain.split():
        if cur == 0:
            cur = len(word)
        elif cur + 1 + len(word) <= cpl:
            cur += 1 + len(word)
        else:
            lines += 1; cur = len(word)
    return lines * fs * 1.25 + 24

def tail(b, bh, tgt):
    bx, by, bw = b["x"], b["y"], b["w"]
    (tx, ty), hc, r = tgt
    if r:
        dx, dy = tx - hc[0], ty - hc[1]
        # tip: başın dışında, bubbleye bakan tarafta
        bcx, bcy = bx + bw/2, by + bh/2
        vx, vy = bcx - hc[0], bcy - hc[1]; d = math.hypot(vx, vy) or 1
        tipx, tipy = hc[0] + vx/d*(r+10), hc[1] + vy/d*(r+10)
    else:
        tipx, tipy = tx, ty
    if tipy > by + bh - 4:
        ax = min(max(tipx, bx+30), bx+bw-30); ay = by + bh - 4
    elif tipy < by + 4:
        ax = min(max(tipx, bx+30), bx+bw-30); ay = by + 4
    elif tipx < bx:
        ax, ay = bx + 4, min(max(tipy, by+18), by+bh-18)
    else:
        ax, ay = bx + bw - 4, min(max(tipy, by+18), by+bh-18)
    vx, vy = tipx - ax, tipy - ay; d = math.hypot(vx, vy) or 1
    px, py = -vy/d*9, vx/d*9
    mx, my = ax + vx*0.55 + px*0.35, ay + vy*0.55 + py*0.35
    return (f'<path d="M{ax+px:.1f} {ay+py:.1f} Q{mx:.1f} {my:.1f} {tipx:.1f} {tipy:.1f} Q{mx-px*0.2:.1f} {my-py*0.2:.1f} {ax-px:.1f} {ay-py:.1f} Z" '
            f'fill="#FFFFFF" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"></path>')

# ---------- panel ----------
def panel(pid, x, y, w, h, scene, bubbles=(), cap=None, tag=None, extra_html="", num=None):
    tails = ""; bh_html = ""
    bubbles = [dict(b_, w=min(round(b_["w"] * BUB_GROW), w - 16)) for b_ in bubbles]
    bubbles = [dict(b_, x=max(8, min(b_["x"] - (b_["w"] - round(b_["w"] / BUB_GROW)) // 2, w - 8 - b_["w"]))) for b_ in bubbles]
    for i, b in enumerate(bubbles):
        key = f"{pid}-{i}"
        bh = HEIGHTS.get(key, est_h(b["t"], b["w"]))
        if b.get("to"):
            tails += tail(b, bh, b["to"]).replace('<path ', f'<path data-tk="{key}" ', 1)
        spk = getattr(b.get("to"), "name", "") or ""
        bh_html += f'<div class="bub" data-k="{key}" data-who="{spk}" style="left: {b["x"]}px; top: {b["y"]}px; width: {b["w"]}px">{b["t"]}</div>'
    o = f'<div class="pn" style="left: {x}px; top: {y}px; width: {w}px; height: {h}px">'
    o += f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">{scene}{tails}</svg>'
    o += bh_html + extra_html
    if cap:
        pos, text = cap
        o += f'<div class="cap cap-{pos}">{text}</div>'
    if tag:
        o += f'<div class="tag">{tag}</div>'
    o += f'<div class="pnum">{num}</div>'
    o += '</div>'
    return o

def b(t, x, y, w, to=None):
    return dict(t=t, x=x, y=y, w=w, to=to)

class Who(tuple):
    """Balon kuyruğunun hedefi; .name konuşan karakter (Reels seslendirmesi için)."""
    def __new__(cls, items, name=""):
        o = super().__new__(cls, items); o.name = name; return o

def who(c):
    return Who((c[1], c[2], c[3]), getattr(c, "name", ""))

DEFS = f'''<pattern id="tiles" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#FFF8EE"></rect><path d="M0 0.5 H22 M0.5 0 V22" stroke="#E8D3B5" stroke-width="1.5"></path></pattern>
{char_symbols()}'''

def page(fname, title, chapter, pnum, panels_html, extra_top="",
         series="KERMESTEKİ KESİRLER", code="MAT.5.1.3", footer="Kesirleri farklı biçimlerde temsil etme", grade=5):
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&amp;family=Nunito:ital,wght@0,600;0,700;0,800;0,900;1,700;1,800&amp;display=swap">
<style>
body{{margin:0}}
a{{color:{INDIGO}}}a:hover{{color:{INDIGO_D}}}
.pn{{position:absolute;box-sizing:border-box;border:2.6px solid {INK};background:#fff;overflow:hidden}}
.pn>svg{{position:absolute;left:0;top:0;display:block}}
.bub{{position:absolute;box-sizing:border-box;background:#fff;border:2.2px solid {INK};border-radius:24px;padding:9px 14px;font-family:Nunito,sans-serif;font-weight:700;font-size:{BUB_FS}px;line-height:1.25;text-align:center;color:{INK}}}
.bub b{{color:#C2410C;font-weight:900}}
.cap{{position:absolute;box-sizing:border-box;background:#FEF3C7;padding:6px 12px;font-family:Nunito,sans-serif;font-weight:800;font-style:italic;font-size:{CAP_FS}px;line-height:1.3;color:{INK};max-width:70%}}
.cap-tl{{left:0;top:0;border-right:2.2px solid {INK};border-bottom:2.2px solid {INK}}}
.cap-bl{{left:0;bottom:0;border-right:2.2px solid {INK};border-top:2.2px solid {INK}}}
.cap-tr{{right:0;top:0;border-left:2.2px solid {INK};border-bottom:2.2px solid {INK}}}
.tag{{position:absolute;left:0;bottom:0;box-sizing:border-box;max-width:88%;background:{INDIGO};color:#fff;border-top:2.2px solid {INK};border-right:2.2px solid {INK};border-top-right-radius:10px;padding:7px 12px;font-family:Nunito,sans-serif;font-weight:700;font-size:{TAG_FS}px;line-height:1.3}}
.tag b{{color:#FED7AA;font-weight:900}}
.pnum{{position:absolute;right:6px;bottom:6px;width:20px;height:20px;border-radius:50%;background:#fff;border:1.6px solid {INK};font-family:Nunito,sans-serif;font-weight:900;font-size:10.5px;display:flex;align-items:center;justify-content:center;color:{INK}}}
</style>
</helmet>
<div style="width: 900px; height: 1272px; position: relative; overflow: hidden; background: #FFFDF8; font-family: Nunito, sans-serif; color: {INK}">
<svg width="0" height="0" style="position: absolute" aria-hidden="true"><defs>{DEFS}</defs></svg>
<div style="position: absolute; left: 40px; right: 40px; top: 10px; height: 24px; display: flex; justify-content: space-between; align-items: center; font-size: 15px">
<span style="font-weight: 900; letter-spacing: 2px; color: {INDIGO}">{series}</span>
<span style="font-weight: 700; color: #475569">{chapter}</span>
</div>
{extra_top}
{panels_html}
<div style="position: absolute; left: 40px; right: 40px; bottom: 12px; height: 28px; display: flex; justify-content: space-between; align-items: center; font-size: 14px; font-weight: 700; color: #475569">
<span>TYMM · Matematik {grade} · {code}</span>
<span style="width: 28px; height: 28px; border-radius: 50%; background: {INK}; color: #fff; display: flex; align-items: center; justify-content: center; font-weight: 900; font-size: 13px">{pnum}</span>
<span>{footer}</span>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":900,"height":1272}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

# =====================================================================
# 5. sınıf · Tema 1 için eklenen mekânlar ve nesneler
# =====================================================================
def bunting(w, y0=0, step=52):
    n = int(w // step) + 1
    o = ''.join(f'<path d="M{i*step} {y0} L{i*step+step} {y0} L{i*step+step} {y0+40} Q{i*step+step*0.75} {y0+54} {i*step+step/2} {y0+40} Q{i*step+step/4} {y0+54} {i*step} {y0+40} Z" fill="{ORANGE if i%2==0 else "#FFF7ED"}" {S}></path>' for i in range(n))
    return o

def corridor(w, h, fy):
    """Okul koridoru: duvar, lambri, zemin. fy = zemin çizgisi."""
    o = f'<rect width="{w}" height="{h}" fill="#E6EDF7"></rect>'
    o += f'<rect y="{fy-90}" width="{w}" height="90" fill="#C7D2FE" {S}></rect><path d="M0 {fy-96} H{w}" stroke="{INK}" stroke-width="2"></path>'
    o += f'<rect y="{fy}" width="{w}" height="{h-fy}" fill="#D6C3A5" {S}></rect>'
    o += ''.join(f'<path d="M{x} {fy} L{x-60} {h}" stroke="#BFA888" stroke-width="2"></path>' for x in range(80, int(w)+80, 140))
    return o

def notice_board(x, y, w, h, lines):
    """Mantar pano + üstünde afiş. lines = [(metin, boyut, renk)]"""
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#9A6238" {S}></rect><rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" fill="#D9A066" {S}></rect>'
    px, py, pw, ph = x+w*0.16, y+20, w*0.68, h-40
    o += f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#FFFFFF" {S}></rect><circle cx="{px+pw/2}" cy="{py+6}" r="5" fill="#DC2626" {S}></circle>'
    yy = py + 14
    for t, fs, col in lines:
        yy += fs * 1.15
        o += T(px+pw/2, yy, t, fs, col, 800, fam=DISP if fs >= 24 else FONT)
    return o

def classroom(w, h, board=None, fy=None, box=None, window=True, bfs=26):
    """Sınıf: duvar, yeşil tahta (isteğe bağlı yazı), pencere. box = (x, y, w, h) tahtanın yeri."""
    fy = fy or h - 40
    o = f'<rect width="{w}" height="{h}" fill="#F4EBDD"></rect>'
    o += f'<rect y="{fy}" width="{w}" height="{h-fy}" fill="#C9A77E" {S}></rect>'
    bx, by, bw, bh = box or (w*0.2, 30, w*0.6, min(170, fy*0.5))
    o += f'<rect x="{bx-8}" y="{by-8}" width="{bw+16}" height="{bh+16}" rx="4" fill="#8A5A34" {S}></rect><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#2F5D50" {S}></rect>'
    if board:
        for i, t in enumerate(board):
            o += T(bx+bw/2, (by+38+i*34) if bfs == 26 else round(by+bfs*1.45+i*bfs*1.3, 1), t, bfs, "#FFFFFF", 800, fam=DISP)
    if window:
        o += f'<rect x="{w-110}" y="40" width="80" height="110" fill="#BFE3F5" {S}></rect><path d="M{w-70} 40 V150 M{w-110} 95 H{w-30}" stroke="{INK}" stroke-width="2"></path>'
    return o

def home_room(w, h, ty):
    """Nene'nin oturma odası: desenli duvar, kitaplık, lamba; ty = masa üstü."""
    o = f'<rect width="{w}" height="{h}" fill="#FBEBD3"></rect>'
    o += ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#E9C9A0"></circle>' for x in range(20, int(w), 44) for y in range(24, int(ty), 44))
    sx = w - 150
    o += f'<rect x="{sx}" y="30" width="120" height="{ty-30}" fill="#8A5A34" {S}></rect>'
    cols = ["#DC2626", INDIGO, "#FACC15", "#0F766E", ORANGE]
    for r in range(int((ty-50)//70)):
        yy = 40 + r*70
        o += f'<rect x="{sx+8}" y="{yy}" width="104" height="60" fill="#F7EFE2" {S}></rect>'
        xx = sx + 12
        for k in range(6):
            bw_ = 12 + (k*5 % 4); bh_ = 44 - (k*7 % 10)
            o += f'<rect x="{xx}" y="{yy+60-bh_}" width="{bw_}" height="{bh_}" fill="{cols[(k+r)%5]}" stroke="{INK}" stroke-width="1.5"></rect>'
            xx += bw_ + 2
    o += f'<path d="M60 {ty-150} L100 {ty-150} L112 {ty-110} L48 {ty-110} Z" fill="#FDE68A" {S}></path><path d="M80 {ty-110} V{ty}" stroke="{INK}" stroke-width="4"></path>'
    o += f'<rect y="{ty}" width="{w}" height="14" fill="#B7794A" {S}></rect><rect y="{ty+14}" width="{w}" height="{h-ty}" fill="#E3B17E" {S}></rect>'
    return o

def planet(x, y, r, col, ring=False, hang=True):
    o = f'<path d="M{x} 0 V{y-r}" stroke="#94A3B8" stroke-width="1.6"></path>' if hang else ''
    o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" {S}></circle><path d="M{x-r*0.6} {y-r*0.3} Q{x} {y-r*0.5} {x+r*0.6} {y-r*0.25}" stroke="#FFFFFF" stroke-width="2" fill="none" opacity=".5"></path>'
    if ring:
        o += f'<ellipse cx="{x}" cy="{y}" rx="{r*1.7}" ry="{r*0.45}" fill="none" stroke="{INK}" stroke-width="2.2"></ellipse>'
    return o

def gym_stand(w, h, ty, banner=None, planets=True):
    """Spor salonunda bilim şenliği standı (arka plan); ty = stand masası üstü.
    Masanın önü karakterlerden SONRA stand_front() ile çizilir."""
    o = f'<rect width="{w}" height="{h}" fill="#EEF2F7"></rect>'
    o += ''.join(f'<rect x="{x}" y="14" width="70" height="40" fill="#CFE5F7" {S}></rect>' for x in range(30, int(w)-60, 150))
    o += bunting(w, 64)
    if planets:
        o += planet(w*0.12, 150, 22, "#F59E0B") + planet(w*0.88, 140, 18, "#60A5FA") + planet(w*0.78, 196, 14, "#F87171", ring=True)
    if banner:
        o += f'<rect x="{w/2-150}" y="{ty-205}" width="300" height="56" rx="10" fill="{INDIGO}" {S}></rect>' + T(w/2, ty-166, banner, 30, "#FFFFFF", 800, fam=DISP)
    return o

def stand_front(w, h, ty, label=None):
    o = front_table(w, h, ty)
    if label:
        o += T(w/2, ty+46, label, 24, "#FFFFFF", 800, fam=DISP, extra=f'letter-spacing="2" stroke="{INDIGO}" stroke-width="10" paint-order="stroke"')
    return o

def ncard(cx, cy, num, label="", fs=24, rot=0, col=None, w=None, fill="#FFFFFF"):
    """Sayı kartı. num düz metin; boşluklar bölük aralığı olarak kalır."""
    col = col or INK
    w = w or max(len(num)*fs*0.6+30, len(label)*7+24)
    hh = 64 if label else 46
    tr = f'transform="rotate({rot} {cx} {cy})"' if rot else ''
    o = f'<g {tr}><rect x="{cx-w/2}" y="{cy-hh/2}" width="{w}" height="{hh}" rx="8" fill="{fill}" {S}></rect>'
    if label:
        o += T(cx, cy-hh/2+18, label, 12.5, "#475569", 800)
        o += T(cx, cy+20, num, fs, col, 900)
    else:
        o += T(cx, cy+fs*0.36, num, fs, col, 900)
    return o + '</g>'

GROUP_COLS = {"MİLYARLAR": "#7C3AED", "MİLYONLAR": "#0F766E", "BİNLER": INDIGO, "BİRLER": ORANGE}

def btable(x, y, groups, cw=30, hh=24, rh=40, hi=(), empty=(), paper=True, sub=True, dfs=24):
    """Bölük tablosu. groups: soldan sağa [(bölük adı, rakamlar)], rakamlar ≤3 karakter,
    sağa yaslanır; "" = boş bölük. hi = turuncu vurgulanan bölük sıraları, empty = kesik çizgili bölükler."""
    gap = 8; gw = 3*cw
    W = len(groups)*gw + (len(groups)-1)*gap
    H = hh + (16 if sub else 0) + rh
    o = ''
    if paper:
        o += f'<rect x="{x-14}" y="{y-12}" width="{W+28}" height="{H+24}" rx="6" fill="#FFFDF5" {S}></rect>'
    for gi, (name, dg) in enumerate(groups):
        gx = x + gi*(gw+gap)
        c = GROUP_COLS.get(name, "#64748B")
        o += f'<rect x="{gx}" y="{y}" width="{gw}" height="{hh}" rx="4" fill="{c}" {S}></rect>'
        o += T(gx+gw/2, y+hh*0.7, name, min(12.5, gw/len(name)*1.3), "#FFFFFF", 900)
        yy = y + hh
        if sub:
            for k, l in enumerate("YOB"):
                o += T(gx+cw*k+cw/2, yy+12, l, 11, "#475569", 900)
            yy += 16
        ds = dg.rjust(3)
        for k in range(3):
            dash = ' stroke-dasharray="5 4"' if gi in empty else ''
            fill = "#F1F5F9" if gi in empty else "#FFFFFF"
            o += f'<rect x="{gx+cw*k}" y="{yy}" width="{cw}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="1.8"{dash}></rect>'
            if ds[k] != " ":
                o += T(gx+cw*k+cw/2, yy+rh/2+dfs*0.36, ds[k], dfs, ORANGE if gi in hi else INK, 900)
    return o

def calculator(x, y, disp, s=1.0):
    """Hesap makinesi; (x, y) sol üst köşe."""
    w, h = 150*s, 190*s
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s}" fill="#334155" {S}></rect>'
    o += f'<rect x="{x+10*s}" y="{y+12*s}" width="{w-20*s}" height="{40*s}" rx="{5*s}" fill="#D9F99D" {S}></rect>'
    fs = min(22*s, (w-34*s)/max(len(disp), 1)*1.75)
    o += T(x+w-16*s, y+12*s+28*s, disp, round(fs, 1), INK, 900, anchor="end", extra='font-variant-numeric="tabular-nums"')
    for r in range(4):
        for c in range(4):
            bx, by = x+16*s+c*31*s, y+66*s+r*29*s
            o += f'<rect x="{bx}" y="{by}" width="{24*s}" height="{21*s}" rx="{5*s}" fill="{ORANGE if c == 3 else "#E2E8F0"}" stroke="{INK}" stroke-width="1.4"></rect>'
    return o

def book(x, y, w, h, col="#9D174D", title=""):
    """Kapalı kalın kitap (ön yüz), (x, y) sol üst."""
    o = f'<rect x="{x+6}" y="{y+6}" width="{w}" height="{h}" rx="4" fill="#F5F0E6" {S}></rect>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{col}" {S}></rect><rect x="{x}" y="{y}" width="{w*0.12}" height="{h}" fill="#000" opacity=".18"></rect>'
    if title:
        o += f'<rect x="{x+w*0.2}" y="{y+h*0.2}" width="{w*0.7}" height="{h*0.22}" rx="3" fill="#FDE68A" {S}></rect>' + T(x+w*0.55, y+h*0.2+h*0.15, title, min(14, h*0.14), INK, 900)
    return o

def open_book(cx, cy, w, h, left_lines=(), right_lines=()):
    """Açık kitap; satırlar [(metin, renk)] ya da None = gri çizgi."""
    o = f'<path d="M{cx} {cy-h/2+6} Q{cx-w/4} {cy-h/2-8} {cx-w/2} {cy-h/2} L{cx-w/2} {cy+h/2} Q{cx-w/4} {cy+h/2-12} {cx} {cy+h/2} Z" fill="#FFFDF5" {S}></path>'
    o += f'<path d="M{cx} {cy-h/2+6} Q{cx+w/4} {cy-h/2-8} {cx+w/2} {cy-h/2} L{cx+w/2} {cy+h/2} Q{cx+w/4} {cy+h/2-12} {cx} {cy+h/2} Z" fill="#FFFDF5" {S}></path>'
    for side, lines in ((-1, left_lines), (1, right_lines)):
        for i, ln in enumerate(lines):
            yy = cy - h/2 + 26 + i*20
            if ln is None:
                o += f'<path d="M{cx+side*14} {yy} H{cx+side*(w/2-14)}" stroke="#CBD5E1" stroke-width="3" stroke-linecap="round"></path>'
            else:
                o += T(cx+side*w/4, yy+5, ln[0], 14, ln[1], 900)
    return o


# =====================================================================
# 5. sınıf · Tema 1 · Bölüm 2 için eklenenler
# =====================================================================
def paper(x, y, w, h, lines, fs=18, rot=0, lined=True, fill="#FFFFFF", pad=16, lh=1.55):
    """Kâğıt/defter sayfası. lines = [(metin, renk, kalın_mı)] ya da düz metin; sola yaslı."""
    tr = f'transform="rotate({rot} {x+w/2} {y+h/2})"' if rot else ''
    o = f'<g {tr}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" {S}></rect>'
    if lined:
        o += ''.join(f'<path d="M{x+6} {yy} H{x+w-6}" stroke="#DBEAFE" stroke-width="1.5"></path>' for yy in range(int(y+fs*lh+pad), int(y+h-4), int(fs*lh)))
        o += f'<path d="M{x+pad*0.7} {y+3} V{y+h-3}" stroke="#FCA5A5" stroke-width="1.5"></path>'
    yy = y + pad + fs
    for ln in lines:
        if isinstance(ln, str):
            ln = (ln, INK, False)
        t, col, bold = (list(ln) + [False])[:3]
        o += T(x+pad*1.3, yy, t, fs, col, 900 if bold else 700, anchor="start")
        yy += fs * lh
    return o + '</g>'

def two_cols(x, y, w, h, left, right, fs=17, lt="VERİLENLER", rt="İSTENEN"):
    """Defterde iki sütun: verilenler | istenen."""
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#FFFFFF" {S}></rect>'
    o += f'<path d="M{x+w*0.58} {y+8} V{y+h-8} M{x+8} {y+40} H{x+w-8}" stroke="{INK}" stroke-width="2"></path>'
    o += T(x+w*0.29, y+28, lt, 15, INDIGO, 900) + T(x+w*0.79, y+28, rt, 15, ORANGE, 900)
    for i, t in enumerate(left):
        o += T(x+14, y+66+i*fs*1.6, t, fs, INK, 800, anchor="start")
    for i, t in enumerate(right):
        o += T(x+w*0.58+12, y+66+i*fs*1.6, t, fs, ORANGE, 900, anchor="start")
    return o

def person(x, y, s=1, col=ORANGE):
    """Koltuk şeması için küçük insan simgesi (baş + gövde)."""
    return (f'<circle cx="{x}" cy="{y-5*s}" r="{4*s}" fill="{col}" stroke="{INK}" stroke-width="1.2"></circle>'
            f'<path d="M{x-6*s} {y+7*s} Q{x-6*s} {y} {x} {y} Q{x+6*s} {y} {x+6*s} {y+7*s} Z" fill="{col}" stroke="{INK}" stroke-width="1.2"></path>')

def seat_block(x, y, filled=16, cell=22, cols=4, rows=4, label=None, col=ORANGE):
    """Minibüs koltuk şeması: 4 x 4 = 16 koltuk, ilk 'filled' tanesi dolu."""
    w, h = cols*cell + 16, rows*cell + 30
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#FEF9C3" {S}></rect>'
    o += f'<rect x="{x+w-22}" y="{y+5}" width="14" height="12" rx="3" fill="#BFDBFE" stroke="{INK}" stroke-width="1.4"></rect>'
    for k in range(cols*rows):
        cx, cy = x + 8 + (k % cols)*cell, y + 22 + (k // cols)*cell
        o += f'<rect x="{cx+2}" y="{cy+2}" width="{cell-4}" height="{cell-4}" rx="3" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.3"></rect>'
        if k < filled:
            o += person(cx+cell/2, cy+cell/2+1, cell/22, col)
    if label:
        o += T(x+w/2, y+h+20, label, 15, INK, 900)
    return o

def division(x, y, a, b, q, r, fs=30, hi_r=True):
    """Bölme işlemi (Türkçe yazılış): sol üstte bölünen, sağda bölen, altında bölüm; solda çıkarma ve kalan."""
    cw = fs*0.62
    o = T(x, y, str(a), fs, INK, 900, anchor="end")
    o += f'<path d="M{x+10} {y-fs} V{y+fs*1.9} M{x+10} {y+10} H{x+10+cw*max(len(str(b)),len(str(q)))+22}" stroke="{INK}" stroke-width="2.6"></path>'
    o += T(x+20, y, str(b), fs, INK, 900, anchor="start") + T(x+20, y+fs+14, str(q), fs, INDIGO, 900, anchor="start")
    o += T(x, y+fs+10, f"−{b*q}", fs, INK, 800, anchor="end")
    o += f'<path d="M{x-cw*len(str(a))-14} {y+fs+20} H{x}" stroke="{INK}" stroke-width="2"></path>'
    o += T(x, y+2*fs+24, str(r), fs, ORANGE if hi_r else INK, 900, anchor="end")
    if hi_r:
        o += f'<circle cx="{x-cw*len(str(r))/2}" cy="{y+2*fs+24-fs*0.35}" r="{fs*0.62}" fill="none" stroke="{ORANGE}" stroke-width="2.6"></circle>'
    return o

def minibus(x, y, s=1.0, col="#FACC15", label=None):
    """Minibüs (yandan); (x, y) sol üst."""
    w, h = 190*s, 92*s
    o = f'<path d="M{x} {y+h-18*s} V{y+14*s} Q{x} {y} {x+14*s} {y} H{x+w-34*s} Q{x+w-10*s} {y} {x+w} {y+34*s} V{y+h-18*s} Z" fill="{col}" {S}></path>'
    for i in range(4):
        o += f'<rect x="{x+12*s+i*36*s}" y="{y+12*s}" width="{28*s}" height="{26*s}" rx="{4*s}" fill="#BFDBFE" stroke="{INK}" stroke-width="1.6"></rect>'
    o += f'<path d="M{x+w-30*s} {y+12*s} L{x+w-12*s} {y+12*s} L{x+w-4*s} {y+38*s} L{x+w-30*s} {y+38*s} Z" fill="#BFDBFE" stroke="{INK}" stroke-width="1.6"></path>'
    o += f'<rect x="{x}" y="{y+h-30*s}" width="{w}" height="{12*s}" fill="#FFFFFF" opacity=".55"></rect>'
    for wx in (x+38*s, x+w-40*s):
        o += f'<circle cx="{wx}" cy="{y+h-16*s}" r="{15*s}" fill="#334155" {S}></circle><circle cx="{wx}" cy="{y+h-16*s}" r="{6*s}" fill="#CBD5E1"></circle>'
    if label:
        o += f'<circle cx="{x+w*0.45}" cy="{y+h*0.62}" r="{16*s}" fill="#FFFFFF" {S}></circle>' + T(x+w*0.45, y+h*0.62+6*s, label, 17*s, INK, 900)
    return o

def school_front(w, h, gy):
    """Okul önü: gökyüzü, okul binası, kaldırım."""
    o = sky(w, h)
    o += f'<rect x="{w*0.05}" y="{gy-260}" width="{w*0.9}" height="260" fill="#FDE6C8" {S}></rect>'
    o += f'<rect x="{w*0.5-90}" y="{gy-250}" width="180" height="34" rx="6" fill="{INDIGO}" {S}></rect>' + T(w*0.5, gy-226, "ORTAOKULU", 20, "#FFFFFF", 800, fam=DISP)
    for i in range(int(w*0.9//90)):
        o += f'<rect x="{w*0.05+20+i*90}" y="{gy-200}" width="54" height="50" fill="#BFD7F0" {S}></rect>'
    o += f'<rect y="{gy}" width="{w}" height="{h-gy}" fill="#CBD5E1" {S}></rect><path d="M0 {gy+18} H{w}" stroke="#94A3B8" stroke-width="2"></path>'
    return o

def water_crate(x, y, n=12, s=1.0):
    """12'lik su kolisi (üstten görünüş), (x, y) sol üst."""
    cols, rows, c = 4, 3, 24*s
    o = f'<rect x="{x}" y="{y}" width="{cols*c+10*s}" height="{rows*c+10*s}" rx="4" fill="#E0F2FE" {S}></rect>'
    for k in range(min(n, cols*rows)):
        cx, cy = x + 5*s + (k % cols)*c + c/2, y + 5*s + (k // cols)*c + c/2
        o += f'<circle cx="{cx}" cy="{cy}" r="{9*s}" fill="#7DD3FC" stroke="{INK}" stroke-width="1.3"></circle><circle cx="{cx}" cy="{cy}" r="{4*s}" fill="#0284C7"></circle>'
    return o

def pogaca_tray(x, y, n=12, s=1.0):
    """12 yerlik poğaça tepsisi; n tane poğaça."""
    cols, rows, c = 4, 3, 26*s
    o = f'<rect x="{x}" y="{y}" width="{cols*c+12*s}" height="{rows*c+12*s}" rx="6" fill="#CBD5E1" {S}></rect>'
    for k in range(cols*rows):
        cx, cy = x + 6*s + (k % cols)*c + c/2, y + 6*s + (k // cols)*c + c/2
        if k < n:
            o += f'<ellipse cx="{cx}" cy="{cy}" rx="{10*s}" ry="{8*s}" fill="#E9B95C" stroke="{INK}" stroke-width="1.3"></ellipse><path d="M{cx-5*s} {cy-2*s} Q{cx} {cy-6*s} {cx+5*s} {cy-2*s}" stroke="#B97A2E" stroke-width="1.4" fill="none"></path>'
        else:
            o += f'<ellipse cx="{cx}" cy="{cy}" rx="{10*s}" ry="{8*s}" fill="none" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="3 3"></ellipse>'
    return o

def cinema_rows(x, y, rows, per_row, n, cw=40, rh=34, lab="#475569"):
    """Sinema koltukları: her sırada per_row koltuk, ilk n tanesi dolu."""
    o = ''
    for r in range(rows):
        o += T(x-10, y+r*rh+rh*0.62, f"{r+1}. sıra", 14, lab, 900, anchor="end")
        for c in range(per_row):
            k = r*per_row + c
            cx, cy = x + c*cw, y + r*rh
            o += f'<path d="M{cx+3} {cy+rh-6} V{cy+8} Q{cx+3} {cy+3} {cx+8} {cy+3} H{cx+cw-8} Q{cx+cw-3} {cy+3} {cx+cw-3} {cy+8} V{cy+rh-6} Z" fill="{"#C7D2FE" if k < n else "#FFFFFF"}" stroke="{INK}" stroke-width="1.5"></path>'
            if k < n:
                o += person(cx+cw/2, cy+rh/2+2, 1.0, ORANGE if k == n-1 and n % per_row else INDIGO)
    return o


def col_add(xr, y, nums, result, fs=24, op="+", gap=1.35):
    """Alt alta işlem: sayılar sağa yaslı, son satırın solunda işlem işareti, çizgi, sonuç turuncu.
    xr = sağ kenar, y = ilk satırın taban çizgisi."""
    o = ''
    lh = fs * gap
    width = max(len(n) for n in nums + [result]) * fs * 0.62
    for i, n in enumerate(nums):
        o += T(xr, y + i*lh, n, fs, INK, 900, anchor="end", extra='font-variant-numeric="tabular-nums"')
    o += T(xr - width - fs*0.5, y + (len(nums)-1)*lh, op, fs, INK, 900, anchor="end")
    ly = y + (len(nums)-1)*lh + fs*0.42
    o += f'<path d="M{xr - width - fs*0.9} {ly} H{xr+4}" stroke="{INK}" stroke-width="2.4"></path>'
    o += T(xr, y + len(nums)*lh + fs*0.15, result, fs, ORANGE, 900, anchor="end", extra='font-variant-numeric="tabular-nums"')
    return o
