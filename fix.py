# Seyahat Planlama Uygulaması — CLAUDE.md

> Proje 9 — Database Programlama dersi ödevi.
> Geliştirici: Beko (Türkiye, üniversite 1. sınıf).

## Proje

Kullanıcıların seyahat planı oluşturduğu, konaklama bilgileri ve günlük rota/aktivite listesi tuttuğu bir planlama uygulaması. PyQt5 ile masaüstü. JSON kalıcılık.

## Hocanın gereksinimleri

- **Min. 3 ana sınıf** — bu projede `Seyahat`, `Konaklama`, `Plan`
- Sınıflarda **attribute + method açıkça** tanımlanmalı
- **List / Dict** veri yapıları (Plan içinde `aktiviteler: list[str]` ve `rota: list[str]`)
- Konsol veya GUI menü — **GUI tercih**, PyQt5
- Kullanım kılavuzu + kod açıklamaları

## Tech stack

- **Python 3.10+**
- **PyQt5** — GUI
- **JSON** — kalıcılık (`data/seyahatler.json`)
- **PBKDF2-HMAC-SHA256** — login
- Hiçbir SQL/ORM yok

## Tasarım dili — KÜTÜPHANE EDITORIAL ile aynı

- **Palet:** kağıt beyazı `#fdfdfb`, mürekkep `#0e0e0c`, accent kırmızı `#c9302c`
- **Tipografi:** Playfair Display + Inter
- **Köşeler 0px radius**, gradient yok
- Kütüphane projesindeki tüm bileşen kuralları geçerli

## Sınıf tasarımı (ödev spec'i + genişletme)

### `Seyahat`
- `seyahat_id: int`
- `gidis_yeri: str` (şehir/ülke)
- `tarih: datetime` (gidiş tarihi)
- `donus_tarihi: datetime` (genişletme — bitiş)
- `kullanici_id: int` (genişletme — kim planladı)
- `konaklama: Konaklama | None` (composition — bir seyahatin tek konaklaması)
- `planlar: list[Plan]` (composition — günlük planlar listesi, her gün bir Plan)
- `notlar: str` (genişletme)
- **Metodlar:**
  - `gun_sayisi() -> int` — `(donus_tarihi - tarih).days + 1`
  - `toplam_butce() -> float` — konaklama fiyatı + (gerekirse aktivite ücretleri)
  - `aktif_mi() -> bool` — bugün tarih aralığında mı
  - `gelecek_mi() -> bool`
  - `gecmis_mi() -> bool`
  - `to_dict()` / `from_dict(d)`

### `Konaklama`
- `otel_adi: str`
- `fiyat: float` (gecelik veya toplam — karar: **gecelik** olsun, daha esnek)
- `adres: str` (genişletme)
- `oda_tipi: str` (genişletme — Tek Kişilik / Çift Kişilik / Suite)
- **Metodlar:**
  - `toplam_fiyat(gun_sayisi: int) -> float` — `fiyat * gun_sayisi`
  - `to_dict()` / `from_dict(d)`

### `Plan`
- `gun: int` (1, 2, 3... seyahatin kaçıncı günü)
- `tarih: datetime` (genişletme — o güne karşılık gelen gerçek tarih)
- `rota: list[str]` (gezilecek yerler sırası — örn ["Sultanahmet", "Ayasofya", "Topkapı Sarayı"])
- `aktiviteler: list[str]` (yapılacak şeyler — örn ["Sabah kahvaltısı", "Müze gezisi", "Akşam yemeği"])
- **Metodlar:**
  - `rota_ekle(yer: str)`
  - `aktivite_ekle(aktivite: str)`
  - `rota_sil(yer: str)`
  - `to_dict()` / `from_dict(d)`

### `Kullanici` (4. sınıf — login için)
- `kullanici_id: int`
- `ad: str`
- `email: str`

## Klasör yapısı

