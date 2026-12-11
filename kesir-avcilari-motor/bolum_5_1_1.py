# 5. sınıf · Tema 1 · Bölüm 1 — Dev Sayılar Standı (MAT.5.1.1), 32 kare / 8 sayfa
import os
BASE = os.path.dirname(os.path.abspath(__file__))
from build import *

SUB = "5-1-1-dev-sayilar"
OUT = os.path.join(BASE, "cikti", "tuval", SUB) + os.sep
os.makedirs(OUT, exist_ok=True)
META = dict(series="DEV SAYILAR STANDI", code="MAT.5.1.1", footer="Çok basamaklı sayıları okuma ve yazma", grade=5)
TEAL = "#0F766E"

import re as _re
_b = b
def b(t, *a, **k):
    # sayıların bölük aralıkları satır sonunda bölünmesin
    return _b(_re.sub(r"(?<=\d) (?=\d)", "&nbsp;", t), *a, **k)

def wood(w, h):
    o = f'<rect width="{w}" height="{h}" fill="#F1DDBD"></rect>'
    o += ''.join(f'<path d="M0 {y} Q{w/3} {y-8} {w/2} {y+4} T{w} {y-2}" fill="none" stroke="#E2C59A" stroke-width="2"></path>' for y in range(30, int(h), 46))
    return o

def desk(w, h, ty):
    return f'<rect y="{ty}" width="{w}" height="12" fill="#8A5A34" {S}></rect><rect y="{ty+12}" width="{w}" height="{h-ty}" fill="#C9A77E" {S}></rect>'

def back_head(cx, top, s, hair="#3B2314", shirt="#60A5FA"):
    """Arkadan görünen adsız ziyaretçi çocuk (ön planda)."""
    return (f'<path d="M{cx-46*s} {top+150*s} Q{cx-44*s} {top+78*s} {cx} {top+76*s} Q{cx+44*s} {top+78*s} {cx+46*s} {top+150*s} Z" fill="{shirt}" {S}></path>'
            f'<circle cx="{cx}" cy="{top+40*s}" r="{36*s}" fill="{hair}" {S}></circle>'
            f'<circle cx="{cx-36*s}" cy="{top+44*s}" r="{7*s}" fill="#E8B48F" {S}></circle><circle cx="{cx+36*s}" cy="{top+44*s}" r="{7*s}" fill="#E8B48F" {S}></circle>')

def simit_tray(cx, cy):
    o = f'<ellipse cx="{cx}" cy="{cy}" rx="70" ry="16" fill="#CBD5E1" {S}></ellipse>'
    for dx in (-40, 0, 40):
        o += f'<ellipse cx="{cx+dx}" cy="{cy-8}" rx="20" ry="9" fill="#B45309" {S}></ellipse><ellipse cx="{cx+dx}" cy="{cy-9}" rx="8" ry="3.5" fill="#CBD5E1" stroke="{INK}" stroke-width="1.4"></ellipse>'
    return o

def card_box(cx, by):
    o = ''
    for i, (dx, r, c) in enumerate([(-40, -12, "#FFFFFF"), (-14, -4, "#FDE68A"), (12, 6, "#FFFFFF"), (36, 14, "#C7D2FE")]):
        o += f'<rect x="{cx+dx-14}" y="{by-92}" width="40" height="56" rx="4" fill="{c}" {S} transform="rotate({r} {cx+dx} {by-60})"></rect>'
    o += f'<rect x="{cx-80}" y="{by-50}" width="160" height="50" rx="6" fill="{ORANGE}" {S}></rect>' + T(cx, by-18, "SAYI KARTLARI", 15, "#FFFFFF", 900)
    return o

FULL = ("MİLYARLAR", "MİLYONLAR", "BİNLER", "BİRLER")
def groups(*vals):
    names = FULL[-len(vals):]
    return list(zip(names, vals))

