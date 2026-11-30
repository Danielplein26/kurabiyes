# Satış reklamı — 3 konsept (Hook & Senaryo Yazarı, 30.11.2026)

Hedef: Meta Reels satış reklamı, dikey 9:16. Alıcı: 25-34, 45-64, 65+; kadın alıcı hacmi erkek kadar (hediye). >>> BU DOSYADA V2 REVİZYONU (en altta, 'REVİZYON V2') GEÇERLİDİR; yukarıdaki klip planı onunla çelişirse V2 kazanır. <<<
Durum: taslak, GM / Kreatif Direktör / Şeytanın Avukatı puanlamasına hazır. Yayın değil. Ümit'e çekim yok.
Önceki sessiz POV'un dersi: insanlar KONUŞUR, doğal Türkçe, kısa replik.

## 0. Ortak kurallar (3 konsepte de geçerli)

Rakamlar (Python, kaynak index.html EMBEDDED_SITE_DATA): 10'lu paket 990 TL, paket başı 990/10 = 99 TL. 36'lı koli 2.345 TL, paket başı 2345/36 = 65,14 TL. 1986 -> 2026 = 40 yıl. Kargo dahil, kapıda ödeme (+50 TL tahsilat bedeli: sesli repliklerde SÖYLENMEZ, sitede görünür), taksit yok.

Gerçek foto sorunu ve çözümü (en büyük risk): Veo ürün/ambalajı bozabilir. Bu yüzden:
1. Ürün görünen klipler "Frames to Video" ile GERÇEK fotodan başlar; prompt sadece hafif kamera/ışık/buhar ister, ürün sabit kalır ("the cookies do not change shape").
2. Yüzlerin göründüğü klipler (text-to-video) kadrajda ürün/ambalaj/yazı İÇERMEZ (`no cookies, no packaging, no logos, no text` negatifi).
3. Ürün yakın planı ve etiketli paket (p10.jpg / urun-10lu-paket.webp) Flow'a SOKULMAZ ya da sokulursa sadece 3% yavaş push-in; etiket bozulursa o kare atılıp ffmpeg'de gerçek foto + zoom kullanılır.
4. Klip başı en fazla 2 deneme. Her klipte kurabiye şekli (sivri, çizgili "kandil" form) ve etiket gözle kontrol edilir; bir tane bozuk kurabiye = klip çöpe.
5. Seslendirme Veo'nun kendi diyaloğu. Ses tutmazsa yedek: ElevenLabs "Chris" ile tek take. Yedekte replikler hazır (aynen aşağıda).
6. Yasak dosyalar kullanılmaz: logo.webp, urun-36li-koli.webp (Yunus Usta yazısı). p36.jpg'de kutu üstünde "Yunus Usta'nın Eşsiz Tarifleri" damgası var, yani p36.jpg DA kullanılmaz (Read ile baktım). 36'lı koli sadece sözle geçer, görüntü olarak 10'lu paket fotoğrafı kullanılır.
7. galeri-2/3/5 kökeni belgelenmemiş (galeri-5 makro render gibi duruyor). K2'de kullanılıyor: Kreatif Direktör/Ümit gerçek çekim olduğunu teyit etmeden kreatif yayına gitmez.
8. Kimse ünlü benzeri değil: `ordinary non-famous Turkish people`. Sağlık iddiası yok, "Yunus Usta" geçmez, kestane şekeri yok.
9. Flow ayarı: 9:16; Veo Fast taslak -> kalite modu tek sefer.
10. Ortak İngilizce prompt son eki (her klipe eklenir): `Vertical 9:16, natural handheld smartphone look, realistic documentary lighting, spoken Turkish dialogue exactly as written in quotes, native Turkish accent, no subtitles, no on-screen text, no logos, no music.`

---

## KONSEPT A — "ZİNCİRLİ KAPI" (kapıda ödeme güveni; 45+ ana, 25-34 ikinci)

Fikir: Şüpheci amca kapıyı zincirle aralık açar, kuryeyle pazarlık eder. Kapıda ödeme itirazını (en büyük satın alma engeli) komedi içinde kırar. Ödeme güveni zaten TEST Kapıda Ödeme kampanyasının konusu.

