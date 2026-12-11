# 5. sınıf · Tema 1 · Bölüm 2 — Gezi Planlama Ekibi (MAT.5.1.2), 32 kare / 8 sayfa
import os, re as _re
BASE = os.path.dirname(os.path.abspath(__file__))
from build import *

SUB = "5-1-2-gezi-planlama"
OUT = os.path.join(BASE, "cikti", "tuval", SUB) + os.sep
os.makedirs(OUT, exist_ok=True)
META = dict(series="GEZİ PLANLAMA EKİBİ", code="MAT.5.1.2", footer="Doğal sayılarla problem çözme", grade=5)

_b = b
def b(t, *a, **k):
    # sayıların bölük aralıkları ve "× 3" gibi parçalar satır sonunda bölünmesin
    t = _re.sub(r"(?<=\d) (?=\d)", "&nbsp;", t)
    t = _re.sub(r" ([×÷=+−]) ", r"&nbsp;\1 ", t)
    return _b(t, *a, **k)

def wood(w, h):
    o = f'<rect width="{w}" height="{h}" fill="#F1DDBD"></rect>'
    o += ''.join(f'<path d="M0 {y} Q{w/3} {y-8} {w/2} {y+4} T{w} {y-2}" fill="none" stroke="#E2C59A" stroke-width="2"></path>' for y in range(30, int(h), 46))
    return o

def desk(w, h, ty):
    return f'<rect y="{ty}" width="{w}" height="12" fill="#8A5A34" {S}></rect><rect y="{ty+12}" width="{w}" height="{h-ty}" fill="#C9A77E" {S}></rect>'

def back_head(cx, top, s, hair="#3B2314", shirt="#60A5FA"):
    return (f'<path d="M{cx-46*s} {top+150*s} Q{cx-44*s} {top+78*s} {cx} {top+76*s} Q{cx+44*s} {top+78*s} {cx+46*s} {top+150*s} Z" fill="{shirt}" {S}></path>'
            f'<circle cx="{cx}" cy="{top+40*s}" r="{36*s}" fill="{hair}" {S}></circle>'
            f'<circle cx="{cx-36*s}" cy="{top+44*s}" r="{7*s}" fill="#E8B48F" {S}></circle><circle cx="{cx+36*s}" cy="{top+44*s}" r="{7*s}" fill="#E8B48F" {S}></circle>')

def tea_tray(cx, cy):
    o = f'<ellipse cx="{cx}" cy="{cy}" rx="60" ry="14" fill="#CBD5E1" {S}></ellipse>'
    for dx in (-30, 0, 30):
        o += f'<path d="M{cx+dx-9} {cy-26} L{cx+dx+9} {cy-26} L{cx+dx+6} {cy-6} L{cx+dx-6} {cy-6} Z" fill="#FECACA" stroke="{INK}" stroke-width="1.6"></path><path d="M{cx+dx-8} {cy-20} H{cx+dx+8}" stroke="#B91C1C" stroke-width="3"></path>'
    return o

def folder(x, y, w=90, h=66, rot=0):
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#FDBA74" {S}></rect>'
            f'<rect x="{x+8}" y="{y-8}" width="{w*0.4}" height="12" rx="3" fill="#FDBA74" {S}></rect>' + T(x+w/2, y+h/2+6, "GEZİ", 16, INK, 900) + '</g>')

