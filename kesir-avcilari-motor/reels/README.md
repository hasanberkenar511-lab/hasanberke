# Kesir Avcıları – Reels / Shorts motoru

Çizgi roman bölümlerini dikey (1080 × 1920, 30 fps) "hareketli çizgi roman" videolarına çevirir.
Her bölüm 3–4 kısma bölünür; her kısım 60–80 saniyedir ve bir soruyla biter.

## Nasıl çalışır

```bash
pip install piper-tts opencv-python-headless       # bir kez
python reels/reel_extract.py 5-1-1-dev-sayilar      # 1. kareleri katman katman yakalar (balonlar sırayla)
python reels/reel_audio.py   5-1-1-dev-sayilar      # 2. replik listesi + ses dosyaları + seslendirme_metni.csv
python reels/reel_render.py  5-1-1-dev-sayilar      # 3. videolar (tek kısım: ... 5-1-1-dev-sayilar 2)
```

Çıktılar `cikti/reels/<bölüm>/` altına yazılır: `<bölüm> kisim N.mp4`, `seslendirme_metni.csv`, `replikler.json`.

## Bölüm ayarı

`reels/bolumler/<bölüm>.json`:
- `kisimlar`: her kısmın kare aralığı, açılış kartı (önceki kısmı bağlayan soru) ve kapanış kartı (sıradaki kısma merak sorusu).
- `konusma`: seslendirmede balondan farklı okunacak satırlar (sayıların okunuşu, karakterin henüz okuyamadığı sayılar vb.).
- `gosterim`: videoda büyük kutuda gösterilecek metin (etkinlik karesi gibi).

Replik kimlikleri: `k07-bub1` = 7. karenin 2. balonu, `k09-tag` = kavram notu, `k05-cap` = anlatıcı kutusu,
`kisim2-acilis` / `kisim2-kapanis` = kısım kartları.

## Seslendirme

- **Gerçek kayıt:** `cikti/reels/<bölüm>/ses_kayit/<replik>.wav` (ya da .mp3/.m4a) koyun ve 2. ile 3. adımı yeniden çalıştırın.
  Video, kayıtların süresine göre kendiliğinden yeniden zamanlanır. Baştaki/sondaki sessizlik kırpılır, ses düzeyi eşitlenir.
- **Taslak ses:** kaydı olmayan replikler Piper (çevrimdışı, Türkçe) ile geçici olarak seslendirilir.
  Çocuk karakterler yetişkin sesin perdesi kaydırılarak yapılır; yayın için gerçek kayıt ya da kaliteli bir yapay ses önerilir.
  Piper ses dosyaları `~/piper-voices/` içinde aranır (`tr_TR-fahrettin-medium`, `tr_TR-fettah-medium`).
- `seslendirme_metni.csv` seslendirmenin okuyacağı listedir: dosya adı, kim, okunacak metin, taslak süre.

## Kare yerleşimi

Kare penceresi platform düğmelerinden uzak tutulur (sol 60 px, üst 372 px, 960 × 1090).
Anlatıcı kutusu ve kavram notu karenin içinde değil, videoda büyük yazıyla gösterilir.
Konuşan karakterin balonu belirirken kamera konuşana kayar; anlatım satırlarında kare yavaşça kaydırılır.
