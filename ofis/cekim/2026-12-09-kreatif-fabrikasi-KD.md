# Kreatif Fabrikası 9 Aralık 2026: 3 satış reklamı konsepti (Kreatif Direktör)

Hedef set: Kapıda Ödeme adset **120253677103870763** (1.193 TL/gün, bütçe değişmez). Görev: tek aktif reklam "TEST Kapıda Ödeme – Kazanan Reel Yeni Metin" (120253677109900763) için **yedek**, ona alternatif dilde.
Puan YOK. Konseptleri `hook-senaristi` keskinleştirir, sonra KD + Şeytanın Avukatı 10 üzerinden puanlar (8 altı elenir).

---

## 0. Ortak zemin

### 0.1 Veriden çıkan üç ders (brief, 2–8 Ara, vergili; kreatif-arsiv.md 9 Kas–8 Ara)
| Ders | Kanıt |
|---|---|
| Video/Reel kazanır, statik IG gönderisi kanıtsız | Kapıda Reel 56 satış / CPA 168 / ROAS 4,63; Tepsiden Kapına 10 satış / CPA 201; "Hediye listende 10 isim" 1 satış, "40 yıldır aynı emek" 0 satış |
| Güven (kapıda ödeme) ve otantiklik ("Gerçek leblebi", 61 satış, CPA 179) satıyor | kreatif-arsiv.md (b) |
| Merak tuzağı tık getiriyor, satış getirmiyor | Mermi Hook Reel CPA 422 · Sivri Kurabiye CPA 455 · Kaçak Final 0 satış |

**Kural:** İlk 2 saniyede ürün + fiyat görünür. Hook bir şey saklamaz; tanıdık bir derdi ya da kimliği söyler.

