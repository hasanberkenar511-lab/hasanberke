# Reels 2. adım: replik listesi, seslendirme metni ve ses dosyaları.
# Kullanım: python reels/reel_audio.py 5-1-1-dev-sayilar
#
# Her replik için ses şu sırayla aranır:
#   1) cikti/reels/<klasör>/ses_kayit/<replik>.wav|.mp3|.m4a  -> gerçek kayıt (oyuncu, öğretmen, ElevenLabs...)
#   2) yoksa Piper ile GEÇİCİ yapay ses üretilir (cikti/reels/<klasör>/ses_taslak/)
# Ayrıca seslendirme_metni.csv yazılır: seslendirmeni kayıt yaparken okuyacağı liste.
import os, re, sys, json, csv, subprocess, wave

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUB = sys.argv[1]
OUT = os.path.join(BASE, "cikti", "reels", SUB)
CFG = json.load(open(os.path.join(BASE, "reels", "bolumler", SUB + ".json")))
MAN = json.load(open(os.path.join(OUT, "kareler.json")))
VOICES = os.environ.get("PIPER_VOICES", os.path.expanduser("~/piper-voices"))

# Taslak oyuncu kadrosu: (Piper sesi, perde kayması [yarım ton], hız çarpanı [>1 yavaş])
CAST = {
    "anlatici": ("fahrettin", 0, 1.00),
    "ayse":     ("fettah",    1, 1.00),
    "nene":     ("fettah",   -2, 1.12),
    "elif":     ("fettah",    5, 0.95),
    "deniz":    ("fahrettin", 7, 0.92),
    "can":      ("fettah",    8, 0.92),
    "ziyaretci":("fahrettin", 4, 0.95),
}
AD = {"sessiz": "(sessiz yazı)", "anlatici": "Anlatıcı", "ayse": "Ayşe Öğretmen", "nene": "Nene", "elif": "Elif", "deniz": "Deniz", "can": "Can", "ziyaretci": "Ziyaretçi"}

# ---------- Türkçe sayı okuma (geçersiz kılınmayan satırlar için) ----------
BIR = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
ON = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
BOLUK = ["", "bin", "milyon", "milyar", "trilyon"]
def uc(n):
    y, o, b = n // 100, n // 10 % 10, n % 10
    return ((BIR[y] + " " if y > 1 else "") + ("yüz " if y else "") + (ON[o] + " " if o else "") + BIR[b]).strip()
def sayi_oku(n):
    if n == 0: return "sıfır"
    parts, i = [], 0
    while n:
        g = n % 1000
        if g:
            w = "bin" if (i == 1 and g == 1) else (uc(g) + (" " + BOLUK[i] if i else ""))
            parts.insert(0, w.strip())
        n //= 1000; i += 1
    return " ".join(parts)
def normalize(t):
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("×", " çarpı ").replace("÷", " bölü ").replace("=", " eşittir ").replace(" + ", " artı ")
    t = re.sub(r"\bTL\b", "lira", t)
    t = re.sub(r"(\d{1,3}(?:[ \u00a0]\d{3})+|\d+)'(\w+)", lambda m: sayi_oku(int(re.sub(r"\D", "", m.group(1)))) + m.group(2), t)
    t = re.sub(r"(\d+)/(\d+)", lambda m: f"{sayi_oku(int(m.group(2)))}de {sayi_oku(int(m.group(1)))}", t)
    t = re.sub(r"\b000\b", "üç sıfır", t)
    t = re.sub(r"\d{1,3}(?:[  ]\d{3})+|\d+", lambda m: sayi_oku(int(re.sub(r"\D", "", m.group(0)))), t)
    t = re.sub(r"\bkm\b", "kilometre", t)
    t = t.replace("→", ",").replace("“", "").replace("”", "").replace("…", "...")
    return re.sub(r"\s+", " ", t).strip()

# ---------- replik listesi ----------
# anlatim: "sesli" -> anlatıcı kutuları anlatıcı sesiyle okunur (eski bölümler)
#          "sessiz" -> anlatıcı kutuları yalnızca yazı olarak görünür; kavram notunu ve etkinliği karakterler okur
SESSIZ = CFG.get("anlatim", "sesli") == "sessiz"
TAG_SES = CFG.get("kavram_notu_sesi", "anlatici")
ETK_SES = CFG.get("etkinlik_sesi", "anlatici")
def sessiz_sure(t):
    return round(min(max(0.6 + 0.025 * len(t), 1.0), 1.8), 2)
