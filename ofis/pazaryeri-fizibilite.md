# Pazaryeri Fizibilitesi

## 1 Aralık 2026 (aylık güncelleme) — Pazaryeri Uzmanı

Durum: öneri raporu. Hesap açmak/fiyat değiştirmek Ümit'in kararı. Kritik uyarı: web'den resmi satıcı paneli verisine ulaşılamadı; aşağıdaki oranlar üçüncü taraf rehber sitelerinden ve **rehber niteliğindedir**. Kesin oran Satıcı Paneli > Anlaşma Bilgileri'nde görülür.

### 1. Komisyon, kargo, vade (kaynaklı)

| Pazaryeri | Gıda/şekerleme komisyonu | Kargo modeli | Ödeme vadesi | Kaynak |
|---|---|---|---|---|
| Trendyol | %10–15 (Süpermarket/gıda, KDV hariç fiyata uygulanır, üstüne %20 KDV) ; başka rehber %8–18 | Kargo ücreti satıcıya ait, hakedişten düşer; desi + firmaya göre. Barem Destek yalnız 350 TL altı ve ≤10 desi, Trendyol Anlaşmalı Kargo ile. Örnek tarife (tarihi belirsiz): 5 desi 80–110 TL, 10 desi 118–148 TL | veri yok (sayfalarda belirtilmemiş) | https://www.parasut.com/blog/trendyol-magaza-komisyon-oranlari (05.11.2026) · https://www.ticimax.com/blog/pazaryerleri-komisyon-oranlari (20.04.2026) · https://www.parasut.com/blog/trendyol-kargo-ucretleri (2023 tarihli, güncelliği şüpheli) |
| Hepsiburada | %12 (+KDV), "Süpermarket > Gıda" grubu; şekerleme/kurabiye ayrı adlandırılmamış. Sayfada 2024 tablo başlığı var, eski olabilir | veri yok | veri yok | https://www.karekod.org/blog/hepsiburada-komisyon-oranlari/ (güncelleme 05.02.2026) |
| Amazon TR | veri yok (gıda oranı hiçbir kaynakta çıkmadı). Not: 1 Mayıs–31 Temmuz 2026 "sıfır komisyon" programı vardı; yalnız Amazon Lojistik (FBA), 300–10.000 TL ürünler, %50 teslimat indirimi; reklam payı artırana 31 Ekim 2026'ya uzatma. Bugün (1 Aralık) geçerli olduğu doğrulanmadı, gıda kapsamı belli değil | FBA / satıcı kargosu: veri yok | veri yok | https://www.ekonomist.com.tr/haberler/amazon-turkiye-den-saticilara-tarihi-destek-sifir-komisyon-ve-yuzde-50-indirimli-teslimat-donemi-basladi--74257 |
| Çiçeksepeti | veri yok (gurme/çikolata satırı yok; yalnız "MP Food yenilebilir çiçek" %25 ve bu tahmini) | veri yok | Kesintiler haftalık dönemlerle toplanır, kalan banka hesabına aktarılır; gün sayısı yok | https://birfatura.com/cicek-sepeti-komisyon-orani-ne-kadar/ (14-16.10.2026) |

Çıkmayanlar (ayrıca "veri yok"): Trendyol hizmet bedeli/iade payı, tüm pazaryerlerinde ödeme vadesi günü, HB ve Amazon kargo tarifesi. Erişilemeyen sayfalar: ideasoft, faturaport, Trendyol mağaza sayfaları (istemci hatası).

### 2. Kurabiye's'in Trendyol varlığı