### 0.2 Kullanılacak gerçek varlıklar (hepsi Read ile açıldı)
| Kod | Dosya | Boyut | Kırpma (kaynak px, x1,y1,x2,y2) | Ne görünüyor |
|---|---|---|---|---|
| F10 | images/urun-10lu-paket.webp (= katalog/p10.jpg) | 800×678 | tamamı | 10 paket yığın (sol kule 4 + sağ kule 4 + üst 1 + ön 1 = 10, sayıldı) |
| F10-S | aynı | | 20,220,400,600 | Sol kule, kapaktan kurabiyeler net |
| F10-D | aynı | | 405,205,785,600 | Sağ kule |
| F10-U | aynı | | 225,20,595,250 | Üst paket, etiket + kurabiye |
| F5-O | images/urun-5li-paket.webp | 900×456 | 210,110,700,430 | Ön paket, tek paket (Grid tile'ı) |

Kontak sayfası: scratchpad `crops.png` (depoya alınmadı).

**Teknik uyarı (prodüksiyon):** Kaynaklar küçük (800 px). 1080 genişliğe çıkarken F10 1,35×, F10-S/D ~2,8× büyür. Lanczos kullan; F10-S/D üzerinde ek zoom ≤ %8 (Ken Burns), daha fazlası yumuşar. Kurabiyeler kapağın arkasında, kurabiye yakın planı için ek zoom yok.
**Yüz kuralı:** Etiket portresi hiçbir karede kadrajın odağı olmaz, portreye zoom yapılmaz (29.11 kararı: etiket kendi ambalajı, okunmuyor; yakın plan bunu bozar).

### 0.3 Kullanılmayanlar
urun-36li-koli.webp / p36 (Yunus Usta), logo.webp, galeri-1..5, hero, hero-mobil, hikaye, met helvası karışık/hediyelik/fıstıklı, ofis/varliklar'daki iki video. Yapay zekâ ile ürün/ambalaj/kurabiye üretimi yok.

### 0.4 Rakamlar (Python, kaynak index.html EMBEDDED_SITE_DATA.products, 9 Ara; KAMPANYA 11–12 Kas, bitti)
| Kalem | Değer |
|---|---|
| 10'lu | 990 TL (10 × 200 gr = 2 kg) · kapıda 990 + 50 = **1.040 TL** |
| 36'lı | 2.345 TL (36 × 200 gr = 7,2 kg) · kapıda 2.395 TL |
| Paket başı | 5'li 550/5 = 110 · 10'lu 990/10 = 99 · 36'lı 2.345/36 = 65,14 → site "65 TL" yazıyor |
| Kart/havale | Ek ücret yok (index.html 1875. satır), tek çekim |
| Kargo | Dahil |

"Paket başı" ile "kapıda" aynı karede yan yana gelmez (kapıda paket başı 104 / 66,53).

### 0.5 Ortak format
9:16, 1080×1920, 30 fps, ≤ 15 sn. Reels güvenli alan: üst 220 px ve alt 420 px'e yazı yok, sağ 120 px boş. Renkler site token'larından: bordo #7d1f2c, koyu bordo #3a0f16, krem #f9f1e3, altın #cda154. 4:5 (1080×1350) sürümü aynı setup, yazılar ortaya toplanır.
Yasak: "Yunus Usta", "1986 tarifi"/"1986'dan beri aynı tarif", "küçük fırın", "fabrika değil", taksit (olumlu anlamda), "katkısız", tarih vaadi (yılbaşı son sipariş teyitsiz).

---

## KONSEPT A: "Yıldızsız Fiyat" (10'lu, güven ama şeffaflıkla)

**Tek cümle fikir:** Herkes fiyatın yanındaki küçük yıldızı (*) bilir, altında hep bir "hariç" yazar; biz yıldızı siliyoruz ve ödenecek her kuruşu ekrana yazıyoruz.

**Neden satar:**
1. Kazanan reklamın gücü güven (Kapıda Reel: 56 satış, CPA 168). A da güven satıyor ama "kapıda öde" cümlesini tekrar etmiyor; güveni **fiyat şeffaflığıyla** veriyor. Böylece aynı alıcıya ikinci bir giriş kapısı olur, aynı reklamın kopyası olmaz.
2. Fiyat ilk saniyede ekranda (990 TL). Merak tuzağı yok: yıldız, 45+ alıcının zaten bildiği bir dert ("kargo hariç", "+ KDV"). 10'lu öne çıkıyor; kapıda toplam (1.040) da dürüstçe yazıyor, sürpriz yok.

**Sahne listesi (14 sn)**
| Sn | Görsel (gerçek dosya) | Hareket | Ekran metni (birebir) |
|---|---|---|---|
| 0,0–2,0 | F10 tamamı, krem fon, görsel ekranın ortasında | Hafif itme %100→%104 | Üst, büyük: **990 TL\*** (yıldız altın renkte, yanıp söner) · altında küçük: "10'lu paket leblebi kurabiyesi" |
| 2,0–4,0 | F10 → F10-S'ye kesme | Yıldız silgiyle silinir (0,4 sn), kart sesi | **990 TL** · altı: "Bizde yıldız yok." |
| 4,0–8,0 | F10-D, %55 koyu bordo perde | Satırlar 0,6 sn arayla gelir | "Ne ödersin?" / "10 paket × 200 gr — 990 TL" / "Kargo — dahil" / "Kartla, tek çekim — 990 TL" / "Kapıda, nakit ya da kart — 1.040 TL" |
| 8,0–10,5 | F10-U | Yavaş sağa kayma (≤ %8) | "Gizli ücret yok." / "Ne yazıyorsa o." |
| 10,5–14,0 | F10 tamamı, bordo fon (son kart) | Sabit | "10'lu paket **990 TL**" / "Kargo dahil · Kapıda ödeme +50 TL" / buton görünümlü: "kurabiyes.com" |

**Ses:** ElevenLabs "Chris" (pLdvonGiDy0kJ3Sjh1Of), eleven_v4, **tek take**, sakin esnaf tonu. Metin (≈ 29 kelime, ~12 sn):
"Fiyatın yanında yıldız varsa, altında bir şey yazar. Bizde yok. On paket leblebi kurabiyesi: dokuz yüz doksan lira, kargo dahil. Kapıda ödersen elli lira fazla. Ne yazıyorsa o."
Alt bant müzik: vokalsiz, düşük (−24 LUFS altı), son kartta biter. Miks hedefi −14 LUFS.

**CTA:** Meta butonu "Şimdi Alışveriş Yap". Başlık önerisi: "990 TL, kargo dahil. Yıldız yok."
**Şart:** Reklamın birincil metninde ve açıklamasında da yıldız (*) ya da dipnot olmayacak, yoksa fikir kendini yalanlar.
**Riskler (ŞA'ya):** "Ne yazıyorsa o" cümlesi kapıda +50'yi gizlemediği sürece doğru; +50 ses ve son kartta iki kez var. Başka markaları ima eder ama kimseyi adıyla anmaz (Hukuk baksın).

---

## KONSEPT B: "Eskişehir'den Dönen" (10'lu, otantiklik + sıcaklık)

**Tek cümle fikir:** Eskişehir'de okuyan, askerlik yapan ya da yolu düşen herkes dönüşte çantasına leblebi kurabiyesi koyardı; artık trene binmeye gerek yok, 10 paket kapına geliyor.

**Neden satar:**
1. Otantiklik kazandı ("Gerçek leblebi": 61 satış, CPA 179). B bu otantikliği "biz gerçeğiz" demeden, **yerin kendisiyle** anlatıyor: leblebi kurabiyesi Eskişehir'in ürünü, Odunpazarı'ndan geliyor.
2. Ana alıcı 45+ erkek ve 25-34 erkek. Eskişehir askerlik ve üniversite şehri; iki yaş grubunun da kendinden bir anı bulacağı bir hook. Hook kimlik söylüyor, bir şey saklamıyor; ürün ilk karede.

**Sahne listesi (14,5 sn)**
| Sn | Görsel (gerçek dosya) | Hareket | Ekran metni (birebir) |
|---|---|---|---|
| 0,0–2,5 | F10-S, sıcak ton | Soldan sağa yavaş kayma | "Eskişehir'de okuyan," / "askerlik yapan," / "yolu düşen…" (0,7 sn arayla) |
| 2,5–5,0 | F10-D | Hafif itme | "…dönüşte çantasına" / "leblebi kurabiyesi koyardı." |
| 5,0–8,0 | F10 tamamı, krem fon | Kesme + kısa ses vurgusu | "Şimdi trene gerek yok." / "Odunpazarı'ndan 10 paket." |
| 8,0–11,0 | F10-U | Yavaş itme (≤ %8) | "Kargo dahil, kapına gelir." |
| 11,0–14,5 | F10 tamamı, bordo fon (son kart) | Sabit | "10'lu paket **990 TL**" / "Kargo dahil · Kapıda ödeme +50 TL" / "kurabiyes.com" |

**Ses:** Seslendirme yok. 0,0 sn'de kısa tren düdüğü SFX (ElevenLabs ses efekti, tek üretim), altında vokalsiz, sıcak, akustik müzik (tek take). Sesiz izleyen için tüm anlatım ekran metninde.
**CTA:** "Şimdi Alışveriş Yap". Başlık önerisi: "Eskişehir'den, kapına. 10 paket 990 TL."
**Riskler (ŞA'ya):** (1) Hook Eskişehir bağı olmayanı dışlayabilir; "yolu düşen" bunu genişletiyor, yine de erişim daralabilir. (2) "çantasına leblebi kurabiyesi koyardı" bir genelleme; Marka/Hukuk "anı" olarak kabul ederse kalır, etmezse "koyardı" yerine "koyar" (gelenek dili). (3) Organikte tüketilen "dolap/en üst raf" nostaljisinden farklı: ev içi değil, yer ve yolculuk.

---

## KONSEPT C: "36 Kare" (36'lı koli, yılbaşı/ofis ikramı)

**Tek cümle fikir:** Koliyi gösteremiyoruz, içini sayıyoruz: ekran 36 gerçek paketle kare kare dolar, sayaç 36'da durur ve paket başı fiyatın 110'dan 65'e indiğini görürsün.

**Neden satar:**
1. 36'lı koli en yüksek sepet (2.345 TL) ve CLAUDE.md §7 onu öne çıkarmamızı istiyor; ama koli fotoğrafı yasak olduğu için şimdiye kadar hiç video reklamı yok (kreatif-arsiv.md'de 36'lı odaklı video yok). C bu boşluğu yasak görsel kullanmadan dolduruyor.
2. Paket başı merdiveni (110 → 99 → 65) site metniyle birebir aynı, hesap yaptırmıyor, tek bakışta anlaşılıyor. Kurumsal yılbaşı penceresi (sezon-takvimi.md) ile ofis/dükkân alıcısına doğrudan sesleniyor. Dolan grid ve tık sesi Reels'te izlenme süresini tutar ama bir şey saklamaz: ilk karede "36 paket" yazıyor.

**Sahne listesi (15 sn)**
| Sn | Görsel (gerçek dosya) | Hareket | Ekran metni (birebir) |
|---|---|---|---|
| 0,0–1,0 | F5-O tek paket, krem fon, ortada büyük | Sabit | Üst: "36 paket leblebi kurabiyesi." · sayaç: **1** |
| 1,0–5,0 | F5-O kopyaları 6×6 grid (her kare 160×100 px, 12 px boşluk) | Kareler tek tek düşer, hızlanarak; her karede tık sesi | Sayaç 1 → **36** · altı: "36 × 200 gr. Tek koli." |
| 5,0–8,5 | Dolu grid, %60 koyu bordo perde | Satırlar 0,8 sn arayla | "Paket başı:" / "5'li — 110 TL" / "10'lu — 99 TL" / "**36'lı koli — 65 TL**" (son satır altın renkte, büyür) |
| 8,5–11,5 | F10-S (gerçek kurabiye görünür) | Yavaş itme (≤ %8) | "Ofis çayına, dükkâna, kalabalık sofraya." |
| 11,5–15,0 | Dolu grid, bordo fon (son kart) | Sabit | "36'lı koli **2.345 TL**" / "Kargo dahil" / "Kapıda ödeme de var (+50 TL)" / "kurabiyes.com" |

(5,0–8,5 karesinde kapıda ödeme geçmez; son kartta paket başı geçmez.)

**Ses:** Seslendirme yok. Tık SFX + vokalsiz ritmik müzik (tek take). Sayaç 36'da müzik bir vuruşta durur.
**CTA:** "Şimdi Alışveriş Yap". Başlık önerisi: "36 paket, tek koli: 2.345 TL, kargo dahil."
**Riskler (ŞA'ya):** (1) Grid aynı paket fotoğrafının tekrarı. Koli içindeki paketler 5'li/10'lu ile aynı şeffaf 200 gr paket (urun-36li-koli.webp iç referans olarak açıldı, reklamda yok), yani 36 kare doğru bir sayım, sahte fotoğraf değil. Yine de Hukuk "temsili" notu ister mi, sorulsun. (2) 65 TL yuvarlanmış (gerçeği 65,14); site de 65 yazıyor, KK onaylasın. (3) Grid kareleri küçük olduğu için 8,5 sn'de gerçek kurabiye yakın planı şart, atlanırsa ürün iştahı kaybolur.

---

## GM için açı özeti

| | A Yıldızsız Fiyat | B Eskişehir'den Dönen | C 36 Kare |
|---|---|---|---|
| Ürün | 10'lu | 10'lu | 36'lı |
| Satış motoru | Güven (şeffaflık) | Otantiklik (yer) | Değer (paket başı) + sezon |
| Kazanan reklamdan farkı | "Kapıda" yerine "yıldız yok" | Güven değil köken | Tamamen farklı ürün ve sepet |
| Ses | Seslendirme (tek take) | SFX + müzik | SFX + müzik |
| Üretim zorluğu | Düşük | Düşük | Orta (grid animasyonu) |

**İki farklı açı önerisi (GM seçer):** A (10'lu, güven: kazanana en yakın ama yeni dil, yedek için en güvenli) ve C (36'lı, sepet büyütme: yeni bir alan açar). B, A ile aynı ürünü hedeflediği için ikisinden biri seçilmeli.

## Başarı ölçütü (her konsept için, yayına girerse)
- 7 gün içinde ≥ 5 Meta satın alması ve vergili CPA ≤ 225 TL (CLAUDE.md §7).
- Panelde 500 TL (vergili ≈ 630 TL) harcayıp satış yoksa kapat; 3 gün üst üste vergili CPA > 380 TL ise kapat.
- Ek ölçüt (C): 36'lı koli siparişlerinin yeni reklam aktifken önceki 7 güne göre artması (Gmail sipariş kayıtlarından sayılır; önceki 7 günün 36'lı sayısı reklam analistinden alınmalı, şu an bende **veri yok**).
- Ek ölçüt (A): CTR ≥ %2,57 (kazanan Kapıda reelinin 7 günlük CTR'ı) ve vergili CPA ≤ 168'e yakın; yedek olma şartı en az kazanan kadar tıklanmak.


---

## Hook & Senaryo (hook-senaristi)

Puan yok. Kaynaklar: index.html EMBEDDED_SITE_DATA (satır 1550), ofis/kreatif-arsiv.md (Mermi Hook CPA 422, Sivri Kurabiye CPA 455 = merak tuzağı; üç konseptte de ilk karede ürün/fiyat/sayı açık, hiçbir şey saklanmıyor).

### Ortak teknik notlar (üç konsept için)
- Rakamlar Python ile: 990+50 = 1.040 · 2.345+50 = 2.395 · 550/5 = 110 · 990/10 = 99 · 2.345/36 = 65,14 · 36×200 gr = 7,2 kg · 10×200 gr = 2 kg.
- Büyütme sınırı: F10-S/D/U kırpmaları ~370–380 px genişlikte. Tam ekran (1080) yapılırsa ~2,9× büyür ve yumuşar. **Kırpmaları krem/bordo fon üzerinde en fazla 820–840 px genişlikte kart olarak koy (~2,2×)**, ek hareket ≤ %8. F10 tamamı (800 px) 1080'e 1,35× çıkabilir.
- Yazı güvenli alanı: y 220–1500 arası, x ≤ 960. Tüm yazılar bu kutuda.
- Yasak ifade taraması: "Yunus Usta", "1986", "küçük fırın", "fabrika değil", "katkısız", taksit hiçbir metinde yok. "Paket başı" ve "kapıda" hiçbir karede birlikte yok (A: paket başı hiç yok; B: yok; C: 5,0–9,0 sn'de paket başı var, kapıda yok; son kartta kapıda var, paket başı yok).
- F10 dosyası organikte 13 Ara'ya kadar dinleniyor (kreatif-arsiv.md); reklamda kullanımı engel değil, yine de KD haberdar olsun.

### KONSEPT A: "Yıldızsız Fiyat" (14 sn)

**1) Hook (ilk 1,5 sn)**
- A1: Ekranda dev "990 TL\*" (altın yıldız yanıp söner), altı "10'lu paket leblebi kurabiyesi". Ürün (F10) arkada.
- A2: "990 TL" + "Altında küçük yazı yok." Yıldız hiç yok.
- **Seçim: A1.** Sessizde de çalışıyor (fiyat + yıldız, ses gerekmiyor), 45+ alıcı yıldızın "altında bir şey yazar" anlamını zaten biliyor; yıldız bir şey saklamıyor, 2,4 sn'de siliniyor, yani merak tuzağı değil. A2 düz fiyat reklamı gibi kayar (scroll'u durduracak kırılma yok). A1 zayıf kalırsa yedek A2.

**2) Sahne akışı** (ses senkronu için KD'ye göre 0,4 sn kaydırıldı; ses 24 kelime, ~10 sn konuşma)
| Sn | Görsel | Hareket | Ekran yazısı (birebir) |
|---|---|---|---|
| 0,0–2,4 | F10 tamamı, krem fon, ortada | %100→%104 itme | **990 TL\*** · altı: "10'lu paket leblebi kurabiyesi" |
| 2,4–4,2 | F10-S kartı (820 px) | Yıldız silgiyle silinir (0,4 sn) | **990 TL** · "Bizde yıldız yok." |
| 4,2–8,8 | F10-D kartı, %55 koyu bordo perde | Satırlar 0,8 sn arayla (4,2 / 5,0 / 5,8 / 6,6 / 7,4), 8,8'e kadar durur | "Ne ödersin?" / "10 paket × 200 gr — 990 TL" / "Kargo — dahil" / "Kartla, tek çekim — 990 TL" / "Kapıda, nakit ya da kart — 1.040 TL" |
| 8,8–10,8 | F10-U kartı | Sağa kayma ≤ %8 | "Gizli ücret yok." / "Ne yazıyorsa o." |
| 10,8–14,0 | F10 tamamı, bordo fon | Sabit | (5) |

**3) Ekran yazıları:** yukarıdaki tabloda birebir. Reklam birincil metin/başlıkta yıldız veya dipnot olmayacak.

**4) Seslendirme** (Chris, eleven_v4, tek take, ≈ 10 sn):
"Yıldız varsa, altında bir şey yazar. [0,2–2,4] Bizde yok. [2,4–4,0] On paket, dokuz yüz doksan lira. Kargo dahil. Kapıda ödersen elli lira fazla. [4,2–8,6] Ne yazıyorsa o. [8,8–10,3]"
Not: KD'nin ilk cümlesi (3,5 sn) 2,4 sn'lik ilk sahneye sığmadığı için kısaltıldı. Sesler yazılarla çakışıyor: "elli lira" 7,4'teki 1.040 satırıyla aynı anda.

**5) Son kart (10,8–14,0):** bordo fon, F10 tamamı. "10'lu paket **990 TL**" / "Kargo dahil · Kapıda ödeme +50 TL" / buton görünümlü "kurabiyes.com". CTA butonu: Şimdi Alışveriş Yap.

