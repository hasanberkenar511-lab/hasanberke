# ElevenLabs karakter sesleri: senaryo hazırlama ve kayıtları repliklere bölme.
#
#   python reels/reel_elevenlabs.py senaryo 5-1-1-dev-sayilar
#       -> cikti/reels/<bölüm>/elevenlabs_senaryo.json: her karakterin tüm replikleri, aralarında [long pause]
#          (her karakter tek kayıtta okunur; ses bölüm boyunca aynı kalır)
#   python reels/reel_elevenlabs.py bol 5-1-1-dev-sayilar elif=elif.mp3 deniz=deniz.mp3 ...
#       -> kayıtları en uzun sessizliklerden repliklere böler, ses_kayit/<replik>.wav olarak yazar
#
# Sonra reel_audio.py ve reel_render.py yeniden çalıştırılır. Anlatıcı satırları ElevenLabs'e gönderilmez.
#
# Ses kadrosu (eleven_v4, ElevenLabs ses kütüphanesi):
SESLER = {
    "elif": "sJ0xHHPzz1LOio4QNlB0",       # Çağlayan – neşeli, çocuksu kadın sesi
    "deniz": "qHjcDL87pelA6RkUz0Ij",      # The Kid – Çocuk (Alex)
    "can": "wRfRD9nLN4QfAuuFAyqY",        # AliCan – genç, enerjik
    "ayse": "rtnDjO8siSxeTEeTVczO",       # Gözde – sıcak öğretmen sesi
    "nene": "9u6Mj3aHb83me7Jy6dpl",       # Hanife + [elderly voice]
    "ziyaretci": "nhdKQlPtAiGaPMemdVVb",  # Efe – genç erkek
}
import os, re, sys, json, subprocess

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cmd, SUB = sys.argv[1], sys.argv[2]
OUT = os.path.join(BASE, "cikti", "reels", SUB)
ILK = {"elif": "[childlike voice] ", "can": "[childlike voice] ", "ayse": "[warmly] ", "nene": "[elderly voice] [warmly] "}

if cmd == "senaryo":
    L = json.load(open(os.path.join(OUT, "replikler.json")))
    out = {}
    for who in SESLER:
        ls = [x for x in L if x["kim"] == who]
        if not ls: continue
        parts = []
        for i, x in enumerate(ls):
            t = x["konusma"]
            tag = "" if t.startswith("[") else "[excited] " if t.endswith("!") else "[curious] " if t.endswith("?") else ""
            parts.append((ILK.get(who, "") if i == 0 else "") + tag + t)
        out[who] = {"voice_id": SESLER[who], "ids": [x["id"] for x in ls], "script": " [long pause] ".join(parts)}
    json.dump(out, open(os.path.join(OUT, "elevenlabs_senaryo.json"), "w"), ensure_ascii=False, indent=1)
    for w, v in out.items(): print(w, len(v["ids"]), "replik,", len(v["script"]), "karakter")

elif cmd == "bol":
    sen = json.load(open(os.path.join(OUT, "elevenlabs_senaryo.json")))
    REC = os.path.join(OUT, "ses_kayit"); os.makedirs(REC, exist_ok=True)
    dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    for arg in sys.argv[3:]:
        who, f = arg.split("=", 1)
        ids = sen[who]["ids"]; n = len(ids); D = dur(f)
        log = subprocess.run(["ffmpeg", "-i", f, "-af", "silencedetect=noise=-40dB:d=0.2", "-f", "null", "-"], capture_output=True, text=True).stderr
        sil = [(a, b) for a, b in zip(map(float, re.findall(r"silence_start: ([\d.]+)", log)), map(float, re.findall(r"silence_end: ([\d.]+)", log))) if a > 0.05 and b < D - 0.05]
        if len(sil) < n - 1: sys.exit(f"{who}: {n} replik bekleniyordu, yalnızca {len(sil)+1} parça bulundu")
        ranked = sorted(sil, key=lambda s: s[1] - s[0], reverse=True)
        cuts = sorted(ranked[:n - 1])
        if len(ranked) >= n and (ranked[n - 2][1] - ranked[n - 2][0]) - (ranked[n - 1][1] - ranked[n - 1][0]) < 0.08:
            print(f"UYARI {who}: kesim noktaları belirsiz, parçaları dinleyerek kontrol edin")
        b = [0] + [x for c in cuts for x in c] + [D]
        for i, lid in enumerate(ids):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, b[2*i]-0.03):.3f}", "-to", f"{min(D, b[2*i+1]+0.12):.3f}",
                            "-i", f, "-ar", "48000", os.path.join(REC, lid + ".wav")], check=True)
        print(who, n, "replik ->", REC)
