# Karakter seti — kitap kalitesi, 120x240 birimlik çizim alanı
INK = "#1F1B2E"
LW = 2.2

CH = {
    "elif":  dict(sk="#F3C9A4", sks="#DDA57D", sl="#F97316", sls="#C2410C", eye="#6B4226"),
    "deniz": dict(sk="#C98F65", sks="#A56F48", sl="#4F46E5", sls="#3730A3", eye="#3B2A20"),
    "can":   dict(sk="#F3C9A4", sks="#DDA57D", sl="#FACC15", sls="#CA8A04", eye="#3E6B3A"),
    "nene":  dict(sk="#EECDB0", sks="#D6A988", sl="#9D4E8D", sls="#7A3A6E", eye="#5A6B7A"),
    "ayse":  dict(sk="#D9A47C", sks="#B9825B", sl="#0F766E", sls="#0B5A53", eye="#4A3020"),
}

def _arm(pts_sleeve, pts_fore, hand, finger=None):
    s = " ".join(f"{x},{y}" for x, y in pts_sleeve)
    f = " ".join(f"{x},{y}" for x, y in pts_fore)
    out = (f'<polyline points="{f}" fill="none" stroke="{INK}" stroke-width="13.5" stroke-linecap="round" stroke-linejoin="round"></polyline>'
           f'<polyline points="{f}" fill="none" stroke="var(--sk)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"></polyline>'
           f'<polyline points="{s}" fill="none" stroke="{INK}" stroke-width="18.5" stroke-linecap="round" stroke-linejoin="round"></polyline>'
           f'<polyline points="{s}" fill="none" stroke="var(--sl)" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"></polyline>'
           f'<polyline points="{s}" fill="none" stroke="var(--sls)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" transform="translate(2.5 1.5)" opacity=".55"></polyline>')
    if finger:
        out += f'<path d="M{hand[0]} {hand[1]} L{finger[0]} {finger[1]}" stroke="{INK}" stroke-width="6" stroke-linecap="round"></path><path d="M{hand[0]} {hand[1]} L{finger[0]} {finger[1]}" stroke="var(--sk)" stroke-width="2.6" stroke-linecap="round"></path>'
    out += f'<circle cx="{hand[0]}" cy="{hand[1]}" r="6.4" fill="var(--sk)" stroke="{INK}" stroke-width="{LW}"></circle>'
    return out

def _mir(p):
    return [(120 - x, y) for x, y in p]

L_DOWN = ([(39, 112), (33, 140)], [(33, 140), (30, 166)], (30, 171))
L_HOLD = ([(39, 112), (36, 138)], [(36, 140), (53, 150)], (57, 151))
R_POINT = ([(81, 112), (97, 122)], [(97, 122), (110, 106)], (112, 103), (119, 94))
R_WAVE = ([(81, 112), (96, 96)], [(96, 96), (101, 72)], (102, 67))

def arm_symbols():
    def mirror(a):
        return (_mir(a[0]), _mir(a[1]), (120 - a[2][0], a[2][1])) + ((120 - a[3][0], a[3][1]),) if len(a) > 3 else (_mir(a[0]), _mir(a[1]), (120 - a[2][0], a[2][1]))
    down = _arm(*L_DOWN) + _arm(*mirror(L_DOWN))
    hold = _arm(*L_HOLD) + _arm(*mirror(L_HOLD))
    point = _arm(*L_DOWN) + _arm(*R_POINT)
    wave = _arm(*L_DOWN) + _arm(*R_WAVE)
    out = ""
    for n, b in (("down", down), ("hold", hold), ("point", point), ("wave", wave)):
        out += f'<symbol id="arms-{n}" viewBox="0 0 120 240" overflow="visible">{b}</symbol>\n'
    return out

S = f'stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"'

NECK = f'<path d="M53 88 L53 106 L67 106 L67 88 Z" fill="var(--sk)" {S}></path><path d="M60 92 L67 92 L67 104 L60 100 Z" fill="var(--sks)" opacity=".7"></path>'