# =================== SAYFA 1 · Bağlam ve soru ===================
def page1():
    P = []
    w, h = 820, 470
    ay = char("ayse", 690, 226, 1.5, "talk", -1, "point", flip=True)
    el = char("elif", 110, 232, 1.42, "happy", 1, "down")
    de = char("deniz", 228, 240, 1.42, "neutral", 1, "down")
    sc = corridor(w, h, 420)
    sc += notice_board(318, 150, 280, 210, [("BİLİM ŞENLİĞİ", 26, ORANGE), ("Cuma · Spor salonu", 16, INK), ("Her grup bir", 14, INDIGO), ("merak standı kuracak!", 14, INDIGO)])
    sc += planet(560, 176, 14, "#F59E0B", ring=True, hang=False)
    sc += ay[0] + el[0] + de[0]
    title = (f'<div style="position: absolute; left: 22px; top: 14px; display: flex; flex-direction: column; align-items: flex-start; gap: 6px">'
             f'<h1 style="margin: 0; font-family: {DISP}; font-weight: 800; font-size: 60px; line-height: 1; color: {ORANGE}; text-shadow: 3px 3px 0 {INK}; letter-spacing: 0.5px">Dev Sayılar Standı</h1>'
             f'<span style="background: {INDIGO}; color: #fff; font-weight: 900; font-size: 17px; padding: 4px 12px; border-radius: 999px; border: 2px solid {INK}">Bölüm 1 · Bilim şenliği yaklaşıyor</span></div>')
    P.append(panel("d1", 40, 40, w, h, sc, [
        b("Her grup bir merak standı kuracak. Sizin konunuz ne olacak?", 598, 22, 214, who(ay)),
    ], cap=("bl", "Bilim şenliğine bir hafta var. 5-B'nin standı henüz bomboş."), extra_html=title, num=1))

    w, h = 403, 360
    de = char("deniz", 96, 150, 1.12, "happy", 1, "wave")
    el = char("elif", 312, 160, 1.12, "think", -1, "down", flip=True)
    sc = classroom(w, h, fy=300)
    sc += planet(150, 80, 16, "#F59E0B", hang=False) + planet(205, 100, 10, "#60A5FA", hang=False) + planet(250, 76, 13, "#F87171", ring=True, hang=False)
    sc += de[0] + el[0] + desk(w, h, 300)
    P.append(panel("d2", 40, 524, w, h, sc, [
        b("Uzay! Gezegenler, uzaklıklar, her şey!", 8, 8, 186, who(de)),
        b("Ama uzaklıklar dev sayılar. Okuyabilecek miyiz ki?", 200, 8, 196, who(el)),
    ], num=2))

    ca = char("can", 112, 168, 1.08, "surprised", 1, "hold")
    el = char("elif", 318, 150, 1.12, "talk", -1, "down", flip=True)
    sc = classroom(w, h, fy=300) + ca[0] + el[0]
    sc += calculator(52, 300, "100000000", 0.78)
    P.append(panel("d3", 457, 524, w, h, sc, [
        b("Abla, sıfıra basmaya devam ettim, ekran doldu!", 8, 8, 222, who(ca)),
        b("Bu kaç ki şimdi?", 238, 40, 156, who(el)),
    ], num=3))

    w, h = 820, 326
    el = char("elif", 190, 74, 1.55, "think", 1, "down")
    ca = char("can", 420, 112, 1.3, "think", 0, "hold")
    de = char("deniz", 650, 74, 1.55, "think", -1, "down")
    sc = f'<rect width="{w}" height="{h}" fill="#E0E7FF"></rect>' + ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#C7D2FE"></circle>' for x in range(20, w, 40) for y in range(20, h, 40))
    sc += el[0] + ca[0] + de[0] + calculator(330, 196, "100000000", 1.2)
    P.append(panel("d4", 40, 898, w, h, sc, [
        b("Altı basamaktan büyük sayılar <b>nasıl okunur?</b>", 560, 210, 250, who(de)),
    ], cap=("tl", "Altı basamağa kadar okuyabiliyorlar. Peki ötesi?"), num=4))
    return "".join(P)

