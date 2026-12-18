// ============================================================
// Bilgilendirme SMS'i (İleti Merkezi)  —  sipariş alındı + kargoya verildi
// ============================================================
// Sadece SİPARİŞ ve KARGO bilgilendirmesi gönderir (iys: "0"). Kampanya /
// reklam SMS'i GÖNDERMEZ; onun için İYS kaydı ve müşterinin açık onayı gerekir.
//
// Netlify > Site yapılandırması > Ortam değişkenleri:
//   ILETIMERKEZI_API_KEY   : İleti Merkezi panelindeki API anahtarı
//   ILETIMERKEZI_API_HASH  : İleti Merkezi panelindeki API hash (panelden kopyalanır, hesaplanmaz)
//   ILETIMERKEZI_BASLIK    : BTK onaylı SMS başlığı (en çok 11 karakter, panelde göründüğü gibi)
// Üçünden biri boşsa SMS sistemi KAPALIDIR: hiçbir SMS gitmez, site etkilenmez.
// Gönderim hatası siparişi, ödemeyi ya da kargoyu ASLA bozmaz; sadece loglanır.
// ============================================================

const URL = 'https://api.iletimerkezi.com/v1/send-sms/json';
const TAKIP = 'kurabiyes.com/siparislerim';
const HAVALE_IBAN = 'TR38 0015 7000 0000 0109 3173 67';
const HAVALE_ALICI = 'Ümit Yıldırım';

function aktif() {
  return !!(process.env.ILETIMERKEZI_API_KEY && process.env.ILETIMERKEZI_API_HASH && process.env.ILETIMERKEZI_BASLIK);
}

// Her biçimden "905xxxxxxxxx" (İleti Merkezi'nin önerdiği 12 hane); geçersizse null
function numara(tel) {
  let s = String(tel || '').replace(/\D/g, '');
  if (s.startsWith('90') && s.length === 12) s = s.slice(2);
  if (s.startsWith('0') && s.length === 11) s = s.slice(1);
  return /^5\d{9}$/.test(s) ? '90' + s : null;
}

const tl = n => Number(n).toLocaleString('tr-TR') + ' TL';

async function gonder(tel, metin) {
  if (!aktif()) return false;
  const no = numara(tel);
  if (!no || !metin) return false;
  const govde = {
    request: {
      authentication: { key: process.env.ILETIMERKEZI_API_KEY, hash: process.env.ILETIMERKEZI_API_HASH },
      order: {
        sender: process.env.ILETIMERKEZI_BASLIK,
        iys: '0', // bilgilendirme (sipariş/kargo) — ticari ileti değil
        message: { text: metin, receipents: { number: [no] } } // "receipents" yazımı API'nin kendisinde böyle
      }
    }
  };
  const ctrl = new AbortController();
  const zaman = setTimeout(() => ctrl.abort(), 6000);
  try {
    const r = await fetch(URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(govde),
      signal: ctrl.signal
    });
    const yazi = await r.text();
    let j = null; try { j = JSON.parse(yazi); } catch { /* */ }
    const kod = j && j.response && j.response.status && Number(j.response.status.code);
    if (!r.ok || (kod && kod !== 200)) {
      console.error('SMS gönderilemedi:', r.status, kod || '', (j && j.response && j.response.status && j.response.status.message) || yazi.slice(0, 200));
      return false;
    }
    return true;
  } catch (e) {
    console.error('SMS hatası:', e && e.name === 'AbortError' ? 'zaman aşımı' : e);
    return false;
  } finally {
    clearTimeout(zaman);
  }
}

// ---------- Metinler ----------
function siparisMetni({ siparisNo, odeme, toplam }) {
  if (odeme === 'kapida') {
    return `Kurabiye's: Siparişiniz alındı! No: ${siparisNo}. 1-3 iş günü içinde kargoda. Ödeme teslimatta nakit ${tl(toplam)}. Takip: ${TAKIP}`;
  }
  if (odeme === 'havale') {
    return `Kurabiye's: Sipariş no ${siparisNo}. Tutar ${tl(toplam)}. IBAN ${HAVALE_IBAN}, ${HAVALE_ALICI}. Açıklamaya sipariş no yazın.`;
  }
  return `Kurabiye's: Ödemeniz onaylandı, siparişiniz alındı! No: ${siparisNo}. 1-3 iş günü içinde kargoda. Takip: ${TAKIP}`;
}

function kargoMetni({ siparisNo, kargoFirmasi, takipLinki }) {
  const firma = kargoFirmasi ? ` (${String(kargoFirmasi).slice(0, 20)})` : '';
  const link = takipLinki && takipLinki.length <= 90 ? takipLinki : TAKIP;
  return `Kurabiye's: ${siparisNo} numaralı siparişiniz kargoya verildi${firma}. Kargo takibi: ${link} Afiyet olsun!`;
}

// Sipariş alındı SMS'i — eposta.js'deki onay e-postasıyla aynı anda çağrılır.
// siparis: { siparisNo, musteri:{telefonHam|gsm}, odeme, toplam }
async function siparisSmsGonder(siparis) {
  try {
    if (!aktif() || !siparis || !siparis.musteri) return false;
    const tel = siparis.musteri.gsm || siparis.musteri.telefonHam;
    return await gonder(tel, siparisMetni(siparis));
  } catch (e) {
    console.error('Sipariş SMS adımı başarısız:', e);
    return false;
  }
}

module.exports = { aktif, numara, gonder, siparisMetni, kargoMetni, siparisSmsGonder };