# =================== SAYFA 1 · Bağlam ve soru ===================
def page1():
    P = []
    w, h = 820, 470
    ay = char("ayse", 350, 222, 1.45, "talk", 1, "point")
    el = char("elif", 100, 244, 1.38, "happy", 1, "down")
    de = char("deniz", 214, 252, 1.38, "happy", 1, "down")
    sc = classroom(w, h, board=["BİLİM MÜZESİ", "GEZİSİ", "5-B"], fy=420, box=(452, 176, 340, 196), window=False, bfs=34)
    sc += ay[0] + el[0] + de[0]
    title = (f'<div style="position: absolute; left: 22px; top: 14px; display: flex; flex-direction: column; align-items: flex-start; gap: 6px">'
             f'<h1 style="margin: 0; font-family: {DISP}; font-weight: 800; font-size: 60px; line-height: 1; color: {ORANGE}; text-shadow: 3px 3px 0 {INK}; letter-spacing: 0.5px">Gezi Planlama Ekibi</h1>'
             f'<span style="background: {INDIGO}; color: #fff; font-weight: 900; font-size: 17px; padding: 4px 12px; border-radius: 999px; border: 2px solid {INK}">Bölüm 2 · Bilim müzesine gidiyoruz</span></div>')
    P.append(panel("g1", 40, 40, w, h, sc, [
        b("Sınıfımız bilim müzesine gidiyor!", 600, 22, 210, who(ay)),
    ], cap=("bl", "Şenlikten bir hafta sonra güzel bir haber geldi."), extra_html=title, num=1))

    w, h = 403, 360
    el = char("elif", 66, 160, 1.0, "happy", 1, "wave")
    de = char("deniz", 170, 182, 0.95, "happy", 1, "down")
    ay = char("ayse", 324, 150, 1.05, "talk", -1, "hold", flip=True)
    sc = classroom(w, h, fy=310) + el[0] + de[0] + ay[0] + folder(282, 270, 80, 56, 6)
    P.append(panel("g2", 40, 524, w, h, sc, [
        b("Biz! Deniz'le ben!", 8, 8, 158, who(el)),
        b("Planı yapacak bir ekip lazım. Gönüllü var mı?", 180, 8, 215, who(ay)),
    ], num=2))

    el = char("elif", 64, 176, 0.95, "talk", 1, "down")
    de = char("deniz", 344, 168, 0.95, "think", -1, "down", flip=True)
    sc = classroom(w, h, fy=310) + el[0] + de[0]
    sc += paper(112, 160, 180, 176, [("GEZİ LİSTESİ", INDIGO, True), "• Kaç minibüs?", "• Bilet parası?", "• Yemek? Su?"], fs=16, rot=-2)
    P.append(panel("g3", 457, 524, w, h, sc, [
        b("Kaç minibüs tutacağız, ne kadar para gerekecek…", 8, 8, 222, who(el)),
        b("Bir sürü soru var!", 238, 30, 158, who(de)),
    ], num=3))

    w, h = 820, 326
    ca = char("can", 150, 120, 1.2, "surprised", 1, "wave")
    el = char("elif", 600, 110, 1.3, "happy", -1, "down")
    de = char("deniz", 724, 114, 1.3, "talk", -1, "down")
    sc = corridor(w, h, 290) + ca[0] + el[0] + de[0]
    P.append(panel("g4", 40, 898, w, h, sc, [
        b("Ben de gelebilir miyim? Minibüse binmeyi çok seviyorum!", 210, 56, 290, who(ca)),
        b("Sen 2. sınıfsın Can. Ama planı birlikte yapabiliriz!", 520, 8, 290, who(de)),
    ], cap=("tl", "Ekip ilk toplantısını teneffüste yaptı."), num=4))
    return "".join(P)