# =================== SAYFA 2 · Ön bilgi ve keşif ===================
def page2():
    P = []
    w, h = 820, 380
    ne = char("nene", 180, 126, 1.42, "happy", 1, "hold")
    el = char("elif", 420, 140, 1.32, "happy", -1, "down")
    de = char("deniz", 540, 140, 1.32, "happy", -1, "down")
    ca = char("can", 646, 184, 1.05, "surprised", -1, "down")
    sc = home_room(w, h, 312) + ne[0] + el[0] + de[0] + ca[0]
    sc += book(112, 250, 138, 88, "#9D174D", "ANSİKLOPEDİ")
    P.append(panel("d5", 40, 40, w, h, sc, [
        b("Benim ansiklopedi burada. Bakalım sayılar size neler anlatacak.", 250, 24, 300, who(ne)),
    ], cap=("tl", "Akşam, Nene'nin evinde."), num=5))

    w, h = 403, 380
    el = char("elif", 92, 150, 1.12, "talk", 1, "down")
    de = char("deniz", 318, 156, 1.1, "neutral", -1, "hold", flip=True)
    sc = home_room(w, h, 306) + el[0] + de[0]
    sc += open_book(150, 330, 190, 70, [("AY", INDIGO), None], [None, None])
    sc += ncard(316, 312, "384 400 km", "AY", 20, -4)
    P.append(panel("d6", 40, 434, w, h, sc, [
        b("Ay'a uzaklık <b>384 400 km</b>. Bunu biliyorum: üç yüz seksen dört bin dört yüz.", 8, 8, 386, who(el)),
    ], num=6))

    de = char("deniz", 96, 150, 1.12, "surprised", 1, "point")
    ca = char("can", 330, 196, 0.92, "proud", -1, "down", flip=True)
    sc = home_room(w, h, 306) + de[0] + ca[0]
    sc += open_book(118, 336, 170, 60, [None, None], [("GÜNEŞ", ORANGE), None])
    sc += ncard(290, 330, "149 600 000 km", "GÜNEŞ", 19, 3)
    P.append(panel("d7", 457, 434, w, h, sc, [
        b("Güneş'e uzaklık <b>149 600 000 km</b>!", 8, 8, 250, who(de)),
        b("Ben saydım, tam <b>dokuz</b> basamak!", 186, 100, 210, who(ca)),
    ], num=7))

    w, h = 820, 392
    el = char("elif", 96, 150, 1.25, "talk", 1, "point")
    ne = char("nene", 742, 164, 1.2, "happy", -1, "down")
    sc = wood(w, h)
    sc += ncard(300, 170, "384 400 km", "AY", 22, -5)
    sc += ncard(530, 150, "149 600 000 km", "GÜNEŞ", 22, 4)
    sc += ncard(330, 290, "dört milyar beş yüz milyon km", "NEPTÜN", 19, 3)
    sc += ncard(585, 285, "86 000 000 000", "BEYİNDEKİ SİNİR HÜCRESİ", 22, -3)
    sc += el[0] + ne[0]
    P.append(panel("d8", 40, 828, w, h, sc, [
        b("Önce altı basamaklıyı nasıl okuduğumuzu hatırlayalım.", 16, 14, 300, who(el)),
    ], cap=("bl", "Kartlar çoğaldı: dokuz, on, on bir basamaklı sayılar."), num=8))
    return "".join(P)

