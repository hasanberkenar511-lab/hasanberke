# Kesilmiş kayıtları konuşma tanımayla kontrol eder: python reels/reel_kontrol.py <bölüm> [karakter ...]
import os, sys, json, re, difflib, importlib.util
import librosa
from faster_whisper import WhisperModel
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUB = sys.argv[1]; WHO = sys.argv[2:]
OUT = os.path.join(BASE, "cikti", "reels", SUB)
sp = importlib.util.spec_from_file_location("ra", os.path.join(BASE, "reels", "reel_audio.py"))
src = open(os.path.join(BASE, "reels", "reel_audio.py")).read()
ns = {"re": re}; exec(src[src.index("BIR = "):src.index("# ---------- replik listesi")], ns)
def norm(t):
    t = ns["normalize"](re.sub(r"\[[^\]]*\]", "", t)).lower()
    return re.sub(r"[^a-zçğıöşü ]", " ", t.replace("'", "")).split()
sen = json.load(open(os.path.join(OUT, "elevenlabs_senaryo.json")))
L = {x["id"]: x for x in json.load(open(os.path.join(OUT, "replikler.json")))}
m = WhisperModel("small", device="cpu", compute_type="int8")
kotu = 0
for who in (WHO or sen):
    for lid in sen[who]["ids"]:
        y, _ = librosa.load(os.path.join(OUT, "ses_kayit", lid + ".wav"), sr=16000)
        s, _ = m.transcribe(y, language="tr", beam_size=1)
        hyp = " ".join(t.text for t in s)
        r = difflib.SequenceMatcher(None, norm(hyp), norm(L[lid]["konusma"])).ratio()
        flag = "  <-- KONTROL" if r < 0.6 else ""
        kotu += r < 0.6
        print(f"{lid:15} {r:.2f} | {hyp.strip()[:70]}{flag}")
print("sorunlu:", kotu)