# =================== SAYFA 2 · Ön bilgi ve keşif ===================
def page2():
    P = []
    w, h = 820, 380
    ne = char("nene", 170, 126, 1.42, "happy", 1, "hold")
    el = char("elif", 420, 140, 1.32, "happy", -1, "down")
    de = char("deniz", 540, 140, 1.32, "happy", -1, "down")
    ca = char("can", 646, 184, 1.05, "happy", -1, "down")
    sc = home_room(w, h, 312) + ne[0] + el[0] + de[0] + ca[0] + tea_tray(170, 300) + folder(380, 282, 90, 40, -4)
    P.append(panel("g5", 40, 40, w, h, sc, [
        b("Önce ne bildiğinizi yazın. Sonra ne aradığınızı.", 250, 44, 300, who(ne)),
    ], cap=("tl", "Akşam, Nene'nin evinde plan masası kuruldu."), num=5))

    w, h = 403, 380
    de = char("deniz", 354, 170, 0.9, "talk", -1, "point", flip=True)
    sc = wood(w, h) + de[0]
    sc += two_cols(14, 122, 286, 192, ["31 öğrenci", "2 öğretmen", "minibüs: 16 kişilik"], [], fs=16)
    P.append(panel("g6", 40, 434, w, h, sc, [
        b("Verilenler: 31 öğrenci, 2 öğretmen. Bir minibüs 16 kişilik.", 8, 8, 300, who(de)),
    ], tag="<b>Verilenler:</b> bildiklerimiz. <b>İstenen:</b> bulmamız gereken.", num=6))

    el = char("elif", 60, 166, 0.92, "talk", 1, "point")
    ca = char("can", 364, 206, 0.78, "think", -1, "down", flip=True)
    sc = wood(w, h) + el[0] + ca[0]
    sc += two_cols(100, 176, 224, 150, ["31 öğrenci", "2 öğretmen", "16 kişilik"], ["Kaç", "minibüs?"], fs=15)
    P.append(panel("g7", 457, 434, w, h, sc, [
        b("İstenen: kaç minibüs lazım?", 8, 8, 180, who(el)),
        b("Önce kaç kişi olduğunuzu bulmalısınız!", 200, 54, 196, who(ca)),
    ], num=7))

    w, h = 820, 392
    de = char("deniz", 110, 150, 1.25, "talk", 1, "point")
    sc = wood(w, h) + de[0]
    sc += paper(270, 132, 330, 180, [("31 öğrenci", INK, True), ("+ 2 öğretmen", INK, True), ("= 33 kişi", ORANGE, True)], fs=30, lh=1.4)
    P.append(panel("g8", 40, 828, w, h, sc, [
        b("Toplam 33 kişi. Şimdi 33 kişiyi 16'şar kişilik minibüslere ayıracağız.", 220, 14, 400, who(de)),
    ], tag="Hangi işlem? “Kaç tane 16'lık grup?” sorusu <b>bölmeyi</b> gösterir.", num=8))
    return "".join(P)

# =================== SAYFA 3 · Temsil, kendi sözleriyle, tahmin ===================
def page3():
    P = []
    w, h = 820, 400
    de = char("deniz", 140, 130, 1.35, "talk", 1, "point")
    sc = home_room(w, h, 340) + de[0]
    bx = [(300, "33 kişi", INDIGO), (470, "16'lık minibüs", TEAL if False else "#0F766E"), (640, "kaç tane?", ORANGE)]
    for i, (x, t, c) in enumerate(bx):
        sc += f'<rect x="{x}" y="196" width="150" height="70" rx="12" fill="#FFFFFF" stroke="{c}" stroke-width="4"></rect>' + T(x+75, 239, t, 20, c, 900)
        if i < 2:
            sc += f'<path d="M{x+154} 231 H{x+166} M{x+160} 224 L{x+168} 231 L{x+160} 238" stroke="{INK}" stroke-width="3" fill="none"></path>'
    P.append(panel("g9", 40, 40, w, h, sc, [
        b("Yani soru şu: 33 kişiyi 16 kişilik minibüslere yerleştirirsek kaç minibüs gerekir?", 260, 20, 420, who(de)),
    ], num=9))

    w, h = 403, 380
    el = char("elif", 66, 156, 1.0, "think", 1, "down")
    sc = wood(w, h) + el[0]
    sc += paper(150, 140, 240, 150, [("16 + 16 = 32", INK, True), ("32 + 16 = 48", INK, True), ("33 → 2 ile 3 arası", ORANGE, True)], fs=20, lh=1.5)
    P.append(panel("g10", 40, 454, w, h, sc, [
        b("Tahmin edelim: 2 minibüs 32 kişi, 3 minibüs 48 kişi alır. 33, 32'ye çok yakın!", 8, 8, 386, who(el)),
    ], tag="<b>Tahmin:</b> Önce yaklaşık sonucu bul. Sonuç tahmine uymuyorsa işlemi kontrol et.", num=10))

    de = char("deniz", 344, 166, 0.95, "talk", -1, "point", flip=True)
    sc = wood(w, h) + de[0]
    sc += seat_block(24, 124, 0, cell=24) + seat_block(150, 124, 0, cell=24)
    sc += T(80, 274, "1. minibüs", 14, INK, 900) + T(206, 274, "2. minibüs", 14, INK, 900)
    P.append(panel("g11", 457, 454, w, h, sc, [
        b("Her minibüsü 16 kutucukla çizelim. Böylece görebiliriz.", 8, 8, 290, who(de)),
    ], tag="Problemi <b>şekil, tablo ya da sayı doğrusuyla</b> göstermek çözümü kolaylaştırır.", num=11))

    w, h = 820, 356
    de = char("deniz", 190, 110, 1.3, "neutral", 1, "down")
    el = char("elif", 620, 100, 1.35, "proud", -1, "hold")
    sc = home_room(w, h, 300) + de[0] + el[0]
    sc += seat_block(300, 262, 0, cell=18) + seat_block(400, 262, 0, cell=18)
    P.append(panel("g12", 40, 868, w, h, sc, [
        b("Şekil uzun sürer. Ben bölme yaparım, daha hızlı!", 320, 40, 250, who(el)),
    ], cap=("tl", "Elif işlemi kendisi yapmak istedi."), num=12))
    return "".join(P)