# =================== SAYFA 3 · Kavram ve temsil ===================
def page3():
    P = []
    w, h = 820, 400
    el = char("elif", 140, 128, 1.38, "talk", 1, "point")
    de = char("deniz", 692, 138, 1.32, "think", -1, "down")
    sc = home_room(w, h, 330) + el[0] + de[0]
    sc += btable(268, 170, groups("384", "400"), cw=46, rh=52, dfs=32)
    sc += f'<path d="M418 260 Q437 292 456 260" fill="none" stroke="{ORANGE}" stroke-width="3"></path>' + T(437, 306, "üçer üçer", 15, ORANGE, 900)
    P.append(panel("d9", 40, 40, w, h, sc, [
        b("Sağdan üçer üçer ayırıyoruz: 384 ve 400. Soldaki bölüğün adı <b>bin</b>.", 230, 14, 340, who(el)),
    ], tag="<b>Bölük:</b> sağdan başlayarak üçerli gruplanan basamaklar. Her bölüğün bir adı vardır.", num=9))

    w, h = 403, 380
    de = char("deniz", 72, 128, 1.0, "happy", 1, "point")
    ca = char("can", 340, 158, 0.86, "surprised", -1, "down", flip=True)
    sc = home_room(w, h, 330) + de[0] + ca[0]
    sc += btable(58, 262, groups("149", "600", "000"), cw=30, hi=(0,))
    P.append(panel("d10", 40, 454, w, h, sc, [
        b("Güneş'in sayısı <b>üç bölük</b> oldu.", 8, 8, 190, who(de)),
        b("Tabloya yeni bir oda açıldı!", 202, 58, 190, who(ca)),
    ], num=10))

    el = char("elif", 72, 148, 1.0, "talk", 1, "point")
    de = char("deniz", 336, 156, 1.0, "happy", -1, "down", flip=True)
    sc = home_room(w, h, 330) + el[0] + de[0]
    for i, (num, lab) in enumerate([("149", "milyon"), ("600", "bin"), ("000", "")]):
        x = 120 + i*58
        sc += f'<rect x="{x}" y="236" width="52" height="40" rx="6" fill="#FFFFFF" {S}></rect>' + T(x+26, 264, num, 20, INK, 900)
        if lab:
            sc += T(x+26, 296, lab, 15, ORANGE, 900)
    P.append(panel("d11", 457, 454, w, h, sc, [
        b("Yüz kırk dokuz <b>milyon</b> altı yüz <b>bin</b>.", 8, 8, 196, who(el)),
        b("Her bölüğü üç basamaklı sayı gibi okuyup adını ekliyoruz!", 210, 8, 186, who(de)),
    ], tag="Her bölük üç basamaklı sayı gibi okunur, sonra bölüğün <b>adı</b> söylenir.", num=11))

    w, h = 820, 356
    ay = char("ayse", 128, 74, 1.38, "talk", 1, "hold")
    el = char("elif", 586, 112, 1.32, "think", -1, "down")
    de = char("deniz", 712, 110, 1.32, "happy", -1, "wave", flip=True)
    sc = classroom(w, h, board=["BİRLER → BİNLER", "→ MİLYONLAR → ?"], fy=316)
    sc += ay[0] + el[0] + de[0]
    sc += ncard(128, 258, "?", "", 34, -4, ORANGE, w=70)
    P.append(panel("d12", 40, 868, w, h, sc, [
        b("Milyonlardan sonra hangi bölük gelir?", 228, 188, 250, who(ay)),
        b("<b>Milyar!</b>", 676, 24, 130, who(de)),
    ], cap=("tl", "Ertesi gün sınıfta."), tag="Birler → binler → milyonlar → milyarlar. Sola doğru her üç basamakta yeni bir bölük adı gelir.", num=12))
    return "".join(P)

