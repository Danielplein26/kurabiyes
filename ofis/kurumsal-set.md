# Kurumsal Yılbaşı Setleri — Taslak (Aralık 2026)

_Hazırlayan: Kurumsal Hediye Uzmanı · 1 Aralık 2026 (Salı) · Backlog #26, Plan A3 · Durum: TASLAK. Hiçbir şey gönderilmedi. Min. adet, nihai fiyat ve gönderim 🟡 Ümit kararıdır._

## Hesap yöntemi ve kaynaklar (tüm rakamlar Python ile hesaplandı)
- **Site fiyatı:** `index.html` EMBEDDED_SITE_DATA → products, Python ile okundu: 10'lu 990 · 36'lı koli 2.345 · Sade met helvası 213 · Çikolatalı kestane 240 gr 170.
- **Birim maliyet:** CLAUDE.md bölüm 6 (10'lu 300 · 36'lı 1.080 · sade met 110 · çikolatalı kestane 80). Kurabiye maliyetine işçilik/ambalaj/sabit gider dahil.
- **Kargo (gerçek panel referansı, 11–29 Kas):** tek 5'li ≈ 111 · 5 desi ≈ 168 · 11–16 desi ≈ 242–249 TL. **Aşağıdaki desi eşleştirmeleri TAHMİNDİR** (10'lu ve karma set için 5 desi = 168; 36'lı koli için 11–16 desi üst değeri = 249). Gerçek desi kargo panelinden teyit edilmeli; tahmin bu yüzden muhafazakâr alındı.
- **iyzico:** kartta %3 (site fiyatı üzerinden), havalede yok.
- **Taban fiyat kuralı (backlog #26):** taban = (maliyet + kargo) × 1,15. Kurumsal fiyat site fiyatını aşmaz.
- **Kademe iskontosu (20 / 50 / 100 adet = %5 / %10 / %15):** bu oranlar benim önerimdir, kaynak kuralı yoktur (🟡). Fiyat = site fiyatı × (1 − iskonto), 5 TL'ye aşağı yuvarlanır (site fiyatını aşmasın diye). Her kademe tabanın üstünde kalıyor (Python kontrolü: hepsi "ok").
- **KDV:** Site fiyatlarının KDV dahil/hariç durumu ve kurumsal faturada KDV'nin nasıl gösterileceği elimde **veri yok**. Tüm tutarlar "site fiyatı mantığıyla" yazıldı. Teklif öncesi muhasebeciye sorulmalı (🟡, madde 6).

## Set önerileri (hepsi mevcut site ürünü; yeni ürün/ambalaj yok)

| Set | İçerik | Site fiyatı | Maliyet | Kargo (tahmin) | Taban (×1,15) |
|---|---|---|---|---|---|
| **A — Kişi Başı Hediye** | 1 × 10'lu paket (10 × 200 gr leblebi kurabiyesi) | 990 | 300 | 168 (5 desi, ayrı adrese) | **538,20** |
| **B — Ofis İkram Kolisi** | 1 × 36'lı koli (7,2 kg) | 2.345 | 1.080 | 249 (11–16 desi üst değer) | **1.528,35** |
| **C — Karma Hediye** | 10'lu + sade met helvası 400 gr + çikolatalı kestane şekeri 240 gr (Bursa'nın kestane şekeri) | 1.373 (990+213+170) | 490 (300+110+80) | 168 (5 desi, tahmin) | **756,70** |

Not: Set C'de ürünler site üzerinde ayrı ayrı satılan kalemlerdir; kurumsal "set" olarak aynı kolide toplanması operasyonel birleştirmedir, yeni ambalaj yapılmaz. Site'deki "Üçlü Paket" (795) CLAUDE.md'ye göre tek başına zarar eder (maliyet 470, kargo hariç bile marjı çok ince); kurumsal teklife **konmadı**.

## Kademe tabloları (adet başı; kâr = fiyat − maliyet − kargo; ayrıca kart/havale)