# =================== SAYFA 4 · Yanılgı: kalanı unutmak ===================
def page4():
    P = []
    w, h = 820, 360
    el = char("elif", 130, 120, 1.32, "proud", 1, "point")
    sc = wood(w, h) + el[0]
    sc += paper(430, 104, 300, 230, [], lined=True)
    sc += division(560, 170, 33, 16, 2, 1, fs=34)
    sc += T(640, 312, "bölüm 2 · kalan 1", 17, "#475569", 900)
    P.append(panel("g13", 40, 40, w, h, sc, [
        b("33 bölü 16, bölüm 2. <b>2 minibüs</b> yeter!", 220, 22, 300, who(el)),
    ], num=13))

    w, h = 403, 380
    ca = char("can", 86, 196, 0.88, "think", 1, "hold")
    de = char("deniz", 330, 152, 1.0, "think", -1, "down", flip=True)
    sc = wood(w, h) + ca[0] + de[0]
    sc += paper(150, 300, 200, 70, [("Tahmin: 2 ile 3 arası", ORANGE, True)], fs=15, lined=False)
    P.append(panel("g14", 40, 414, w, h, sc, [
        b("Abla, kalan 1 kişi kim olacak? Ayşe Öğretmen yürüyerek mi gelecek?", 8, 8, 250, who(ca)),
    ], num=14))

    el = char("elif", 334, 178, 0.9, "surprised", -1, "down", flip=True)
    sc = f'<rect width="{w}" height="{h}" fill="#EEF2FF"></rect>' + el[0]
    sc += seat_block(16, 230, 16, cell=22) + seat_block(130, 230, 16, cell=22)
    sc += person(256, 300, 1.6, "#DC2626") + T(256, 336, "1 kişi", 15, "#DC2626", 900)
    P.append(panel("g15", 457, 414, w, h, sc, [
        b("1 kişi kaldırımda kalıyor! Minibüste herkesin bir koltuğu olmalı.", 12, 64, 250, who(el)),
    ], cap=("tl", "Şema, işlemin söylemediğini gösteriyor."), num=15))

    w, h = 820, 416
    el = char("elif", 110, 124, 1.3, "happy", 1, "point")
    de = char("deniz", 724, 140, 1.2, "talk", -1, "down")
    sc = wood(w, h) + el[0] + de[0]
    for i, n in enumerate((16, 16, 1)):
        sc += seat_block(232 + i*136, 170, n, cell=26, label=f"{i+1}. minibüs")
    P.append(panel("g16", 40, 808, w, h, sc, [
        b("Kalan 1 kişi için bir minibüs daha lazım: <b>3 minibüs</b>.", 220, 16, 300, who(el)),
        b("Tek kişi bile kalsa yeni bir minibüs gerekiyor!", 536, 16, 230, who(de)),
    ], tag="Bölmede <b>kalan</b> önemlidir. Herkesin binmesi gerekiyorsa kalan 1 bile olsa bir grup daha gerekir.", num=16))
    return "".join(P)

