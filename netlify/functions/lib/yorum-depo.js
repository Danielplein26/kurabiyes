// ============================================================
// Müşteri yorumları deposu (Netlify Blobs, kutu: "yorumlar")
// ============================================================
// Anahtarlar:
//   bekleyen/<id>  : onay bekleyen yorum (sitede GÖRÜNMEZ)
//   onayli/<id>    : Ümit'in onayladığı yorum (sitede görünür)
//   hiz/<ipHash>   : basit spam/hız sınırı sayacı (IP'nin kendisi saklanmaz)
// Her kayıtta rastgele bir "anahtar" (token) vardır; onay/ret/kaldır linkleri
// sadece bu anahtarla çalışır ve anahtar yalnızca Ümit'e giden e-postada yer alır.
// ============================================================

const crypto = require('crypto');
const { connectLambda, getStore } = require('@netlify/blobs');

function depo(event) {
  if (event && event.blobs) connectLambda(event);
  return getStore('yorumlar');
}

const yeniId = () => Date.now().toString(36) + '-' + crypto.randomBytes(4).toString('hex');
const yeniAnahtar = () => crypto.randomBytes(24).toString('hex');
const ipHash = ip => crypto.createHash('sha256').update('kurabiyes-yorum:' + String(ip || '')).digest('hex').slice(0, 32);

// "Ayşe Kaya" -> "Ayşe K." ; tek kelime -> olduğu gibi (ilk harf büyük)
function kisaAd(ad) {
  const parcalar = String(ad || '').trim().split(/\s+/).filter(Boolean);
  if (!parcalar.length) return 'Müşterimiz';
  const ilk = parcalar[0].charAt(0).toLocaleUpperCase('tr-TR') + parcalar[0].slice(1);
  if (parcalar.length === 1) return ilk;
  const son = parcalar[parcalar.length - 1];
  return ilk + ' ' + son.charAt(0).toLocaleUpperCase('tr-TR') + '.';
}

// Sitede gösterilecek alanlar (anahtar, IP vb. ASLA dışarı çıkmaz)
function herkeseAcik(k) {
  return { id: k.id, kaynak: 'site', ad: kisaAd(k.ad), puan: k.puan, metin: k.yorum, urun: k.urun || '', urunKodu: k.urunKodu || '', tarih: k.tarih };
}

module.exports = { depo, yeniId, yeniAnahtar, ipHash, kisaAd, herkeseAcik };
