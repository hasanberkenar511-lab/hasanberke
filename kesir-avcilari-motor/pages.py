import os
BASE = os.path.dirname(os.path.abspath(__file__))
from build import *

OUT = os.path.join(BASE, "cikti", "tuval") + os.sep
RED = "#DC2626"; PINK = "#FECACA"; TEAL = "#0F766E"

def wood(w, h):
    o = f'<rect width="{w}" height="{h}" fill="#F1DDBD"></rect>'
    o += ''.join(f'<path d="M0 {y} Q{w/3} {y-8} {w/2} {y+4} T{w} {y-2}" fill="none" stroke="#E2C59A" stroke-width="2"></path>' for y in range(30, int(h), 46))
    return o

def notebook(w, h):
    o = f'<rect width="{w}" height="{h}" fill="#FFFDF5"></rect>'
    o += ''.join(f'<path d="M{x} 0 V{h}" stroke="#E0E7FF" stroke-width="1"></path>' for x in range(0, int(w), 24))
    o += ''.join(f'<path d="M0 {y} H{w}" stroke="#E0E7FF" stroke-width="1"></path>' for y in range(0, int(h), 24))
    return o

def sfx(x, y, text, size=40, rot=-10, fill=ORANGE):
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="{DISP}" font-weight="800" font-size="{size}" '
            f'fill="{fill}" stroke="{INK}" stroke-width="5" paint-order="stroke" stroke-linejoin="round">{text}</text>')

