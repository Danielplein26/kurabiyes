// ============================================================
// kargo-sms  —  "Siparişiniz kargoya verildi" SMS'i (zamanlanmış)
// ============================================================
// netlify.toml'daki zamanlamayla (gündüz, 30 dakikada bir) çalışır.
// İleti Merkezi ortam değişkenleri yoksa HİÇBİR ŞEY YAPMAZ (Basit Kargo'ya bile sormaz).
//
// Ne yapar:
//   1) Son 7 günün site siparişlerini Basit Kargo'dan SADECE OKUR (/v2/order/filter,
//      sipariş numarasındaki tarihle arar). Sadece sitenin ürettiği numaralar
//      (K/H öneki ya da öneksiz YYYYMMDD-SSDDSS) dikkate alınır; paneldeki başka
//      gönderilere dokunulmaz.
//   2) Durumu kargoda / dağıtımda olan ve takip numarası çıkmış siparişe bir kez
//      "kargoya verildi" SMS'i atar. Gönderildi işareti "sms-kargo" deposunda
//      sadece sipariş numarasıyla tutulur (telefon/ad saklanmaz).
//   3) İlk çalıştığı gün o an zaten kargoda olanları SMS atmadan "gönderildi"
//      sayar; böylece SMS açıldığında eski siparişlere toplu mesaj gitmez.
// Depo açılamazsa o tur hiç SMS atılmaz (çift mesaj riski yerine sessiz kalır).
// Basit Kargo'da sipariş oluşturmaz, değiştirmez.
// ============================================================

const { connectLambda, getStore } = require('@netlify/blobs');
const sms = require('./lib/sms');
const { bkAra, siparisNoBul, sade, tel10 } = require('./lib/siparis-oku');

const SITE_NO = /^[KH]?(\d{8})-\d{6}$/;
const KARGODA = new Set(['SHIPPED', 'OUT_FOR_DELIVERY']);
const GUN = 7;
const TUR_BASINA_EN_COK_SMS = 40;

function depo(event) {
  if (event && event.blobs) connectLambda(event);
  return getStore('sms-kargo');
}

function trGunKodu(gunOnce) {
  const d = new Date(Date.now() - gunOnce * 86400000);
  const p = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Istanbul', year: 'numeric', month: '2-digit', day: '2-digit' })
    .formatToParts(d).reduce((a, x) => (a[x.type] = x.value, a), {});
  return `${p.year}${p.month}${p.day}`;
}

function aliciTelefonu(o) {
  const c = o && (o.recipient || o.client || o.customer || o.receiver) || {};
  return tel10(c.phone || c.phoneNumber || c.gsm || c.mobile || o.phone || o.clientPhone);
}

exports.handler = async (event) => {
  if (!sms.aktif()) return { statusCode: 200, body: 'SMS kapalı' };
  if (!process.env.BASITKARGO_TOKEN) return { statusCode: 200, body: 'Basit Kargo bağlı değil' };

  let d;
  try {
    d = depo(event);
    await d.get('_kontrol'); // depo erişilebilir mi?
  } catch (e) {
    console.error('kargo-sms: depo açılamadı, bu tur SMS atılmadı:', e);
    return { statusCode: 200, body: 'depo yok' };
  }

  let ilkTur = false;
  try { ilkTur = !(await d.get('_baslangic')); } catch { ilkTur = false; }

  // Son 7 günün site siparişleri (tekrarsız)
  const siparisler = new Map();
  const gunler = new Set();
  for (let i = 0; i < GUN; i++) gunler.add(trGunKodu(i));
  for (const gun of gunler) {
    try {
      const liste = await bkAra(gun);
      for (const o of liste) {
        const no = siparisNoBul(o).toUpperCase();
        const m = no.match(SITE_NO);
        if (!m || !gunler.has(m[1]) || siparisler.has(no)) continue;
        siparisler.set(no, o);
      }
    } catch (e) {
      console.error('kargo-sms: Basit Kargo okunamadı:', gun);
    }
  }

  let gonderilen = 0, isaretlenen = 0;
  for (const [no, o] of siparisler) {
    if (gonderilen >= TUR_BASINA_EN_COK_SMS) break;
    const s = sade(o);
    if (!KARGODA.has(s.durumKodu) || !s.takipNo) continue;
    try {
      if (await d.get(no)) continue; // daha önce gönderildi / sayıldı
      if (ilkTur) {
        await d.setJSON(no, { atlandi: true, t: new Date().toISOString() });
        isaretlenen++;
        continue;
      }
      // Önce işaretle, sonra gönder: hata olursa en kötü ihtimalle SMS gitmez, iki kez gitmez.
      await d.setJSON(no, { t: new Date().toISOString() });
      const tel = aliciTelefonu(o);
      const ok = tel ? await sms.gonder(tel, sms.kargoMetni({ siparisNo: no, kargoFirmasi: s.kargoFirmasi, takipLinki: s.takipLinki })) : false;
      if (ok) gonderilen++;
      else await d.setJSON(no, { hata: true, t: new Date().toISOString() });
    } catch (e) {
      console.error('kargo-sms: sipariş atlandı:', no);
    }
  }

  if (ilkTur) {
    try { await d.setJSON('_baslangic', { t: new Date().toISOString() }); } catch { /* */ }
  }
  console.log(`kargo-sms: ${siparisler.size} site siparişi, ${gonderilen} SMS, ${isaretlenen} eski sipariş işaretlendi`);
  return { statusCode: 200, body: 'tamam' };
};
