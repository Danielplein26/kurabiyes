# Flow senaryosu — Aralık 2026 viral Reels (V2 ana, V3 yedek)

Hazırlayan: Kreatif Direktör · 30.11.2026 · Durum: GM onayına hazır (yayın değil, üretim brief'i)
Üretim: Google Flow (Veo, Ümit'in Chrome'u, PRO hesap) + ffmpeg/Pillow setup. **Ümit'e çekim yok.**

## 0. Değişmez kurallar (bu dosyadaki her klip için)

1. **Yapay zekâ kurabiye, kutu, etiket üretmez.** Text-to-video kliplerinde kurabiye/tabak içeriği **kadrajda hiç yok**. Prompt'ta negatif: `no cookies, no food visible, no packaging, no text, no logos`. Klipte tek bir yapay kurabiye bile görünürse klip çöpe, yeniden üretilir.
2. **Ürün görünen her saniye gerçek fotoğraftır.** Seçilen dosyalar (Read ile açıldı, kontrol edildi):
   - `images/hero-mobil.webp` (800×900, gerçek fırın tepsisi, etiket yok) → Flow "Frames to Video" başlangıç karesi. Prompt sadece kamera + ışık ister.
   - `images/urun-10lu-paket.webp` (800×678, gerçek 10'lu paket, etiketler düz ve okunur) → **Flow'a verilmez**; son kare ffmpeg'de hafif zoom ile kullanılır (etiket bozulma riski sıfır). Etiketteki küçük yazı ürünün kendi ambalajı (karar defteri 29.11).
   - `images/hero.webp` (1600×900, aynı tepsi serisi) → V3'te Frames to Video.
   - **Kullanılmayanlar:** `logo.webp`, `urun-36li-koli.webp` (Yunus Usta yazıyor). `galeri-1.webp` ve `galeri-4.webp` (pencere/manzara) stüdyo-render görünümlü, gerçek çekim olduğu doğrulanamadı → kullanma. `galeri-2/3` gerçek olabilir ama kökeni doğrulanmadı → bu işte gerek yok.
3. İnsanlar: gerçekçi, sıradan Türk aile; ünlü benzeri yok. Prompt'a `ordinary non-famous people` eklenir.
4. Flow ayarı: En-boy oranı **9:16 (dikey)**. Önce hızlı modelle (Veo Fast) taslak; doğru tutan prompt kalite moduyla tek sefer. Klip başı en fazla 2 deneme (kredi israfı yok). 9:16 seçeneği çıkmazsa 16:9 üretilir, ffmpeg'de ortadan 9:16 kırpılır (insanlar kadraj ortasında tutulduğu için prompt buna göre yazıldı).
5. Fiyat (index.html `EMBEDDED_SITE_DATA`, 30.11 kontrol, Python): 10'lu paket **990 TL**, paket başı 990 / 10 = **99 TL**, 10 × 200 gr. Taksit yazılmaz.

---

## 1. V2 ANA — "POV: Misafir tabağısın" (21 sn)

**Tek cümle fikir:** Kamera kurabiye tabağının ta kendisi; ev sahibi ile misafir "zahmet etmeyin / ne zahmeti" ping-pong'unda tabak masada bir o yana bir bu yana itilir — Türkiye'de "bir tane"nin asla bir tane olmadığını herkes kendi teyzesinden tanır.

**Neden bu setup:** Eski V2 fotoğraf montajıydı. Bu sürümde POV fikri iki derdi birden çözüyor: (a) yapay zekâ kurabiye üretmek zorunda kalmıyoruz, çünkü tabağın *içinden* bakıyoruz, tabak görünmüyor; (b) ilk saniyede reklam değil, oturma odası skeci gibi duruyor.

### Sahne tablosu

| # | Saniye | Kaynak | Kadraj / ne görünüyor | Ekran metni (birebir) | Ses |
|---|---|---|---|---|---|
| K1 | 0,0–1,5 **HOOK** | Flow Text-to-Video | Masa seviyesinden alçak açı, kamera danteli örtünün üstünde. Ellili yaşlarda ev sahibi kadın gülümseyerek eğilir, iki eliyle kamerayı (tabağı) karşıya iter; kamera örtü üstünde kayar. | Üst, büyük: **POV: Misafirlikte kurabiye tabağısın** | Veo ortam sesi: ince belli bardakta kaşık şıngırtısı, oturma odası |
| K1 | 1,5–3,5 | (aynı klip) | Kamera kırklı yaşlarda erkek misafirin önünde durur; misafir avucunu kaldırır, tabağı geri iter. | Balon (sol): **— Zahmet etmeyin.** · Balon (sağ): **— Ne zahmeti!** | Örtü üstünde kayma sesi (Veo) |
| K1 | 3,5–7,0 | (aynı klip) | Ping-pong bir tur daha, daha hızlı. Ev sahibi kararlı, misafir eli göğsünde. | **— Valla tokum.** · **— Bir tane al bari.** | Aynı |
| K2 | 7,0–9,0 | Flow Text-to-Video | Aynı POV. Misafir pes eder, eli lensin altına, kadraj dışına uzanır, eli kadraj dışında kalır; sonra çiğner. | Köşe sayaç: **1** | Çiğneme + çay yudumu |
| K2 | 9,0–10,5 | (aynı klip) | Eli yine kadraj altına iner; ev sahibi memnun başını sallar. | Sayaç: **2** | Aynı |
| K2 | 10,5–12,5 | (aynı klip) | Üçüncü kez uzanır, bu sefer kameraya suçlu suçlu bakar. Ev sahibi çoktan mutfağa doğru kalkmış. | **(üçüncüsü)** → altında: **Üçüncüden sonra sayan yok.** | Kısa sessizlik + SFX "tık" (sayaç) |
| K3 | 12,5–16,5 | Flow Frames to Video ← `images/hero-mobil.webp` | Gerçek fırın tepsisi; kamera tepsi sıraları boyunca yavaşça ilerler, pencere ışığı hafif ısınır. Kurabiyeler değişmez. | Üst: **Mutfakta ise durum:** → **Türkiye'de "bir tane" hiçbir zaman bir tane değildir.** | Veo sesi kapalı; hafif fırın uğultusu SFX |
| K4 | 16,5–21,0 | **Flow yok** — ffmpeg, `images/urun-10lu-paket.webp` %100 → %106 yavaş zoom, krem zemin üstünde | Gerçek 10'lu paket | Üst: **Misafir eksik olmaz, kurabiye eksik olmasın.** · Alt: **Kurabiye's leblebi kurabiyesi · 10'lu paket 990 TL · kargo dahil** · **kurabiyes.com** | Kaşık şıngırtısıyla kapanış |

**Gönderi açıklaması (Instagram):** `"Tokum" deyip üç tane yiyen o arkadaşı etiketle. Leblebi kurabiyesi, Eskişehir · 10'lu paket 990 TL, kargo dahil · kurabiyes.com`

**CTA:** paylaşım için "etiketle", satış için son karede 10'lu paket + fiyat + kargo dahil.

### Flow prompt'ları (İngilizce, olduğu gibi yapıştır)

**K1 — Text to Video, 8 sn, 9:16**
```
Vertical 9:16 handheld-feel shot. The camera IS a serving plate lying on a low coffee table in a modest Turkish living room: extreme low angle at table height, lens looking slightly upward across a white lace tablecloth. Two thin tulip-shaped Turkish tea glasses on small saucers sit at the edges of frame. A warm, smiling Turkish woman in her mid-50s, knitted cardigan, short dyed hair, leans in and pushes the camera forward with both hands; the camera slides smoothly across the tablecloth toward a Turkish man in his 40s sitting on a sofa, plain sweater, mustache. He raises his palm politely refusing and pushes the camera back toward her. She pushes it back again, faster, laughing. Soft afternoon window light from the left, warm tones, realistic home video look, natural skin, slight motion blur on the slides. Ordinary non-famous people. Ambient sound: tea spoons clinking, quiet living room, fabric sliding. No speech.
Negative: no cookies, no food visible, no plate visible, no packaging, no text, no subtitles, no logos, no watermark, no celebrities.
```

**K2 — Text to Video, 8 sn, 9:16** (K1'in son karesinden "Extend/Jump to" ile devam ettirilebiliyorsa onu kullan; değilse aynı prompt karakter tarifleriyle)
```
Same vertical 9:16 low table-height POV from a serving plate on a lace tablecloth in a modest Turkish living room. The Turkish man in his 40s with a mustache gives in: he reaches his hand down below the bottom edge of the frame and pulls it back out of frame, then chews, sips his tea from a tulip glass. He reaches down out of frame a second time, the smiling woman in her 50s nods approvingly. On the third reach he freezes and looks straight into the lens with a guilty, embarrassed smile while the woman stands up and walks toward the kitchen in the background. Warm afternoon window light, realistic home video look, natural comedic timing. Ordinary non-famous people. Ambient: chewing, tea glass on saucer, room tone. No speech.
Negative: no cookies, no food in hands, no plate visible, no packaging, no text, no subtitles, no logos, no watermark, no celebrities.
```

**K3 — Frames to Video, başlangıç karesi `images/hero-mobil.webp`, 8 sn (4 sn kullanılır)**
```
Use the provided photo as the exact first frame. Slow, steady dolly forward along the rows on the baking tray, very slight upward tilt. Warm window light gently brightens from the top right. Everything in the photo stays exactly as it is: same shapes, same number, same color, nothing added, nothing removed, no hands. Subtle natural depth of field, realistic.
Negative: no new objects, no morphing, no text, no logos, no people.
```

### Setup (ffmpeg / Pillow — Prodüksiyon)

1. K1 0–7,0 · K2 0–5,5 · K3 0–4,0 · K4 4,5 sn kesilir → toplam 21,0 sn (Python ile hesaplandı: 7 + 5,5 + 4 + 4,5).
2. Altyazı ve balonlar **Pillow ile PNG** üretilip overlay edilir (bu makinede ffmpeg `drawtext` fontconfig hatası verip çöküyor — 30.11 denendi). Eski V2'nin balon stili (krem balon, bordo yazı) korunur; tüm metinler üst %25'te, Reels arayüzüne çarpmaz.
3. Ses: K1–K2 Veo ortam sesi; K3–K4 Veo sesi kapalı + SFX. Konuşma/seslendirme **yok** (metin balonları sessiz izlemede çalışır, %80+ sessiz izlenir). ElevenLabs kredisi harcanmaz.
4. Kare kontrolü: her klipten 0,5 sn'de bir kare çıkar, Read ile bak. Yapay kurabiye, bozuk el, yazı/logo görünen kare varsa klip yeniden.
5. Çift anahtar: Kalite Kontrol (990 TL / 10'lu doğrulaması) + Marka Bekçisi.

### Puan: **8,5 / 10**
- (+) Hook 1,5 sn'de net ve tanıdık; "POV" formatı Reels'te doğal, reklam gibi başlamıyor; "etiketle" çağrısına gerçekten oturuyor (herkesin bir "tokum" diyen akrabası var).
- (+) Kazanan reklam verisine bağlı: son 8,5 sn gerçek tepsi (otantiklik = "Gerçek leblebi") ve çay masası sıcaklığı ("Çay Masası"); son kare 10'lu paket ve fiyat. Merak tuzağı değil, ürün hikâyenin parçası.
- (−) Veo'da iki karakterin K1→K2 tutarlılığı ve "kamera itilerek kayıyor" fiziği tutmayabilir; ilk 12,5 sn ürün yok → organikte iyi, reklamda satışa dönüşü V3'ten zayıf olabilir. Bu yüzden 9 değil.

---

## 2. V3 YEDEK — "Çay Masası Belgeseli" (22 sn)

**Tek cümle fikir:** Sabah çay masası, sakin bir doğa belgeseli ciddiyetiyle anlatılır; tepsideki leblebi kurabiyeleri "sürü", misafir elleri "avcı" — finalde hayatta kalmanın tek yolu sürüyü büyük tutmak, yani 10'lu paket.

**Hukuk şartı:** Anlatıcı nötr, sakin bir belgesel tonu; **hiçbir ünlü anlatıcının sesi/üslubu taklit edilmez**, belgesel kanalı/dizi adı geçmez.

| # | Saniye | Kaynak | Kadraj / ne görünüyor | Ekran metni / anlatım (birebir) | Ses |
|---|---|---|---|---|---|
| K1 | 0,0–1,5 **HOOK** | Flow Text-to-Video | Ekstrem makro: ince belli çay bardağından yükselen buhar, sabah ışığında. | Anlatım + altyazı: **Sabah dokuz. Çay masasında hayat yeniden başlıyor.** | ElevenLabs anlatıcı + Veo kuş/sabah ortamı |
| K1 | 1,5–6,0 | (aynı klip) | Kamera geri çekilir: tepsi, iki çay bardağı, şekerlik; tabak kadraj dışında. | (anlatım devam) | Aynı |
| K2 | 6,0–11,0 | Flow Frames to Video ← `images/hero.webp` (9:16 kırpılmış) | Gerçek tepsi, kamera sıralar boyunca yavaş yatay kayar. | **Bu, leblebi kurabiyesi. Eskişehir'de tepsilerde, sıra sıra yaşar.** | Anlatıcı, alçak müzik altlığı (telifsiz/ElevenLabs SFX) |
| K3 | 11,0–17,0 | Flow Text-to-Video | Masa üstü geniş plan; üç farklı el kadraj dışından aynı anda masanın ortasına (kadraj altına) uzanır, çay bardakları hafif sallanır. Yavaş çekim. | **Ama doğada hiçbir şey sonsuza dek sürmez. Hele misafir geldiyse.** | Anlatıcı + gerilim vuruşu SFX |
| K4 | 17,0–22,0 | **Flow yok** — ffmpeg, `images/urun-10lu-paket.webp` yavaş zoom | Gerçek 10'lu paket | Anlatım: **Hayatta kalmanın tek yolu: sürüyü büyük tutmak.** · Alt yazı: **Kurabiye's leblebi kurabiyesi · 10'lu paket 990 TL · kargo dahil** · **kurabiyes.com** | Anlatıcı, kapanış |

Anlatım temposu (Python): 7/6 sn = 1,17 · 9/5 = 1,80 · 10/6 = 1,67 · 7/5 = 1,40 kelime/sn → hepsi ≤ 2 kelime/sn, rahat okunur.

**Ses:** ElevenLabs, mevcut reklam sesi Chris (pLdvonGiDy0kJ3Sjh1Of, eleven_v4), sakin/yavaş ayar, **tek take** (4 cümle tek dosya, ffmpeg'de bölünür). Türkçe telaffuz kötü çıkarsa Ses & Müzik voice library'den nötr Türkçe erkek ses seçer — ünlü benzeri değil.

**Gönderi açıklaması:** `Çay masasında sürü ne kadar dayanır? Bizde 3 dakika. Sizde? 10'lu paket 990 TL, kargo dahil · kurabiyes.com`

### Flow prompt'ları

**K1 — Text to Video, 8 sn, 9:16**
```
Vertical 9:16 nature-documentary style macro shot. Extreme close-up of steam rising from a thin tulip-shaped Turkish tea glass filled with deep red tea on a small saucer, golden morning window light, shallow depth of field. The camera slowly pulls back to reveal a breakfast tray with two tea glasses and a sugar bowl on a wooden table in a Turkish home. Calm, majestic, cinematic, realistic. Ambient: soft morning birds outside, faint spoon clink.
Negative: no cookies, no food other than tea and sugar cubes, no plate in frame, no packaging, no text, no logos, no people, no watermark.
```

**K2 — Frames to Video, başlangıç karesi `images/hero.webp`, 8 sn (5 sn kullanılır)**
```
Use the provided photo as the exact first frame. Very slow lateral tracking shot from left to right along the rows on the tray, documentary style, slight rack focus from the front row to the rows behind. Warm natural light. Everything in the photo stays exactly the same: same shapes, same number, same color, nothing added or removed, no hands.
Negative: no new objects, no morphing, no text, no logos, no people.
```

**K3 — Text to Video, 8 sn, 9:16**
```
Vertical 9:16 slow-motion wide top-down shot of a wooden table in a Turkish living room with three tulip tea glasses on saucers. Three different hands of ordinary adults (a woman with a ring, an older man, a young man) enter from three edges of the frame at the same time and reach toward the bottom center, moving out of frame below; the tea glasses tremble slightly. Dramatic nature-documentary tension, warm afternoon light, realistic.
Negative: no cookies, no food visible, no plate visible, no packaging, no text, no logos, no faces, no watermark.
```

### Puan: **7,5 / 10**
- (+) Ürün 6. saniyede gerçek tepsiyle giriyor (otantiklik); kapanış satır "sürüyü büyük tutmak" 10'lu paketi esprinin ta kendisi yapıyor — satışa V2'den daha bağlı.
- (−) "Doğa belgeseli" formatı tanıdık, paylaşım isteği V2'den düşük; ilk 1,5 sn'de buhar makrosu güzel ama "dur" dedirtmiyor; anlatıcı sesinin Türkçesi ve ünlü-taklit çizgisi ek risk. 8'in altı → yalnızca V2 tutmazsa üretilir.

---

## 3. Başarı ölçütü (4b — baştan yazıldı)

- Organik Reels: 7 günde **gönderilme + kaydetme ≥ son 5 Reels ortalamasının 2 katı** (ortalama Instagram Analitik'ten çekilir; şu an bu dosyada veri yok).
- Tutarsa: mevcut reklam setinde etkinleştirme adayı (bütçe değişmez); reklamda 7 günde vergili CPA ≤ 225 TL ise kalır.
- Tutmazsa: V3'e geçilmez, ders karar defterine yazılır.

## 4. Üretim sırası (GM için)

1. Prodüksiyon: K3 (en düşük risk, gerçek foto) → K1 → K2. Her klip en fazla 2 deneme.
2. Kare kontrolü (yapay kurabiye/yazı/logo/bozuk el = red).
3. Setup + altyazı (Pillow) → 9:16 1080×1920 + 4:5 1080×1350 sürüm.
4. Kreatif Direktör + Şeytanın Avukatı puanı (≥ 8) → Kalite Kontrol + Marka Bekçisi → paylaşım takvimi (09:00–21:30).

---

## 5. GM REVİZYONU (30.11 21:45) — Şeytanın Avukatı 7,5 → 3 düzeltme uygulandı

1. **K3 Veo'dan çıktı.** `images/hero-mobil.webp` ffmpeg'de yavaş zoom (Ken Burns, 3 sn). Ürün pikseli yapay zekâya hiç verilmez. Altyazı: **"Evde 'bir tane' diye açılan tepsi:"** (geçiş bağlı, soğuk kesme yok).
2. **K2 yemeksiz.** Prompt'tan reach/chew/hand çıkarıldı; sadece misafirin yüz tepkisi (yan bakış, suçlu gülümseme, ev sahibinin onaylayan baş sallaması). Sayaç 1–2–(üçüncüsü) ve çiğneme/çay sesi setup'ta SFX + Pillow ile.
3. **Hook:** 0,0–1,5 sn büyük metin **"POV: Tabaksın"** + ilk itişle birlikte balon **"— Zahmet etmeyin."** / **"— Ne zahmeti!"** (1,0 sn'den itibaren).
- Flow modeli: Omni 1.2 Flash, 720p, 9:16, x1 (24 kredi/klip). Proje: Flow "Kas 30 - 21:33".
- Yeniden puanlama: üretim bittikten sonra bitmiş video üzerinden KD + ŞA.