FACE = (f'<circle cx="27" cy="66" r="7.5" fill="var(--sk)" {S}></circle><circle cx="93" cy="66" r="7.5" fill="var(--sk)" {S}></circle>'
        f'<path d="M26 64 Q24 98 60 99 Q96 98 94 64 Q94 26 60 26 Q26 26 26 64 Z" fill="var(--sk)" {S}></path>'
        f'<path d="M84 38 Q97 62 86 88 Q80 96 70 98 Q90 80 84 38 Z" fill="var(--sks)" opacity=".55"></path>'
        f'<path d="M60 70 Q56 78 62 79" fill="none" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"></path>'
        f'<ellipse cx="42" cy="80" rx="6.5" ry="3.6" fill="#F28B82" opacity=".45"></ellipse><ellipse cx="78" cy="80" rx="6.5" ry="3.6" fill="#F28B82" opacity=".45"></ellipse>')

def shoes(c1, c2="#FFFFFF"):
    return (f'<path d="M34 226 Q34 218 46 218 L56 218 L57 234 L32 234 Q30 230 34 226 Z" fill="{c1}" {S}></path>'
            f'<path d="M86 226 Q86 218 74 218 L64 218 L63 234 L88 234 Q90 230 86 226 Z" fill="{c1}" {S}></path>'
            f'<path d="M32 231 L57 231 M63 231 L88 231" stroke="{c2}" stroke-width="2.4"></path>')