### KONSEPT B: "Eskişehir'den Dönen" (14,5 sn)

**1) Hook (ilk 1,5 sn)**
- B1 (KD'nin): "Eskişehir'de okuyan," / "askerlik yapan," / "yolu düşen…" 0,7 sn arayla. Üç satır ancak 2,1 sn'de tamamlanır; ilk 1,5 sn'de cümle yarım, sessizde anlam gecikir.
- B2: Tek cümle, iki parça: "Eskişehir'den dönen herkes" (0,0) / "çantasına bunu koyardı." (0,7). "Bunu" = ekrandaki F10-S, yani ürün ve kimlik 1,5 sn'de tamam; tren düdüğü SFX 0,0'da.
- **Seçim: B2.** Cümle 1,5 sn'de biter, sessizde de eksiksiz okunur; "okuyan/askerlik/yolu düşen" listesi ikinci sahneye geçer ve kimlik alanını genişletir. B1 sadece listeyi öne alıyordu.

**2) Sahne akışı**
| Sn | Görsel | Hareket | Ekran yazısı (birebir) |
|---|---|---|---|
| 0,0–1,5 | F10-S kartı, sıcak tonlu krem fon | Soldan sağa kayma ≤ %8 | "Eskişehir'den dönen herkes" / "çantasına bunu koyardı." |
| 1,5–4,0 | F10-D kartı | Hafif itme ≤ %6 | "Okuyan." (1,5) / "Askerlik yapan." (2,1) / "Yolu düşen." (2,7) |
| 4,0–6,5 | F10 tamamı, krem fon | Kesme | "Şimdi trene gerek yok." / "Odunpazarı'ndan kapına." |
| 6,5–10,5 | F10-U kartı | Yavaş itme ≤ %8 | "10 paket · 2 kg" / "Odunpazarı'nda üretilen leblebi kurabiyesi." |
| 10,5–14,5 | F10 tamamı, bordo fon | Sabit | (5) |