# =================== SAYFA 1 ===================
def page1():
    P = []
    # 1 — açılış karesi
    w, h = 820, 470
    el = char("elif", 210, 250, 1.55, "happy", 1, "point")
    de = char("deniz", 690, 236, 1.55, "talk", -1, "down")
    sc = yard(w, h, 400)
    sc += f'<rect x="400" y="330" width="12" height="90" fill="#8A5A34" {S}></rect><rect x="528" y="330" width="12" height="90" fill="#8A5A34" {S}></rect>'
    sc += f'<rect x="366" y="206" width="208" height="136" rx="6" fill="#D9A066" {S}></rect><rect x="382" y="220" width="176" height="108" fill="#FFFFFF" {S}></rect>'
    sc += f'<circle cx="470" cy="222" r="5" fill="{RED}" {S}></circle>'
    sc += T(470, 262, "KERMES", 32, ORANGE, 800, fam=DISP) + T(470, 288, "Cuma · 10.00", 16, INK, 800) + T(470, 311, "Kütüphane yararına", 14, INDIGO, 800)
    sc += el[0] + de[0]
    title = (f'<div style="position: absolute; left: 22px; top: 14px; display: flex; flex-direction: column; align-items: flex-start; gap: 6px">'
             f'<h1 style="margin: 0; font-family: {DISP}; font-weight: 800; font-size: 60px; line-height: 1; color: {ORANGE}; text-shadow: 3px 3px 0 {INK}; letter-spacing: 0.5px">Kermesteki Kesirler</h1>'
             f'<span style="background: {INDIGO}; color: #fff; font-weight: 900; font-size: 14px; padding: 4px 12px; border-radius: 999px; border: 2px solid {INK}">Bölüm 1 · Tepsi bölünüyor</span></div>')
    P.append(panel("p1", 40, 40, w, h, sc, [
        b("Nenemin ıspanaklı böreğini kermese götürelim!", 40, 146, 250, who(el)),
        b("Olur, ama birazı evde kalsın. Nenem de yesin!", 560, 108, 230, who(de)),
    ], cap=("bl", "Pazartesi sabahı, okul bahçesindeki panoda yeni bir duyuru var."), extra_html=title, num=1))

    # 2 — mutfak, tepsi
    w, h = 403, 360
    ne = char("nene", 335, 62, 1.3, "talk", -1, "point", flip=True)
    el = char("elif", 62, 150, 1.2, "happy", 1, "down")
    sc = kitchen(w, h, 262) + ne[0] + el[0] + counter(w, h, 262) + tray_persp(190, 222, 112, 140, 266)
    P.append(panel("p2", 40, 524, w, h, sc, [
        b("Tepsiyi 4 eş parçaya kestim. Bak, hepsi aynı büyüklükte!", 112, 40, 168, who(ne)),
        b("Mmm, ne güzel kokuyor!", 8, 52, 108, who(el)),
    ], cap=("tl", "O akşam, nenenin mutfağında…"), tag="<b>Bütün</b> = 4 eş parça", num=2))

    # 3 — tepsi yakın plan
    w, h = 403, 360
    el = char("elif", 338, 150, 1.15, "talk", -1, "point", flip=True)
    sc = wood(w, h)
    x0, y0, s = 34, 92, 206
    sc += f'<rect x="{x0-10}" y="{y0-10}" width="{s+20}" height="{s+20}" rx="12" fill="#CBD5E1" {S}></rect>'
    q = (s - 6) / 2
    for i, (dx, dy) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]):
        qx, qy = x0 + dx*(q+6), y0 + dy*(q+6)
        if i < 3:
            sc += f'<rect x="{qx}" y="{qy}" width="{q}" height="{q}" rx="5" fill="{ORANGE_L}" {S}></rect>'
            sc += f'<path d="M{qx+q/2} {qy} V{qy+q} M{qx} {qy+q/2} H{qx+q}" stroke="{RED}" stroke-width="3"></path><circle cx="{qx+q/2}" cy="{qy+q/2}" r="7" fill="{RED}" {S}></circle>'
            sc += T(qx+q/2, qy+34, "1/4", 22, INK, 900) + T(qx+q/2, qy+q-12, "kermes", 12, INK, 800)
        else:
            sc += f'<rect x="{qx}" y="{qy}" width="{q}" height="{q}" rx="5" fill="#E9B95C" {S}></rect>'
            sc += ''.join(f'<circle cx="{qx+a}" cy="{qy+c}" r="2.6" fill="#B97A2E"></circle>' for a, c in [(20, 60), (70, 24), (76, 72), (30, 22)])
            sc += T(qx+q/2, qy+34, "1/4", 22, INK, 900) + T(qx+q/2, qy+q-12, "ev", 12, INK, 800)
    sc += el[0]
    P.append(panel("p3", 457, 524, w, h, sc, [
        b("Her dilim <b>1/4</b>. Kermese 3 dilim gidiyor, yani <b>3/4</b>!", 152, 12, 240, who(el)),
    ], tag="<b>Alan modeli:</b> 3 tane 1/4 → 3/4", num=3))

    # 4 — Can geliyor
    w, h = 820, 326
    ca = char("can", 150, 92, 1.3, "surprised", 1, "wave")
    el = char("elif", 650, 58, 1.45, "talk", -1, "hold")
    sc = kitchen(w, h, 250, window_x=330) + ca[0] + el[0] + counter(w, h, 250)
    sc += f'<rect x="572" y="186" width="156" height="100" rx="8" fill="#FFFFFF" {S} transform="rotate(-3 650 236)"></rect>'
    sc += T(650, 236, "3/4", 46, ORANGE, 800, fam=DISP, extra='transform="rotate(-3 650 236)"') + T(650, 270, "dörtte üç", 20, INK, 900, extra='transform="rotate(-3 650 236)"')
    P.append(panel("p4", 40, 898, w, h, sc, [
        b("“Dörtte üç” ne demek ki?", 206, 48, 150, who(ca)),
        b("Böyle okunur. Yazılışı <b>3/4</b>: 4 eş parçadan 3'ü!", 362, 30, 222, who(el)),
    ], cap=("tl", "Kapı açıldı, küçük Can içeri daldı."),
       tag="<b>Söz:</b> dörtte üç · <b>Sembol:</b> 3/4 · <b>Payda 4:</b> eş parça sayısı · <b>Pay 3:</b> alınan parça", num=4))
    return "".join(P)