```
seyahat_planlama/
├── main.py
├── requirements.txt
├── data/
│   └── seyahatler.json           # Tüm seyahatler tek dosyada (içinde konaklama + planlar nested)
│   └── kullanicilar.json
├── backend/
│   ├── __init__.py
│   ├── seyahat.py
│   ├── konaklama.py
│   ├── plan.py
│   ├── kullanici.py
│   ├── veri_yoneticisi.py
│   ├── auth.py
│   └── seed.py                   # 6 örnek seyahat (geçmiş + aktif + gelecek karışık)
└── frontend/
    ├── tema.py
    ├── login.py
    ├── ana_pencere.py
    ├── widgets/
    │   ├── bilesenler.py
    │   └── diyaloglar.py         # SeyahatDiyalog, KonaklamaDiyalog, PlanDuzenle
    └── views/
        ├── dashboard.py          # Yaklaşan seyahatler + metrikler
        ├── seyahatler.py         # Tüm seyahatler kart grid
        ├── seyahat_detay.py      # Tek seyahat detayı (konaklama + günlük planlar)
        ├── takvim.py             # (opsiyonel) Aylık takvim görünümü
        └── raporlar.py           # En çok gidilen yer, toplam harcama, vs
```

## Sayfalar (5 sayfa)

1. **Dashboard** — 4 metrik kart (Toplam Seyahat / Aktif Seyahat / Yaklaşan / Toplam Harcama), yaklaşan seyahatler kart listesi
2. **Seyahatler** — tüm seyahatler kart grid: gidiş yeri (büyük serif), tarih aralığı, gün sayısı, otel adı, durum rozeti (GEÇMİŞ / AKTİF / YAKLAŞIYOR — örn "12 GÜN KALDI")
3. **Seyahat Detay** — tek seyahat: büyük başlık (gidiş yeri), tarih aralığı, konaklama bilgileri kartı (otel, fiyat, oda tipi), aşağıda günlük planlar (her gün için ayrı kart — rota listesi + aktivite listesi)
4. **Takvim** (opsiyonel — zaman varsa) — aylık takvim, seyahat tarihleri renkli noktayla işaretli
5. **Raporlar** — en çok ziyaret edilen şehirler, toplam harcama, ortalama seyahat süresi, CSV export

## Önemli mimari kararlar

- **Seyahat ile ilgili her şey tek dosyada nested:** `data/seyahatler.json` içinde her seyahat objesi konaklama + planlar dict olarak gömülü. Çünkü Konaklama bağımsız anlam taşımıyor — bir seyahate ait.
- **Plan günlere göre otomatik üretilebilir:** Yeni seyahat oluşturulduğunda `gun_sayisi()` kadar boş Plan objesi otomatik eklenir, kullanıcı sonradan içlerini doldurur.
- **Tarih validasyonu:** `donus_tarihi >= tarih` kontrolü zorunlu.
- **Geçmiş seyahatler düzenlenemez:** `gecmis_mi()` true ise düzenle butonu disabled (veya sadece notlar değiştirilebilir).
- **Konaklama zorunlu değil:** Bazı seyahatlerde konaklama olmayabilir (günübirlik). `Konaklama | None` olabilmeli.

## Seed verisi

**6 seyahat (karışık zaman):**

1. **Kapadokya** — geçmiş (1 ay önce, 3 gün), Otel: Cave Hotel, 1500 TL/gece, planlar: balon turu, peri bacaları, Göreme açıkhava müzesi
2. **Antalya** — geçmiş (2 hafta önce, 5 gün), Otel: Sea View Resort, 2200 TL/gece, planlar: Düden şelalesi, Aspendos, Konyaaltı plajı
3. **İstanbul (iş gezisi)** — aktif (bugün başladı, 4 gün), Otel: Bosphorus Hotel, 3000 TL/gece, planlar: konferans, Sultanahmet, Galata
4. **Bodrum** — yaklaşan (2 hafta sonra, 7 gün), Otel: Beach Resort, 1800 TL/gece, planlar: yat turu, antik tiyatro, plaj
5. **Trabzon** — yaklaşan (1 ay sonra, 4 gün), Otel: Karadeniz Otel, 1200 TL/gece, planlar: Uzungöl, Sümela manastırı, Ayder yaylası
6. **Eskişehir** — yaklaşan (3 hafta sonra, 2 gün), Konaklama yok (günübirlik gibi), planlar: Odunpazarı, Sazova parkı