**3) Ekran yazıları:** tabloda birebir (KD'nin "Kargo dahil, kapına gelir" 8–11 satırı kaldırıldı; kargo dahil son kartta var, tekrar yok).

**4) Seslendirme:** yok. 0,0'da tren düdüğü SFX (≤ 0,8 sn, tek üretim), altında vokalsiz sıcak akustik müzik; 10,5'te müzik düşer.

**5) Son kart (10,5–14,5):** bordo fon, F10. "10'lu paket **990 TL**" / "Kargo dahil · Kapıda ödeme +50 TL" / "kurabiyes.com".

**Metin riski (Marka/Hukuk'a):** "koyardı" genelleme. Onaylanmazsa yedek: "Eskişehir'den dönenler / çantasına bunu koyar." (gelenek dili, aynı uzunluk).

### KONSEPT C: "36 Kare" (15 sn)

**1) Hook (ilk 1,5 sn)**
- C1 (KD'nin): 1,0 sn tek paket sabit + "36 paket leblebi kurabiyesi." + sayaç 1. İlk saniye hareketsiz, scroll'u durdurmaz.
- C2: Üstte baştan "36 paket · 2.345 TL", sayaç 0,0'da 1, grid 0,5'te dolmaya başlar (1,5 sn'de sayaç ~12). Hareket + sayı + fiyat ilk 1,5 sn'de, sessizde sayaç ve kareler anlatıyor.
- **Seçim: C2.** Hareket ilk yarım saniyede başlıyor, fiyat KD'nin "ilk 2 sn'de ürün + fiyat" kuralına uyuyor. Fiyat ve kapıda aynı karede değil (kapıda yalnız son kartta).

**2) Sahne akışı**
| Sn | Görsel | Hareket | Ekran yazısı (birebir) |
|---|---|---|---|
| 0,0–0,5 | F5-O (210,110,700,430) tek paket, krem fon, ortada | Sabit | Üst: "36 paket · 2.345 TL" · sayaç **1** |
| 0,5–4,0 | Aynı kırpma 6×6 grid: kare 160×105 px, boşluk 12 → 1.020×690 px, sol-üst x30, y480 (güvenli alanda) | Kareler tek tek düşer, hızlanarak, her karede tık | Sayaç 1 → **36** |
| 4,0–5,0 | Dolu grid | Sabit, sayaç 36'da vurgu | "36 × 200 gr. Tek koli." |
| 5,0–8,5 | Dolu grid, %60 bordo perde | Satırlar 0,8 sn arayla (5,0 / 5,8 / 6,6 / 7,4) | "Paket başı:" / "5'li — 110 TL" / "10'lu — 99 TL" / "36'lı koli — yaklaşık 65 TL" (son satır altın, büyür) |
| 8,5–11,5 | F10-S kartı (840 px) | Yavaş itme ≤ %8 | "Ofis çayına, dükkâna, kalabalık sofraya." |
| 11,5–15,0 | Dolu grid, bordo fon | Sabit | (5) |

**3) Ekran yazıları:** tabloda birebir. Tile'lar yazı değil; sayaç ve metinler x ≤ 960 içinde.