# =================== SAYFA 4 · Yanılgı ve tartışma ===================
def page4():
    P = []
    w, h = 820, 360
    de = char("deniz", 170, 110, 1.4, "proud", 1, "hold")
    el = char("elif", 690, 112, 1.38, "think", -1, "down")
    sc = classroom(w, h, fy=300) + de[0] + el[0] + desk(w, h, 300)
    sc += open_book(450, 266, 300, 110, [("NEPTÜN", INDIGO), None, None], [("dört milyar", INK), ("beş yüz milyon", INK), ("kilometre", INK)])
    sc += ncard(178, 296, "4 500 000", "NEPTÜN", 26, -3)
    P.append(panel("d13", 40, 40, w, h, sc, [
        b("Dört milyar beş yüz milyon. Kolay: <b>4 500 000</b>!", 260, 18, 300, who(de)),
    ], num=13))

    w, h = 403, 380
    ca = char("can", 74, 172, 0.95, "proud", 1, "hold")
    el = char("elif", 336, 152, 1.02, "think", -1, "down", flip=True)
    sc = classroom(w, h, fy=330) + ca[0] + el[0]
    sc += ncard(200, 268, "149 600 000", "GÜNEŞ", 24, 0, w=200)
    sc += ncard(166, 336, "4 500 000", "NEPTÜN", 24, 0, w=132)
    P.append(panel("d14", 40, 414, w, h, sc, [
        b("Güneş'inki daha uzun ama!", 8, 8, 176, who(ca)),
        b("Neptün, Güneş'ten çok daha uzakta değil miydi?", 190, 8, 206, who(el)),
    ], num=14))

    de = char("deniz", 318, 82, 0.92, "surprised", -1, "down", flip=True)
    sc = f'<rect width="{w}" height="{h}" fill="#EEF2FF"></rect>' + de[0]
    sc += btable(44, 238, groups("", "4", "500", "000"), cw=24, hi=(1,), empty=(0,), dfs=22)
    sc += T(80, 356, "boş!", 16, "#7C3AED", 900)
    P.append(panel("d15", 457, 414, w, h, sc, [
        b("Benim yazdığım sayı “dört <b>milyon</b> beş yüz bin” okunuyor!", 10, 74, 222, who(de)),
    ], cap=("tl", "Tablo, sayının gerçekte ne olduğunu gösteriyor."), num=15))

    w, h = 820, 416
    de = char("deniz", 150, 118, 1.4, "happy", 1, "hold")
    ca = char("can", 752, 168, 1.1, "happy", -1, "point", flip=True)
    sc = classroom(w, h, fy=360) + de[0] + ca[0]
    sc += btable(262, 226, groups("4", "500", "000", "000"), cw=30, hi=(2,))
    sc += ncard(160, 300, "4 500 000 000", "NEPTÜN", 26, -2)
    P.append(panel("d16", 40, 808, w, h, sc, [
        b("Boş kalan bölüğü <b>000</b> ile doldurmalıymışım.", 250, 20, 270, who(de)),
        b("Sıfırlar yer tutuyor!", 560, 56, 170, who(ca)),
    ], tag="Bir bölükte değer yoksa bile o bölük <b>000</b> diye yazılır. Sıfırlar bölüğün yerini tutar.", num=16))
    return "".join(P)

# =================== SAYFA 5 · Okunuş ve yazılış farkı ===================
def page5():
    P = []
    w, h = 820, 380
    ca = char("can", 160, 150, 1.2, "happy", 1, "hold")
    el = char("elif", 580, 136, 1.3, "neutral", -1, "down")
    de = char("deniz", 706, 140, 1.3, "happy", -1, "down")
    sc = gym_stand(w, h, 310) + ca[0] + el[0] + de[0] + stand_front(w, h, 310, "DEV SAYILAR STANDI")
    sc += ncard(160, 300, "7 000 000 012", "BİLMECE", 24, -4)
    P.append(panel("d17", 40, 40, w, h, sc, [
        b("Size bir bilmece kartı yaptım. Bunu kimse okuyamaz!", 250, 150, 280, who(ca)),
    ], cap=("tl", "Şenlik günü sabahı. Stand neredeyse hazır."), num=17))

    w, h = 403, 380
    el = char("elif", 72, 130, 1.0, "talk", 1, "down")
    de = char("deniz", 334, 130, 1.0, "surprised", -1, "down", flip=True)
    sc = gym_stand(w, h, 330) + el[0] + de[0] + stand_front(w, h, 330)
    sc += btable(52, 250, groups("7", "000", "000", "012"), cw=24, dfs=22)
    P.append(panel("d18", 40, 434, w, h, sc, [
        b("Yedi milyar on&nbsp;iki.", 8, 8, 176, who(el)),
        b("Milyon ve bin nereye gitti?", 196, 8, 200, who(de)),
    ], num=18))

    el = char("elif", 72, 136, 1.0, "talk", 1, "point")
    de = char("deniz", 334, 136, 1.0, "happy", -1, "down", flip=True)
    sc = gym_stand(w, h, 330) + el[0] + de[0] + stand_front(w, h, 330)
    sc += btable(52, 240, groups("7", "000", "000", "012"), cw=24, hi=(1, 2), sub=False, rh=34, dfs=22)
    P.append(panel("d19", 457, 434, w, h, sc, [
        b("O bölükler 000. Okurken adları söylenmiyor.", 8, 8, 200, who(el)),
        b("Okurken kaybolan, yazarken kalıyor!", 214, 8, 182, who(de)),
    ], tag="Okunuşta <b>000</b> bölüğünün adı söylenmez; yazılışta <b>000</b> yazılır.", num=19))

    w, h = 820, 376
    ne = char("nene", 150, 110, 1.35, "talk", 1, "hold")
    el = char("elif", 470, 112, 1.3, "think", -1, "down")
    de = char("deniz", 690, 116, 1.3, "talk", -1, "down")
    sc = gym_stand(w, h, 300) + ne[0] + el[0] + de[0] + stand_front(w, h, 300)
    sc += simit_tray(150, 268)
    sc += ncard(560, 322, "12 000 003 000", "", 26, -2)
    P.append(panel("d20", 40, 848, w, h, sc, [
        b("Bir de benden: <b>on iki milyar üç bin!</b>", 236, 26, 250, who(ne)),
        b("Milyon bölüğü boş, bin bölüğü <b>003</b>!", 540, 14, 270, who(de)),
    ], num=20))
    return "".join(P)

