// ============================================================
// uyelik  —  "Hesabım": e-posta koduyla şifresiz üyelik
// ============================================================
// Müşteri e-posta adresini yazar, adrese 6 haneli kod gider (Resend, mevcut
// siparis@kurabiyes.com göndericisi), kodu yazınca giriş yapar. Şifre yok.
// Hesap bilgileri Netlify Blobs'ta ('uyeler' deposu) durur:
//   u/<e-posta özeti> : { eposta, ad, telefon, il, ilce, adres, teller[], olusturma, guncelleme }
//   kod/<e-posta özeti>: { g[] (son bir saatteki kod gönderim zamanları) }
//   deneme/<bilet özeti>: { n (yanlış deneme), kullanildi }
// Siparişler, hesaba BAĞLANMIŞ (telefon + sipariş no ile kanıtlanmış) telefonlar
// için Basit Kargo'dan anlık okunur. Profilde yazan telefon tek başına sipariş
// göstermez (başkasının numarası yazılabileceği için).
//
// İstekler (POST, JSON), "oturum" = imzalı, 60 gün geçerli kısa metin:
//   { islem:'kodGonder',  eposta }                       → { ok, bilet }
//   { islem:'kodDogrula', eposta, kod, bilet }           → { oturum, profil, yeni }
//   { islem:'profil',     oturum }                       → { profil }
//   { islem:'profilKaydet', oturum, ad?, telefon?, il?, ilce?, adres? } → { profil }
//   { islem:'siparisler', oturum }                       → { siparisler, bagliTel }
//   { islem:'siparisEkle', oturum, telefon, siparisNo }  → { siparisler, bagliTel }
//   { islem:'hesapSil',   oturum }                       → { ok }
//
// Ödeme, fiyat, kapıda ödeme ve kargo oluşturma akışına DOKUNMAZ.
// ============================================================

const crypto = require('crypto');
const { connectLambda, getStore } = require('@netlify/blobs');
const { girisKoduGonder } = require('./lib/eposta');
const { tel10, telefonunSiparisleri, siparisDogrula, siparisNoTemizle } = require('./lib/siparis-oku');

const OTURUM_GUN = 60;
const KOD_DK = 10;
const KOD_DENEME = 5;          // bir kod için en fazla yanlış deneme
const KOD_SAATLIK = 5;          // bir e-postaya saatte en fazla kod
const IP_KOD_SAATLIK = 10;      // bir IP'den saatte en fazla kod isteği
const IP_EKLE_SAATLIK = 12;     // bir IP'den saatte en fazla "sipariş ekle" denemesi
const EN_FAZLA_TEL = 5;

const json = (statusCode, obj) => ({
  statusCode,
  headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
  body: JSON.stringify(obj)
});

function gizli() {
  const a = process.env.RESEND_API_KEY || '';
  const b = process.env.BASITKARGO_TOKEN || '';
  if (!a) return null; // e-posta gönderilemiyorsa üyelik kapalı
  return crypto.createHash('sha256').update('kurabiyes-uyelik|' + a + '|' + b).digest();
}
const hmac = (veri) => crypto.createHmac('sha256', gizli()).update(veri).digest('base64url');
const esit = (a, b) => typeof a === 'string' && typeof b === 'string' && a.length === b.length &&
  crypto.timingSafeEqual(Buffer.from(a), Buffer.from(b));

