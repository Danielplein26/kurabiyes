// ============================================================
// yorumlar — sitede gösterilen yorum listesi (GET)
// ============================================================
// Döner: { ozet, site: [onaylı site yorumları], ice: [Google/Instagram'dan alınanlar] }
// Onay bekleyen yorumlar ve gizli alanlar (anahtar, IP) asla dönmez.
// ============================================================

const y = require('./lib/yorum-depo');
const ICE = require('./lib/ice-aktarilan-yorumlar.json');
const { URUNLER } = require('./lib/ortak');

// Instagram kullanıcı adının tamamı gösterilmez: "@enginozdemir3460" -> "@eng•••"
function maskeliKullanici(ad) {
  const s = String(ad || '').replace(/^@/, '');
  return '@' + s.slice(0, 3) + '•••';
}

exports.handler = async (event) => {
  let site = [];
  try {
    const d = y.depo(event);
    const { blobs } = await d.list({ prefix: 'onayli/' });
    const kayitlar = await Promise.all(blobs.map(b => d.get(b.key, { type: 'json' }).catch(() => null)));
    site = kayitlar.filter(k => k && k.durum === 'onayli').map(y.herkeseAcik)
      .sort((a, b) => String(b.tarih).localeCompare(String(a.tarih)));
  } catch (e) {
    console.error('Onaylı yorumlar okunamadı:', e);
  }

  const ice = (ICE.yorumlar || []).map(r => ({
    kaynak: r.kaynak,
    ad: r.kaynak === 'instagram' ? maskeliKullanici(r.ad) : y.kisaAd(r.ad),
    puan: r.kaynak === 'google' && r.puan ? r.puan : null,
    metin: r.metin,
    tarih: r.tarih,
    yaklasik: !!r.yaklasik
  })).sort((a, b) => String(b.tarih).localeCompare(String(a.tarih)));

  const ort = arr => Math.round(arr.reduce((a, b) => a + b, 0) / arr.length * 10) / 10;
  const puanlar = site.map(r => r.puan);

  // Ürün bazlı puan: SADECE o ürün için sitede bırakılıp onaylanmış yorumlar.
  // Mağazanın genel Google puanı ürünlere basılmaz (yorumlar ürüne göre ayrılmıyor).
  const adaGoreKod = {};
  Object.keys(URUNLER || {}).forEach(k => { adaGoreKod[URUNLER[k].ad] = k; });
  const urunPuanlari = {};
  site.forEach(r => {
    const kod = (r.urunKodu && URUNLER[r.urunKodu]) ? r.urunKodu : adaGoreKod[r.urun];
    if (kod) (urunPuanlari[kod] = urunPuanlari[kod] || []).push(r.puan);
  });
  const urunler = {};
  Object.keys(urunPuanlari).forEach(k => { urunler[k] = { ortalama: ort(urunPuanlari[k]), adet: urunPuanlari[k].length }; });

  const ozet = {
    site: puanlar.length ? { ortalama: ort(puanlar), adet: puanlar.length } : null,
    google: ICE.googleOzet || null,
    urunler
  };

  return {
    statusCode: 200,
    headers: { 'Content-Type': 'application/json', 'Cache-Control': 'public, max-age=60' },
    body: JSON.stringify({ ozet, site, ice })
  };
};