# =================== SAYFA 6 · 12 basamağa kadar tahmin ===================
def page6():
    P = []
    w, h = 820, 380
    el = char("elif", 430, 118, 1.32, "happy", -1, "hold")
    sc = gym_stand(w, h, 290) + el[0] + stand_front(w, h, 290)
    sc += ncard(430, 282, "86 000 000 000", "SİNİR HÜCRESİ", 24, 0)
    sc += back_head(130, 250, 1.1, "#3B2314", "#34D399") + back_head(250, 270, 1.0, "#78350F", "#F472B6") + back_head(700, 262, 1.05, "#111827", "#FBBF24")
    P.append(panel("d21", 40, 40, w, h, sc, [
        b("Beynimizde bu kadar hücre mi var?", 30, 140, 220, ((130, 300), (130, 294), 40)),
        b("Yaklaşık <b>seksen altı milyar</b>!", 560, 150, 240, who(el)),
    ], cap=("tl", "Kapılar açıldı. İlk ziyaretçiler standda."), num=21))

    w, h = 403, 380
    de = char("deniz", 330, 160, 1.0, "talk", -1, "point", flip=True)
    sc = gym_stand(w, h, 290) + de[0] + stand_front(w, h, 290)
    for i, (x, y, r, dots) in enumerate([(78, 244, -6, "••• ••• •••"), (176, 284, 4, "•• ••• ••• •••")]):
        sc += f'<g transform="rotate({r} {x} {y})"><rect x="{x-62}" y="{y-24}" width="124" height="48" rx="7" fill="{INDIGO}" {S}></rect>' + T(x, y+8, dots, 22, "#FFFFFF", 900) + '</g>'
    P.append(panel("d22", 40, 434, w, h, sc, [
        b("Kartı açmadan tahmin et: <b>dört bölüklü</b> sayı milyonlarda mı, milyarlarda mı?", 8, 8, 248, who(de)),
    ], tag="Bölük sayısı, bir sayının büyüklüğünü tahmin etmeye yarar.", num=22))

    ca = char("can", 96, 170, 1.0, "proud", 1, "hold")
    de = char("deniz", 334, 186, 1.0, "talk", -1, "down", flip=True)
    sc = gym_stand(w, h, 330) + ca[0] + de[0] + stand_front(w, h, 330)
    sc += calculator(14, 262, "999999999999", 1.1)
    P.append(panel("d23", 457, 434, w, h, sc, [
        b("En büyük on iki basamaklı sayı bu!", 8, 8, 200, who(ca)),
        b("Dokuz yüz doksan dokuz milyar… dur, nefes alayım!", 214, 8, 182, who(de)),
    ], num=23))

    w, h = 820, 376
    ay = char("ayse", 140, 110, 1.4, "happy", 1, "down")
    el = char("elif", 560, 112, 1.3, "surprised", -1, "down")
    de = char("deniz", 690, 116, 1.3, "happy", -1, "down")
    sc = gym_stand(w, h, 300) + ay[0] + el[0] + de[0] + stand_front(w, h, 300)
    sc += card_box(380, 300)
    P.append(panel("d24", 40, 848, w, h, sc, [
        b("Bu standda epey keşif yapılmış. Bakalım bir <b>kural</b> bulabildiniz mi?", 236, 40, 290, who(ay)),
    ], cap=("bl", "Öğretmenleri bir süredir onları izliyordu."), num=24))
    return "".join(P)