**4) Seslendirme:** yok. Tık SFX + vokalsiz ritmik müzik (tek take); sayaç 36'da müzik tek vuruşla durur.

**5) Son kart (11,5–15,0):** bordo fon. "36'lı koli **2.345 TL**" / "Kargo dahil" / "Kapıda ödeme de var (+50 TL)" / "kurabiyes.com". Paket başı yok.

**"65 TL" kontrolü:** index.html satır 1550, p36 → `"desc":"Paket başı 65 TL. Toplu siparişler..."` ve `"save":"1.615 TL avantaj"`. Yani site gerçekten 65 TL yazıyor. Gerçek değer 2.345/36 = 65,14. Kuruş farkı yüzünden ekranda **"yaklaşık 65 TL"** öneriyorum (bir kelime, sıfır risk); Hukuk "65 TL" yeter derse site ile birebir olur. 5'li 110 ve 10'lu 99 tam sayı, yaklaşık yok.

**Grid notu:** Koli içi paketler 5'li/10'lu ile aynı 200 gr paket, 36 kare doğru bir sayım. Yine de Hukuk "temsili" ibaresi gerekip gerekmediğini yanıtlasın; gerekirse son kartın altına küçük "Görseller temsilidir" eklenir.

📈 Bir sonraki iyileştirme: Üç konseptin ilk 1,5 sn'sini yayından önce 3 kare (0,0 / 0,75 / 1,5 sn) olarak render edip sessiz modda (ses kapalı) okunur mu diye Kalite Kontrol'e kontrol listesiyle denetlet; yayındaki reklamlar için de aynı 1,5 sn kare seti kreatif-arsiv.md'ye hook türü ve CPA ile birlikte eklensin, böylece hangi hook yapısının satış getirdiği veriyle öğrenilsin.