# =================== SAYFA 2 ===================
def page2():
    P = []
    # 5
    w, h = 340, 360
    ne = char("nene", 85, 120, 1.25, "happy", 1, "hold")
    de = char("deniz", 262, 128, 1.25, "talk", -1, "hold")
    sc = kitchen(w, h, 300) + ne[0] + de[0] + counter(w, h, 300)
    sc += f'<rect x="84" y="276" width="180" height="13" fill="{RED}" {S}></rect>'
    sc += f'<path d="M92 262 H256 M92 262 l8 -5 M92 262 l8 5 M256 262 l-8 -5 M256 262 l-8 5" stroke="{INK}" stroke-width="2.2" fill="none"></path>'
    sc += f'<rect x="138" y="246" width="72" height="24" rx="12" fill="#FFFFFF" {S}></rect>' + T(174, 263, "1 metre", 14, INK, 900)
    P.append(panel("p5", 40, 40, w, h, sc, [
        b("Bu kurdele tam <b>1 metre</b>.", 10, 14, 150, who(ne)),
        b("Paketi sarmaya <b>3/4</b> metresi yetiyor.", 172, 34, 158, who(de)),
    ], cap=("bl", "Börek paketine kurdele lazım."), num=5))

    # 6
    w, h = 466, 360
    el = char("elif", 404, 196, 1.05, "happy", -1, "point", flip=True)
    sc = wood(w, h)
    sc += ribbon_line(40, 330, 236, 4, 3, RED, PINK, {0: "0", 1: "1/4", 2: "2/4", 3: "*3/4", 4: "1"}, 18)
    sc += f'<path d="M257.5 168 V222" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="6 4"></path>'
    sc += scissors(257.5, 150, 1.15) + sfx(160, 160, "ŞAK!", 42, -12)
    sc += el[0]
    P.append(panel("p6", 394, 40, w, h, sc, [
        b("0 ile 1 arasını 4 eş parçaya böldüm. 3. çizgiden keselim!", 196, 12, 260, who(el)),
    ], tag="<b>Sayı doğrusu:</b> 3/4 = 0'dan üç tane 1/4'lük adım", num=6))

    # 7
    w, h = 820, 400
    ca = char("can", 200, 112, 1.45, "proud", 1, "hold")
    de = char("deniz", 650, 112, 1.5, "think", -1, "down")
    sc = kitchen(w, h, 330, window_x=420) + ca[0] + de[0] + counter(w, h, 330)
    for i in range(8):
        sc += f'<rect x="{70+i*40}" y="290" width="40" height="18" fill="{INDIGO if i < 6 else INDIGO_L}" stroke="{INK}" stroke-width="1.8"></rect>'
        sc += f'<circle cx="{90+i*40}" cy="274" r="10" fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"></circle>' + T(90+i*40, 279, str(i+1), 12, INK, 900)
    sc += f'<rect x="398" y="282" width="62" height="34" rx="8" fill="#FFFFFF" {S}></rect>' + T(429, 307, "6/8", 22, INDIGO, 900)
    P.append(panel("p7", 40, 414, w, h, sc, [
        b("Ben 8 eş parçaya böldüm, 6'sını aldım. 6, 3'ten büyük; benimki daha uzun!", 292, 40, 270, who(ca)),
        b("Emin misin? Gel, yan yana koyalım.", 586, 18, 210, who(de)),
    ], cap=("tl", "Ertesi gün Can da kendi kurdelesini kesti."), num=7))

    # 8
    w, h = 820, 396
    el = char("elif", 96, 176, 1.3, "happy", 1, "point")
    ca = char("can", 784, 282, 0.9, "surprised", -1, "down")
    sc = notebook(w, h)
    sc += ribbon_line(214, 734, 176, 4, 3, RED, PINK, {0: "0", 1: "1/4", 2: "2/4", 3: "*3/4", 4: "1"}, 18)
    sc += ribbon_line(214, 734, 300, 8, 6, INDIGO, INDIGO_L, {0: "0", 2: "2/8", 4: "4/8", 6: "*6/8", 8: "1"}, 18)
    sc += f'<path d="M604 120 V336" stroke="{ORANGE}" stroke-width="3.2" stroke-dasharray="8 6"></path>'
    sc += f'<circle cx="604" cy="112" r="14" fill="{ORANGE}" {S}></circle>' + T(604, 118, "=", 20, "#FFFFFF", 900)
    sc += el[0] + ca[0]
    P.append(panel("p8", 40, 828, w, h, sc, [
        b("Bak! İkisi de aynı yerde bitiyor: <b>3/4 = 6/8</b>", 16, 16, 330, who(el)),
        b("Vay canına!", 650, 214, 118, who(ca)),
    ], tag="<b>Denk kesirler:</b> 3/4'ün payı ve paydası 2 ile çarpılınca 6/8 olur. Parçalar küçüldü, uzunluk aynı kaldı.", num=8))
    return "".join(P)