# =================== SAYFA 7 · Genelleme ve yeni bağlam ===================
def page7():
    P = []
    w, h = 403, 420
    el = char("elif", 64, 160, 1.0, "proud", 1, "point")
    sc = gym_stand(w, h, 370, planets=False) + el[0] + stand_front(w, h, 370)
    sc += btable(108, 230, groups("86", "000", "000", "000"), cw=21, dfs=20)
    sc += f'<path d="M376 196 H116" stroke="{ORANGE}" stroke-width="3"></path><path d="M124 189 L112 196 L124 203" fill="none" stroke="{ORANGE}" stroke-width="3"></path>' + T(246, 186, "her 3 basamakta yeni ad", 14, ORANGE, 900)
    P.append(panel("d25", 40, 40, w, h, sc, [
        b("Sayıyı sağdan üçerli bölüklere ayırırız. Sola doğru her üç basamakta yeni bölük adı gelir.", 8, 8, 386, who(el)),
    ], num=25))

    de = char("deniz", 354, 196, 0.9, "talk", -1, "point", flip=True)
    sc = gym_stand(w, h, 370, planets=False) + de[0] + stand_front(w, h, 370)
    sc += btable(24, 236, groups("7", "000", "000", "012"), cw=20, hi=(1, 2), dfs=20)
    P.append(panel("d26", 457, 40, w, h, sc, [
        b("Her bölüğü üç basamaklı sayı gibi okuyup adını ekleriz. <b>000</b> olan bölüğün adı söylenmez, yazarken yerine <b>000</b> konur.", 8, 8, 386, who(de)),
    ], num=26))

    w, h = 820, 360
    ay = char("ayse", 150, 96, 1.4, "happy", 1, "down")
    el = char("elif", 560, 106, 1.3, "proud", -1, "down")
    de = char("deniz", 690, 110, 1.3, "happy", -1, "wave", flip=True)
    sc = classroom(w, h, board=["MİLYAR · MİLYON", "BİN · BİR"], fy=320) + ay[0] + el[0] + de[0]
    P.append(panel("d27", 40, 474, w, h, sc, [
        b("Yani sayıları okumak ve yazmak bir <b>örüntüye</b> dayanıyor.", 240, 196, 290, who(ay)),
    ], tag="<b>Genelleme:</b> Sayıların yazılışı ve okunuşu, basamak değeri ve bölük kavramına dayalı bir örüntü içerir.", num=27))

    w, h = 820, 376
    ay = char("ayse", 120, 110, 1.38, "talk", 1, "point")
    el = char("elif", 640, 112, 1.3, "talk", -1, "down")
    de = char("deniz", 750, 118, 1.3, "happy", -1, "down")
    sc = corridor(w, h, 330)
    sc += notice_board(240, 50, 300, 250, [("KÜTÜPHANE", 26, INDIGO), ("KAMPANYASI", 26, INDIGO), ("İlçe hedefi:", 15, INK), ("1 250 000", 30, ORANGE), ("kitap", 15, INK)])
    sc += ay[0] + el[0] + de[0]
    P.append(panel("d28", 40, 848, w, h, sc, [
        b("Peki şu afişi okuyabilir misiniz?", 14, 14, 220, who(ay)),
        b("Bir milyon iki yüz elli bin kitap!", 556, 14, 250, who(el)),
    ], num=28))
    return "".join(P)

