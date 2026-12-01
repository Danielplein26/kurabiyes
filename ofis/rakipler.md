# Rakip İstihbaratı

Hazırlayan: Rakip İstihbarat Analisti · Kontrol tarihi: **1 Aralık 2026** (aylık kapanış)
Fiyatlar herkese açık sayfalardan okundu; hesaplar Python ile yapıldı. Bulunamayan veri "veri yok" yazıldı.

## 1 Aralık 2026 — Karşılaştırma tablosu

Kurabiye's değerleri: index.html EMBEDDED_SITE_DATA (28 Kasım fiyatları), paket = 200 gr.

| Rakip / kanal | Ürün | Gramaj | Fiyat (TL) | 200 gr fiyatı (TL) | TL/kg | Kargo / min. sepet | Kampanya | Kaynak |
|---|---|---|---|---|---|---|---|---|
| **Kurabiye's (biz)** 5'li | Leblebi kurabiyesi | 1.000 gr | 550 | 110,00 | 550,0 | Kargo dahil · min. sepet 500 | veri yok | kurabiyes.com |
| **Kurabiye's (biz)** 10'lu | Leblebi kurabiyesi | 2.000 gr | 990 | 99,00 | 495,0 | Kargo dahil | veri yok | kurabiyes.com |
| **Kurabiye's (biz)** 36'lı koli | Leblebi kurabiyesi | 7.200 gr | 2.345 | 65,14 | 325,7 | Kargo dahil | veri yok | kurabiyes.com |
| Kurabiye's, Trendyol vitrinimiz | "Glutensiz Leblebi (Talkan) 10'lu Fırsat" | gramaj sayfada yok (10'lu = 2.000 gr varsayımı) | 999 | 99,90 | 499,5 | veri yok | veri yok | https://www.trendyol.com/talkan-kurabiyesi-y-s279681 |
| Kuroots (Trendyol) | Glutensiz Leblebi (Talkan) Kurabiyesi | 200 gr | 170 | 170,00 | 850,0 | Trendyol kargo koşulu: veri yok | veri yok | https://www.trendyol.com/talkan-kurabiyesi-y-s279681 |
| Pamuk (Trendyol) | Glütensiz Leblebili (Talkan) Kurabiye, sade | 200 gr | 195 | 195,00 | 975,0 | veri yok | veri yok | https://www.trendyol.com/talkan-kurabiyesi-y-s279681 |
| BY FIRIN (Trendyol) | Talkan Kurabiyesi | veri yok | 195 | hesaplanamaz | hesaplanamaz | veri yok | veri yok | https://www.trendyol.com/talkan-kurabiyesi-y-s279681 |
| Kurtuluş Kuruyemiş | Talkan Kurabiyesi | 250 gr | **doğrulanamadı** (meta 100, görünen alan 0) | 80,00 (yalnız meta fiyat doğruysa) | 400,0 (aynı şartla) | 500 TL üstü kargo ücretsiz, altı 60 TL | Genel: 500 TL üstü ücretsiz kargo | https://www.kurtuluskuruyemis.com.tr/urun/talkan-kurabiyesi-250gr |
| Ayten Usta Pazar | Eskişehir Hediye Seti (met helvası 400 gr + leblebi kurabiyesi 250 gr + cevizli nuga helvası 200 gr) | 850 gr karışık | 550 | karışık set, kıyaslanmaz (ortalama 129,41) | 647,1 (karışık) | 750 TL üstü kargo ücretsiz; altı ücret sayfada yok | Yılbaşı/kurumsal: veri yok (ana sayfada yok) | https://aytenustapazar.com/products/eskisehir-hediye-seti |

Hesap kontrolü: 550/1000×200 = 110 · 990/2000×200 = 99 · 2.345/36 = 65,14 (36 × 200 gr = 7.200 gr).

## Fiyat konumu (sadece gerçekten kıyaslanabilen kalemler: 200 gr kurabiye)

- Kuroots 170 TL ve Pamuk 195 TL, tek paket fiyatı. Bizim tek paket fiyatımız yok (en küçük sipariş 5'li, paket başı 110).
- **Bizim 5'li (110 TL/paket) Kuroots'un %35,3 altında, Pamuk'un %43,6 altında.** 10'lu (99 TL) sırayla %41,8 ve %49,2 altında. 36'lı koli (65,14 TL) %61,7 ve %66,6 altında. (Hesap: 1 − 110/170, 1 − 110/195 vb., Python ile.)
- Dikkat: bunlar tek paket fiyatları, bizimkiler çoklu paket fiyatı; elmaları elmayla kıyaslamak için rakiplerin çoklu paket fiyatı gerekir (veri yok).
- Kargo: biz kargo dahil. Rakip Trendyol fiyatlarında kargo ayrı olabilir; veri yok. Kurtuluş'ta 500 TL altı 60 TL kargo, Ayten Usta'da 750 TL eşiği var, bizde fark yaratır.

## Bulunamayan / yapılamayan

- Met helvası: Eskişehir met helvası satan çevrimiçi rakiplerin güvenilir gramaj+fiyatı bu turda bulunamadı. Tek veri: Ayten Usta setinde 400 gr met helvası var, tek başına fiyatı yok. **Met helvası rakip fiyatı: veri yok.**
- Kuroots ve Pamuk ürün sayfaları açılamadı (erişim izni yanıtlanmadı); fiyatlar yalnız Trendyol liste sayfasından. Kargo/kampanya veri yok.
- Hepsiburada ve diğer Eskişehir markaları bu turda bulunamadı. Yılbaşı/kurumsal kampanya hiçbir rakipte görülmedi.
- Meta Reklam Kütüphanesi bu ortamdan taranmadı: rakiplerin aktif reklam açıları veri yok.
- Trendyol'daki Kurabiye's 10'lu ilanı 999 TL, sitemiz 990 TL. Fiyat çelişkisi. Kontrol edilmeli (fiyat değişikliği 🟡 onay işi).

## 3 fırsat

1. **Çoklu paket fiyat avantajı:** 36'lı koli 65,14 TL/paket, rakip tek paket 170–195 TL. Reklam ve Trendyol'da "paket başı" kıyası öne çıkar (10'lu ve 36'lı yönlendirme CLAUDE.md ile uyumlu).
2. **Kargo dahil + net toplam:** Ayten Usta 750 TL, Kurtuluş 500 TL eşiğinde kargo ücretsiz; biz her siparişte kargo dahil. "Sürpriz kargo yok" vaadi.
3. **Hediye/yılbaşı boşluğu:** Hiçbir rakipte yılbaşı veya kurumsal kampanya görülmedi. 1986 hikâyesi ve glutensiz (analiz raporlu) vaadiyle yılbaşı hediye seti öne alınabilir (içerik ve fiyat kararı GM/onay).

## 📈 Bir sonraki iyileştirme

Aylık turda her rakip için **çoklu paket (500 gr–1 kg) fiyatını ve kargo koşulunu ürün sayfasından** alıp Meta Reklam Kütüphanesi taramasını ekle (Chrome ile); gerçek TL/kg kıyası ve rakip reklam açıları tabloya girsin. Önce Trendyol 10'lu ilanımızdaki 999 TL / 990 TL farkını düzelt.
