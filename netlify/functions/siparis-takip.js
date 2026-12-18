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

const BASE = (process.env.BASITKARGO_BASE || 'https://basitkargo.com/api').replace(/\/$/, '');
const OTURUM_GUN = 60;
const GIRIS_SINIRI = 12; // saatte

const json = (statusCode, obj) => ({
  statusCode,
  headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
  body: JSON.stringify(obj)
});

// ---------- yardımcılar ----------
function tel10(t) {
  let s = String(t || '').replace(/\D/g, '');
  if (s.startsWith('90') && s.length === 12) s = s.slice(2);
  if (s.startsWith('0') && s.length === 11) s = s.slice(1);
  return /^5\d{9}$/.test(s) ? s : null;
}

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

// ---------- Basit Kargo (sadece okuma) ----------
async function bkAra(keyword) {
  const ctrl = new AbortController();
  const z = setTimeout(() => ctrl.abort(), 8000);
  try {
    const r = await fetch(BASE + '/v2/order/filter', {
      method: 'POST',
      headers: { Authorization: 'Bearer ' + process.env.BASITKARGO_TOKEN, 'Content-Type': 'application/json' },
      body: JSON.stringify({ keyword, sortBy: 'CREATED_TIME', page: 0, size: 50 }),
      signal: ctrl.signal
    });
    const metin = await r.text();
    if (!r.ok) { console.error('Basit Kargo filtre hatası:', r.status, metin.slice(0, 300)); throw new Error('bk'); }
    let j = null; try { j = JSON.parse(metin); } catch { /* */ }
    if (Array.isArray(j)) return j;
    if (j && Array.isArray(j.content)) return j.content;
    if (j && Array.isArray(j.data)) return j.data;
    if (j && Array.isArray(j.items)) return j.items;
    return [];
  } finally { clearTimeout(z); }
}

// Siparişin içinde (alan adı ne olursa olsun) bu telefonun geçip geçmediği
function telefonEslesir(o, tel) {
  const c = o && (o.client || o.customer || o.receiver);
  const adaylar = [];
  if (c) adaylar.push(c.phone, c.phoneNumber, c.gsm, c.mobile);
  adaylar.push(o.phone, o.clientPhone);
  return adaylar.some(p => p && tel10(p) === tel);
}

function siparisNoBul(o) {
  return String((o.content && o.content.code) || o.code || o.orderNumber || o.orderCode || '');
}

const DURUM = {
  NEW:              { ad: 'Hazırlanıyor',           adim: 1 },
  READY_TO_SHIP:    { ad: 'Kargoya hazır',          adim: 2 },
  SHIPPED:          { ad: 'Kargoda (yolda)',        adim: 3 },
  OUT_FOR_DELIVERY: { ad: 'Dağıtımda',              adim: 4 },
  DELIVERED:        { ad: 'Teslim edildi',          adim: 5 },
  DELAYED:          { ad: 'Gecikmeli',              adim: 3 },
  NEEDS_SUPPORT:    { ad: 'Kargoda (kontrol ediliyor)', adim: 3 },
  RETURNING:        { ad: 'İade sürecinde',         adim: 0 },
  RETURNED:         { ad: 'Bize geri döndü',        adim: 0 },
  LOST:             { ad: 'Kargo ile görüşülüyor',  adim: 0 },
  CANCELLED:        { ad: 'İptal edildi',           adim: 0 },
  CANCELED:         { ad: 'İptal edildi',           adim: 0 }
};
const ODEME = { COLLECT_ON_DELIVERY: 'Kapıda ödeme', BANK_TRANSFER: 'Havale / EFT', CREDIT_CARD: 'Kart' };

function tarihCoz(v) {
  if (!v) return null;
  // Saat dilimi yazmayan tarihler Türkiye saati kabul edilir (Basit Kargo yerel saat döner)
  let t = String(v).replace(' ', 'T');
  if (typeof v !== 'number' && /T\d{2}:\d{2}/.test(t) && !/(Z|[+-]\d{2}:?\d{2})$/.test(t)) t += '+03:00';
  const d = typeof v === 'number' ? new Date(v) : new Date(t);
  return isNaN(d) ? null : d.toISOString();
}

// Müşteriye gösterilecek alanlar — adres, telefon, e-posta GERİ GÖNDERİLMEZ
function sade(o) {
  const st = String(o.status || o.orderStatus || '').toUpperCase();
  const d = DURUM[st] || { ad: 'Hazırlanıyor', adim: 1 };
  const si = o.shipmentInfo || {};
  const h = si.handler || o.handler || {};
  const icerik = o.content || {};
  const urunler = Array.isArray(icerik.items) && icerik.items.length
    ? icerik.items.map(i => ({ ad: String(i.name || '').slice(0, 120), adet: Number(i.quantity) || 1 }))
    : (icerik.name ? [{ ad: String(icerik.name).slice(0, 200), adet: 0 }] : []);
  const izler = Array.isArray(o.traces) ? o.traces : (Array.isArray(si.traces) ? si.traces : []);
  const son = izler.length ? izler[izler.length - 1] : null;
  return {
    no: siparisNoBul(o),
    tarih: tarihCoz(o.createdTime || o.createdAt || o.createdDate),
    durumKodu: st || 'NEW',
    durum: d.ad,
    adim: d.adim,
    urunler,
    toplam: Number(o.orderTotal || (o.priceInfo && o.priceInfo.orderTotal) || 0) || null,
    odeme: ODEME[o.orderPaymentType] || '',
    kargoFirmasi: (h && (h.name || h.code)) ? String(h.name || h.code) : '',
    takipNo: si.handlerShipmentCode ? String(si.handlerShipmentCode) : '',
    sonHareket: son ? {
      metin: String(son.status || son.description || son.message || '').slice(0, 160),
      yer: String(son.location || '').slice(0, 80),
      zaman: tarihCoz(son.time || son.date)
    } : null
  };
}