# =================== SAYFA 5 · Masraf hesabı ve kısa yol ===================
def page5():
    P = []
    w, h = 820, 380
    ay = char("ayse", 140, 110, 1.35, "talk", 1, "hold")
    sc = classroom(w, h, fy=340) + ay[0]
    sc += paper(360, 150, 430, 180, [("FİYAT LİSTESİ", INDIGO, True), "Minibüs (16 kişilik, şoförlü, günlük): 14 000 TL", "Müze öğrenci grup bileti: 160 TL", "Yetişkin bileti: 450 TL"], fs=17, lh=1.6)
    P.append(panel("g17", 40, 40, w, h, sc, [
        b("Fiyatlar burada. Toplam masrafı siz bulun bakalım.", 236, 44, 290, who(ay)),
    ], cap=("tl", "Sıra paraya geldi."), num=17))

    w, h = 403, 380
    el = char("elif", 62, 170, 0.95, "think", 1, "down")
    sc = wood(w, h) + el[0]
    sc += paper(136, 130, 258, 170, [("30 × 160 = 4 800 (tahmin)", "#475569", False), ("31 × 160 = 4 960", INK, True), ("2 × 450 = 900", INK, True), ("Biletler: 5 860 TL", ORANGE, True)], fs=17, lh=1.55)
    P.append(panel("g18", 40, 434, w, h, sc, [
        b("Öğrenci biletleri 31 × 160 = 4 960. Tahminim 4 800'dü, yakın! Öğretmenlerle 5 860 TL.", 8, 8, 386, who(el)),
    ], tag="Sonucu tahminle karşılaştırmak hatayı erken yakalar.", num=18))

    de = char("deniz", 70, 186, 0.95, "talk", 1, "down")
    ca = char("can", 350, 214, 0.78, "surprised", -1, "point", flip=True)
    sc = wood(w, h) + de[0] + ca[0]
    sc += paper(142, 196, 150, 168, [], lined=False) + col_add(272, 232, ["14 000", "14 000", "14 000"], "42 000", fs=20)
    P.append(panel("g19", 457, 434, w, h, sc, [
        b("Üç minibüs: 14 000 + 14 000 + 14 000 = 42 000.", 8, 8, 222, who(de)),
        b("Aynı sayıyı üç kere mi yazdın? Çarpsana!", 236, 8, 160, who(ca)),
    ], num=19))

    w, h = 820, 376
    el = char("elif", 120, 120, 1.3, "talk", 1, "point")
    de = char("deniz", 704, 120, 1.3, "happy", -1, "down")
    sc = wood(w, h) + el[0] + de[0]
    sc += paper(262, 140, 330, 166, [("14 000 = 14 bin", INK, True), ("14 × 3 = 42", INK, True), ("→ 42 bin = 42 000", ORANGE, True)], fs=26, lh=1.4)
    P.append(panel("g20", 40, 848, w, h, sc, [
        b("Can haklı. 14 000, 14 tane bin demek. 14 × 3 = 42, yani 42 bin.", 232, 14, 340, who(el)),
    ], tag="<b>Kısa yol:</b> Tekrar eden toplama yerine çarpma; binlikleri gruplayarak zihinden hesap.", num=20))
    return "".join(P)