# =================== SAYFA 3 ===================
def page3():
    P = []
    # 9
    w, h = 820, 380
    de = char("deniz", 140, 92, 1.5, "talk", 1, "down")
    el = char("elif", 690, 92, 1.5, "happy", -1, "down")
    sc = fair(w, h, 300) + de[0] + el[0] + front_table(w, h, 300)
    sc += f'<path d="M300 168 L320 120 L500 120 L520 168 Z" fill="#C08552" {S}></path>'
    sc += f'<rect x="300" y="166" width="220" height="134" rx="6" fill="#B07A4A" {S}></rect><rect x="310" y="174" width="200" height="118" fill="#F7E7CF" {S}></rect>'
    k = 0
    for r in range(3):
        for c in range(4):
            x, y = 335 + c*50, 194 + r*39
            sc += cup(x, y, 16) if k < 9 else cookie(x, y, 16)
            k += 1
    P.append(panel("p9", 40, 40, w, h, sc, [
        b("12 kurabiyenin 9'u satıldı bile!", 220, 74, 200, who(de)),
        b("Yani satılan kısım <b>9/12</b>.", 436, 74, 190, who(el)),
    ], cap=("tl", "Cuma sabahı kermes başladı!"), tag="<b>Çokluk modeli:</b> 12 kurabiyenin 9'u → 9/12", num=9))

    # 10
    w, h = 403, 420
    sc = notebook(w, h)
    bx, by, bw, bhh = 92, 100, 206, 290
    sc += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bhh}" rx="8" fill="#B07A4A" {S}></rect><rect x="{bx+10}" y="{by+10}" width="{bw-20}" height="{bhh-20}" fill="#F7E7CF" {S}></rect>'
    rh = (bhh - 20) / 4
    for r in range(4):
        cy = by + 10 + rh*r + rh/2
        if r < 3:
            sc += f'<rect x="{bx+16}" y="{cy-rh/2+5}" width="{bw-32}" height="{rh-10}" rx="26" fill="#FFEDD5" stroke="{ORANGE}" stroke-width="3"></rect>'
        for c in range(3):
            x = bx + 10 + (bw-20)/3*c + (bw-20)/6
            sc += cup(x, cy, 21) if r < 3 else cookie(x, cy, 21)
        sc += T(bx-8, cy+5, f"{r+1}. grup", 13, INK, 900, anchor="end")
    sc += f'<path d="M{bx+bw+8} {by+14} Q{bx+bw+20} {by+14} {bx+bw+20} {by+40} L{bx+bw+20} {by+105} L{bx+bw+28} {by+113} L{bx+bw+20} {by+121} L{bx+bw+20} {by+186} Q{bx+bw+20} {by+212} {bx+bw+8} {by+212}" fill="none" stroke="{ORANGE}" stroke-width="3"></path>'
    sc += T(bx+bw+32, by+118, "satıldı", 15, ORANGE, 900, anchor="start") + T(bx+bw+32, by+10+rh*3.5+5, "kaldı", 15, INK, 900, anchor="start")
    P.append(panel("p10", 40, 434, w, h, sc, [
        b("3'erli gruplarsam 4 grup olur. 3 grubu satılmış: yine <b>3/4</b>!", 12, 12, 300, ((403, 60), None, 0)),
    ], tag="<b>Denk kesir:</b> 9/12 → pay ve payda ÷ 3 → 3/4", num=10))

    # 11
    w, h = 403, 420
    de = char("deniz", 58, 172, 1.1, "talk", 1, "down")
    ca = char("can", 350, 178, 1.05, "happy", -1, "wave", flip=True)
    sc = fair(w, h, 330) + de[0] + ca[0] + front_table(w, h, 330)
    for i, (x, f, lab) in enumerate([(120, 1, "1 tam"), (186, 1, "1 tam"), (252, 0.5, "*1/2")]):
        sc += pitcher(x, 330, 46, 96, f)
        sc += T(x+23, 222, lab.strip("*"), 15, ORANGE if lab.startswith("*") else INK, 900)
    P.append(panel("p11", 457, 434, w, h, sc, [
        b("Yarım yarım sayayım: 1, 2, 3, 4, 5 yarım… <b>5/2</b> sürahi!", 190, 74, 204, who(ca)),
        b("Yani <b>2 tam 1/2</b> sürahi!", 10, 96, 168, who(de)),
    ], cap=("tl", "Limonata köşesi"), tag="<b>Bileşik kesir</b> 5/2 = <b>tam sayılı kesir</b> 2 1/2", num=11))

    # 12
    w, h = 820, 356
    ay = char("ayse", 150, 74, 1.5, "happy", 1, "point")
    ca = char("can", 420, 150, 1.15, "proud", 0, "down")
    el = char("elif", 562, 96, 1.4, "happy", -1, "wave")
    de = char("deniz", 704, 104, 1.4, "happy", -1, "down")
    sc = fair(w, h, 292) + ay[0] + ca[0] + el[0] + de[0] + front_table(w, h, 292)
    sc += f'<rect x="262" y="270" width="70" height="22" rx="4" fill="{ORANGE_L}" {S}></rect><path d="M297 270 V292" stroke="{RED}" stroke-width="2.5"></path>'
    sc += cookie(356, 280, 12) + cookie(382, 282, 12) + pitcher(460, 292, 28, 48, 0.7)
    P.append(panel("p12", 40, 868, w, h, sc, [
        b("Bugün kaç farklı yerde kesir gördünüz?", 252, 22, 230, who(ay)),
        b("Börekte, kurdelede, kurabiyede, limonatada… Her yerde!", 498, 16, 300, who(el)),
    ], cap=("tl", "Ayşe Öğretmen kermese uğradı."), num=12))
    return "".join(P)