function ilkAd(o) {
  const c = o && (o.client || o.customer || o.receiver) || {};
  const ad = String(c.name || '').trim().split(/\s+/)[0] || '';
  return ad ? ad.charAt(0).toLocaleUpperCase('tr-TR') + ad.slice(1).toLocaleLowerCase('tr-TR') : '';
}

async function telefonunSiparisleri(tel) {
  let liste = await bkAra(tel);
  if (!liste.length) liste = await bkAra('0' + tel);
  const benim = liste.filter(o => telefonEslesir(o, tel) && siparisNoBul(o));
  const gorulen = new Set();
  const sonuc = [];
  for (const o of benim) {
    const no = siparisNoBul(o);
    if (gorulen.has(no)) continue;
    gorulen.add(no);
    sonuc.push(sade(o));
  }
  sonuc.sort((a, b) => String(b.tarih || '').localeCompare(String(a.tarih || '')));
  return { ad: benim.length ? ilkAd(benim[0]) : '', siparisler: sonuc.slice(0, 30) };
}

// GEÇİCİ: Basit Kargo cevabının alan adları ve türleri (değerler YOK)
function yapi(o, on = '', out = []) {
  if (out.length > 200) return out;
  if (Array.isArray(o)) { out.push(on + '[]:' + o.length); if (o.length) yapi(o[o.length - 1], on + '[-1]', out); return out; }
  if (o && typeof o === 'object') { for (const k of Object.keys(o)) yapi(o[k], on ? on + '.' + k : k, out); return out; }
  out.push(on + ':' + (o === null ? 'null' : typeof o) + (typeof o === 'string' && /^[A-Z_]{3,30}$/.test(o) ? '=' + o : ''));
  return out;
}

// ---------- giriş noktası ----------
// GEÇİCİ TANI (kaldırılacak): sadece alan adları/sayılar, değer yok
async function bkHam(govde) {
  const r = await fetch(BASE + '/v2/order/filter', {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + process.env.BASITKARGO_TOKEN, 'Content-Type': 'application/json' },
    body: JSON.stringify(govde)
  });
  const metin = await r.text();
  let j = null; try { j = JSON.parse(metin); } catch { /* */ }
  return { status: r.status, j, toplam: r.headers.get('x-total-count'), hata: r.ok ? '' : metin.slice(0, 160) };
}
async function tani(no) {
  const sonuc = {};
  for (const [ad, govde] of [
    ['kw', { keyword: no, page: 0, size: 5 }],
    ['kwSort', { keyword: no, sortBy: 'CREATED_TIME', page: 0, size: 5 }],
    ['kwSade', { keyword: no.replace(/^[KH]/, ''), page: 0, size: 5 }],
    ['son', { page: 0, size: 3 }]
  ]) {
    try {
      const r = await bkHam(govde);
      const dizi = Array.isArray(r.j) ? r.j : (r.j && (r.j.content || r.j.data || r.j.items)) || null;
      sonuc[ad] = {
        status: r.status, hata: r.hata, toplam: r.toplam,
        tip: Array.isArray(r.j) ? 'dizi' : (r.j ? 'nesne:' + Object.keys(r.j).join(',') : 'yok'),
        uzunluk: dizi ? dizi.length : null,
        kodEslesen: dizi ? dizi.filter(o => siparisNoBul(o).toUpperCase() === no).length : null,
        yapi: ad === 'son' && dizi && dizi[0] ? yapi(dizi[0]) : undefined
      };
    } catch (e) { sonuc[ad] = { hata: String(e).slice(0, 100) }; }
  }
  return sonuc;
}

exports.handler = async (event) => {
  if (event.httpMethod === 'GET' && event.queryStringParameters && /^[KH]?\d{8}-\d{6}$/.test(event.queryStringParameters.tani || '')) {
    if (!anahtar()) return json(503, { error: 'yok' });
    if (!(await hizSiniri(event))) return json(429, { error: 'sinir' });
    return json(200, await tani(event.queryStringParameters.tani));
  }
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
      const no = String(istek.siparisNo || '').trim().toUpperCase().replace(/\s+/g, '');
      if (!tel) return json(400, { error: 'Telefon numarasını 05xx xxx xx xx şeklinde yazın.' });
      if (!/^[KH]?\d{8}-\d{6}$/.test(no)) return json(400, { error: 'Sipariş numarasını siparişte gördüğünüz gibi yazın (ör. K20261218-104512).' });
      if (!(await hizSiniri(event))) return json(429, { error: 'Çok fazla deneme yapıldı. Lütfen bir saat sonra tekrar deneyin.' });

      const bulunan = (await bkAra(no)).filter(o => siparisNoBul(o).toUpperCase() === no);
      const eslesen = bulunan.find(o => telefonEslesir(o, tel));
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
      if (istek.yapi === true) cevap._yapi = yapi(eslesen); // GEÇİCİ: alan adlarını görmek için (değer yok)
      return json(200, cevap);
    }

    return json(400, { error: 'Geçersiz istek' });
  } catch (e) {
    console.error('Sipariş takibi hatası:', e);
    return json(502, { error: 'Kargo sistemine şu anda ulaşılamadı. Lütfen biraz sonra tekrar deneyin.' });
  }
};