# =================== SAYFA 6 · Bütçe kontrolü ===================
def page6():
    P = []
    w, h = 403, 400
    de = char("deniz", 336, 184, 0.98, "talk", -1, "down", flip=True)
    sc = wood(w, h) + de[0]
    sc += paper(18, 190, 250, 170, [], lined=False) + col_add(200, 240, ["5 860", "42 000"], "47 860", fs=28) + T(214, 328, "TL", 22, ORANGE, 900, anchor="start")
    P.append(panel("g21", 40, 40, w, h, sc, [
        b("Biletler ve minibüsler birlikte 47 860 TL.", 8, 8, 300, who(de)),
    ], num=21))

    ay = char("ayse", 74, 150, 0.98, "talk", 1, "down")
    el = char("elif", 334, 196, 0.95, "proud", -1, "down", flip=True)
    sc = classroom(w, h, fy=360, window=False) + ay[0] + el[0]
    sc += paper(120, 290, 200, 96, [("50 000 − 47 860", INK, True), ("= 2 140 TL", ORANGE, True)], fs=19, lh=1.35, lined=False)
    P.append(panel("g22", 457, 40, w, h, sc, [
        b("Okul aile birliği 50 000 TL ayırdı. Yetiyor mu?", 8, 8, 386, who(ay)),
        b("Yetiyor, 2 140 TL de artıyor!", 186, 96, 210, who(el)),
    ], num=22))

    w, h = 820, 380
    de = char("deniz", 690, 112, 1.35, "surprised", -1, "down")
    sc = corridor(w, h, 340) + de[0]
    sc += paper(40, 40, 330, 150, [("KANTİN FİYAT LİSTESİ", INDIGO, True), "3 çeşit tabldot: 245 TL", "Su (0,5 L): 15 TL"], fs=19, lh=1.6)
    sc += paper(40, 210, 330, 110, [("33 × 245 = 8 085 TL", ORANGE, True), ("artan: 2 140 TL", INK, False)], fs=24, lh=1.45, lined=False)
    P.append(panel("g23", 40, 454, w, h, sc, [
        b("Herkese yemek: 33 × 245 = 8 085 TL. Artan paranın üç katından fazla!", 390, 26, 240, who(de)),
    ], num=23))

    w, h = 820, 376
    el = char("elif", 120, 116, 1.3, "proud", 1, "hold")
    de = char("deniz", 712, 120, 1.3, "happy", -1, "down")
    sc = wood(w, h) + el[0] + de[0]
    sc += paper(226, 196, 430, 118, [("Yeni plan: beslenme evden, artan parayla su", INDIGO, True), ("Kontrol: 47 860 + 2 140 = 50 000 doğru!", ORANGE, True)], fs=16, lh=1.7)
    P.append(panel("g24", 40, 848, w, h, sc, [
        b("Yemek bütçeyi aşıyor. Herkes beslenmesini getirsin, artan parayla su alalım. Hesap da doğru: toplamı tam 50 000.", 222, 40, 400, who(el)),
    ], cap=("tl", "Ekip bir yol işe yaramayınca yenisini aradı."),
       tag="<b>Kontrol:</b> Çıkarmayı toplama ile sına. Bir plan sonuç vermezse stratejiyi değiştir.", num=24))
    return "".join(P)