Hook alternatifleri (ilk replik):
1. "Peşin vermem, ben seni tanımam!" (seçildi)
2. "Kurabiye mi? Posta yoluyla mı? Olmaz öyle iş!"
3. "Önce göreceğim, sonra vereceğim parayı."
4. "Kapıyı açmam, içeriden konuşalım."
5. "Eskişehir'den mi geliyor bu? Yalan söylüyorsun!"

En iyi 2: (1) görüntü + replik uyumlu: zincirli kapı aralığından sinirli göz teması, sözü itirazın kendisi, izleyici "bende de aynı korku var" der. (2) "Eskişehir'den mi..." merak yaratır ama ürünü erken söyler, güven itirazı daha zayıf. Seçilen: 1.

Hook 1,5 sn: Yakın plan, kapı aralığı, zincir gerili, kaşlı bir amca (55-60 yaş) tam kameraya bakar: "Peşin vermem, ben seni tanımam!"

### Klip 1 — 8 sn — text-to-video, ürün YOK
- Görüntü: apartman kapısı, zincir takılı, aralıktan amca; karşı tarafta sırt çantalı kurye (30'lu yaşlar), omuz üstü kamera.
- Kamera: 0-1,5 sn sabit yakın plan amca; sonra yavaş geçiş kurye omzu üzerinden.
- Replikler (birebir):
  - AMCA: "Peşin vermem, ben seni tanımam!"
  - KURYE: "Abi, kapıda ödeme zaten. Önce aç, bak, sonra verirsin."
  - AMCA (bir an durur): "Haa... o zaman tamam."
- Flow prompt (EN): `Close-up through a chain-latched apartment door gap, a gruff ordinary non-famous Turkish man in his late 50s, grey stubble, cardigan, suspicious eyes looking straight at camera, he says in Turkish "Peşin vermem, ben seni tanımam!" Cut to over-the-shoulder of a tired friendly courier in his 30s with a backpack, hallway light, he replies in Turkish "Abi, kapıda ödeme zaten. Önce aç, bak, sonra verirsin." The man softens and says "Haa... o zaman tamam." Speaking Turkish, comic deadpan, realistic. No cookies, no packaging, no boxes, no logos. ` + ortak son ek.

### Klip 2 — 8 sn — GERÇEK FOTO: images/hero-mobil.webp (Frames to Video, başlangıç karesi)
- Görüntü: tepsi serisi; ekran dışı iki ses (amca ve eşi) mutfakta. Ürün sabit, sadece ışık/derinlik.
- Kamera: çok yavaş sağa kayma + hafif push-in; keskinlik öndeki kurabiyede.
- Replikler (ekran dışı):
  - AMCA (ağız dolu, mutlu): "Yahu bu... eskiden çarşıda yediğimiz tadın ta kendisi."
  - EŞİ: "Ver bir tane de bana, bırak bakayım!"
- Flow prompt (EN): `Start from the provided photo of baking trays full of cookies. Extremely slow lateral dolly and subtle push-in, warm window light flickering gently, the cookies do not change shape, colour or position. Off-screen, two Turkish voices in a kitchen: an older man with his mouth full says in Turkish "Yahu bu... eskiden çarşıda yediğimiz tadın ta kendisi." A woman laughs and says "Ver bir tane de bana, bırak bakayım!" Speaking Turkish, warm, natural. No on-screen people, no subtitles, no text.` + ortak son ek.

### Klip 3 — 8 sn — CTA: önce 5 sn kapı sahnesi (text-to-video), sonra 3 sn ffmpeg kartı
- Görüntü: kapı artık sonuna kadar açık, amca elinde cüzdan kapıda gülüyor, kurye gülüyor (ürün yok). Son 3 sn: gerçek foto `images/urun-10lu-paket.webp` ffmpeg'de yavaş zoom, ekran yazısı (ffmpeg): "10'lu paket 990 TL · paket başı 99 TL" / "Kargo dahil · Kapıda ödeme" / "kurabiyes.com".
- Replikler:
  - KURYE: "Kargo dahil, kapıda ödüyorsun. Daha ne istiyorsun?"
  - AMCA (kameraya dönüp): "Eskişehir'in kurabiyesi. kurabiyes.com, ben söyledim."
- Flow prompt (EN): `Same apartment doorway, now fully open, the older Turkish man in a cardigan holds his wallet and smiles, the courier laughs. The courier says in Turkish "Kargo dahil, kapıda ödüyorsun. Daha ne istiyorsun?" The man turns to camera, pointing with a smile, and says "Eskişehir'in kurabiyesi. kurabiyes.com, ben söyledim." Speaking Turkish, warm, funny. No packaging, no boxes, no text on screen.` + ortak son ek.
- Not: "kurabiyes.com" Veo'da yanlış okunabilir; yedek ElevenLabs "Chris" ile "kurabiye-s nokta com" yazım/telaffuz testi (ses-muzik).

Hukuk/marka: sağlık iddiası yok, taksit yok, "kapıda ödeme" doğru. Replik 2'deki "eskiden çarşıda yediğimiz tat" kişisel nostalji ifadesi, iddia değil.
Risk: Klip 1-3 aynı amca ve kurye yüzü tutarlılığı (üç ayrı üretim). Çözüm: Klip 1'in bir karesini Klip 3'e "Ingredients/Frames" başlangıç karesi yap; olmazsa kapı aralığı yakın planlarıyla kes (yüz tutarlılığı gerekmeyecek şekilde sadece göz ve omuz üstü).

Puan (kendim): **8,5/10.** Hook 9, ürün gerçekliği 7 (ürün sadece klip 2 ve kart), satış mesajı 9, Ümit'in itirazına cevap 9. Zayıf: yüz tutarlılığı riski.

---

## KONSEPT B — "YÜZ LİRALIK BAHİS" (25-34 erkek ana; ürün baştan gerçek foto)

Fikir: Masaüstü kuş bakışı, kurabiyelerin üstüne yüz liralık kâğıt para şak diye vurulur. İki arkadaş "bir tane yiyip duramazsın" bahsi tutar, kaybeden konuşur. Paket başı 99 TL = bahis parasının altında, bu cümleyle fiyat çapası. Kameraya yüz yok, sadece eller ve gerçek ürün: Veo sadece masayı canlandırır, yüz/ürün tutarlılığı problemi biter.

Hook alternatifleri:
1. "Yüz lira koyuyorum, bir tane yiyip duramazsın!" (seçildi; para sesi + replik aynı anda)
2. "Bu kurabiyeden bir tane yeyip bırakırsan yüz lira senin."
3. "Leblebi kurabiyesi dediğin bir tane yenir mi? Yenmez."
4. "Sakın bir tane deme. Ben dedim, kalmadı."
5. "Saymaya başla. Üçüncüde sen de bitiyorsun."

En iyi 2: (1) görüntü (para şak) + rakam + meydan okuma, 1,5 sn'de tam açılır. (3) daha yumuşak, ama itiraz/tartışma yaratır. Seçilen: 1.

Hook 1,5 sn: Kuş bakışı, ahşap masa, sivri kurabiyeler; sağdan bir el yüz liralık banknotu şak diye masaya vurur. Ses: "Yüz lira koyuyorum, bir tane yiyip duramazsın!"

### Klip 1 — 8 sn — GERÇEK FOTO: images/galeri-2.webp (Frames to Video)
- Görüntü: masa üstü kuş bakışı; sağdan el banknotu vurur, soldan el bir kurabiye alır (el kısa, flulaştırılmış, kadraja yarım girer; yüz yok).
- Kamera: sabit kuş bakışı, çok hafif aşağı doğru push-in.
- Replikler (ekran dışı, 2 erkek 25-34):
  - ERKEK 1: "Yüz lira koyuyorum, bir tane yiyip duramazsın!"
  - ERKEK 2: "Ya bırak şimdi, bir tane ne olacak?"
- Flow prompt (EN): `Start from the provided top-down photo of cookies on a rustic wooden table. A man's hand enters from the right edge and slaps a 100 Turkish lira banknote onto the table beside the cookies, a second hand from the left takes one cookie and exits frame. The cookies on the table keep their exact shape and colour. Off-screen, two young Turkish men: the first says in Turkish "Yüz lira koyuyorum, bir tane yiyip duramazsın!" The second says "Ya bırak şimdi, bir tane ne olacak?" Warm natural light, slight push-in. Speaking Turkish. No faces, no subtitles, no text, no logos.` + ortak son ek.

### Klip 2 — 8 sn — GERÇEK FOTO: images/galeri-5.webp (makro; Frames to Video)
- Görüntü: tek kurabiyenin makro çatlak dokusu; ısırık sesi (crunch), sonra tatmin sessizliği; ses ağırlıklı.
- Kamera: çok yavaş push-in, arka plan flu, ürün sabit.
- Replikler (ekran dışı):
  - ERKEK 2 (kısık, ağzı dolu): "Mmm... tamam, bir tane daha."
  - ERKEK 1 (gülerek): "Ben demedim mi? Yüz lira benim!"
- Flow prompt (EN): `Start from the provided macro photo of a single cookie. Extremely slow push-in, soft warm background light, the cookie does not change shape. A crisp crunch bite sound from off-screen. Two young Turkish men talk: the second, mouth full, says in Turkish "Mmm... tamam, bir tane daha." The first laughs and says "Ben demedim mi? Yüz lira benim!" Speaking Turkish, natural, playful. No faces, no subtitles, no text.` + ortak son ek.

### Klip 3 — 8 sn — CTA: önce 5 sn masa (hero.webp Frames to Video), sonra 3 sn ffmpeg kartı
- Görüntü: images/hero.webp tepsi serisi, yavaş kayma; son 3 sn ffmpeg: `images/urun-10lu-paket.webp` zoom + ekran yazısı: "10'lu paket 990 TL · paket başı 99 TL" / "Kargo dahil · Kapıda ödeme" / "kurabiyes.com".
- Replikler:
  - ERKEK 2 (pes etmiş, gülüyor): "Yüz liraya paket almak varken bahse girmişiz."
  - ERKEK 1: "Paket başı doksan dokuz lira, kargo dahil. kurabiyes.com."
- Flow prompt (EN): `Start from the provided photo of cookie trays. Slow lateral dolly, warm light, cookies unchanged. Off-screen, two young Turkish men laugh: the second says in Turkish "Yüz liraya paket almak varken bahse girmişiz." The first says "Paket başı doksan dokuz lira, kargo dahil. kurabiyes.com." Speaking Turkish. No faces, no subtitles, no text.` + ortak son ek.
- Doğrulama: "paket başı 99" 10'lu pakette 990/10 = 99 (Python). Cümle "10'lu paket" demiyor; kartta 10'lu net yazıyor. Kalite Kontrol: "yüz lira" bahis parasının 99 TL ile oynaması mizah, aldatıcı değil.

Hukuk/marka: bahis/kumar çağrışımı yok (arkadaş şakası, para ödülü sembolik), ancak hukuk-uyum "bahis" kelimesini kontrol etsin; alternatif kelime "iddia". 
Risk: Veo kurabiyeleri masada hareketlendirirken şeklini bozabilir, en büyük risk bu konsept. Yedek: klip 1 elleri ekleyerek, ürün alanını foto statik bırakıp ffmpeg'de el katmanı (kırpma) birleştirme; ya da aynı kare + sadece ses (Ken Burns).

Puan: **8/10.** Hook 8,5, ürün gerçekliği 9 (baştan sona gerçek foto), mizah 8, yüz-tutarlılık riski yok, ama "bir tane" şakası Türkiye'de yeni değil. Kuş bakışı galeri-2'nin gerçekliği teyit edilmeli.

---

## KONSEPT C — "TELEFON SUSMUYOR" (45+ ve 25-34, miras/ustalık, koliyi öne çıkarır)

Fikir: Fırın içi. Usta (60'lı) elinde tepsi, telefon susmuyor, çırak "usta, bir koli daha istiyorlar" der. Miras (1986 tarifi) + talep + 36'lı koli. Hook ses ve görüntü: sıcak fırın buharında usta kameraya doğru yürür, telefon zili.

Hook alternatifleri:
1. "Telefon susmuyor ya, kurabiye daha tepsiden çıkmadı!" (seçildi)
2. "Kırk yıldır aynı tarif, aynı tepsi. Bir gram değiştirmedik."
3. "Çırak! Koliyi hazırla, yine Eskişehir'den çıkıyor."
4. "Bu tepsi 1986'dan beri boş kalmadı."
5. "Bayram öncesi değil, bugün sipariş yağıyor, yetişemiyoruz."

En iyi 2: (1) sıcak komedi + talep kanıtı. (2) güçlü miras, 45+ için duygusal; ama reklam hook'u olarak durağan. Seçilen: 1; (2) klip 2'de kullanılıyor.
Dürüstlük notu: "sipariş yağıyor" iddiası dramatize. Satış rakamı söylenmiyor; "telefon susmuyor" mizah. Kalite Kontrol onaylasın.

Hook 1,5 sn: Fırın buharı, tepsi taşıyan usta kameraya yürür, arkada telefon çalar. Usta: "Telefon susmuyor ya, kurabiye daha tepsiden çıkmadı!"

### Klip 1 — 8 sn — text-to-video (fırın, ürün YOK; tepsiler boş/arka planda belirsiz değil, ürün kadrajda yok)
- Görüntü: rustik fırın, un, buhar, usta kameraya yürür; çırak (20'li yaş) telefonu tutuyor.
- Kamera: elde, geriye doğru takip (usta üzerine), sonra çırağa pan.
- Replikler:
  - USTA: "Telefon susmuyor ya, kurabiye daha tepsiden çıkmadı!"
  - ÇIRAK: "Usta, bir koli daha istiyorlar. Otuz altılık."
- Flow prompt (EN): `Handheld backward tracking shot in a small traditional Turkish bakery, flour dust and steam, a weathered ordinary non-famous Turkish baker in his 60s with a white apron walks toward camera, phone ringing off-screen, he says in Turkish "Telefon susmuyor ya, kurabiye daha tepsiden çıkmadı!" Pan to a young apprentice holding a phone who says "Usta, bir koli daha istiyorlar. Otuz altılık." Speaking Turkish, tired but proud, comic. Empty metal counters only, no cookies, no packaging, no text, no logos.` + ortak son ek.

### Klip 2 — 8 sn — GERÇEK FOTO: images/hero-mobil.webp (Frames to Video)
- Görüntü: tepsi serisi, buhar/ışık, ürün sabit; ekran dışı usta anlatır.
- Kamera: çok yavaş geri çekilme + push-in karışımı yok; sadece hafif sola kayma.
- Replikler (ekran dışı, usta):
  - USTA: "Kırk yıldır aynı tarif. Tepsi de aynı, ellerimiz de."
  - ÇIRAK: "Yaz yaz, kargo bizden diyelim mi?"
  (40 yıl = 2026 - 1986, Python.)
- Flow prompt (EN): `Start from the provided photo of baking trays. Very slow lateral drift to the left, warm window light, faint oven steam, cookies unchanged in shape and colour. Off-screen, an older Turkish baker says in Turkish, calm and proud "Kırk yıldır aynı tarif. Tepsi de aynı, ellerimiz de." A young apprentice says "Yaz yaz, kargo bizden diyelim mi?" Speaking Turkish, natural. No people on screen, no subtitles, no text.` + ortak son ek.

### Klip 3 — 8 sn — CTA: 5 sn fırın sahnesi (text-to-video, ürün yok), sonra 3 sn ffmpeg kartı
- Görüntü: usta fırın önünde kameraya dönüp elini sallar; son 3 sn ffmpeg: `images/urun-10lu-paket.webp` zoom + yazı: "10'lu paket 990 TL · paket başı 99 TL" / "36'lı koli 2.345 TL" / "Kargo dahil · Kapıda ödeme" / "kurabiyes.com".
- Replikler:
  - USTA (kameraya): "Eskişehir'den kapınıza, kargo dahil. Kapıda ödersiniz."
  - USTA: "kurabiyes.com'dan söyleyin, tepsiden yeni çıkar."
- Flow prompt (EN): `Same small Turkish bakery, the baker in his 60s faces the camera, wipes his hands on his apron, smiles warmly. He says in Turkish "Eskişehir'den kapınıza, kargo dahil. Kapıda ödersiniz." then "kurabiyes.com'dan söyleyin, tepsiden yeni çıkar." Speaking Turkish, sincere. No cookies, no packaging, no text, no logos.` + ortak son ek.
- Dürüstlük: "tepsiden yeni çıkar" üretim iddiası; Ümit siparişe göre üretiyorsa doğru, değilse "özenle hazırlanır" (Ümit/uretim-planlama teyit etsin, yoksa cümle değişir: "kurabiyes.com'dan söyleyin, kapınıza gelsin").

Puan: **7,5/10.** Duygusal ve güvenilir, ama hook'un görüntüsü A ve B kadar "şok" değil, yüz tutarlılığı riski, "tepsiden yeni çıkar" iddiası teyit ister. Konsept A'dan daha klasik.

---

## Öneri sıralaması
1. **A Zincirli Kapı (8,5)**: itiraz kırar (kapıda ödeme), en çok konuşan, 45+ ve 25-34'e uygun, TEST Kapıda Ödeme ile birebir.
2. **B Yüz Liralık Bahis (8)**: gerçek ürün baştan sona, yüz tutarlılığı sorunu yok, paket başı 99 TL çapası. Kökeni teyit edilmemiş galeri-2/5 kullanılıyor.
3. **C Telefon Susmuyor (7,5)**: yedek / yılbaşı öncesi miras açısı.
Tavsiye: A + B ikisini de Flow'da deneyin (haftada en fazla 2 yeni kreatif sınırı içinde). KD ve Şeytanın Avukatı puanlaması 8 altı kalanı eler.

## Yapılacak kontrol (Üretim'e)
- Kare kontrolü: her kliple kurabiye şekli + etiket gözle (ffmpeg kare dökümü + Read).
- Ses: "kurabiyes.com" ve "doksan dokuz" doğru telaffuz mu; değilse ElevenLabs "Chris" tek take yedek.
- Kalite Kontrol: 990 / paket başı 99 / kargo dahil / kapıda ödeme / taksit yok; Hukuk: "bahis", "tepsiden yeni çıkar", "kargo dahil" cümleleri.

📈 Bir sonraki iyileştirme: Üç konseptin yalnızca ilk 8 sn'lik hook klibini (Veo Fast, her biri tek deneme) üretip Ümit'e/KD'ye göster; ses ve yüz tutarlılığı çalışan konsept tam 24 sn'ye genişletilsin, böylece kredi 3 yerine 1 konsepte harcanır.


---

## REVİZYON V2 (Reklam Performans veri brief'i işlendi, bu bölüm yukarıyı ezer)

Veriden gelen 6 kural ve nasıl uygulandı:
1. Kazanan "Gerçek leblebi" (CPA 177, satışların %60'ı) = gerçek kurabiye odağı: ürün (gerçek foto) her konseptte ilk kareden itibaren ekranda.
2. "Kapıda ödeme" metni CPA 156: her konseptte bir karakter "kapıda ödeme" sözünü SÖYLER (A zaten; B ve C'ye eklendi).
3. Sadece şok hook (Mermi Hook) CTR %8 ama CPA 422: hook ilk 1,5 sn'de ÜRÜNÜ de gösterir; 3. saniyeye kadar ürün + değer teklifi (ekranda "10'lu 990 TL · kargo dahil") verilir.
4. Ortalama izleme 3-4,5 sn: fiyat/CTA ilk 10 sn'de de geçer; toplam süre 24 değil **20 sn** (aralık 15-25).
5. Karakterler 35-65 yaş, aile/misafir/çay; kadın karakter var; 18-24 yok. B'deki "iki genç erkek" çıkarıldı: **kırklı-ellili evli çift** (kadın baskın/esprili). C'deki çırak 35'lik kalfa yapıldı.
6. 10'lu 990 / 36'lı koli 2.345 öne çıkar; üçlü set yok, yılbaşı teması yok (hiçbir repliğe/görüntüye "yılbaşı" girmez).

Yeni süre planı (hepsi): Klip1 8 sn (tam) + Klip2 trim 6 sn + Klip3 trim 3 sn konuşma + 3 sn ffmpeg kartı = **20 sn**. Fiyat kartı ilk 10 sn içinde de bir kez (sn 2-4) küçük alt bant olarak geçer (ffmpeg yazısı, Flow'da yazı YOK): "10'lu paket 990 TL · kargo dahil".
Not: fiyat rakamları Python ile doğrulandı (990/10=99; 2345/36=65,14; 2026-1986=40).

### A v2 — ZİNCİRLİ KAPI (hook'a ürün eklendi)
- Sn 0-1,5 (ffmpeg, GERÇEK foto `images/urun-10lu-paket.webp`, çok hafif push-in): kadrajda gerçek 10'lu paket yığını; üstüne amcanın sesi (Flow klip 1'den alınan ses ya da ElevenLabs yedek): "Peşin vermem, ben seni tanımam!". Ekranda yok yazı henüz.
- Sn 1,5-3: kapı aralığına kesme (Klip 1 görüntüsü), kurye "Kapıda ödeme abi, önce aç bak." Alt bant (ffmpeg): "10'lu paket 990 TL · kargo dahil".
- Sn 3-8: amca yumuşar, "Haa... o başka."; Sn 8-14 (Klip 2, hero-mobil tepsi, ekran dışı eş + amca): "Yahu bu eskiden çarşıda yediğimiz tadın ta kendisi" / eşi: "Ver bir tane de bana." Sn 14-17 (Klip 3 konuşma): kurye "Kargo dahil, kapıda ödüyorsun." amca kameraya: "Eskişehir'in kurabiyesi, ben söyledim." Sn 17-20 kart: gerçek foto + "10'lu 990 TL · paket başı 99 TL" / "36'lı koli 2.345 TL" / "Kargo dahil · Kapıda ödeme" / "kurabiyes.com".
- Klip 1 Flow prompt değişmez (ürünsüz kapı sahnesi); açılıştaki ürün kadrajı ffmpeg'de eklenir, yani Flow'da ürün bozulması riski yok. Kurye yaşı 35. Karakterler: amca 58, eşi 55 (ses).
- Güncel puan: **9/10** (hook artık ürün + itiraz + 3 sn'de teklif; kapıda ödeme sözlü).

### B v2 — YÜZ LİRALIK İDDİA (çift, kapıda ödeme eklendi)
- Karakterler: 45'lik koca ve 42'lik eşi (ekran dışı sesler); kuşbakışı masada ürün baştan görünür (galeri-2, hook'ta zaten ürün var).
- Sn 0-1,5: el banknotu kurabiyelerin yanına vurur; EŞİ (ağır espriyle): "Yüz lira koy bakalım, bir tane yiyip duramazsın!" (replik rolü eşe verildi; koca "ya bırak, bir tane ne olacak" der).
- Sn 1,5-3 alt bant: "10'lu paket 990 TL · kargo dahil".
- Klip 2 (6 sn): crunch; KOCA: "Mmm... tamam, bir tane daha." EŞİ: "Ben demedim mi? Yüz lira benim."
- Klip 3 (3 sn konuşma + 3 sn kart): EŞİ: "Yüz liraya paket var, bahse gerek yok. Kapıda ödersin, kargo da dahil." Kart: "10'lu 990 TL · paket başı 99 TL" / "36'lı koli 2.345 TL" / "Kapıda ödeme" / "kurabiyes.com". Not: "bahis" yerine "iddia" kullanıldı (hukuk-uyum için).
- Flow prompt değişikliği (üç klipte de): `two young Turkish men` yerine `a Turkish married couple in their 40s, a husband and a wife` ve repliklerin sahibi yukarıdaki gibi.
- Güncel puan: **8,5/10.**

### C v2 — TELEFON SUSMUYOR (hook'a ürün eklendi, ses ağır)
- Sn 0-1,5 (Flow klip 1 başlangıç karesi: gerçek foto `images/hero-mobil.webp`, buhar): ürün baştan görünür, ustanın sesi: "Telefon susmuyor ya, kurabiye daha tepsiden çıkmadı!" Kamera tepsiden geri çekilir, usta/kalfa kadraja girer (ürün hero-mobil'den ayrılınca yüz klibine kesilir; kesme kuralı: tepsi karesi 3 sn'den uzun kalmaz).
- Sn 1,5-3 alt bant: "10'lu paket 990 TL · kargo dahil".
- Klip 1 repliği ek: KALFA (kadın, 38): "Usta, bir de otuz altılık koli istiyorlar. Kapıda ödeyecekmiş." (kapıda ödeme + 36'lı koli sözlü)
- Klip 2: "Kırk yıldır aynı tarif. Tepsi de aynı, ellerimiz de." Klip 3: usta kameraya: "Eskişehir'den kapınıza, kargo dahil, kapıda ödersiniz. kurabiyes.com." Kart: "10'lu 990 TL · paket başı 99 TL" / "36'lı koli 2.345 TL (paket başı 65 TL)" / "Kargo dahil · Kapıda ödeme" / "kurabiyes.com".
- Güncel puan: **8/10.** Sıralama değişmedi: A (9) > B (8,5) > C (8). Hepsi 8 eşiğini geçiyor, KD/Şeytanın Avukatı yine bağımsız puanlayacak.
