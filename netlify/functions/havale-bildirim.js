// ============================================================
// havale-bildirim  —  Havale/EFT siparişinde "Ödemeyi Yaptım" bildirimi
// ============================================================
// siparis-olustur.js havale siparişinde Basit Kargo taslağı AÇMAZ; sipariş
// bilgisini "bekleyen-siparisler" kutusunda saklar. Müşteri ödeme bildirimini
// yapınca bu fonksiyon çağrılır ve Basit Kargo'da taslak açılır.
// Aynı sipariş için ikinci bildirimde yeni taslak açılmaz (islendi işareti +
// Basit Kargo Idempotency-Key). Sadece "H" ile başlayan havale siparişleri kabul edilir.
// Dönen: { kargo: '<sipariş kaydına yazılacak not>' }
// ============================================================

const basitKargo = require('./lib/basitkargo');
const bekleyen = require('./lib/bekleyen');

const json = (statusCode, obj) => ({ statusCode, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(obj) });

exports.handler = async (event) => {
  if (event.httpMethod !== 'POST') return json(405, { error: 'Yöntem desteklenmiyor' });

  let istek;
  try { istek = JSON.parse(event.body); } catch { return json(400, { error: 'Geçersiz istek' }); }

  const siparisNo = String((istek && istek.siparisNo) || '');
  if (!/^H\d{8}-\d{6}$/.test(siparisNo)) return json(400, { error: 'Geçersiz sipariş numarası' });

  if (!basitKargo.aktif()) return json(200, { kargo: '' });

  try {
    const kayit = await bekleyen.oku(event, siparisNo);
    if (!kayit) return json(200, { kargo: 'KARGO: sipariş verisi bulunamadı — Basit Kargo panelinden elle girin' });
    if (kayit.islendi) return json(200, { kargo: 'KARGO: taslak bu sipariş için zaten açıldı' });
    if (kayit.odeme !== 'havale') return json(400, { error: 'Geçersiz sipariş' });

    const k = await basitKargo.gonderiOlustur(kayit);
    if (k.durum === 'TASLAK' || k.durum === 'BARKOD') await bekleyen.islendiIsaretle(event, siparisNo);
    return json(200, { kargo: k.not });
  } catch (e) {
    console.error('Havale bildirimi kargo adımı başarısız:', e);
    return json(200, { kargo: 'KARGO: otomatik açılamadı — Basit Kargo panelinden elle girin' });
  }
};
