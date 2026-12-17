// ============================================================
// yorum-onay — Ümit'in e-postadaki Onayla / Reddet linkleri
// ============================================================
// GET  : yorumu ve bir onay düğmesi gösterir (hiçbir şeyi değiştirmez; e-posta
//        programlarının linki önizlemesi yorumu kendiliğinden onaylamasın diye).
// POST : düğmeye basılınca işlemi yapar: onayla | reddet | kaldir
// Her işlem yorumun gizli anahtarıyla (t) korunur.
// ============================================================

const y = require('./lib/yorum-depo');

const kacis = s => String(s == null ? '' : s)
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

function sayfa(baslik, icerik) {
  return {
    statusCode: 200,
    headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' },
    body: `<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>${kacis(baslik)} – Kurabiye's</title>
<style>body{margin:0;background:#f9f1e3;font-family:Arial,Helvetica,sans-serif;color:#33201a}
.k{max-width:560px;margin:40px auto;background:#fff;border-radius:16px;padding:28px 24px;box-shadow:0 14px 34px rgba(58,15,22,.12)}
h1{font-size:20px;color:#7d1f2c;margin:0 0 14px}.y{background:#f9f1e3;border-radius:12px;padding:14px 16px;margin:14px 0;line-height:1.5;white-space:pre-wrap}
.s{color:#cda154;font-size:20px;letter-spacing:2px}.m{color:#8a7a66;font-size:13px}
button{border:0;border-radius:999px;padding:12px 22px;font-weight:bold;font-size:15px;cursor:pointer;margin:6px 6px 0 0}
.on{background:#2e7d32;color:#fff}.red{background:#b3261e;color:#fff}.gri{background:#eee;color:#33201a}a{color:#7d1f2c}</style></head>
<body><div class="k">${icerik}<p class="m" style="margin-top:22px"><a href="/#yorumlar">Sitedeki yorumlara git</a></p></div></body></html>`
  };
}

function yorumKutusu(k) {
  return `<div class="s">${'★'.repeat(k.puan)}${'☆'.repeat(5 - k.puan)}</div>
<div class="y">${kacis(k.yorum)}</div>
<div class="m">${kacis(k.ad)} → sitede “${kacis(y.kisaAd(k.ad))}” olarak görünür${k.urun ? ' · ' + kacis(k.urun) : ''} · ${kacis(new Date(k.tarih).toLocaleString('tr-TR', { timeZone: 'Europe/Istanbul' }))}</div>`;
}

const form = (id, t, islem, etiket, sinif) =>
  `<form method="POST" style="display:inline"><input type="hidden" name="id" value="${kacis(id)}"><input type="hidden" name="t" value="${kacis(t)}"><input type="hidden" name="islem" value="${islem}"><button class="${sinif}" type="submit">${etiket}</button></form>`;

exports.handler = async (event) => {
  let p = event.queryStringParameters || {};
  if (event.httpMethod === 'POST') {
    const govde = event.isBase64Encoded ? Buffer.from(event.body || '', 'base64').toString() : (event.body || '');
    p = Object.fromEntries(new URLSearchParams(govde));
  } else if (event.httpMethod !== 'GET') {
    return { statusCode: 405, body: 'Yöntem desteklenmiyor' };
  }

  const id = String(p.id || '');
  const t = String(p.t || '');
  const islem = String(p.islem || '');
  if (!/^[a-z0-9-]{6,40}$/.test(id) || !/^[a-f0-9]{48}$/.test(t) || !['onayla', 'reddet', 'kaldir'].includes(islem)) {
    return sayfa('Geçersiz link', '<h1>Geçersiz link</h1><p>Bu link eksik ya da bozuk.</p>');
  }

  let d;
  try { d = y.depo(event); } catch (e) { console.error(e); return sayfa('Hata', '<h1>Şu an yapılamadı</h1><p>Biraz sonra tekrar deneyin.</p>'); }

  const bekleyen = await d.get('bekleyen/' + id, { type: 'json' }).catch(() => null);
  const onayli = await d.get('onayli/' + id, { type: 'json' }).catch(() => null);
  const kayit = bekleyen || onayli;
  if (!kayit) return sayfa('Bulunamadı', '<h1>Bu yorum artık yok</h1><p>Daha önce reddedilmiş ya da yayından kaldırılmış olabilir.</p>');
  if (kayit.anahtar !== t) return sayfa('Geçersiz link', '<h1>Geçersiz link</h1><p>Bu link bu yoruma ait değil.</p>');

  // ---- GET: sadece göster, onay düğmesi sun ----
  if (event.httpMethod === 'GET') {
    if (onayli) {
      return sayfa('Yayında', `<h1>Bu yorum sitede yayında ✅</h1>${yorumKutusu(onayli)}
<p>Kaldırmak isterseniz:</p>${form(id, t, 'kaldir', 'Yayından kaldır', 'red')}`);
    }
    const soru = islem === 'reddet' ? 'Bu yorumu reddetmek istiyor musunuz?' : 'Bu yorumu sitede yayınlayalım mı?';
    return sayfa('Yorum onayı', `<h1>${soru}</h1>${yorumKutusu(bekleyen)}
${form(id, t, 'onayla', 'Onayla, yayınla', 'on')} ${form(id, t, 'reddet', 'Reddet', 'red')}`);
  }

  // ---- POST: işlemi yap ----
  try {
    if (islem === 'onayla') {
      if (onayli) return sayfa('Yayında', `<h1>Bu yorum zaten yayında ✅</h1>${yorumKutusu(onayli)}`);
      const yeni = { ...bekleyen, durum: 'onayli', onayTarihi: new Date().toISOString() };
      await d.setJSON('onayli/' + id, yeni);
      await d.delete('bekleyen/' + id);
      return sayfa('Yayınlandı', `<h1>Yorum yayınlandı ✅</h1>${yorumKutusu(yeni)}
<p class="m">Sitede 1–2 dakika içinde görünür.</p>${form(id, t, 'kaldir', 'Vazgeç, yayından kaldır', 'gri')}`);
    }
    if (islem === 'reddet') {
      if (bekleyen) await d.delete('bekleyen/' + id);
      if (onayli) await d.delete('onayli/' + id);
      return sayfa('Reddedildi', '<h1>Yorum reddedildi</h1><p>Sitede görünmeyecek ve silindi.</p>');
    }
    // kaldir
    if (onayli) await d.delete('onayli/' + id);
    if (bekleyen) await d.delete('bekleyen/' + id);
    return sayfa('Kaldırıldı', '<h1>Yorum yayından kaldırıldı</h1><p>Sitede artık görünmeyecek ve silindi.</p>');
  } catch (e) {
    console.error('Yorum işlemi başarısız:', e);
    return sayfa('Hata', '<h1>Şu an yapılamadı</h1><p>Biraz sonra tekrar deneyin.</p>');
  }
};