BODY = {}
BODY["elif"] = (
    f'<rect x="43" y="186" width="12" height="36" fill="var(--sk)" {S}></rect><rect x="65" y="186" width="12" height="36" fill="var(--sk)" {S}></rect>'
    f'<rect x="43" y="206" width="12" height="14" fill="#FFFFFF" {S}></rect><rect x="65" y="206" width="12" height="14" fill="#FFFFFF" {S}></rect>'
    + shoes("#B91C1C") + NECK +
    f'<path d="M36 112 Q60 100 84 112 L88 166 Q60 172 32 166 Z" fill="#F97316" {S}></path>'
    f'<path d="M72 106 Q84 110 84 112 L88 166 Q80 168 74 168 Q78 136 72 106 Z" fill="#C2410C" opacity=".55"></path>'
    f'<path d="M48 104 L60 114 L72 104 L68 100 L60 106 L52 100 Z" fill="#FFFFFF" {S}></path>'
    f'<path d="M34 160 L86 160 L96 194 Q60 202 24 194 Z" fill="#4F46E5" {S}></path>'
    f'<path d="M46 164 L42 196 M60 164 L60 199 M74 164 L78 196" stroke="#3730A3" stroke-width="2"></path>'
    f'<path d="M34 160 L86 160 L87 167 L33 167 Z" fill="#3730A3" {S}></path>'
)
BODY["deniz"] = (
    f'<path d="M38 164 L82 164 L82 222 L64 222 L61 182 L59 182 L56 222 L38 222 Z" fill="#3B5B8C" {S}></path>'
    f'<path d="M70 168 L82 168 L82 222 L72 222 Z" fill="#2C4570" opacity=".6"></path>'
    + shoes("#FFFFFF", "#EA580C") + NECK +
    f'<path d="M42 104 Q60 92 78 104 L74 114 L46 114 Z" fill="#3730A3" {S}></path>'
    f'<path d="M35 112 Q60 102 85 112 L87 170 Q60 176 33 170 Z" fill="#4F46E5" {S}></path>'
    f'<path d="M73 108 Q85 112 85 112 L87 170 Q80 172 75 172 Q79 140 73 108 Z" fill="#3730A3" opacity=".6"></path>'
    f'<path d="M44 146 L76 146 L73 164 L47 164 Z" fill="#4338CA" {S}></path>'
    f'<path d="M54 108 L52 128 M66 108 L68 128" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round"></path>'
)
BODY["can"] = (
    f'<rect x="44" y="180" width="12" height="40" fill="var(--sk)" {S}></rect><rect x="64" y="180" width="12" height="40" fill="var(--sk)" {S}></rect>'
    + shoes("#DC2626") + NECK +
    f'<path d="M37 160 L83 160 L85 190 L62 190 L60 178 L58 190 L35 190 Z" fill="#0F766E" {S}></path>'
    f'<path d="M36 112 Q60 102 84 112 L85 166 Q60 172 35 166 Z" fill="#FACC15" {S}></path>'
    f'<path d="M72 108 Q84 112 84 112 L85 166 Q80 168 75 168 Q78 138 72 108 Z" fill="#CA8A04" opacity=".55"></path>'
    f'<path d="M60 124 L63 132 L72 132 L65 137 L68 146 L60 141 L52 146 L55 137 L48 132 L57 132 Z" fill="#EA580C" {S}></path>'
)
BODY["nene"] = (
    f'<path d="M34 112 Q60 100 86 112 L96 222 Q60 228 24 222 Z" fill="#FDF2E9" {S}></path>'
    f'<g fill="#F97316" opacity=".7"><circle cx="52" cy="140" r="2.4"></circle><circle cx="66" cy="158" r="2.4"></circle><circle cx="50" cy="178" r="2.4"></circle><circle cx="68" cy="196" r="2.4"></circle><circle cx="56" cy="210" r="2.4"></circle><circle cx="62" cy="124" r="2.4"></circle></g>'
    f'<path d="M34 112 Q44 106 50 106 L46 220 Q34 222 26 220 Z" fill="#9D4E8D" {S}></path>'
    f'<path d="M86 112 Q76 106 70 106 L74 220 Q86 222 94 220 Z" fill="#9D4E8D" {S}></path>'
    f'<path d="M78 110 L86 112 L94 220 L82 221 Z" fill="#7A3A6E" opacity=".6"></path>'
    + NECK + shoes("#6B3E26")
)
BODY["ayse"] = (
    f'<rect x="44" y="190" width="12" height="32" fill="var(--sk)" {S}></rect><rect x="64" y="190" width="12" height="32" fill="var(--sk)" {S}></rect>'
    + shoes("#1E1B4B") + NECK +
    f'<path d="M37 160 L83 160 L88 196 Q60 202 32 196 Z" fill="#1E1B4B" {S}></path>'
    f'<path d="M46 106 L74 106 L72 150 L48 150 Z" fill="#FFF7ED" {S}></path>'
    f'<path d="M35 112 Q46 104 52 106 L56 166 L33 166 Z" fill="#0F766E" {S}></path>'
    f'<path d="M85 112 Q74 104 68 106 L64 166 L87 166 Z" fill="#0F766E" {S}></path>'
    f'<path d="M76 108 L85 112 L87 166 L78 166 Z" fill="#0B5A53" opacity=".6"></path>'
    f'<rect x="70" y="126" width="13" height="17" rx="2" fill="#FFFFFF" {S}></rect><path d="M73 131 L80 131 M73 136 L78 136" stroke="{INK}" stroke-width="1.4"></path>'
)