## Komutlar

```bash
pip install -r requirements.txt
python main.py
```

Login: `admin / admin123`

## Beko'nun çalışma stili

- **Türkçe** — `seyahat_id`, `konaklama`, `plan_ekle` (snake_case)
- **Kütüphane projesinden bileşen kopyala**
- **Çakışan QSS yerine inline stylesheet**
- **Min-width 96 rozet, min-height 28**
- **Login pencere boyutu 1080x680**

## Kütüphane projesinden direkt taşınacak dosyalar

- `frontend/tema.py`
- `frontend/widgets/bilesenler.py`
- `backend/auth.py`
- `frontend/login.py` — adapt: "The Library" → "Yol Defteri" veya "Seyyah"
- `frontend/ana_pencere.py` — sayfa importları

## Domain-specific yeni bileşenler

- **TarihAraligiKart** — başlangıç tarihi - bitiş tarihi şık gösterimi (ay isimleri italic)
- **GunlukPlanKart** — bir günün planını gösterir: "GÜN 1" başlık + numaralı rota listesi + bullet aktivite listesi (gazete numaralı stil)
- **DurumRozeti** — özel: GEÇMİŞ (notr/gri), AKTİF (basari/yeşil), "12 GÜN KALDI" (uyari/altın)
- **HaritaPlaceholder** (opsiyonel) — gerçek harita yerine SVG/QPainter ile şehir adı + dekoratif çizgiler. Gerçek harita API'si projeyi karmaşıklaştırır.

## Marka adı ve branding

- Uygulama adı: **Yol Defteri** (veya "Seyyah", Beko karar verir)
- Sidebar başlık: "Yol Defteri" + alt etiket "SEYAHAT PLANLAMA"
- Login sloganı: "Yolculuğunu planla, anılarını biriktir." gibi

## Test senaryoları

1. Yeni seyahat ekleme → tarih kontrolü (donus >= gidis)
2. Konaklama ekleme/güncelleme
3. Plan günlerine rota/aktivite ekleme
4. Seyahat süresi hesaplama (gun_sayisi)
5. Toplam bütçe hesaplama (otel x gün sayısı)
6. Geçmiş seyahati düzenleme yasaklı mı kontrol
7. Aktif/yaklaşan/geçmiş filtreleri çalışıyor mu
8. JSON kalıcılık

## TODO sırası

1. `backend/konaklama.py`, `backend/plan.py` (en alt seviye, bağımsız)
2. `backend/seyahat.py` (Konaklama + list[Plan] içerir)
3. `backend/kullanici.py`, `backend/auth.py`
4. `backend/veri_yoneticisi.py` — nested JSON serialize/deserialize çok dikkatli
5. `backend/seed.py`
6. Backend CLI testi
7. `frontend/tema.py` + `bilesenler.py` kopyala
8. Yeni bileşenler: `TarihAraligiKart`, `GunlukPlanKart`
9. `login.py` adapt
10. `ana_pencere.py`
11. Sayfaları yaz: dashboard → seyahatler → seyahat_detay → raporlar (takvim opsiyonel, son)
12. Diyaloglar
13. Test + screenshot
14. ZIP paketle

## Önemli detaylar

- **Tarih formatı:** `%d.%m.%Y` her yerde tutarlı olsun. Rozet içinde `%d.%m.%y`.
- **Tarih aralığı gösterimi:** "12-19 Ekim 2026" şeklinde (ay ortak ise tek yaz). Kütüphanedeki `strftime('%d %B %Y')` benzeri Türkçe ay isimleri için `locale` ayarı veya manuel dict.
- **Türkçe ay isimleri:** Python `locale` Linux'ta tutarsız olabilir, manuel dict tut: `{1:'Ocak', 2:'Şubat', ...}`.
- **Geçmiş seyahatlerde "anı" notları:** Düzenlemeye değil, salt okunur görünüm. Sayfa detayda "Bu seyahat tamamlandı" şeklinde notr rozet.