// ============================================================
// siparis-takip  —  "Siparişlerim" (müşteri girişi + sipariş takibi)
// ============================================================
// Hafif üyelik: şifre, SMS ya da e-posta servisi YOK, yeni müşteri verisi
// SAKLANMAZ. Müşteri telefon numarası + kendisine ait herhangi bir sipariş
// numarasıyla giriş yapar. Siparişler ve kargo durumu Basit Kargo'dan
// (BASITKARGO_TOKEN ile, sadece OKUMA) anlık çekilir.
//
// İstekler (POST, JSON):
//   { islem: 'giris', telefon, siparisNo }  → { oturum, ad, siparisler }
//   { islem: 'liste', oturum }               → { ad, siparisler }
// "oturum": telefonu ve son kullanma tarihini taşıyan, sunucu anahtarıyla
// imzalı (HMAC) kısa metin. Müşterinin tarayıcısında durur, 60 gün geçerli.
//
// Ödeme, fiyat, kapıda ödeme ve kargo oluşturma akışına DOKUNMAZ:
// Basit Kargo'ya sadece POST /v2/order/filter (listeleme) isteği gider.
// Hız sınırı: IP başına saatte 12 giriş denemesi (IP'nin kendisi saklanmaz).
// ============================================================

const crypto = require('crypto');
const { connectLambda, getStore } = require('@netlify/blobs');
const { tel10, telefonunSiparisleri, siparisDogrula, siparisNoTemizle, sade } = require('./lib/siparis-oku');

const OTURUM_GUN = 60;
const GIRIS_SINIRI = 12; // saatte

const json = (statusCode, obj) => ({
  statusCode,
  headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
  body: JSON.stringify(obj)
});

// ---------- yardımcılar ----------
function anahtar() {
  const t = process.env.BASITKARGO_TOKEN;
  if (!t) return null;
  return crypto.createHash('sha256').update('kurabiyes-siparis-takip|' + t).digest();
}
const b64 = s => Buffer.from(s).toString('base64url');
function imza(veri) {
  return crypto.createHmac('sha256', anahtar()).update(veri).digest('base64url');
}
function oturumOlustur(tel) {
  const veri = b64(JSON.stringify({ t: tel, e: Date.now() + OTURUM_GUN * 864e5 }));
  return veri + '.' + imza(veri);
}
function oturumCoz(o) {
  if (typeof o !== 'string' || o.length > 400 || !o.includes('.')) return null;
  const [veri, im] = o.split('.');
  const dogru = imza(veri);
  if (!im || im.length !== dogru.length || !crypto.timingSafeEqual(Buffer.from(im), Buffer.from(dogru))) return null;
  try {
    const j = JSON.parse(Buffer.from(veri, 'base64url').toString('utf8'));
    if (!j || !tel10(j.t) || !(j.e > Date.now())) return null;
    return j.t;
  } catch { return null; }
}

async function hizSiniri(event) {
  try {
    if (event && event.blobs) connectLambda(event);
    const d = getStore('siparis-takip');
    const ip = (event.headers && (event.headers['x-nf-client-connection-ip'] || event.headers['x-forwarded-for'])) || '';
    const k = 'hiz/' + crypto.createHash('sha256').update('kurabiyes-takip:' + ip).digest('hex').slice(0, 32);
    const simdi = Date.now();
    const kayit = (await d.get(k, { type: 'json' })) || { n: 0, b: simdi };
    if (simdi - kayit.b > 3600e3) { kayit.n = 0; kayit.b = simdi; }
    kayit.n++;
    await d.setJSON(k, kayit);
    return kayit.n <= GIRIS_SINIRI;
  } catch (e) {
    console.error('Hız sınırı kontrol edilemedi:', e);
    return true; // depo çalışmazsa müşteriyi engelleme
  }
}

// ---------- giriş noktası ----------
exports.handler = async (event) => {
  if (event.httpMethod !== 'POST') return json(405, { error: 'Yöntem desteklenmiyor' });
  if (!anahtar()) return json(503, { error: 'Sipariş takibi şu anda kullanılamıyor. Lütfen bize WhatsApp\'tan yazın.' });

  let istek;
  try { istek = JSON.parse(event.body || '{}'); } catch { return json(400, { error: 'Geçersiz istek' }); }

  try {
    if (istek.islem === 'liste') {
      const tel = oturumCoz(istek.oturum);
      if (!tel) return json(401, { error: 'Oturumun süresi doldu, lütfen tekrar giriş yapın.' });
      return json(200, await telefonunSiparisleri(tel));
    }

    if (istek.islem === 'giris') {
      if (istek['bot-field']) return json(400, { error: 'Geçersiz istek' });
      const tel = tel10(istek.telefon);
      const no = siparisNoTemizle(istek.siparisNo);
      if (!tel) return json(400, { error: 'Telefon numarasını 05xx xxx xx xx şeklinde yazın.' });
      if (!no) return json(400, { error: 'Sipariş numarasını siparişte gördüğünüz gibi yazın (ör. K20261218-104512).' });
      if (!(await hizSiniri(event))) return json(429, { error: 'Çok fazla deneme yapıldı. Lütfen bir saat sonra tekrar deneyin.' });

      const eslesen = await siparisDogrula(tel, no);
      if (!eslesen) {
        const havale = no.startsWith('H');
        return json(404, {
          error: havale
            ? 'Bu bilgilerle sipariş bulamadık. Havale siparişleri, ödeme bildiriminiz alındıktan sonra burada görünür.'
            : 'Bu telefon ve sipariş numarasıyla eşleşen bir sipariş bulamadık. Bilgileri kontrol edip tekrar deneyin. Yeni verdiğiniz bir kart siparişiyse birkaç dakika sonra tekrar deneyin.'
        });
      }
      const veri = await telefonunSiparisleri(tel);
      if (!veri.siparisler.some(s => s.no.toUpperCase() === no)) veri.siparisler.unshift(sade(eslesen));
      const cevap = { oturum: oturumOlustur(tel), ...veri };
      return json(200, cevap);
    }

    return json(400, { error: 'Geçersiz istek' });
  } catch (e) {
    console.error('Sipariş takibi hatası:', e);
    return json(502, { error: 'Kargo sistemine şu anda ulaşılamadı. Lütfen biraz sonra tekrar deneyin.' });
  }
};