BACK = {
    "elif": f'<path d="M24 62 Q18 20 60 20 Q102 20 96 62 L102 124 Q92 132 82 122 L82 92 L38 92 L38 122 Q28 132 18 124 Z" fill="#3B2314" {S}></path>',
    "deniz": "",
    "can": f'<path d="M70 24 Q100 10 112 26 Q104 30 90 36 Z" fill="#991B1B" {S}></path>',
    "nene": f'<circle cx="60" cy="22" r="13" fill="#CFCFD6" {S}></circle><path d="M52 18 Q60 12 68 18" fill="none" stroke="#A3A3AD" stroke-width="2"></path>',
    "ayse": f'<path d="M22 66 Q18 22 60 22 Q102 22 98 66 L100 100 Q90 106 82 98 L80 70 L40 70 L38 98 Q30 106 20 100 Z" fill="#5B3A29" {S}></path>',
}
FRONT = {
    "elif": (f'<path d="M26 62 Q24 24 60 24 Q96 24 94 62 Q88 44 74 40 Q68 50 56 45 Q44 52 34 47 Q29 53 26 62 Z" fill="#3B2314" {S}></path>'
             f'<path d="M42 32 Q54 27 68 31" fill="none" stroke="#7A5338" stroke-width="3" stroke-linecap="round"></path>'
             f'<rect x="78" y="36" width="13" height="6" rx="3" fill="#14B8A6" {S} transform="rotate(-25 84 39)"></rect>'),
    "deniz": (f'<path d="M25 60 Q20 40 32 33 Q32 20 47 23 Q53 13 66 19 Q78 13 86 26 Q100 30 95 48 Q97 56 93 60 Q88 46 77 44 Q67 51 57 44 Q45 51 34 46 Q29 52 25 60 Z" fill="#1F140E" {S}></path>'
              f'<path d="M46 28 Q56 23 66 26" fill="none" stroke="#4A3528" stroke-width="3" stroke-linecap="round"></path>'
              f'<circle cx="47" cy="66" r="9" fill="#FFFFFF" fill-opacity=".18" stroke="{INK}" stroke-width="2.4"></circle><circle cx="73" cy="66" r="9" fill="#FFFFFF" fill-opacity=".18" stroke="{INK}" stroke-width="2.4"></circle>'
              f'<path d="M56 65 Q60 62 64 65 M38 64 L28 62 M82 64 L92 62" fill="none" stroke="{INK}" stroke-width="2.2"></path>'),
    "can": (f'<path d="M27 56 L22 48 L30 50 M93 56 L98 48 L90 50" fill="#111" stroke="{INK}" stroke-width="2"></path>'
            f'<path d="M25 56 Q24 20 60 20 Q96 20 95 56 Q60 46 25 56 Z" fill="#DC2626" {S}></path>'
            f'<path d="M60 20 L60 50 M40 26 Q46 40 44 52 M80 26 Q74 40 76 52" fill="none" stroke="#991B1B" stroke-width="1.8"></path>'
            f'<circle cx="60" cy="21" r="3.5" fill="#991B1B" {S}></circle>'
            f'<path d="M30 54 Q60 46 90 54" fill="none" stroke="#FFFFFF" stroke-width="2.4"></path>'),
    "nene": (f'<path d="M26 62 Q26 28 60 28 Q94 28 94 62 Q86 42 62 41 Q38 42 26 62 Z" fill="#DADAE0" {S}></path>'
             f'<path d="M40 36 Q50 32 58 35 M66 34 Q76 33 84 40" fill="none" stroke="#A3A3AD" stroke-width="1.8"></path>'
             f'<circle cx="47" cy="66" r="8.5" fill="#FFFFFF" fill-opacity=".15" stroke="#7A3A6E" stroke-width="2.4"></circle><circle cx="73" cy="66" r="8.5" fill="#FFFFFF" fill-opacity=".15" stroke="#7A3A6E" stroke-width="2.4"></circle>'
             f'<path d="M55.5 65 Q60 62 64.5 65" fill="none" stroke="#7A3A6E" stroke-width="2.2"></path>'
             f'<circle cx="27" cy="76" r="2.6" fill="#EAB308" stroke="{INK}" stroke-width="1"></circle><circle cx="93" cy="76" r="2.6" fill="#EAB308" stroke="{INK}" stroke-width="1"></circle>'),
    "ayse": (f'<path d="M26 62 Q28 26 62 26 Q94 26 94 60 Q80 40 52 44 Q38 48 26 62 Z" fill="#5B3A29" {S}></path>'
             f'<path d="M50 32 Q62 28 76 32" fill="none" stroke="#8A5E45" stroke-width="3" stroke-linecap="round"></path>'),
}

def char_symbols():
    out = arm_symbols()
    for c in CH:
        out += f'<symbol id="{c}-back" viewBox="0 0 120 240" overflow="visible">{BACK[c]}</symbol>\n'
        out += f'<symbol id="{c}-body" viewBox="0 0 120 240" overflow="visible">{BODY[c]}</symbol>\n'
        out += f'<symbol id="{c}-front" viewBox="0 0 120 240" overflow="visible">{FRONT[c]}</symbol>\n'
    out += f'<symbol id="face" viewBox="0 0 120 240" overflow="visible">{FACE}</symbol>\n'
    return out

