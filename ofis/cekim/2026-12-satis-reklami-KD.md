# Satış reklamı videosu, Aralık 2026: 3 konsept (Kreatif Direktör)

Hazırlayan: Kreatif Direktör · 30.11.2026 · Durum: GM seçimine hazır (üretim brief'i, yayın değil)
Hedef: Meta satış reklamı, Instagram Reels 9:16, 23,5 sn · Alıcı: 35–65 yaş, kadın + erkek (45+ ağırlık), çay/misafir/aile
Üretim: Google Flow (Veo 3.1, sesli) + ffmpeg/Pillow setup. **Ümit'e çekim yok.**

---

## 0. Ortak kurallar (her konsept için geçerli)

### 0.1 Veri brief'inden alınanlar (Reklam Performans, 30 gün)
| Veri | Videoya yansıması |
|---|---|
| Kazanan "Gerçek leblebi – Kopya" CPA 177, satışların %60'ı: gerçek kurabiye odağı | Her konsept **gerçek tepsi fotoğrafıyla açılır** (0,0–1,5 sn) |
| Aynı Reel + "kapıda ödeme" metni CPA 156 | Her konseptte bir karakter **"kapıda ödedim" der** + ekranda yazar |
| Mermi Hook: CTR %8 ama CPA 422 | Şok/merak hook'u yok. 1,5 sn'de ürün, 3 sn'de fiyat bandı |
| Ortalama izleme 3–4,5 sn | Fiyat + "kargo dahil" bandı **3,0 sn'de** ekranda; "Kapıda ödeme" 5,0 sn'de |
| Alıcılar 65+, 45-54, 55-64, 25-34; kadın hacmi erkek kadar | Karakterler 35–65, karışık; 18-24 yok |
| 10'lu ve 36'lı öne; üçlü set ve yılbaşı yok | Sadece 10'lu (990) + 36'lı (2.345). Yılbaşı motifi yok |

### 0.2 Gerçek görseller (hepsi Read ile açıldı, kontrol edildi)
Flow'a verilecek hazır dosyalar `ofis/cekim/flow/satis-reklami/` içinde (Python/Pillow ile gerçek fotoğraftan **sadece kırpma/ölçekleme**, renk ve içerik değişmedi):

| Dosya | Kaynak | Kullanım |
|---|---|---|
| `T1_tepsi_hero_9x16.jpg` (720×1280) | `images/hero.webp` kırpma | Açılış insert'i (ffmpeg) + Frames to Video başlangıç karesi |
| `T3_tepsi_mobil_9x16.jpg` (720×1280) | `images/hero-mobil.webp` kırpma | Frames to Video başlangıç karesi |
| `R1_kurabiye_ref.jpg` (500×320) | `images/hero.webp` net orta plan | **Ingredients (içerik öğesi):** kurabiye şekli referansı |
| `P10_paket_krem_9x16.jpg` (720×1280) | `images/urun-10lu-paket.webp` krem zemin | Ingredients: kutu referansı (kutu geniş planda/kısa) |
| `SON_kart_9x16.png` (1080×1920) | `urun-10lu-paket.webp` + Pillow metin | Son kart (ffmpeg). Üretici: `son_kart.py` (fiyatı index.html'den okur) |

**Kullanılmayanlar ve nedeni:**
- `logo.webp`, `urun-36li-koli.webp`: Yunus Usta yazıyor (CLAUDE.md 5).
- **`images/katalog/p36.jpg`: KULLANMA.** Koli üzerinde "Yunus Ustanın Eşsiz Tarifleri" ve portre baskısı var; görünüm de yapay zekâ render'ı gibi ("KurabiYe'S" harfleri bozuk). GM'nin listesindeydi, burada çıkarıldı.
- `galeri-2.webp`, `galeri-3.webp`: **gerçek çekim olduğu doğrulanamadı.** galeri-2'deki kurabiyeler basık yıldız biçiminde, gerçek ürün ise sivri konik; galeri-3 aşırı kusursuz bir stüdyo/AI makrosu görünümünde. Flow'a referans verirsek yanlış şekli öğretir → kullanılmadı.
- `galeri-5.webp` ve `katalog/p10.jpg`: `urun-10lu-paket.webp` ile aynı fotoğraf, ayrıca gerek yok. `urun-5li-paket.webp`: 5'li paket öne çıkarılmıyor (CLAUDE.md 7).
- `hikaye.webp`: hero.webp ile aynı tepsi serisi, yedek.

### 0.3 Kurabiyenin tarifi (her ürün prompt'unda aynen)
`tall cone-shaped piped cookies with sharp vertical ridges spiraling to a pointed tip, matte golden-tan color, about 3 cm high, exactly like the reference image`

### 0.4 Flow ayarları ve disiplin
1. Model: **Veo 3.1 (ses açık)**. Önce **Fast** ile taslak, tutan prompt **Quality** ile tek sefer. Klip başına en fazla 2 deneme (kredi israfı yok). En-boy: **9:16**.
2. Modlar: "Frames to Video" = başlangıç karesi gerçek fotoğraf · "Ingredients to Video" = gerçek fotoğraflar içerik öğesi (R1 her zaman, P10 sadece kutu görünecekse).
3. **Karakter tutarlılığı:** K1 onaylanınca en net yüz karesini ffmpeg ile çıkar (`ffmpeg -ss 3 -i K1.mp4 -frames:v 1 K1_karakter.jpg`) → K2 ve K3'te içerik öğesi olarak ekle.
4. **Etiket:** Kutu her zaman ya geniş planda, ya "label facing away from camera". Kutunun yakın planı **yalnızca son karttaki gerçek fotoğraftır.**
5. Replikler 2–6 kelime. Prompt'ta: `speaks in Turkish`, `no subtitles, no text on screen`. Marka adı ("Kurabiye's") ve fiyat **sesli söylenmez** (Veo telaffuzu ve rakamları bozabilir); fiyat yalnızca ekrandadır (Pillow + ffmpeg, kesin doğru).
6. **Kare kontrolü (4b):** Her klipten 0,5 sn'de bir kare → Read ile bak. Kurabiye şekli yanlışsa (yuvarlak/çikolatalı/yıldız), kutuda okunur bozuk yazı varsa, el/yüz bozuksa ya da Türkçe telaffuz anlaşılmıyorsa klip çöpe. Ses kontrolü: ElevenLabs `transcribe` ile replik metni doğrulanır.
7. Ekran metinleri Pillow PNG + ffmpeg overlay (bu makinede `drawtext` çöküyor, 30.11 denendi). Font: Segoe UI Black/Bold (C:/Windows/Fonts). **Reels güvenli alanı:** metinler yalnızca y = 270–1250 px (1080×1920) aralığında; alt %35 Reels arayüzüne kalır.

### 0.5 Ortak zaman çizelgesi (Python ile hesaplandı)
| Parça | Saniye | Süre |
|---|---|---|
| Açılış insert'i (gerçek tepsi, ffmpeg) | 0,0–1,5 | 1,5 |
| K1 | 1,5–8,0 | 6,5 |
| K2 | 8,0–14,5 | 6,5 |
| K3 | 14,5–20,0 | 5,5 |
| Son kart | 20,0–23,5 | 3,5 |
| **Toplam** | | **23,5 sn** |

**Açılış insert'i (her konseptte aynı teknik, J-cut):** `T1_tepsi_hero_9x16.jpg` %100 → %108 hızlı itme, 1,5 sn. K1'in ilk repliği **insert'in üstünde başlar** (ses önden gelir, görüntü sonra karaktere kesilir). Böylece 0. saniyede gerçek ürün görünür, 1. saniyede insan konuşur.

### 0.6 Ortak fiyat bandı (ilk 10 sn kuralı)
- 3,0–10,0 sn, üst güvenli alan (y ≈ 280), krem bant, bordo yazı: **10'lu paket 990 TL · kargo dahil**
- 5,0–10,0 sn, altına ikinci satır: **Kapıda ödeme**
- Son kart 20,0–23,5: `SON_kart_9x16.png` (10'lu paket 990 TL / paket başı 99 TL · 36'lı koli 2.345 TL / Kargo dahil · Kapıda ödeme / kurabiyes.com / Eskişehir leblebi kurabiyesi · 1986'dan beri aynı tarif)

### 0.7 Rakamlar (Python, kaynak `index.html` EMBEDDED_SITE_DATA, 30.11.2026)
- 10'lu paket **990 TL** → 990 / 10 = **99 TL** paket başı
- 36'lı koli **2.345 TL** (2.345 / 36 = 65,14 → site "paket başı 65 TL" diyor; videoda paket başı 36'lı rakamı **kullanılmıyor**)
- `KAPIDA_ODEME = { aktif: true, ucret: 50 }`, `MIN_SEPET = 500` → kapıda ödeme var; +50 TL ücret ödeme ekranında görünür. Reklam metninde (birincil metin) "kapıda ödeme (+50 TL)" yazılmalı (Hukuk kontrol etsin).
- Taksit kelimesi hiçbir yerde yok.

---

## KONSEPT A: "Eskişehir'e Gitmedim ki" (TV reklamı tadında mini hikâye)

**Tek cümle fikir:** Komşu, çay masasındaki leblebi kurabiyesini görünce "Eskişehir'e mi gittin?" diye sorar; ev sahibi gururla "Yok, kapıya geldi, kapıda ödedim" der. Eskişehir'in tadı yol gerektirmiyor.

**Neden satar:**
- Alıcının iki itirazını tek replikle çözüyor: "Eskişehir'e gitmeden gerçeğini nereden bulurum?" (otantiklik, kazanan "Gerçek leblebi" açısı) ve "internetten alırsam ya gelmezse?" (kapıda ödeme, CPA 156 verisi).
- Kazanan "Çay Masası" sıcaklığı: aile, misafir, ince belli bardak. 45–65 kadın ve erkek kendini görüyor; "misafire ikram" hediye/çoklu alım (10'lu) davranışına bağlanıyor.

### Klip tablosu
| Klip | Süre (kullanılan) | Flow modu + gerçek foto | Kamera | Aksiyon | Replik (Türkçe, birebir) | Ses |
|---|---|---|---|---|---|---|
| İnsert | 0,0–1,5 | ffmpeg, `T1_tepsi_hero_9x16.jpg` | Hızlı itme | Gerçek tepsi | (K1'in ilk repliği bu görüntünün üstünde başlar) | K1 sesi önden |
| K1 | 1,5–8,0 | **Ingredients:** `R1_kurabiye_ref.jpg` | Orta plan, göz hizası, yavaş itme | Salon, akşamüstü. Ev sahibi kadın (50'ler) kurabiye tabağını çay masasına koyar. Komşu erkek (60'lar) tabağa bakar, kaşları kalkar. | Komşu: **"Aa, Eskişehir'e mi gittiniz?"** | Çay kaşığı şıngırtısı, oda sesi |
| K2 | 8,0–14,5 | **Ingredients:** `R1_kurabiye_ref.jpg` + `K1_karakter.jpg` (+ `P10_paket_krem_9x16.jpg` sadece arka planda) | Ev sahibi erkek (55) yakın plan, sonra ikili plan | Ev sahibi erkek arkasına yaslanır, gururlu gülümser. Masanın ucunda şeffaf kurabiye kutuları geniş planda, etiket kameraya dönük değil. | Ev sahibi: **"Yok be, kapıya geldi."** · (kısa es) **"Kapıda ödedim."** | Oda sesi, hafif gülüş |
| K3 | 14,5–20,0 | **Frames to Video:** başlangıç karesi `T3_tepsi_mobil_9x16.jpg` → ilk 2 sn gerçek tepsi; sonra **ffmpeg ile** K3b'ye kesme. K3b: **Ingredients** `R1_kurabiye_ref.jpg` + `K1_karakter.jpg` | K3a: tepside yavaş kayma · K3b: komşu yakın plan | K3a (14,5–16,5): gerçek tepsi. K3b (16,5–20,0): komşu kurabiyeyi ısırır, durur, başını sallar. | K3b komşu: **"Hakiki leblebi tadı bu."** · Ev sahibi kadın (gülerek): **"Onluk aldık."** | Isırık çıtırtısı; K3a'da Veo sesi kapalı, oda sesi devam |
| Son kart | 20,0–23,5 | ffmpeg, `SON_kart_9x16.png` %100 → %103 | Sabit | Gerçek 10'lu paket + fiyat | (yok) | Çay bardağı tıkırtısı ile kapanış |

**Ekran metni (birebir, Pillow):**
- 3,0–10,0: **10'lu paket 990 TL · kargo dahil**
- 5,0–10,0: **Kapıda ödeme**
- 14,5–16,5 (K3a gerçek tepsi): **Eskişehir, Odunpazarı · 1986'dan beri aynı tarif**
- 20,0–23,5: son kart

**CTA:** Meta butonu "Şimdi Alışveriş Yap" + son kart **kurabiyes.com**. Birincil metin önerisi: `Eskişehir'e gitmeden gerçek leblebi kurabiyesi. 10'lu paket 990 TL (paket başı 99 TL) · 36'lı koli 2.345 TL · Kargo dahil · Kapıda ödeme (+50 TL)`

### Flow prompt'ları (İngilizce, olduğu gibi yapıştır)

**A-K1 · Ingredients to Video · 8 sn · 9:16 · içerik öğesi: R1_kurabiye_ref.jpg**
```
Vertical 9:16 cinematic TV commercial shot, warm late-afternoon window light, shallow depth of field. A modest, tidy Turkish living room. A friendly Turkish woman in her early 50s, cardigan, short brown hair, places a white porcelain plate of cookies on a low wooden coffee table next to thin tulip-shaped Turkish tea glasses on red-and-white saucers. The cookies on the plate are tall cone-shaped piped cookies with sharp vertical ridges spiraling to a pointed tip, matte golden-tan color, about 3 cm high, exactly like the reference image. A Turkish neighbor man in his early 60s, grey hair, neat mustache, plain V-neck sweater, sitting on the sofa, leans forward, looks at the plate, raises his eyebrows in pleasant surprise and says in Turkish, warmly: "Aa, Eskişehir'e mi gittiniz?" Slow push-in at eye level. Natural lip-sync, natural Turkish pronunciation. Ordinary non-famous people, realistic skin. Ambient sound: tea spoon clinking on a glass, quiet room tone.
Avoid: no subtitles, no text on screen, no captions, no logos, no packaging, no watermark, no celebrities, no round cookies, no chocolate.
```

**A-K2 · Ingredients to Video · 8 sn · 9:16 · içerik öğeleri: R1_kurabiye_ref.jpg, K1_karakter.jpg, P10_paket_krem_9x16.jpg**
```
Vertical 9:16 cinematic TV commercial shot, same Turkish living room and same warm window light as the reference frame. The host, a Turkish man around 55, short salt-and-pepper hair, checked shirt, sits back in his armchair, smiles proudly and says in Turkish, relaxed and a little boastful: "Yok be, kapıya geldi." Short pause, then he taps the table lightly and adds: "Kapıda ödedim." The grey-haired neighbor from the reference nods, impressed. On the far edge of the table, out of focus in the background, a small stack of clear plastic cookie boxes like the reference, label facing away from camera. On the plate in the foreground: tall cone-shaped piped cookies with sharp vertical ridges, matte golden-tan, exactly like the reference image. Medium close-up on the host, then gentle rack focus to a two-shot. Natural lip-sync, natural Turkish pronunciation. Ordinary non-famous people. Ambient: room tone, soft laugh.
Avoid: no subtitles, no text on screen, no readable labels, no logos, no watermark, no celebrities, no round cookies.
```

**A-K3a · Frames to Video · 8 sn (2 sn kullanılır) · başlangıç karesi: T3_tepsi_mobil_9x16.jpg**
```
Use the provided photo as the exact first frame. Slow, steady lateral slide along the rows of cookies on the baking tray, very slight push-in. Warm light gently brightens. Everything in the photo stays exactly as it is: same shapes, same number, same color, nothing added, nothing removed, no hands, no people. Realistic, subtle depth of field.
Avoid: no morphing, no new objects, no text, no subtitles, no logos.
```

**A-K3b · Ingredients to Video · 8 sn (3,5 sn kullanılır) · içerik öğeleri: R1_kurabiye_ref.jpg, K1_karakter.jpg**
```
Vertical 9:16 cinematic close-up, same living room and warm light as the reference frame. The grey-haired Turkish neighbor in his early 60s picks one tall cone-shaped piped cookie with sharp vertical ridges, matte golden-tan, exactly like the reference image, takes a bite, pauses, nods slowly with genuine appreciation and says in Turkish: "Hakiki leblebi tadı bu." Off to the side, the smiling Turkish woman in her early 50s laughs and says in Turkish: "Onluk aldık." Natural lip-sync, natural Turkish pronunciation. Ordinary non-famous people. Ambient: soft bite crunch, tea glass set down on saucer.
Avoid: no subtitles, no text on screen, no logos, no packaging, no watermark, no celebrities, no round cookies, no chocolate.
```

### Puan: **8,5 / 10** ("Ümit TV'de görse 'işte bu' der mi?")
- (+) Gerçek bir TV reklamının yapısı: soru, gururlu cevap, ürün tadımı, ürün kartı. Her replik satış argümanı taşıyor, hiçbiri boş espri değil.
- (+) "Kapıda ödedim" bir karakterin ağzından, gururla söyleniyor (CPA 156 verisi). Fiyat 3. saniyede ekranda.
- (−) Üç karakter + K1→K3 yüz tutarlılığı Veo'da en zor iş; "onluk aldık" Veo'nun Türkçe telaffuzunda yutulabilir. Bu yüzden 9 değil.

---

## KONSEPT B: "Tepsiden Çay Bardağına" (ürün iştahı + anlatım)

**Tek cümle fikir:** Kamera gerçek fırın tepsisinden çay masasına yolculuk eder; 60'larında sıcak sesli bir müşteri anlatır, finalde çayının yanında kurabiyeyi kırıp "İşte bu" der. Saf ürün iştahı.

**Neden satar:**
- Kazanan reklamın formülünü büyütüyor: süresinin %50'sinden fazlası gerçek kurabiye (CPA 177 olan "Gerçek leblebi" ürün odağı).
- Anlatım tek seferde değer teklifini veriyor (1986, Eskişehir, kargo dahil, kapıda ödeme). Sessiz izlemede bile fiyat bandı ve tepsi satıyor.

### Klip tablosu
| Klip | Süre | Flow modu + gerçek foto | Kamera | Aksiyon | Replik (Türkçe, birebir) | Ses |
|---|---|---|---|---|---|---|
| İnsert | 0,0–1,5 | ffmpeg, `T1_tepsi_hero_9x16.jpg` | Hızlı itme | Gerçek tepsi | Anlatıcı başlar | K1 sesi önden |
| K1 | 1,5–8,0 | **Frames to Video:** `T1_tepsi_hero_9x16.jpg` | Tepsi sıraları boyunca yavaş dolly | Gerçek tepsi; ışık ısınır | Anlatıcı (erkek, 60'lar, dış ses): **"Eskişehir'de, 1986'dan beri aynı tarif."** | Hafif fırın uğultusu |
| K2 | 8,0–14,5 | **Ingredients:** `R1_kurabiye_ref.jpg` | Masa üstü, yakın plan | Mutfak masası. Kadın eli (50'ler) tabağa kurabiyeleri dizer, ince belli bardağa çay doldurulur, buhar. | Anlatıcı: **"Kapına gelir, kargo dahil. Kapıda ödersin."** | Çay dökülme sesi |
| K3 | 14,5–20,0 | **Ingredients:** `R1_kurabiye_ref.jpg` | Göz hizası, yakın plan | Erkek (60'lar), pencere önünde. Kurabiyeyi çaya yakın tutar, ısırır, gözlerini kapatır. | Erkek (kameraya değil, kendi kendine): **"İşte bu. Leblebi."** | Isırık çıtırtısı, kuş sesi uzakta |
| Son kart | 20,0–23,5 | ffmpeg, `SON_kart_9x16.png` | Sabit | Gerçek 10'lu paket + fiyat | (yok) | Kaşık tıkırtısı |

**Ekran metni (birebir):**
- 3,0–10,0: **10'lu paket 990 TL · kargo dahil**
- 5,0–10,0: **Kapıda ödeme**
- 14,5–20,0: **MSG, glikoz, koruyucu, trans yağ yoktur** (etiket iddiası, izinli)
- 20,0–23,5: son kart

**CTA:** "Şimdi Alışveriş Yap" + kurabiyes.com. Birincil metin: `1986'dan beri aynı tarif, Eskişehir'den kapına. 10'lu paket 990 TL · 36'lı koli 2.345 TL · Kargo dahil · Kapıda ödeme (+50 TL)`

### Flow prompt'ları

**B-K1 · Frames to Video · 8 sn (6,5 kullanılır) · başlangıç karesi: T1_tepsi_hero_9x16.jpg**
```
Use the provided photo as the exact first frame. Slow, steady dolly forward along the rows of cookies on the baking tray, very slight upward tilt, warm window light gradually brightening. Everything in the photo stays exactly as it is: same cookie shapes, same number, same color, nothing added, nothing removed, no hands, no people. Off-screen narration: a warm, calm Turkish male voice in his 60s says in Turkish, slowly: "Eskişehir'de, 1986'dan beri aynı tarif." Natural Turkish pronunciation. Ambient: soft bakery hum.
Avoid: no morphing, no new objects, no text on screen, no subtitles, no logos.
```

**B-K2 · Ingredients to Video · 8 sn · içerik öğesi: R1_kurabiye_ref.jpg**
```
Vertical 9:16 food commercial shot, overhead-to-45-degree close-up on a wooden kitchen table in a Turkish home, morning window light. A woman's hands (around 50, simple ring) arrange tall cone-shaped piped cookies with sharp vertical ridges spiraling to a pointed tip, matte golden-tan, about 3 cm high, exactly like the reference image, on a white porcelain plate. Hot tea is poured into a thin tulip-shaped Turkish tea glass, gentle steam rising. Off-screen narration, the same warm Turkish male voice in his 60s says in Turkish: "Kapına gelir, kargo dahil. Kapıda ödersin." Natural Turkish pronunciation. Ambient: tea pouring, glass on saucer.
Avoid: no subtitles, no text on screen, no logos, no packaging, no watermark, no round cookies, no chocolate.
```

**B-K3 · Ingredients to Video · 8 sn (5,5 kullanılır) · içerik öğesi: R1_kurabiye_ref.jpg**
```
Vertical 9:16 cinematic close-up, a Turkish man in his early 60s, white hair, neat mustache, cardigan, sitting by a sunlit window with a tulip-shaped tea glass. He holds one tall cone-shaped piped cookie with sharp vertical ridges, matte golden-tan, exactly like the reference image, takes a bite, closes his eyes for a second, smiles and says quietly in Turkish, to himself: "İşte bu. Leblebi." Natural lip-sync, natural Turkish pronunciation. Ordinary non-famous person, realistic skin. Ambient: soft crunch, distant birds.
Avoid: no subtitles, no text on screen, no logos, no packaging, no watermark, no celebrities, no round cookies.
```

### Puan: **7,5 / 10**
- (+) Teknik olarak en güvenli: tek karakter, yüz tutarlılığı derdi yok, ürün süresi en uzun.
- (−) Ümit'in istediği "insanlar konuşsun" şartını büyük ölçüde dış sesle karşılıyor; "işte bu" anı TV'de güzel ama sıradan bir gıda reklamı gibi. **8'in altı: yayına aday değil (4b), yedek olarak duruyor.**

---

## KONSEPT C: "Kahvehane Jürisi" (sosyal kanıt + diyalog) — ÖNERİM

**Tek cümle fikir:** Kahvehanede tavla masasının en şüpheci abisi "İnternetten kurabiye mi alınır?" diye dalga geçer; bir ısırık sonra çaycıya bağırır: "Oğlum, kahveye bir koli söyle!"

**Neden satar:**
- 45+ erkeğin gerçek itirazını ("internetten gıda alınmaz") onun akranına söyletip yine onun ağzından çürütüyor. Sosyal kanıt reklam sesiyle değil, masadaki en zor ikna olan adamın dönüşüyle geliyor. "Kapıda ödedim abi, içim rahat" CPA 156 verisinin birebir karşılığı.
- Final repliği **36'lı koliyi** (en kârlı sepet) doğal biçimde satıyor: "bir koli" toplu alım, iş yeri, kahvehane, ofis. Toptan/bayilik kanalına da sinyal. Kahkahayla biten son, paylaşılabilirlik getirir.

### Klip tablosu
| Klip | Süre | Flow modu + gerçek foto | Kamera | Aksiyon | Replik (Türkçe, birebir) | Ses |
|---|---|---|---|---|---|---|
| İnsert | 0,0–1,5 | ffmpeg, `T1_tepsi_hero_9x16.jpg` | Hızlı itme | Gerçek tepsi | Hüseyin abinin repliği bu görüntünün üstünde başlar | K1 sesi önden |
| K1 | 1,5–8,0 | **Ingredients:** `R1_kurabiye_ref.jpg` + `P10_paket_krem_9x16.jpg` | Masa seviyesinde orta plan, iki kişi | Mahalle kahvehanesi, gündüz. Kapalı tavla, ince belli çay bardakları. Genç abi (40'ların ortası) masaya bir tabak kurabiye koyar; yanında şeffaf kutu geniş planda, etiket kameraya dönük değil. Hüseyin abi (60'lar, kasket, şüpheci) gözlüğünün üstünden bakar. | Hüseyin abi: **"İnternetten kurabiye mi alınır?"** · Genç abi: **"Kapıda ödedim abi, içim rahat."** | Kahvehane uğultusu, zar sesi uzakta |
| K2 | 8,0–14,5 | **Ingredients:** `R1_kurabiye_ref.jpg` + `K1_karakter.jpg` | Hüseyin abi yakın plan | Hüseyin abi isteksizce bir tane alır, ısırır. Çiğnemeyi bırakır, kurabiyeye bakar. | Hüseyin abi (yavaş): **"Bu... leblebi mi bu?"** · Genç abi (gülümseyerek): **"Eskişehir'in kurabiyesi."** | Isırık çıtırtısı, kısa sessizlik |
| K3 | 14,5–20,0 | **Ingredients:** `R1_kurabiye_ref.jpg` + `K1_karakter.jpg` | Geniş plan, masa + arka plan | Hüseyin abi ikinci kurabiyeyi alırken başını çevirmeden çaycıya seslenir; masadaki herkes güler. | Hüseyin abi: **"Oğlum! Kahveye bir koli söyle!"** | Masa kahkahası, çay ocağı sesi |
| Son kart | 20,0–23,5 | ffmpeg, `SON_kart_9x16.png` | Sabit | Gerçek 10'lu paket + fiyat | (yok) | Tavla pulu "tak" sesiyle kapanış |

**Ekran metni (birebir):**
- 3,0–10,0: **10'lu paket 990 TL · kargo dahil**
- 5,0–10,0: **Kapıda ödeme**
- 14,5–20,0 (koli repliği sırasında): **36'lı koli 2.345 TL**
- 20,0–23,5: son kart

**CTA:** "Şimdi Alışveriş Yap" + kurabiyes.com. Birincil metin: `Kahvehanenin en zor beğenen abisi bile ikna oldu. Eskişehir leblebi kurabiyesi, 1986 tarifi. 10'lu paket 990 TL · 36'lı koli 2.345 TL · Kargo dahil · Kapıda ödeme (+50 TL)`

### Flow prompt'ları

**C-K1 · Ingredients to Video · 8 sn · içerik öğeleri: R1_kurabiye_ref.jpg, P10_paket_krem_9x16.jpg**
```
Vertical 9:16 cinematic TV commercial shot, a traditional neighborhood Turkish coffeehouse (kahvehane) in daytime, warm light through large windows, wooden tables, a closed backgammon board, thin tulip-shaped Turkish tea glasses on small saucers. A friendly Turkish man in his mid-40s, short dark hair, light stubble, casual jacket, puts a white plate of cookies on the table. The cookies are tall cone-shaped piped cookies with sharp vertical ridges spiraling to a pointed tip, matte golden-tan, about 3 cm high, exactly like the reference image. Beside the plate, a clear plastic cookie box like the reference, seen from the side, label facing away from camera. Across the table, a skeptical Turkish man in his 60s, flat cap, reading glasses low on his nose, grey mustache, looks over his glasses and says in Turkish, teasing: "İnternetten kurabiye mi alınır?" The younger man shrugs confidently and answers in Turkish: "Kapıda ödedim abi, içim rahat." Table-height medium two-shot, slow push-in. Natural lip-sync, natural Turkish pronunciation, natural comedic timing. Ordinary non-famous people, realistic skin. Ambient: coffeehouse murmur, dice rolling in the distance, tea glasses clinking.
Avoid: no subtitles, no text on screen, no readable labels, no logos, no watermark, no celebrities, no cigarettes, no money on the table, no round cookies, no chocolate.
```

**C-K2 · Ingredients to Video · 8 sn · içerik öğeleri: R1_kurabiye_ref.jpg, K1_karakter.jpg**
```
Vertical 9:16 cinematic close-up, same coffeehouse and same two men as the reference frame. The skeptical Turkish man in his 60s with the flat cap and reading glasses reluctantly picks up one tall cone-shaped piped cookie with sharp vertical ridges, matte golden-tan, exactly like the reference image, and takes a bite. He stops chewing, looks down at the cookie in surprise and says slowly in Turkish: "Bu... leblebi mi bu?" The younger man in his mid-40s smiles and answers in Turkish: "Eskişehir'in kurabiyesi." Natural lip-sync, natural Turkish pronunciation. Ordinary non-famous people. Ambient: soft crunch, a beat of silence, coffeehouse murmur.
Avoid: no subtitles, no text on screen, no logos, no packaging, no watermark, no celebrities, no cigarettes, no round cookies.
```

**C-K3 · Ingredients to Video · 8 sn (5,5 kullanılır) · içerik öğeleri: R1_kurabiye_ref.jpg, K1_karakter.jpg**
```
Vertical 9:16 cinematic wide shot, same coffeehouse, same two men plus two other ordinary Turkish men in their 50s at the table. The skeptical man in his 60s with the flat cap reaches for a second cone-shaped golden-tan cookie, exactly like the reference image, and without turning his head calls out loudly toward the tea counter in Turkish: "Oğlum! Kahveye bir koli söyle!" Everyone at the table bursts out laughing; the younger man slaps the table. Natural lip-sync, natural Turkish pronunciation, warm comedic energy. Ordinary non-famous people. Ambient: hearty laughter, tea counter sounds.
Avoid: no subtitles, no text on screen, no logos, no packaging, no watermark, no celebrities, no cigarettes, no money on the table, no round cookies.
```

### Puan: **9 / 10**
- (+) TV reklamı seviyesinde dramatik yapı: itiraz, deneme, dönüşüm, punchline. Her replik bir satış argümanı (güven, otantiklik, toplu alım). Ümit'in "insanlar konuşsun" şartını en iyi karşılayan konsept.
- (+) Verideki üç kazananı birden taşıyor: gerçek ürün, kapıda ödeme repliği, çay masası. Final 36'lı koliye bağlanıyor.
- (−) Sadece erkek karakterler: kadın alıcıyı (hediye) A kadar yakalamaz. Çözüm: A ile C aynı reklam setinde 2 kreatif olarak test edilir (haftalık 2 kreatif sınırı içinde).

---

## Özet ve öneri

| Konsept | Açı | Puan | Yayın adayı |
|---|---|---|---|
| **C · Kahvehane Jürisi** | Sosyal kanıt + diyalog, 36'lı koli | **9** | Evet: ana |
| **A · Eskişehir'e Gitmedim ki** | Aile/misafir mini hikâye, 10'lu | **8,5** | Evet: ikinci kreatif |
| B · Tepsiden Çay Bardağına | Ürün iştahı + anlatım | 7,5 | Hayır: yedek |

**Önerim:** C + A birlikte üretilsin, ana kampanyada iki ayrı reklam olarak etkinleştirilsin (bütçe değişmeden, haftada 2 kreatif sınırı). **Başarı ölçütü (7 gün):** vergili CPA ≤ 225 TL ve en az 5 satış; 36'lı koli payı C'de A'dan yüksek olmalı.
**Sıradaki adım (çift anahtar):** Şeytanın Avukatı puanı → Flow üretimi (Fast taslak) → kare + ses kontrolü (transcribe) → Hukuk (kapıda ödeme ücreti, "hakiki" kelimesi) + Kalite Kontrol (990 / 2.345) + Marka Bekçisi.

**Kredi planı:** Konsept başına 3 klip (A'da 4) × en fazla 2 deneme. Fast taslak tutmadan Quality çalıştırılmaz.
