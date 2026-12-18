// ============================================================
// siparis-oku  —  Basit Kargo'dan müşteri siparişlerini OKUMA yardımcıları
// (siparis-takip ve uyelik fonksiyonları ortak kullanır)
// Sadece POST /v2/order/filter (listeleme) isteği atar; sipariş oluşturmaz,
// değiştirmez. Müşteriye adres/telefon/e-posta geri döndürülmez.
// ============================================================

const BASE = (process.env.BASITKARGO_BASE || 'https://basitkargo.com/api').replace(/\/$/, '');

function tel10(t) {
  let s = String(t || '').replace(/\D/g, '');
  if (s.startsWith('90') && s.length === 12) s = s.slice(2);
  if (s.startsWith('0') && s.length === 11) s = s.slice(1);
  return /^5\d{9}$/.test(s) ? s : null;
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
  const c = o && (o.recipient || o.client || o.customer || o.receiver);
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
    takipLinki: (si.handlerShipmentCode && /^https:\/\/[^\s"'<>]+$/.test(String(si.handlerShipmentTrackingLink || '')))
      ? String(si.handlerShipmentTrackingLink).slice(0, 300) : '',
    sonHareket: son ? {
      metin: String(son.status || son.description || son.message || '').slice(0, 160),
      yer: String(son.location || '').slice(0, 80),
      zaman: tarihCoz(son.time || son.date)
    } : null
  };
}

function ilkAd(o) {
  const c = o && (o.recipient || o.client || o.customer || o.receiver) || {};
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

// Bu telefon + sipariş no gerçekten eşleşiyor mu? (eşleşen sipariş ya da null)
async function siparisDogrula(tel, no) {
  const bulunan = (await bkAra(no)).filter(o => siparisNoBul(o).toUpperCase() === no);
  return bulunan.find(o => telefonEslesir(o, tel)) || null;
}

const SIPARIS_NO_RE = /^[KH]?\d{8}-\d{6}$/;
function siparisNoTemizle(v) {
  const no = String(v || '').trim().toUpperCase().replace(/\s+/g, '');
  return SIPARIS_NO_RE.test(no) ? no : null;
}

module.exports = { tel10, bkAra, telefonEslesir, siparisNoBul, sade, ilkAd, telefonunSiparisleri, siparisDogrula, siparisNoTemizle };