### Set A — 10'lu paket, her kişiye ayrı adrese (kargo 168 tahmin)
| Adet | İskonto | Kurumsal fiyat | Kâr (havale) | Marj | Kâr (kart, −%3) | Toplam kâr (havale) | Toplam ciro |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 990 | 522 | %52,7 | 492,30 | 522 | 990 |
| 20 | %5 | 940 | 472 | %50,2 | 443,80 | 9.440 | 18.800 |
| 50 | %10 | 890 | 422 | %47,4 | 395,30 | 21.100 | 44.500 |
| 100 | %15 | 840 | 372 | %44,3 | 346,80 | 37.200 | 84.000 |

Alternatif — tek adrese toplu sevkiyat (TAHMİN: 36'lı koli kargosu 249 TL'yi paket başı 6,92 TL, 10'lu için 69,17 TL varsayıp): kâr (havale) 20 adet 570,83 · 50 adet 520,83 · 100 adet 470,83 TL/adet. Bu varsayım zayıf (desi toplanma oranı bilinmiyor); **teklifte kullanma, panel teyidi sonrası** yazılır. Fiyat aynı kalır, kâr artar.

### Set B — 36'lı koli, ofis ikramı (kargo 249 tahmin; koli başı tek adres)
| Adet (koli) | İskonto | Kurumsal fiyat | Kâr (havale) | Marj | Kâr (kart, −%3) | Toplam kâr (havale) | Toplam ciro |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.345 | 1.016 | %43,3 | 945,65 | 1.016 | 2.345 |
| 20 | %5 | 2.225 | 896 | %40,3 | 829,25 | 17.920 | 44.500 |
| 50 | %10 | 2.110 | 781 | %37,0 | 717,70 | 39.050 | 105.500 |
| 100 | %15 | 1.990 | 661 | %33,2 | 601,30 | 66.100 | 199.000 |

Uyarı: Site koli fiyatı zaten paket başı 65 TL (en düşük). B için iskonto en ince marjı yapıyor; tavsiyem B'de 100 koli kademesi yazılmasın, B'nin kademe tablosu 5/10/20 koli olsun (🟡 madde 2). Kâr yine de tabanın (1.528) çok üstünde.

### Set C — Karma hediye (kargo 168 tahmin, ayrı adrese)
| Adet | İskonto | Kurumsal fiyat | Kâr (havale) | Marj | Kâr (kart, −%3) | Toplam kâr (havale) | Toplam ciro |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.373 (site) | 715 | %52,1 | ≈674 | 715 | 1.373 |
| 20 | %5 | 1.300 | 642 | %49,4 | 603,00 | 12.840 | 26.000 |
| 50 | %10 | 1.235 | 577 | %46,7 | 539,95 | 28.850 | 61.750 |
| 100 | %15 | 1.165 | 507 | %43,5 | 472,05 | 50.700 | 116.500 |

(1 adet satırı: 1.373 − 490 − 168 = 715; kart ≈ 715 − 41,19 = 673,81.)

## Kişi başı özet (200 ürün/adet, 20 kişilik teklif örneği, havale, ayrı adres)
- A: 940 TL/kişi, kâr 472 · C: 1.300 TL/kişi, kâr 642 · B: 2.225 TL/koli, kâr 896 (koli birkaç kişiye ikramdır, kişi başı sayılmaz).
- Karşılaştırma için bütçe bandı sunulabilir: ~900 TL (A), ~1.300 TL (C). Bütçesi daha düşük firmalar için A en uygun set; 5'li paket kurumsal teklife **konmadı** (kargo 111 + maliyet 150 ile marj zayıf, hediye hissi düşük).

## Önerilen min. adet (🟡 Ümit kararı)
- A: 20 kişi · B: 5 koli · C: 20 kişi. Gerekçe: küçük adetlerde paketleme ve kargo etiketi işi Ümit'in zamanını yer, 20 adet A için 9.440 TL toplam kâr (havale) demektir. Ümit'in tek işi paketleme/kargo; 100 adet kademesi **paketleme yükü** demek (günde ne kadar kapasite?) — bu veri yok, Ümit söylemeli.

## Hedef sektörler (3–5; yalnızca sektör, örnek firma/isim yok)
Satış yapılan iller: Tekirdağ, Kocaeli, Yalova, Bursa, Balıkesir, Bilecik, Eskişehir, Ankara, Çorum, Aydın, Isparta. Aday sayısı/sektör büyüklüğü için bu görevde web araştırması yapılmadı → "veri yok"; bayi araştırması ayrı çıktıdır.
1. **Sanayi ve OSB üretim firmaları** (Eskişehir, Bursa, Kocaeli, Tekirdağ): çalışan başı yılbaşı hediyesi → Set A (20–100 kişi).
2. **Muhasebe/mali müşavirlik, hukuk, mimarlık ofisleri** (Eskişehir, Ankara): müşteri hediyesi + ofis ikramı → Set C ve B. KDV/fatura konusu bu kitlede kritik.
3. **Üniversite çevresi: bölüm, vakıf, öğrenci toplulukları, teknokent firmaları** (Eskişehir, Ankara, Bursa): küçük adetli ofis ikramı → Set B (5–10 koli).
4. **Diş/sağlık klinikleri, güzellik merkezleri, oto galeri/servis (bekleme alanı ikramı)** (tüm iller): küçük adet, hızlı karar → Set B, Set C (20 altında istek gelirse Ümit'e sor).
5. **Yerel işletmeler: otel/butik, emlak, sigorta acentesi** (Eskişehir, Bilecik, Balıkesir, Isparta): müşteri hediyesi → Set C. "Eskişehir ve Bursa'nın meşhur lezzetleri" anlatımı (kestane şekeri Bursa'nındır) uygun.
Not: bu liste varsayımdır; hangi sektörün dönüştüğü verisi yok, ilk 5 teklifin geri dönüşü ölçülünce güncellenir.

## Teklif geçerlilik tarihi önerisi (tarihler Python ile haftanın gününe çevrildi)
- Teklif çıkış: **7–11 Aralık haftası** (7 Ara Pazartesi → 11 Ara Cuma). Gönderim Ümit'in kendisi.
- **Teklif geçerlilik: 18 Aralık 2026 Cuma** (sipariş + ödeme/havale teyidi). Gerekçe: şirket bütçeleri Aralık ortası kapanıyor, hazırlık 18 Ara'da başlıyor (sezon-takvimi), üretim/ambalaj planı bu tarihe kadar kesinleşir.
- **Geç sipariş penceresi (opsiyonel):** 18–22 Ara arası, "stok varsa" şartıyla; fiyat aynı.
- **Teslim:** son sipariş önerisi **29 Aralık Salı — KARGODAN TEYİTSİZ**; kurumsal toplu sevkiyat için daha erken (öneri: toplu siparişlerde teslim 22 Ara'ya kadar) → kargo teyidi gelmeden teklif metnine kesin teslim tarihi yazılmamalı.
- Ödeme: kartla tek çekim veya havale; **taksit yok**. Kapıda ödeme kurumsal teklifte önerilmez (+50 TL ücret ve nakit/tahsilat riski).

## 🟡 Ümit'in karar vermesi gerekenler (özet)
1. Min. adet: A 20, B 5 koli, C 20 uygun mu?
2. Kademe iskontoları %5/%10/%15 uygun mu? B için 100 koli kademesi kaldırılsın mı?
3. Fiyatlar (A 940/890/840, B 2.225/2.110/1.990, C 1.300/1.235/1.165) onayı + "site fiyatı aşılmaz" ilkesi.
4. Kargo desi teyidi: 10'lu 5 desi mi? 36'lı koli 11–16 desi mi? Toplu tek adrese sevkiyatta gerçek ücret (panelden bir deneme gönderim/fiyat sorgusu).
5. Paketleme kapasitesi: günde kaç 10'lu/koli hazırlanabilir? (Üretim & Stok ile çakıştırılacak; 100 adet kademesi için şart.)
6. KDV/fatura: şahıs şirketi olarak kurumsal faturada KDV nasıl gösterilecek, fiyatlar KDV dahil mi? (Muhasebeci.)
7. Teklif geçerlilik 18 Ara ve çıkış haftası 7–11 Ara onayı; gönderimi Ümit yapar.

Bu taslaktaki hiçbir rakam fiyat değişikliği değildir; site fiyatları dokunulmadı.

📈 Bir sonraki iyileştirme: Basit Kargo panelinde 10'lu paket ve 36'lı koli için gerçek desi/ücret sorgusunu (tek adres + 20 kolilik toplu örnek) yapıp tahmin satırlarını gerçek rakamla değiştirmek; kâr tablosu "tahmin"den "ölçülmüş"e geçer ve tek adrese toplu sevkiyatta kâr artışı net görülür.

### Finans denetimi (1 Ara 2026)
_Finans & Kârlılık Analisti · tüm rakamlar bağımsız Python ile yeniden hesaplandı (script: kademe = site fiyatı × (1 − iskonto), 5 TL'ye aşağı yuvarlama; kâr = fiyat − maliyet − kargo; kart = kâr − fiyat × %3)._

**Doğrulandı (hata yok, rakam değişmedi):**
- Site fiyatları (index.html EMBEDDED_SITE_DATA, products): 10'lu 990 · 36'lı koli 2.345 · sade met 213 · çikolatalı kestane 170 → dosyayla aynı. Set C site toplamı 990+213+170 = 1.373 ✓.
- Set maliyetleri (CLAUDE.md §6): A 300 · B 1.080 · C 490 ✓.
- Taban (maliyet+kargo)×1,15: A 538,20 · B 1.528,35 · C 756,70 ✓.
- Kademe fiyatları: A 940/890/840 · B 2.225/2.110/1.990 · C 1.300/1.235/1.165 ✓. Hepsi tabanın üstünde, hiçbiri site fiyatını aşmıyor ✓.
- Adet başı kâr (havale): A 522/472/422/372 · B 1.016/896/781/661 · C 715/642/577/507 ✓. Marjlar (A %52,7/50,2/47,4/44,3 · B %43,3/40,3/37,0/33,2 · C %52,1/49,4/46,7/43,5) ✓.
- Kart kârı (−%3): A 492,30/443,80/395,30/346,80 · B 945,65/829,25/717,70/601,30 · C 673,81/603,00/539,95/472,05 ✓. Toplam kâr/ciro sütunları ✓.
- Tek adres alternatifi: 249/36 = 6,92 TL/paket → 10'lu için 69,17; kâr 940−300−69,17 = 570,83 · 890→520,83 · 840→470,83 ✓ (zaten "tahmin, teklifte kullanma" notlu).
- Düzeltilen rakam: **yok**.

**Eklenen eksik tablo — Set B önerilen 5/10/20 koli kademesi** (aynı %5/%10/%15 iskonto, kargo 249 tahmin):
| Koli | İskonto | Fiyat | Kâr (havale) | Marj | Kâr (kart) | Toplam kâr (havale) | Toplam ciro |
|---|---|---|---|---|---|---|---|
| 5 | %5 | 2.225 | 896 | %40,3 | 829,25 | 4.480 | 11.125 |
| 10 | %10 | 2.110 | 781 | %37,0 | 717,70 | 7.810 | 21.100 |
| 20 | %15 | 1.990 | 661 | %33,2 | 601,30 | 13.220 | 39.800 |
Not: 100 koli kademesi kaldırılırsa en ince marj %33,2 (20 koli) olur; hepsi tabanın (1.528,35) çok üstünde.

**Kurumsal sipariş vs site siparişi (adet/sipariş başı):**
- Site siparişi (CLAUDE.md §7): reklam öncesi katkı ≈ 380 TL, vergili CPA ≈ 246 TL → net ≈ 134–135 TL/sipariş.
- Kurumsal: reklam maliyeti **yok** (satış Ümit'in taslak teklifi/WhatsApp ile; Meta ×1,26 vergisi geçerli değil). Net katkı = tablodaki kâr: A 20 adet 472 TL (havale) / 443,80 (kart) → site net kârın ≈ 3,5 katı. 20 kişilik A teklifi = 9.440 TL ≈ 70 site siparişinin net kârı (9.440 ÷ 135).
- Dikkat: bu karşılaştırma reklam-sonrası net (site) ile reklam-öncesi (kurumsal) arasındadır; kurumsalda reklam yok ama Ümit'in paketleme/teklif zamanı ve (veri yok) komisyon/fatura/KDV etkisi dahil değil. Kargo desi hâlâ tahmin; KDV durumu "veri yok" (muhasebeci).