def expression(expr, look, eye):
    lk = look * 1.7
    e = ""
    def open_eye(x, big=False):
        ry = 7 if big else 6
        return (f'<ellipse cx="{x}" cy="66" rx="5.4" ry="{ry}" fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"></ellipse>'
                f'<circle cx="{x+lk}" cy="67" r="3.7" fill="{eye}"></circle><circle cx="{x+lk}" cy="67" r="1.8" fill="{INK}"></circle>'
                f'<circle cx="{x+lk+1.3}" cy="65.3" r="1.1" fill="#FFFFFF"></circle>')
    def happy_eye(x):
        return f'<path d="M{x-5.5} 68 Q{x} 60.5 {x+5.5} 68" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"></path>'
    brow = {"neutral": (55, 55, 0), "surprised": (50, 50, 0), "think": (51, 56, 1), "worried": (54, 54, 2)}
    if expr in ("happy", "proud"):
        e += happy_eye(47) + happy_eye(73)
        b = brow["neutral"]
    elif expr == "surprised":
        e += open_eye(47, True) + open_eye(73, True)
        b = brow["surprised"]
    elif expr == "think":
        e += open_eye(47) + open_eye(73)
        b = brow["think"]
    else:
        e += open_eye(47) + open_eye(73)
        b = brow["neutral"]
    if b[2] == 1:
        e += f'<path d="M41 {b[0]} Q47 {b[0]-3} 53 {b[0]}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"></path><path d="M67 {b[1]-1} L79 {b[1]+1}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"></path>'
    else:
        e += f'<path d="M41 {b[0]} Q47 {b[0]-3.5} 53 {b[0]-0.5}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"></path><path d="M67 {b[1]-0.5} Q73 {b[1]-3.5} 79 {b[1]}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"></path>'
    if expr in ("happy", "talk"):
        e += (f'<path d="M50 83 Q60 97 70 83 Z" fill="#7F1D1D" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"></path>'
              f'<path d="M55 90 Q60 86.5 65 90 Q60 94 55 90 Z" fill="#F87171"></path>')
    elif expr == "surprised":
        e += f'<ellipse cx="60" cy="87" rx="4.6" ry="5.6" fill="#7F1D1D" stroke="{INK}" stroke-width="1.8"></ellipse>'
    elif expr == "think":
        e += f'<path d="M52 87 Q57 84 62 87 T71 85" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"></path>'
    elif expr == "proud":
        e += f'<path d="M48 82 Q60 95 72 82 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"></path><path d="M49.5 84.5 L70.5 84.5" stroke="{INK}" stroke-width="1.2"></path>'
    else:
        e += f'<path d="M51 84 Q60 91 69 84" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"></path>'
    return e

def char(cid, cx, top, s, expr="neutral", look=0, arms="down", flip=False):
    """top = saç üstünün piksel konumu (yaklaşık birim y=20)."""
    c = CH[cid]
    y0 = top - 20 * s
    if flip:
        tr = f"translate({cx + 60*s:.1f} {y0:.1f}) scale({-s} {s})"
        look = -look
    else:
        tr = f"translate({cx - 60*s:.1f} {y0:.1f}) scale({s})"
    style = f"--sk:{c['sk']};--sks:{c['sks']};--sl:{c['sl']};--sls:{c['sls']}"
    u = lambda h: f'<use href="#{h}" width="120" height="240"></use>'
    svg = (f'<g transform="{tr}" style="{style}">' + u(f"{cid}-back") + u(f"{cid}-body") + u(f"arms-{arms}")
           + u("face") + expression(expr, look, c["eye"]) + u(f"{cid}-front") + '</g>')
    mouth = (cx, y0 + 86 * s)
    headc = (cx, y0 + 62 * s)
    return Char((svg, mouth, headc, 38 * s), cid)

class Char(tuple):
    """char() sonucu; ilk dört öğe eskisi gibi, .name karakter kimliği (Reels seslendirmesi için)."""
    def __new__(cls, items, name=""):
        o = super().__new__(cls, items); o.name = name; return o