---

## A — Revize v2 (GM kararı, üretime giden son hal)

B ve C elendi (GM, 9 Ara). Bu bölüm A'nın üretime giden tek sürümüdür; yukarıdaki A tabloları geçersizdir.
Uygulanan şartlar: (1) "Kartla, tek çekim — 990 TL" satırı çıktı, kapıda satırı "Kapıda +50 TL. Bunu da baştan yazıyoruz." (seste de aynı cümle) · (2) yıldız en geç 1,0 sn'de silinmiş durumda · (3) "Gizli ücret yok." kalktı; başka firmaya karşılaştırma yok (ses "Yıldızı silelim." diye başlar, "başkaları" ima edilmez) · (4) yazı alanı x 60–960, alt 420 px boş (≥ 300 şartını aşar), üst 220 px boş · (5) 4:5 sürüm aşağıda.
Rakamlar (Python, index.html EMBEDDED_SITE_DATA p10, 9 Ara): 990 TL · 10 × 200 gr = 2 kg · kapıda 990 + 50 = 1.040 TL (ekranda toplam değil "+50 TL" yazılır).

### 9:16 (1080×1920, 30 fps, 13,5 sn)
Görseller: F10 = images/urun-10lu-paket.webp (800×678) tamamı; F10-S (20,220,400,600), F10-D (405,205,785,600), F10-U (225,20,595,250). Kırpmalar fon üzerinde en fazla 840 px kart (≈ 2,2×, Lanczos), ek hareket ≤ %8. Etiket portresine zoom yok.

