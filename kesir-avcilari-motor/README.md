# Kesir Avcıları – Çizim Motoru

TYMM matematik çizgi roman serisinin (1–7. sınıf) karakterlerini ve sayfalarını çizen kod.
İlk örnek bölüm: **Kermesteki Kesirler** (5. sınıf, MAT.5.1.3).

## Klasör yapısı

| Dosya / klasör | Ne işe yarar |
| --- | --- |
| `chars.py` | Karakter seti: Elif, Deniz, Can, Nene, Ayşe Öğretmen. Gövde, kol pozları (`down`, `point`, `wave`, `hold`), ifadeler (`neutral`, `happy`, `talk`, `surprised`, `think`, `proud`), bakış yönü ve aynalama. |
| `build.py` | Sayfa ve kare altyapısı: mekânlar (bahçe, mutfak, kermes, defter), nesneler (tepsi, kurdele, sayı doğrusu, kurabiye, sürahi), konuşma balonları ve kuyrukları, anlatıcı kutusu, kavram notu bandı, sayfa şablonu. |
| `pages.py` | Örnek bölümün 4 sayfası ve 16 karesi. Yeni bölümler bu dosya örnek alınarak yazılır. |
| `bolum_5_1_1.py` | 5. sınıf Tema 1, Bölüm 1: **Dev Sayılar Standı** (MAT.5.1.1), 32 kare / 8 sayfa. Çıktısı `cikti/tuval/5-1-1-dev-sayilar/`. |
| `bolum_5_1_2.py` | 5. sınıf Tema 1, Bölüm 2: **Gezi Planlama Ekibi** (MAT.5.1.2), 32 kare / 8 sayfa. Çıktısı `cikti/tuval/5-1-2-gezi-planlama/`. Temanın ortak tuval dizini: `cikti/tuval/5-tema1-canvas.json`. |
| `preview.py` | Sayfaları tarayıcıda açar, balon yüksekliklerini ölçüp `heights.json`'a yazar ve önizleme görsellerini (`cikti/onizleme`) üretir. |
| `pdf.py` | 4 sayfayı 17 × 24 cm boyutunda tek bir PDF'te birleştirir (`cikti/pdf`). |
| `reels/` | Bölümleri dikey Reels/Shorts videolarına çevirir (kareler, seslendirme, video). Ayrıntı: `reels/README.md`. |
| `plan_calc.py` | Seri planındaki bölüm, kare ve sayfa hesapları. |
| `fonts/` | Nunito ve Baloo 2 yazı tipleri (SIL Open Font License). Türkçe karakterleri destekler. |
| `cikti/tuval/` | Claude tasarım tuvaline yüklenen `.dc.html` sayfaları ve `canvas.json`. |

## Çalıştırma

```bash
pip install -r requirements.txt
python -m playwright install chromium      # Chrome kuruluysa gerekmez
# Yazı tiplerini sisteme kurun: fonts/ klasöründeki iki dosyaya çift tıklayın.

python pages.py      # sayfaları üretir (cikti/tuval)
python preview.py    # balonları ölçer + önizleme görselleri
python pages.py      # ölçülen balon yükseklikleriyle kuyrukları düzeltir
python pdf.py        # 17 x 24 cm PDF (cikti/pdf)
```

Yeni bölümler kendi klasörüne yazılır; önizleme ve PDF'e klasör adını verin:

```bash
python bolum_5_1_1.py
python preview.py 5-1-1-dev-sayilar
python bolum_5_1_1.py
python preview.py 5-1-1-dev-sayilar
python pdf.py 5-1-1-dev-sayilar "5-1-1 Dev Sayilar Standi"
```

`build.py`'deki `page()` artık kitap başlığı, öğrenme çıktısı kodu ve alt bilgi alır (`series`, `code`, `footer`, `grade`). 5. sınıf Tema 1 için eklenen mekânlar: `corridor`, `classroom`, `home_room`, `gym_stand` + `stand_front`; nesneler: `btable` (bölük tablosu), `ncard` (sayı kartı), `calculator`, `book`, `open_book`, `planet`, `notice_board`. Bölüm 2 için: `school_front`, `minibus`, `seat_block` (koltuk şeması), `division` (bölme işlemi), `col_add` (alt alta işlem), `paper`, `two_cols` (verilenler/istenen), `water_crate`, `pogaca_tray`, `cinema_rows`, `person`.

Chrome başka bir yerdeyse: `CHROME_PATH=/yol/chrome python preview.py`

## Yeni bir bölüm eklemek

1. `pages.py` içindeki bir `pageN()` fonksiyonunu kopyalayın.
2. Her kare için `panel(kimlik, x, y, genişlik, yükseklik, sahne, balonlar, cap=..., tag=..., num=...)` çağırın.
3. Karakterleri `char("elif", merkez_x, üst_y, ölçek, ifade, bakış, kol_pozu, flip=...)` ile yerleştirin. Bu fonksiyon, balon kuyruğu için konum bilgisini de döndürür: `who(karakter)`.
4. Balonlar: `b("metin", x, y, genişlik, who(karakter))`. Metin içinde `<b>3/4</b>` vurgu yapar.

Claude ile devam ederken bu klasörü paylaşmanız yeterlidir. Claude buradan okuyup kaldığı yerden devam eder.

## Baskı ölçüsü

Seri **17 × 24 cm** basılır. Sayfalar 900 × 1272 piksel çizilir (900 px = 170 mm), bu yüzden oran aynıdır ve okulda A4'e büyütülerek de basılabilir.
Yazı boyları `build.py`'nin başındadır: balon `BUB_FS = 20.5` (≈11 punto), anlatıcı ve kavram notu 17 px (≈9 punto).
İlkokul kitaplarında sayfa başına 3 kare ve ≈12 punto balon yazısı kullanılacak.

`preview.py` her çalıştığında balon, anlatıcı kutusu ve kavram notlarının birbirine binip binmediğini ya da kareden taşıp taşmadığını kontrol eder ve sorunları listeler.
