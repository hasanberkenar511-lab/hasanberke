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
            tails += tail(b, bh, b["to"])
        bh_html += f'<div class="bub" data-k="{key}" style="left: {b["x"]}px; top: {b["y"]}px; width: {b["w"]}px">{b["t"]}</div>'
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

def who(c):
    return (c[1], c[2], c[3])

DEFS = f'''<pattern id="tiles" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#FFF8EE"></rect><path d="M0 0.5 H22 M0.5 0 V22" stroke="#E8D3B5" stroke-width="1.5"></path></pattern>
{char_symbols()}'''

def page(fname, title, chapter, pnum, panels_html, extra_top=""):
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
<span style="font-weight: 900; letter-spacing: 2px; color: {INDIGO}">KERMESTEKİ KESİRLER</span>
<span style="font-weight: 700; color: #475569">{chapter}</span>
</div>
{extra_top}
{panels_html}
<div style="position: absolute; left: 40px; right: 40px; bottom: 12px; height: 28px; display: flex; justify-content: space-between; align-items: center; font-size: 14px; font-weight: 700; color: #475569">
<span>TYMM · Matematik 5 · MAT.5.1.3</span>
<span style="width: 28px; height: 28px; border-radius: 50%; background: {INK}; color: #fff; display: flex; align-items: center; justify-content: center; font-weight: 900; font-size: 13px">{pnum}</span>
<span>Kesirleri farklı biçimlerde temsil etme</span>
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