| Sn | Görsel | Hareket | Ekran yazısı (birebir) |
|---|---|---|---|
| 0,0–0,6 | F10 tamamı, 1.080 px genişlik (1,35×), krem #f9f1e3 fon, dikey ortada | %100→%102 itme | Üst (y≈300), büyük, bordo: **990 TL\*** (yıldız altın #cda154, 0,15 sn'de bir yanıp söner) · altı küçük: "10'lu paket leblebi kurabiyesi" |
| 0,6–1,0 | aynı | Silgi yıldızın üstünden geçer, yıldız 1,0'da tamamen yok; kısa "silgi" SFX | **990 TL** |
| 1,0–3,0 | F10-S kartı (840 px) krem fon | Sola kayma ≤ %6 | **990 TL** · altı: "Bizde yıldız yok." |
| 3,0–8,0 | F10-D kartı, %55 koyu bordo #3a0f16 perde | Satırlar alttan kayar: 3,0 / 3,8 / 4,6 / 5,4; 8,0'a kadar hepsi ekranda | "Ne ödersin?" / "10 paket × 200 gr — 990 TL" / "Kargo — dahil" / "Kapıda +50 TL. Bunu da baştan yazıyoruz." (son satır iki satıra kırılır, krem; 990 TL altın) |
| 8,0–10,0 | F10-U kartı krem fon | Sağa kayma ≤ %8 | "Ne yazıyorsa o." |
| 10,0–13,5 | F10 tamamı, bordo #7d1f2c fon (son kart) | Sabit | "10'lu paket **990 TL**" / "Kargo dahil · Kapıda ödeme +50 TL" / buton görünümlü krem kutu: "kurabiyes.com" |