**Doğrulanmadı.** Trendyol sayfası (https://www.trendyol.com/talkan-kurabiyesi-y-s279681) bu turda açılamadı (izin yanıtlanmadı). Arama sonuçlarında Kurabiye's mağazası/ilanı çıkmadı. Elimizdeki tek kayıt `ofis/rakipler.md` satır 15: "Glutensiz Leblebi (Talkan) 10'lu Fırsat" 999 TL (önceki turdan; yorum/puan verisi yok). 999 TL / site 990 TL çelişkisi bu turda da çözülemedi.

### 3. Sipariş başı katkı (Python)

Formül: fiyat − komisyon − ürün maliyeti − kargo. Fiyatlar CLAUDE.md bölüm 6; maliyet bölüm 6 (5'li 150, 10'lu 300, 36'lı 1.080); kargo bölüm 6 gerçek panel kayıtları (5'li tek ≈ 111, 10'lu ≈ 5 desi ≈ 168, 36'lı ≈ 245 TL). Komisyon liste fiyatı (KDV dahil) üzerinden hesaplandı = temkinli (düşük tahmin). Pazaryeri hizmet bedeli, iade, reklam, vade maliyeti DAHİL DEĞİL.

| Ürün (fiyat) | %8 | %12 | %15 | %18 | Komisyonsuz |
|---|---|---|---|---|---|
| 5'li (550) | 245,0 | 223,0 | 206,5 | 190,0 | 289 |
| 10'lu (990) | 442,8 | 403,2 | 373,5 | 343,8 | 522 |
| 10'lu (999, mevcut Trendyol ilanı) | 451,1 | 411,1 | 381,2 | 351,2 | 531 |
| 36'lı (2.345) | 832,4 | 738,6 | 668,3 | 597,9 | 1.020 |

Site kanalı aynı kargo ve %3 iyzico ile reklam öncesi: 5'li 272,5 · 10'lu 492,3 · 36'lı 949,7 TL. Site genel ortalaması ~380 TL/sipariş (ort. sepet 807); reklam sonrası ~246 TL (CPA ≈ 246) → ~135 TL net (bölüm 7).

### 4. Yorum

- Birim ekonomi: 10'lu %15 komisyonda 373,5 TL; site reklam öncesi 492 TL ama reklam sonrası ~246 TL. Pazaryerinde reklam maliyeti trafik için yine gerekir (veri yok), ama organik/arama trafiği potansiyeli var.
- 5'li pazaryerinde 190–245 TL katkı bırakır, sitede reklam sonrası zarara yakındı. Pazaryerinde 5'li ve 10'lu mantıklı, 36'lı katkıca en yüksek (598–832 TL) ama kargo/talep riski; pazaryeri müşterisi 2.345 TL koli almaz (veri yok, varsayım).
- Rekabet: Trendyol "talkan kurabiyesi" listesinde 200 gr 170–195 TL; bizim 10'lu paket başı 99 TL (rakipler.md). Kargo dahil iddiası pazaryerinde kargo gideri bizde kalır (yukarıda hesapta).
- Belge/uyum: gıda satışı için işletme kaydı, gıda işletme tescil/onay, fatura/e-arşiv gerekir; pazaryerine göre ek belge listesi veri yok. Hesap kararı Ümit'in.

### 5. Öneri

1. **Trendyol** mevcut ilanını koru; kârlı sayılır (10'lu %8–18 komisyonda 344–443 TL katkı, hizmet bedeli hariç). Önce satıcı panelinden gerçek komisyon ve vade okunmalı.
2. **Hepsiburada**: %12 ile kâr benzer (10'lu ≈ 403 TL); yeni hesap açmadan önce Trendyol'dan 30 günlük sipariş verisi toplanmalı.
3. **Amazon TR ve Çiçeksepeti**: karar için veri yetersiz; Çiçeksepeti hediye/yılbaşı mevsimi için ilginç ama oran bilinmiyor. Başlamayın.
4. Başlangıç ürünü 10'lu; Hangi fiyat: site ile aynı (990). Pazaryeri sürekli indirim isteyebilir; %15 komisyonda 990 TL → 373,5 TL, 900 TL'ye inerse 900−135−300−168 = 297 TL.

### 🟡 Ümit onayı

- 🟡 Trendyol 10'lu ilan fiyatını 999 → 990 TL eşitleme (veya sitedeki 990'ı 999 yapma). Öneri: ilanı 990 yap, katkı farkı 9 TL ve fiyat tutarlılığı; Ümit'in kararı.
- 🟡 Yeni pazaryeri hesabı (HB/Amazon/Çiçeksepeti) açmak: şimdilik önerilmez.

### Riskler

Oranlar rehber niteliğinde; Trendyol sayfası ve vade verisi doğrulanamadı; pazaryerinde ödeme gecikmesi nakit akışını etkiler (vade günü bilinmiyor); iade/hasar ve rekabetçi fiyat baskısı hesapta yok.

📈 Bir sonraki iyileştirme: Ümit'ten Trendyol Satıcı Paneli "Anlaşma Bilgileri", "Hakediş" ve son 30 gün sipariş/iade ekran görüntüsünü (müşteri bilgisi kapalı) alıp oranı, vadeyi ve gerçek kargoyu panelden yazmak; sonraki turda tahmin yerine gerçek veriyle katkı tablosu.