lines = []
for k in MAN["kareler"]:
    bi = 0
    items = k["items"]
    if not items and f"{k['id']}-cap" in CFG["konusma"]:
        items = [{"kind": "cap", "who": "", "text": CFG["konusma"][f"{k['id']}-cap"], "x": 0, "y": 0, "w": k["W"], "h": k["H"], "sentetik": True}]
        k["items_sentetik"] = items
    for n, it in enumerate(items):
        if it["kind"] == "bub":
            lid = f"{k['id']}-bub{bi}"; bi += 1
            who = it["who"] or "ziyaretci"
        else:
            lid = f"{k['id']}-{it['kind']}"
            who = ETK_SES if it.get("sentetik") else TAG_SES if it["kind"] == "tag" else ("sessiz" if SESSIZ else "anlatici")
        speech = CFG["konusma"].get(lid) or normalize(it["text"])
        lines.append(dict(id=lid, kare=k["id"], durum=n + 1, kim=who, metin=it["text"], konusma=speech))
for p in CFG["kisimlar"]:
    for part in ("acilis", "kapanis"):
        if p.get(part):
            q = p[part]
            lines.append(dict(id=f"kisim{p['no']}-{part}", kare="", durum=0, kim=q.get("kim", "anlatici"),
                              metin=q.get("metin") or q.get("soru") or q.get("alt", ""), konusma=q["ses"]))

# ---------- ses ----------
REC = os.path.join(OUT, "ses_kayit"); TAS = os.path.join(OUT, "ses_taslak"); FIN = os.path.join(OUT, "ses")
for d in (REC, TAS, FIN): os.makedirs(d, exist_ok=True)
_models = {}
def piper(voice, text, path, length):
    from piper import PiperVoice, SynthesisConfig
    if voice not in _models:
        _models[voice] = PiperVoice.load(os.path.join(VOICES, voice + ".onnx"), config_path=os.path.join(VOICES, voice + ".onnx.json"))
    with wave.open(path, "wb") as w:
        _models[voice].synthesize_wav(re.sub(r"\[[^\]]*\]\s*", "", text), w, syn_config=SynthesisConfig(length_scale=length, noise_scale=0.55, noise_w_scale=0.7))

def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)

for L in lines:
    if L["kim"] == "sessiz":
        L["sure"], L["kaynak"] = sessiz_sure(L["metin"]), "sessiz"; continue
    out = os.path.join(FIN, L["id"] + ".wav")
    rec = next((os.path.join(REC, L["id"] + e) for e in (".wav", ".mp3", ".m4a", ".ogg") if os.path.exists(os.path.join(REC, L["id"] + e))), None)
    if rec:
        src, L["kaynak"] = rec, "kayıt"
        filt = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-1.5"
    else:
        voice, semi, length = CAST[L["kim"]]
        src = os.path.join(TAS, L["id"] + ".wav"); L["kaynak"] = "taslak"
        key = os.path.join(TAS, L["id"] + ".txt")
        if not (os.path.exists(src) and os.path.exists(key) and open(key).read() == f"{L['kim']}|{L['konusma']}"):
            piper(voice, L["konusma"], src, length)
            open(key, "w").write(f"{L['kim']}|{L['konusma']}")
        filt = (f"rubberband=pitch={2 ** (semi / 12):.4f}:formant=shifted," if semi else "") + "loudnorm=I=-16:TP=-1.5"
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(src):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", filt, "-ar", "48000", "-ac", "1", out], check=True)
    L["sure"] = round(dur(out), 3)

json.dump(lines, open(os.path.join(OUT, "replikler.json"), "w"), ensure_ascii=False, indent=1)
with open(os.path.join(OUT, "seslendirme_metni.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["dosya_adi", "kisim", "kim", "okunacak_metin", "balondaki_metin", "taslak_sure_sn"])
    for L in lines:
        if L["kim"] == "sessiz": continue
        kno = next((p["no"] for p in CFG["kisimlar"] if L["kare"] and p["kareler"][0] <= L["kare"] <= p["kareler"][1]), L["id"][5] if L["id"].startswith("kisim") else "")
        w.writerow([L["id"] + ".wav", kno, AD[L["kim"]], L["konusma"], L["metin"], L["sure"]])
print(len(lines), "replik;", sum(L["kaynak"] == "sessiz" for L in lines), "sessiz,", sum(L["kaynak"] == "kayıt" for L in lines), "kayıt,", sum(L["kaynak"] == "taslak" for L in lines), "taslak")