# =================== SAYFA 4 ===================
def page4():
    P = []
    # 13
    w, h = 470, 840
    de = char("deniz", 118, 604, 1.55, "happy", 1, "point")
    el = char("elif", 362, 624, 1.55, "talk", -1, "down")
    sc = f'<rect width="{w}" height="{h}" fill="#E0E7FF"></rect><rect y="{h-120}" width="{w}" height="120" fill="#C7D2FE"></rect>'
    px0, py0, pw, ph = 40, 74, 390, 470
    sc += f'<rect x="{px0+6}" y="{py0+6}" width="{pw}" height="{ph}" fill="#A5B4FC"></rect><rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" fill="#FFFFFF" {S}></rect>'
    sc += f'<rect x="{px0}" y="{py0}" width="{pw}" height="52" fill="{INDIGO}" {S}></rect>' + T(px0+pw/2, py0+37, "3/4'ÜN HALLERİ", 30, "#FFFFFF", 800, fam=DISP)
    sc += ''.join(f'<rect x="{x-22}" y="{y-9}" width="44" height="18" fill="#FDE68A" opacity=".85" transform="rotate({r} {x} {y})"></rect>' for x, y, r in [(px0+8, py0+4, -35), (px0+pw-8, py0+4, 35)])
    mx, my = px0 + pw/2, py0 + 52 + (ph-52)/2
    sc += f'<path d="M{mx} {py0+52} V{py0+ph} M{px0} {my} H{px0+pw}" stroke="{INK}" stroke-width="1.8" stroke-dasharray="6 5"></path>'
    qx, qy = px0 + pw/4, py0 + 52 + (ph-52)/4
    for i, (dx, dy) in enumerate([(-1, -1), (0, -1), (-1, 0), (0, 0)]):
        sc += f'<rect x="{qx+dx*56}" y="{qy-22+dy*56}" width="56" height="56" fill="{ORANGE if i < 3 else "#FFFFFF"}" {S}></rect>'
    sc += T(qx, my-20, "model", 15, "#475569", 800)
    sc += ribbon_line(mx+22, px0+pw-22, qy+12, 4, 3, RED, PINK, {0: "0", 3: "*3/4", 4: "1"}, 15, thick=12)
    sc += T(mx+pw/4, my-20, "sayı doğrusu", 15, "#475569", 800)
    sc += T(qx, my+105, "dörtte üç", 34, TEAL, 800, fam=DISP) + T(qx, py0+ph-18, "söz", 15, "#475569", 800)
    sc += T(mx+pw/4, my+96, "3/4", 54, ORANGE, 800, fam=DISP) + T(mx+pw/4, my+132, "= 6/8 = 9/12", 20, INK, 900) + T(mx+pw/4, py0+ph-18, "sembol", 15, "#475569", 800)
    sc += de[0] + el[0]
    P.append(panel("p13", 40, 40, w, h, sc, [
        b("Dört farklı görünüş, ama hepsi aynı büyüklük!", 176, 552, 270, who(de)),
    ], cap=("tl", "Kermesten sonra sınıfta bir poster hazırladılar."),
       tag="<b>Aynı kesir, dört gösterim:</b> model · sayı doğrusu · söz · sembol", num=13))

    # 14
    w, h = 336, 413
    ca = char("can", 66, 264, 1.0, "think", 1, "down")
    el = char("elif", 272, 264, 1.0, "talk", -1, "down")
    sc = f'<rect width="{w}" height="{h}" fill="#EEF2FF"></rect>'
    for i, x in enumerate([22, 124, 226]):
        sc += f'<rect x="{x}" y="26" width="88" height="42" rx="6" fill="{ORANGE}" {S}></rect>' + T(x+44, 54, "1/4", 20, "#FFFFFF", 900)
    sc += T(117, 55, "+", 22, INK, 900) + T(219, 55, "+", 22, INK, 900)
    sc += f'<path d="M168 76 V96 M160 88 L168 98 L176 88" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"></path>'
    sc += ''.join(f'<rect x="{48+i*60}" y="104" width="60" height="44" fill="{ORANGE if i < 3 else "#FFFFFF"}" {S}></rect>' for i in range(4))
    sc += T(138, 133, "3/4", 22, "#FFFFFF", 900)
    sc += ca[0] + el[0]
    P.append(panel("p14", 524, 40, w, h, sc, [
        b("Peki 1/4 neden bu kadar önemli?", 8, 162, 156, who(ca)),
        b("Hepsi ondan oluşur: <b>3/4</b> = üç tane <b>1/4</b>!", 172, 158, 156, who(el)),
    ], tag="<b>Genelleme:</b> Kesirler birim kesirden türetilir.", num=14))

    # 15
    w, h = 336, 413
    ne = char("nene", 44, 214, 1.1, "happy", 1, "point")
    de = char("deniz", 298, 224, 1.05, "proud", -1, "down")
    sc = f'<rect width="{w}" height="{h}" fill="#EEE7DC"></rect><rect y="372" width="{w}" height="41" fill="#C9A77E" {S}></rect>'
    sx, sy, sw, shh = 92, 120, 152, 252
    sc += f'<rect x="{sx}" y="{sy}" width="{sw}" height="{shh}" rx="4" fill="#8A5A34" {S}></rect>'
    rh = (shh - 12) / 4
    cols = [RED, INDIGO, "#FACC15", TEAL, ORANGE, "#7C3AED"]
    for r in range(4):
        yy = sy + 6 + r*rh
        sc += f'<rect x="{sx+8}" y="{yy}" width="{sw-16}" height="{rh-6}" fill="#F7EFE2" {S}></rect>'
        if r < 3:
            x = sx + 11
            for k in range(8):
                bw_ = 14 + (k*7 % 5)
                bh_ = rh - 14 - (k*5 % 9)
                sc += f'<rect x="{x}" y="{yy+rh-6-bh_}" width="{bw_}" height="{bh_}" fill="{cols[(k+r) % 6]}" stroke="{INK}" stroke-width="1.6"></rect>'
                x += bw_ + 1.5
        else:
            sc += T(sx+sw/2, yy+rh/2+2, "boş · 1/4", 15, ORANGE, 900)
    sc += T(sx+sw+14, sy+rh*1.5+6, "3/4", 16, INK, 900, anchor="start") if False else ""
    sc += ne[0] + de[0]
    P.append(panel("p15", 524, 467, w, h, sc, [
        b("Aferin! Rafın <b>3/4</b>'ü yeni kitaplarla doldu.", 8, 10, 172, who(ne)),
        b("Kalan <b>1/4</b> için bir kermes daha!", 186, 26, 142, who(de)),
    ], cap=("bl", "Bir hafta sonra, okul kütüphanesi."), num=15))

    # 16
    w, h = 820, 330
    el = char("elif", 622, 100, 1.05, "happy", 1, "wave")
    ca = char("can", 706, 152, 0.9, "happy", 0, "wave")
    de = char("deniz", 786, 104, 1.05, "happy", -1, "wave", flip=True)
    sc = f'<rect width="{w}" height="{h}" fill="#FFF7ED"></rect>'
    sc += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".35"></circle>' for x, y, r, c in [(600, 60, 30, ORANGE_L), (760, 40, 22, INDIGO_L), (700, 300, 40, ORANGE_L)])
    sc += el[0] + ca[0] + de[0]
    box = lambda lab, col: (f'<div style="flex: 1; height: 118px; border: 2.5px dashed {col}; border-radius: 12px; background: #fff; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 8px; font-weight: 900; font-size: 14px; color: {INK}">{lab}</div>')
    act = (f'<div style="position: absolute; left: 22px; top: 16px; width: 540px; display: flex; flex-direction: column; gap: 10px">'
           f'<h2 style="margin: 0; font-family: {DISP}; font-weight: 800; font-size: 34px; line-height: 1; color: {ORANGE}; text-shadow: 2px 2px 0 {INK}">Sıra sende, kesir avcısı!</h2>'
           f'<p style="margin: 0; font-size: 15px; font-weight: 700; line-height: 1.35">Evinde bir kesir bul: pizza dilimleri, bir çikolata, bir şerit ya da bir kutu kalem. Aynı kesri üç farklı biçimde göster.</p>'
           f'<div style="display: flex; gap: 10px">{box("Model çiz", ORANGE)}{box("Sayı doğrusunda göster", TEAL)}{box("Söz ve sembolle yaz", INDIGO)}</div>'
           f'<p style="margin: 0; font-size: 13.5px; font-weight: 800; color: {INDIGO}">Bonus: Bulduğun kesre denk bir kesir daha yaz!</p></div>')
    P.append(panel("p16", 40, 894, w, h, sc, [], extra_html=act, num=16))
    return "".join(P)

pages = [
    ("Main.dc.html", "Sayfa 1 · Tepsi bölünüyor", "Bölüm 1 · Tepsi bölünüyor", 1, page1),
    ("Sayfa2.dc.html", "Sayfa 2 · Kurdele ve sayı doğrusu", "Bölüm 2 · Kurdele ve sayı doğrusu", 2, page2),
    ("Sayfa3.dc.html", "Sayfa 3 · Kermes masası", "Bölüm 3 · Kermes masası", 3, page3),
    ("Sayfa4.dc.html", "Sayfa 4 · Aynı kesir, dört gösterim", "Bölüm 4 · Aynı kesir, dört gösterim", 4, page4),
]
for fn, title, chap, n, f in pages:
    open(OUT + fn, "w").write(page(fn, title, chap, n, f()))
print("ok")
