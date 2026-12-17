// ============================================================
// yorum-gonder — sitedeki "Yorum yaz" formu
// ============================================================
// Yorum "bekleyen" olarak saklanır, sitede onaylanmadan GÖRÜNMEZ.
// Ümit'e Netlify Forms ("yorumlar" formu) üzerinden e-posta bildirimi gider;
// içinde Onayla / Reddet linkleri vardır (linkler yorum-onay fonksiyonuna gider).
// Spam koruması: gizli bot alanı, uzunluk/link kontrolü, IP başına saatte 3 yorum.
// ============================================================

const { SITE_URL, URUNLER } = require('./lib/ortak');
const y = require('./lib/yorum-depo');

const json = (statusCode, obj) => ({ statusCode, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(obj) });
const temiz = (s, max) => String(s == null ? '' : s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, '').trim().slice(0, max);

exports.handler = async (event) => {
  if (event.httpMethod !== 'POST') return json(405, { error: 'Yöntem desteklenmiyor' });

  let g;
  try { g = JSON.parse(event.body || '{}'); } catch { return json(400, { error: 'Geçersiz istek' }); }

  // Bot alanı doluysa sessizce "tamam" de (botlara ipucu verme)
  if (g['bot-field']) return json(200, { ok: true });

  const puan = Number(g.puan);
  const ad = temiz(g.ad, 40);
  const yorum = temiz(g.yorum, 1000);
  const urunKodu = temiz(g.urun, 40);
  const urun = urunKodu && URUNLER[urunKodu] ? URUNLER[urunKodu].ad : '';

  if (!Number.isInteger(puan) || puan < 1 || puan > 5) return json(400, { error: 'Lütfen 1 ile 5 arasında yıldız seçin.' });
  if (ad.length < 2) return json(400, { error: 'Lütfen adınızı yazın.' });
  if (yorum.length < 10) return json(400, { error: 'Yorumunuz en az 10 karakter olmalı.' });
  if (/(https?:\/\/|www\.|\.com\b|\.net\b|<\s*a\s)/i.test(yorum + ' ' + ad)) return json(400, { error: 'Yorumlarda link paylaşılamıyor.' });

  let d;
  try { d = y.depo(event); } catch (e) { console.error('Blobs hazırlanamadı:', e); return json(500, { error: 'Yorum şu an kaydedilemedi, lütfen daha sonra deneyin.' }); }

  // Hız sınırı: aynı IP'den saatte en fazla 3 yorum
  const ip = (event.headers && (event.headers['x-nf-client-connection-ip'] || event.headers['x-forwarded-for'] || '')).split(',')[0].trim();
  const hizAnahtar = 'hiz/' + y.ipHash(ip);
  try {
    const h = (await d.get(hizAnahtar, { type: 'json' })) || { bas: Date.now(), adet: 0 };
    if (Date.now() - h.bas > 3600e3) { h.bas = Date.now(); h.adet = 0; }
    if (h.adet >= 3) return json(429, { error: 'Çok fazla deneme yapıldı, lütfen biraz sonra tekrar deneyin.' });
    h.adet += 1;
    await d.setJSON(hizAnahtar, h);
  } catch (e) { console.error('Hız sınırı okunamadı:', e); }

  const kayit = {
    id: y.yeniId(), anahtar: y.yeniAnahtar(), durum: 'bekliyor',
    puan, ad, yorum, urun, urunKodu: urun ? urunKodu : '', tarih: new Date().toISOString()
  };
  try {
    await d.setJSON('bekleyen/' + kayit.id, kayit);
  } catch (e) {
    console.error('Yorum saklanamadı:', e);
    return json(500, { error: 'Yorum şu an kaydedilemedi, lütfen daha sonra deneyin.' });
  }

  // Ümit'e bildirim (Netlify Forms -> e-posta). Hata olursa yorum yine bekleyende durur.
  const link = islem => `${SITE_URL}/.netlify/functions/yorum-onay?id=${encodeURIComponent(kayit.id)}&t=${kayit.anahtar}&islem=${islem}`;
  try {
    const govde = new URLSearchParams({
      'form-name': 'yorumlar',
      subject: `Yeni yorum (${puan}/5) - onay bekliyor`,
      puan: '★'.repeat(puan) + '☆'.repeat(5 - puan) + ` (${puan}/5)`,
      ad, yorum, urun: urun || '-',
      tarih: new Date().toLocaleString('tr-TR', { timeZone: 'Europe/Istanbul' }),
      onayla: link('onayla'),
      reddet: link('reddet')
    }).toString();
    await fetch(SITE_URL + '/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: govde });
  } catch (e) {
    console.error('Yorum bildirimi gönderilemedi:', e);
  }

  return json(200, { ok: true });
};