# =================== SAYFA 7 · Kalanın yorumu ===================
def page7():
    P = []
    w, h = 403, 400
    ne = char("nene", 80, 150, 1.0, "talk", 1, "point")
    sc = kitchen(w, h, 300) + ne[0] + counter(w, h, 300)
    sc += water_crate(170, 244, 12, 0.95) + water_crate(282, 252, 12, 0.85)
    P.append(panel("g25", 40, 40, w, h, sc, [
        b("33 kişiye birer şişe su. Kolide 12 şişe var. Kaç koli alalım?", 8, 8, 386, who(ne)),
    ], cap=("bl", "Akşam Nene bir soru daha sordu."), num=25))

    de = char("deniz", 336, 176, 0.95, "happy", -1, "down", flip=True)
    sc = wood(w, h) + de[0]
    sc += paper(16, 150, 262, 236, [], lined=False)
    sc += division(110, 200, 33, 12, 2, 9, fs=30)
    sc += T(30, 342, "3 koli = 36 şişe", 18, ORANGE, 900, anchor="start") + T(30, 370, "36 × 15 = 540 TL", 18, INK, 900, anchor="start")
    P.append(panel("g26", 457, 40, w, h, sc, [
        b("2 koli 24 şişe eder, 9 kişi susuz kalır. Bu yüzden <b>3 koli</b>! 36 × 15 = 540 TL, artan paramız yetiyor.", 8, 8, 386, who(de)),
    ], num=26))

    w, h = 820, 380
    ne = char("nene", 130, 110, 1.3, "talk", 1, "hold")
    el = char("elif", 706, 122, 1.3, "talk", -1, "down")
    sc = kitchen(w, h, 300, window_x=420) + ne[0] + el[0] + counter(w, h, 300)
    sc += pogaca_tray(250, 214, 12, 0.95) + pogaca_tray(372, 214, 12, 0.95) + pogaca_tray(494, 214, 9, 0.95)
    sc += T(312, 330, "dolu", 15, INK, 900) + T(434, 330, "dolu", 15, INK, 900) + T(556, 330, "9 tane, dolmadı", 15, ORANGE, 900)
    P.append(panel("g27", 40, 454, w, h, sc, [
        b("33 poğaça, tepside 12 yer. Kaç tepsi tam dolar?", 12, 12, 250, who(ne)),
        b("Burada soru farklı: kaç tepsi <b>tam</b> dolar? 2 tepsi. Kalan 9 poğaça bir tepsiyi doldurmaz.", 440, 12, 370, who(el)),
    ], tag="<b>Kalanı sorunun ne istediğine göre yorumlarız:</b> Herkes yer bulmalıysa bir grup daha eklenir. Tam dolan grup soruluyorsa kalan sayılmaz.", num=27))

    w, h = 820, 376
    de = char("deniz", 124, 176, 1.25, "talk", 1, "point")
    sc = f'<rect width="{w}" height="{h}" fill="#1E1B4B"></rect><rect x="300" y="20" width="440" height="80" rx="6" fill="#E0E7FF" {S}></rect>' + T(520, 70, "PERDE", 22, INDIGO, 800, fam=DISP)
    sc += f'<rect x="0" y="0" width="250" height="{h}" fill="#EEF2FF"></rect>' + de[0]
    sc += cinema_rows(372, 130, 5, 8, 33, cw=44, rh=40, lab="#E0E7FF")
    P.append(panel("g28", 40, 848, w, h, sc, [
        b("Sinemada bir sırada 8 koltuk var. 33 ÷ 8 = 4, kalan 1. Bu 1 kişi de oturacak, yani <b>5 sıra</b>. Kural tuttu!", 14, 14, 236, who(de)),
    ], num=28))
    return "".join(P)