Yazı kutusu: x 60–960, y 220–1500. Hiçbir yazı x > 960 veya y > 1500'de değil. Font: sitedeki başlık fontu, en küçük yazı 44 px.
Aynı karede "paket başı" yok (hiç kullanılmıyor).

### Seslendirme (ElevenLabs "Chris" pLdvonGiDy0kJ3Sjh1Of, eleven_v4, TEK TAKE, sakin esnaf tonu)
Metin, birebir (19 kelime):
"Yıldızı silelim. On paket, dokuz yüz doksan lira. Kargo dahil. Kapıda elli lira fazla. Bunu da baştan yazıyoruz. Ne yazıyorsa o."
Senkron: "Yıldızı silelim." 0,1–1,0 · "On paket, dokuz yüz doksan lira." 1,1–3,0 · "Kargo dahil." 4,6–5,3 · "Kapıda elli lira fazla. Bunu da baştan yazıyoruz." 5,4–7,8 · "Ne yazıyorsa o." 8,1–9,4. Take sonrası sadece kesme/boşluk ayarı; ikinci üretim yok. Take süresi 9,4 sn'yi aşarsa satırlar arası sessizlik kısaltılır, yazı zamanlaması sese göre kaydırılır.
Müzik: vokalsiz, düşük (konuşmanın altında), son kartta biter. Miks −14 LUFS.

### 4:5 (1080×1350, aynı süre ve aynı ses)
- F10 tamamı 1.000 px genişlik (1,25×), üstte y 120–967; yazı altına.
- Kırpma kartları 760 px, ortada y 140–900.
- Yazılar ortaya toplanır: x 60–960, y 80–1270. 3,0–8,0 sahnesinde perde tüm kareyi kaplar, 4 satır y 300–1000 arası.
- Son kart: F10 y 100–760, yazılar y 820–1250.

### Reklam metinleri (yıldız, dipnot, "*" yok)
- **Birincil metin:** "10 paket leblebi kurabiyesi: 990 TL. Kargo dahil. Kartla ödemede ek ücret yok. Kapıda ödersen +50 TL; bunu da baştan yazıyoruz. Eskişehir Odunpazarı'nda üretilir."
- **Başlık:** "990 TL, kargo dahil."
- **Açıklama:** "Kapıda ödeme +50 TL"
- **CTA butonu:** Şimdi Alışveriş Yap · Hedef URL: https://kurabiyes.com
- Yer: Kapıda Ödeme adset 120253677103870763, kazanan reel 120253677109900763'ün yedeği; bütçe değişmez.

### Başarı ölçütü (7 gün sonra ölçülür)
- ≥ 5 Meta satın alması ve vergili CPA ≤ 225 TL (CLAUDE.md §7).
- Yedek olma şartı: CTR ≥ %2,57 (kazanan Kapıda reelinin 7 günlük CTR'ı).
- Kapatma: panelde 500 TL (vergili ≈ 630 TL) harcayıp satış yoksa · 3 gün üst üste vergili CPA > 380 TL.
- Sessiz kontrol (yayın öncesi, KK): 0,0 / 0,6 / 1,0 sn kareleri ses kapalı okunur mu; yıldız 0,0–0,6'da gözle görülür mü.

**Puan (KD, v2): 8,5/10.**