function epostaTemizle(v) {
  const e = String(v || '').trim().toLowerCase();
  return e.length <= 120 && /^[^\s@<>"',;]+@[^\s@<>"',;]+\.[a-z]{2,}$/.test(e) ? e : null;
}
const epostaOzeti = (e) => crypto.createHash('sha256').update('kurabiyes-uye:' + e).digest('hex').slice(0, 40);

// Güçlü tutarlılık: yazılan kayıt hemen okunabilsin (yeni hesap, profil kaydı).
// Lambda uyumluluk modu "uncached" adresi kendisi ayarlamadığı için elle veriyoruz.
function depo(event) {
  if (event && event.blobs) {
    try {
      const b = JSON.parse(Buffer.from(event.blobs, 'base64').toString('utf8'));
      const siteID = event.headers && event.headers['x-nf-site-id'];
      if (b.url && b.url_uncached && b.token && siteID) {
        return getStore({ name: 'uyeler', consistency: 'strong', siteID, token: b.token, edgeURL: b.url, uncachedEdgeURL: b.url_uncached });
      }
    } catch (e) { console.error('Blobs bağlamı okunamadı:', e); }
    connectLambda(event);
  }
  return getStore('uyeler');
}

// Giriş kodu depoya yazılmaz: imzalı "bilet" + bilete bağlı 6 hane.
// (Depo okuması birkaç saniye gecikse bile kod doğrulaması çalışır.)
function biletOlustur(eh) {
  const veri = Buffer.from(JSON.stringify({ u: eh, e: Date.now() + KOD_DK * 60e3, r: crypto.randomBytes(9).toString('base64url') })).toString('base64url');
  return veri + '.' + hmac('bilet|' + veri);
}
function biletCoz(b) {
  if (typeof b !== 'string' || b.length > 400 || !b.includes('.')) return null;
  const [veri, im] = b.split('.');
  if (!esit(im, hmac('bilet|' + veri))) return null;
  try {
    const j = JSON.parse(Buffer.from(veri, 'base64url').toString('utf8'));
    return j && typeof j.u === 'string' && j.r ? { ...j, id: crypto.createHash('sha256').update(veri).digest('hex').slice(0, 32) } : null;
  } catch { return null; }
}
function biletKodu(bilet) {
  const h = crypto.createHmac('sha256', gizli()).update('kod|' + bilet).digest();
  return String(h.readUInt32BE(0) % 1000000).padStart(6, '0');
}

function oturumOlustur(eh, olusturma) {
  const veri = Buffer.from(JSON.stringify({ u: eh, c: olusturma, e: Date.now() + OTURUM_GUN * 864e5 })).toString('base64url');
  return veri + '.' + hmac('oturum|' + veri);
}
function oturumCoz(o) {
  if (typeof o !== 'string' || o.length > 500 || !o.includes('.')) return null;
  const [veri, im] = o.split('.');
  if (!esit(im, hmac('oturum|' + veri))) return null;
  try {
    const j = JSON.parse(Buffer.from(veri, 'base64url').toString('utf8'));
    if (!j || typeof j.u !== 'string' || !(j.e > Date.now())) return null;
    return j;
  } catch { return null; }
}

async function hesapGetir(d, istek) {
  const o = oturumCoz(istek.oturum);
  if (!o) return null;
  const h = await d.get('u/' + o.u, { type: 'json' });
  if (!h || h.olusturma !== o.c) return null; // silinmiş hesap → eski oturum geçersiz
  return { eh: o.u, h };
}

async function ipSiniri(d, event, tur, sinir) {
  try {
    const ip = (event.headers && (event.headers['x-nf-client-connection-ip'] || event.headers['x-forwarded-for'])) || '';
    const k = 'hiz/' + tur + '/' + crypto.createHash('sha256').update('kurabiyes-uyelik-ip:' + ip).digest('hex').slice(0, 32);
    const simdi = Date.now();
    const kayit = (await d.get(k, { type: 'json' })) || { n: 0, b: simdi };
    if (simdi - kayit.b > 3600e3) { kayit.n = 0; kayit.b = simdi; }
    kayit.n++;
    await d.setJSON(k, kayit);
    return kayit.n <= sinir;
  } catch (e) {
    console.error('Hız sınırı kontrol edilemedi:', e);
    return true;
  }
}

const kisalt = (v, n) => String(v == null ? '' : v).replace(/[<>]/g, '').replace(/\s+/g, ' ').trim().slice(0, n);

function profilCikti(h) {
  return {
    eposta: h.eposta, ad: h.ad || '', telefon: h.telefon || '',
    il: h.il || '', ilce: h.ilce || '', adres: h.adres || '',
    bagliTel: (h.teller || []).length
  };
}

async function hesabinSiparisleri(h) {
  const teller = (h.teller || []).slice(0, EN_FAZLA_TEL);
  const gorulen = new Set();
  const hepsi = [];
  for (const t of teller) {
    const { siparisler } = await telefonunSiparisleri(t);
    for (const s of siparisler) {
      if (gorulen.has(s.no)) continue;
      gorulen.add(s.no);
      hepsi.push(s);
    }
  }
  hepsi.sort((a, b) => String(b.tarih || '').localeCompare(String(a.tarih || '')));
  return { siparisler: hepsi.slice(0, 30), bagliTel: teller.length };
}

// ---------- giriş noktası ----------
exports.handler = async (event) => {
  if (event.httpMethod !== 'POST') return json(405, { error: 'Yöntem desteklenmiyor' });
  if (!gizli()) return json(503, { error: 'Üyelik şu anda kullanılamıyor. Siparişlerinizi telefon ve sipariş numaranızla takip edebilirsiniz.' });

  let istek;
  try { istek = JSON.parse(event.body || '{}'); } catch { return json(400, { error: 'Geçersiz istek' }); }
  const d = depo(event);

  try {
    // ---- 1) Kod gönder ----
    if (istek.islem === 'kodGonder') {
      if (istek['bot-field']) return json(400, { error: 'Geçersiz istek' });
      const eposta = epostaTemizle(istek.eposta);
      if (!eposta) return json(400, { error: 'E-posta adresinizi kontrol edin.' });
      const eh = epostaOzeti(eposta);
      const simdi = Date.now();
      const eski = (await d.get('kod/' + eh, { type: 'json' })) || {};
      const gonderimler = (eski.g || []).filter(t => simdi - t < 3600e3);
      if (gonderimler.length && simdi - gonderimler[gonderimler.length - 1] < 60e3)
        return json(429, { error: 'Kod az önce gönderildi. Yeni kod için 1 dakika bekleyin.' });
      if (gonderimler.length >= KOD_SAATLIK)
        return json(429, { error: 'Bu adrese çok fazla kod istendi. Lütfen bir saat sonra tekrar deneyin.' });
      if (!(await ipSiniri(d, event, 'kod', IP_KOD_SAATLIK)))
        return json(429, { error: 'Çok fazla deneme yapıldı. Lütfen bir saat sonra tekrar deneyin.' });

      const bilet = biletOlustur(eh);
      gonderimler.push(simdi);
      await d.setJSON('kod/' + eh, { g: gonderimler });
      const gitti = await girisKoduGonder(eposta, biletKodu(bilet));
      if (!gitti) return json(502, { error: 'Kod e-postası şu anda gönderilemedi. Lütfen biraz sonra tekrar deneyin.' });
      return json(200, { ok: true, bilet });
    }

    // ---- 2) Kodu doğrula → giriş ----
    if (istek.islem === 'kodDogrula') {
      const eposta = epostaTemizle(istek.eposta);
      const kod = String(istek.kod || '').replace(/\D/g, '');
      if (!eposta || kod.length !== 6) return json(400, { error: 'E-postanıza gelen 6 haneli kodu yazın.' });
      const eh = epostaOzeti(eposta);
      const b = biletCoz(istek.bilet);
      if (!b || b.u !== eh) return json(400, { error: 'Lütfen yeni kod isteyin.' });
      if (!(b.e > Date.now())) return json(400, { error: 'Kodun süresi doldu. Lütfen yeni kod isteyin.' });
      const dk = 'deneme/' + b.id;
      const den = (await d.get(dk, { type: 'json' })) || { n: 0 };
      if (den.kullanildi) return json(400, { error: 'Bu kod kullanıldı. Lütfen yeni kod isteyin.' });
      if (den.n >= KOD_DENEME) return json(429, { error: 'Çok fazla yanlış deneme. Lütfen yeni kod isteyin.' });
      if (!esit(biletKodu(istek.bilet), kod)) {
        den.n++;
        await d.setJSON(dk, den);
        return json(400, { error: 'Kod hatalı. Lütfen e-postanızdaki kodu kontrol edin.' });
      }
      await d.setJSON(dk, { n: den.n, kullanildi: true }); // kod tek kullanımlık

      let h = await d.get('u/' + eh, { type: 'json' });
      let yeni = false;
      if (!h) {
        const simdi = new Date().toISOString();
        h = { eposta, ad: '', telefon: '', il: '', ilce: '', adres: '', teller: [], olusturma: simdi, guncelleme: simdi };
        await d.setJSON('u/' + eh, h);
        yeni = true;
      }
      return json(200, { oturum: oturumOlustur(eh, h.olusturma), profil: profilCikti(h), yeni });
    }

    // ---- Bundan sonrası giriş ister ----
    const hesap = await hesapGetir(d, istek);
    if (!hesap) return json(401, { error: 'Oturumun süresi doldu, lütfen tekrar giriş yapın.' });
    const { eh, h } = hesap;

    if (istek.islem === 'profil') return json(200, { profil: profilCikti(h) });

    if (istek.islem === 'profilKaydet') {
      if (istek.telefon !== undefined && String(istek.telefon).trim() !== '' && !tel10(istek.telefon))
        return json(400, { error: 'Telefon numarasını 05xx xxx xx xx şeklinde yazın.' });
      if (istek.ad !== undefined) h.ad = kisalt(istek.ad, 80);
      if (istek.telefon !== undefined) h.telefon = tel10(istek.telefon) ? '0' + tel10(istek.telefon) : '';
      if (istek.il !== undefined) h.il = kisalt(istek.il, 40);
      if (istek.ilce !== undefined) h.ilce = kisalt(istek.ilce, 60);
      if (istek.adres !== undefined) h.adres = kisalt(istek.adres, 300);
      h.guncelleme = new Date().toISOString();
      await d.setJSON('u/' + eh, h);
      return json(200, { profil: profilCikti(h) });
    }

    if (istek.islem === 'siparisler') return json(200, await hesabinSiparisleri(h));

    if (istek.islem === 'siparisEkle') {
      const tel = tel10(istek.telefon);
      const no = siparisNoTemizle(istek.siparisNo);
      if (!tel) return json(400, { error: 'Telefon numarasını 05xx xxx xx xx şeklinde yazın.' });
      if (!no) return json(400, { error: 'Sipariş numarasını siparişte gördüğünüz gibi yazın (ör. K20261218-104512).' });
      if (!(h.teller || []).includes(tel)) {
        if (!(await ipSiniri(d, event, 'ekle', IP_EKLE_SAATLIK)))
          return json(429, { error: 'Çok fazla deneme yapıldı. Lütfen bir saat sonra tekrar deneyin.' });
        const eslesen = await siparisDogrula(tel, no);
        if (!eslesen) return json(404, { error: 'Bu telefon ve sipariş numarasıyla eşleşen bir sipariş bulamadık. Yeni verdiğiniz bir kart siparişiyse birkaç dakika sonra tekrar deneyin.' });
        if ((h.teller || []).length >= EN_FAZLA_TEL) return json(400, { error: 'Hesabınıza en fazla 5 telefon numarası bağlanabilir.' });
        h.teller = [...(h.teller || []), tel];
        if (!h.telefon) h.telefon = '0' + tel;
        h.guncelleme = new Date().toISOString();
        await d.setJSON('u/' + eh, h);
      }
      return json(200, await hesabinSiparisleri(h));
    }

    if (istek.islem === 'hesapSil') {
      await d.delete('u/' + eh);
      await d.delete('kod/' + eh);
      return json(200, { ok: true });
    }

    return json(400, { error: 'Geçersiz istek' });
  } catch (e) {
    console.error('Üyelik hatası:', e);
    return json(502, { error: 'Şu anda işlem yapılamadı. Lütfen biraz sonra tekrar deneyin.' });
  }
};