# =================== SAYFA 8 · Toparlama ve Sıra sende ===================
def page8():
    P = []
    w, h = 820, 400
    ne = char("nene", 120, 128, 1.32, "happy", 1, "down")
    el = char("elif", 372, 128, 1.3, "happy", 1, "down")
    ca = char("can", 520, 182, 1.05, "proud", -1, "wave")
    de = char("deniz", 690, 130, 1.3, "happy", -1, "down")
    sc = gym_stand(w, h, 320) + ne[0] + el[0] + ca[0] + de[0] + stand_front(w, h, 320) + card_box(260, 320)
    P.append(panel("d29", 40, 40, w, h, sc, [
        b("Bugün kaç sayı okudunuz acaba?", 12, 14, 230, who(ne)),
        b("<b>Milyarlarca!</b>", 560, 80, 150, who(ca)),
    ], cap=("bl", "Günün sonunda Dev Sayılar Standı'nın kart kutusu doldu."), num=29))

    w, h = 403, 380
    de = char("deniz", 92, 150, 1.05, "happy", 1, "hold")
    el = char("elif", 330, 150, 1.05, "happy", -1, "down", flip=True)
    sc = gym_stand(w, h, 330) + de[0] + el[0] + stand_front(w, h, 330)
    sc += ncard(160, 322, "4 500 000 000", "NEPTÜN", 22, -3)
    P.append(panel("d30", 40, 454, w, h, sc, [
        b("Üç sıfırı unutunca Neptün, Güneş'ten yakın olmuştu!", 8, 8, 210, who(de)),
        b("Tablo olmasa fark etmezdik.", 226, 8, 170, who(el)),
    ], num=30))

    ca = char("can", 96, 184, 0.92, "think", 1, "down")
    de = char("deniz", 334, 146, 1.05, "happy", -1, "point", flip=True)
    sc = gym_stand(w, h, 330) + ca[0] + de[0] + stand_front(w, h, 330)
    sc += btable(64, 300, groups("", "", "", ""), cw=22, sub=False, rh=32)
    P.append(panel("d31", 457, 454, w, h, sc, [
        b("Ben de büyüyünce dev sayıları okuyacağım.", 8, 8, 196, who(ca)),
        b("Önce üçer üçer ayırmayı öğren!", 214, 8, 182, who(de)),
    ], num=31))

    w, h = 820, 376
    el = char("elif", 640, 136, 1.0, "happy", 1, "wave")
    ca = char("can", 716, 176, 0.86, "happy", 0, "wave")
    de = char("deniz", 790, 140, 1.0, "happy", -1, "wave", flip=True)
    sc = f'<rect width="{w}" height="{h}" fill="#FFF7ED"></rect>'
    sc += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".35"></circle>' for x, y, r, c in [(620, 60, 30, ORANGE_L), (770, 40, 22, INDIGO_L), (700, 330, 40, ORANGE_L)])
    sc += btable(40, 250, groups("", "", "", ""), cw=34, rh=44)
    sc += el[0] + ca[0] + de[0]
    act = (f'<div style="position: absolute; left: 22px; top: 16px; width: 560px; display: flex; flex-direction: column; gap: 10px">'
           f'<h2 style="margin: 0; font-family: {DISP}; font-weight: 800; font-size: 38px; line-height: 1; color: {ORANGE}; text-shadow: 2px 2px 0 {INK}">Sıra sende, sayı avcısı!</h2>'
           f'<p style="margin: 0; font-size: 18px; font-weight: 700; line-height: 1.3">Evde, gazetede ya da internette 7 ile 12 basamak arası üç sayı bul: nüfus, uzaklık, bütçe… Her birini bölük tablosuna yerleştir ve okunuşunu yaz.</p>'
           f'<p style="margin: 0; font-size: 17px; font-weight: 800; color: {INDIGO}">Bonus: İçinde 000 bölüğü olan bir sayı bulabilir misin?</p></div>')
    P.append(panel("d32", 40, 848, w, h, sc, [], extra_html=act, num=32))
    return "".join(P)

pages = [
    ("Main.dc.html", "Sayfa 1 · Bilim şenliği yaklaşıyor", page1),
    ("Sayfa2.dc.html", "Sayfa 2 · Ansiklopedideki sayılar", page2),
    ("Sayfa3.dc.html", "Sayfa 3 · Bölük tablosu", page3),
    ("Sayfa4.dc.html", "Sayfa 4 · Neptün nereye kaçtı?", page4),
    ("Sayfa5.dc.html", "Sayfa 5 · Okurken kaybolan sıfırlar", page5),
    ("Sayfa6.dc.html", "Sayfa 6 · Bölük avı", page6),
    ("Sayfa7.dc.html", "Sayfa 7 · Kuralı bulduk", page7),
    ("Sayfa8.dc.html", "Sayfa 8 · Sıra sende", page8),
]
if __name__ == "__main__":
    for n, (fn, title, f) in enumerate(pages, 1):
        open(OUT + fn, "w").write(page(fn, title, title, n, f(), **META))
    print("ok", OUT)