# =================== SAYFA 8 · Toparlama ve Sıra sende ===================
def page8():
    P = []
    w, h = 820, 400
    ay = char("ayse", 110, 150, 1.3, "talk", 1, "hold")
    sc = school_front(w, h, 330) + ay[0]
    for i in range(3):
        sc += minibus(250 + i*188, 236, 0.92)
    sc += back_head(330, 300, 0.75, "#3B2314", "#34D399") + back_head(520, 310, 0.7, "#78350F", "#F472B6") + back_head(700, 304, 0.72, "#111827", "#FBBF24")
    sc += book(66, 300, 70, 52, "#0F766E", "LİSTE")
    P.append(panel("g29", 40, 40, w, h, sc, [
        b("Herkes yerinde mi? Planlama ekibi, harika iş!", 220, 70, 290, who(ay)),
    ], cap=("tl", "Gezi sabahı okul önünde tam 3 minibüs vardı."), num=29))

    w, h = 403, 380
    de = char("deniz", 86, 190, 0.92, "happy", 1, "down")
    el = char("elif", 330, 190, 0.92, "happy", -1, "down", flip=True)
    sc = school_front(w, h, 330)
    for i in range(3):
        sc += minibus(4 + i*134, 222, 0.66, label="11")
    sc += de[0] + el[0]
    P.append(panel("g30", 40, 454, w, h, sc, [
        b("Öğretmenimiz herkesi eşit dağıttı: 33 ÷ 3 = 11. Her minibüste 11 kişi!", 8, 8, 236, who(de)),
        b("İyi ki kalanı unutmadık!", 250, 8, 146, who(el)),
    ], num=30))

    ca = char("can", 128, 196, 0.92, "happy", 1, "wave")
    ne = char("nene", 300, 150, 1.05, "happy", -1, "down", flip=True)
    sc = school_front(w, h, 330) + ca[0] + ne[0]
    P.append(panel("g31", 457, 454, w, h, sc, [
        b("Ben de büyüyünce gezi planlayacağım!", 8, 8, 220, who(ca)),
        b("O zaman kalanları unutma!", 236, 8, 160, who(ne)),
    ], num=31))

    w, h = 820, 376
    el = char("elif", 650, 140, 1.0, "happy", 1, "wave")
    ca = char("can", 726, 180, 0.86, "happy", 0, "wave")
    de = char("deniz", 796, 144, 1.0, "happy", -1, "wave", flip=True)
    sc = f'<rect width="{w}" height="{h}" fill="#FFF7ED"></rect>'
    sc += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".35"></circle>' for x, y, r, c in [(620, 60, 30, ORANGE_L), (770, 40, 22, INDIGO_L), (700, 330, 40, ORANGE_L)])
    sc += el[0] + ca[0] + de[0]
    box = lambda lab, col: (f'<div style="flex: 1; height: 92px; border: 2.5px dashed {col}; border-radius: 12px; background: #fff; display: flex; align-items: flex-start; justify-content: center; padding-top: 8px; font-weight: 900; font-size: 15px; color: {INK}">{lab}</div>')
    act = (f'<div style="position: absolute; left: 22px; top: 16px; width: 580px; display: flex; flex-direction: column; gap: 10px">'
           f'<h2 style="margin: 0; font-family: {DISP}; font-weight: 800; font-size: 38px; line-height: 1; color: {ORANGE}; text-shadow: 2px 2px 0 {INK}">Sıra sende, gezi planlayıcısı!</h2>'
           f'<p style="margin: 0; font-size: 17px; font-weight: 700; line-height: 1.3">Sınıfınla bir gezi planla. Sınıfındaki öğrenci ve öğretmen sayısını yaz. Bir minibüs 16 kişilik: kaç minibüs gerekir? Kalanı nasıl yorumladığını açıkla.</p>'
           f'<div style="display: flex; gap: 8px">{box("Verilenler", INDIGO)}{box("İstenen", ORANGE)}{box("Tahmin", "#0F766E")}{box("Çözüm", INDIGO)}{box("Kontrol", ORANGE)}</div>'
           f'<p style="margin: 0; font-size: 16px; font-weight: 800; color: {INDIGO}">Bonus: Bir minibüs günlük 14 000 TL ise toplam ne tutar?</p></div>')
    P.append(panel("g32", 40, 848, w, h, sc, [], extra_html=act, num=32))
    return "".join(P)

pages = [
    ("Main.dc.html", "Sayfa 1 · Bilim müzesine gidiyoruz", page1),
    ("Sayfa2.dc.html", "Sayfa 2 · Verilenler ve istenen", page2),
    ("Sayfa3.dc.html", "Sayfa 3 · Tahmin ve şema", page3),
    ("Sayfa4.dc.html", "Sayfa 4 · Kalan 1 kişi", page4),
    ("Sayfa5.dc.html", "Sayfa 5 · Masraf ve kısa yol", page5),
    ("Sayfa6.dc.html", "Sayfa 6 · Bütçe yetiyor mu?", page6),
    ("Sayfa7.dc.html", "Sayfa 7 · Kalanı yorumlamak", page7),
    ("Sayfa8.dc.html", "Sayfa 8 · Sıra sende", page8),
]
if __name__ == "__main__":
    for n, (fn, title, f) in enumerate(pages, 1):
        open(OUT + fn, "w").write(page(fn, title, title, n, f(), **META))
    print("ok", OUT)
