# "Yıldızsız Fiyat" (Konsept A, revize v2) — SESSİZ video setup'ı
# Spec: ofis/cekim/2026-12-09-kreatif-fabrikasi-KD.md -> "## A — Revize v2"
# Ses zamanları: ofis/cekim/kreatif-2026-12-09/vo_A_zamanlar.json (ElevenLabs alignment, 9,84 sn)
# Kullanım: python3 ofis/araclar/yildizsiz_fiyat_setup.py [9x16|4x5|hepsi]
# Kaynak SADECE images/urun-10lu-paket.webp (gerçek fotoğraf). Renk/şekil değişikliği yok, sadece ölçek + kırpma + kayma.
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CIKTI = os.path.join(KOK, "ofis", "cekim", "kreatif-2026-12-09")
FOTO = os.path.join(KOK, "images", "urun-10lu-paket.webp")
FPS, SURE = 30, 13.5

KREM = (0xF9, 0xF1, 0xE3); BORDO = (0x7D, 0x1F, 0x2C); KOYU = (0x3A, 0x0F, 0x16); ALTIN = (0xCD, 0xA1, 0x54)

def font_bul(adaylar):
    for p in adaylar:
        if os.path.exists(p): return p
    sys.exit("Font yok: " + adaylar[0])

# Site başlık fontu Cormorant Garamond; bu ortamda yok -> aynı Garamond ailesinden Crimson Text Bold.
SERIF = font_bul(["/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Bold.ttf",
                  "C:/Windows/Fonts/georgiab.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"])
SANS = font_bul(["/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf",
                 "C:/Windows/Fonts/segoeuib.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"])
_fc = {}
def F(yol, boy, agirlik=b"SemiBold"):
    k = (yol, boy, agirlik)
    if k not in _fc:
        f = ImageFont.truetype(yol, boy)
        try: f.set_variation_by_name(agirlik)
        except Exception: pass
        _fc[k] = f
    return _fc[k]

# ---- Ses zamanları (JSON'dan) -> ekran yazısı zamanları ----
VO = json.load(open(os.path.join(CIKTI, "vo_A_zamanlar.json"), encoding="utf-8"))
W_ = VO["words"]
def kelime(i): return W_[i]["start"]
# 0 Yıldızı 1 silelim. 2 On 3 paket, 4 dokuz 5 yüz 6 doksan 7 lira. 8 Kargo 9 dahil. 10 Kapıda 11 elli 12 lira 13 fazla.
# 14 Bunu 15 da 16 baştan 17 yazıyoruz. 18 Ne 19 yazıyorsa 20 o.
T_SIL = kelime(1)                 # "silelim" -> silgi başlar (0,56)
T_SIL_BIT = 0.90                  # yıldız tamamen gider (şart: <= 1,0)
T_S2 = kelime(2)                  # "On paket..." -> F10-S kartı + 990 TL / 10'lu paket leblebi kurabiyesi
T_S3 = 3.00                       # F10-D kartı + bordo yazı paneli (perdesiz)
T_L1, T_L2 = 3.00, 3.40           # "Ne ödersin?" / "10 paket × 200 gr — 990 TL" (sessiz özet satırları)
T_L3 = kelime(8)                  # "Kargo dahil."
T_L4 = kelime(10)                 # "Kapıda elli lira fazla."
T_L5 = kelime(14)                 # "Bunu da baştan yazıyoruz."
T_S4 = round((W_[17]["end"] + kelime(18)) / 2, 2)   # cümle arası boşlukta kesme
T_L6 = kelime(18)                 # "Ne yazıyorsa o."
T_S5 = 10.00                      # son kart

def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def lerp(a, b, x): return a + (b - a) * x

FOTO_IM = Image.open(FOTO).convert("RGB")
KIRP = {"S": (20, 220, 400, 600), "D": (405, 205, 785, 600), "U": (225, 20, 595, 250)}

def foto_parca(kutu, w, h, zoom=1.0):
    """kutu (kaynak px) -> w x h, merkezden zoom (>=1). Lanczos, alt-piksel kutu."""
    x0, y0, x1, y1 = kutu; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    bw, bh = (x1 - x0) / zoom, (y1 - y0) / zoom
    return FOTO_IM.resize((int(round(w)), int(round(h))), Image.LANCZOS,
                          box=(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2))

def yuvarla(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    out = im.convert("RGBA"); out.putalpha(m); return out

def golge(zemin, x, y, w, h, r=28, guc=70):
    g = Image.new("RGBA", zemin.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle((x, y + 14, x + w, y + h + 14), r, fill=(60, 20, 10, guc))
    zemin.alpha_composite(g.filter(ImageFilter.GaussianBlur(22)))

def kart(zemin, kutu, x, y, w, h, zoom=1.0, r=28):
    golge(zemin, int(x), int(y), int(w), int(h), r)
    zemin.alpha_composite(yuvarla(foto_parca(kutu, w, h, zoom), r), (int(round(x)), int(round(y))))

# ---- Yazı katmanları (renkli parçalar, ortalı) ----
_tc = {}
def yazi_katman(parcalar, boy, yol=SERIF, agirlik=b"Bold"):
    """parcalar: [(metin, renk), ...] tek satır. Döner: RGBA görüntü, taban çizgisi y."""
    k = (tuple(parcalar), boy, yol, agirlik)
    if k in _tc: return _tc[k]
    f = F(yol, boy, agirlik); d = ImageDraw.Draw(Image.new("L", (1, 1)))
    gen = sum(d.textlength(m, font=f) for m, _ in parcalar)
    asc, desc = f.getmetrics(); pad = 8
    im = Image.new("RGBA", (int(gen) + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    x = pad
    for m, renk in parcalar:
        dd.text((x, pad + asc), m, font=f, fill=renk, anchor="ls"); x += d.textlength(m, font=f)
    _tc[k] = (im, pad + asc); return _tc[k]

def yaz(zemin, parcalar, boy, taban_y, cx, alfa=1.0, dy=0.0, yol=SERIF, agirlik=b"Bold", maks_gen=900, golgeli=False):
    im, b = yazi_katman(parcalar, boy, yol, agirlik)
    if im.width - 16 > maks_gen:  # 900 px kutuya sığdır
        return yaz(zemin, parcalar, int(boy * maks_gen / (im.width - 16)) - 1, taban_y, cx, alfa, dy, yol, agirlik, maks_gen, golgeli)
    if alfa <= 0: return None
    if alfa < 1:
        im = im.copy(); a = im.getchannel("A").point(lambda v: int(v * alfa)); im.putalpha(a)
    x = int(round(cx - im.width / 2)); y = int(round(taban_y - b + dy))
    if golgeli:  # okunurluk için yumuşak koyu gölge (fotoğrafa dokunmaz)
        g = Image.new("RGBA", (im.width + 40, im.height + 40), (0, 0, 0, 0))
        sg = Image.new("RGBA", im.size, (20, 5, 8, 255)); sg.putalpha(im.getchannel("A").point(lambda v: int(v * 0.85)))
        g.alpha_composite(sg, (20, 22)); g = g.filter(ImageFilter.GaussianBlur(9))
        zemin.alpha_composite(g, (x - 20, y - 20)); zemin.alpha_composite(g, (x - 20, y - 20))
    zemin.alpha_composite(im, (x, y)); return (x + 8, y, x + im.width - 8, y + im.height)

def giris(t, t0, sure=0.22, mesafe=36):
    """alttan kayarak giriş: (alfa, dy)"""
    x = ease((t - t0) / sure); return (x, (1 - x) * mesafe) if t >= t0 else (0.0, mesafe)

# ---- Format düzenleri (TX = yazı kutusu merkezi: x 60–960 -> 510) ----
TX = 510
DUZEN = {
    "9x16": dict(W=1080, H=1920,
        s1=dict(fw=1080, fcy=1015, big=220, big_y=422, sub=48, sub_y=500),
        s2=dict(kw=840, ky=590, big=220, big_y=422, sub=48, sub_y=500, kay=50),
        s3=dict(kh=760, ky=230, panel=(1020, 1490), l1=92, ys=(1112, 1210, 1292, 1380, 1458), lb=58),
        s4=dict(kw=840, kcy=1010, big=124, big_y=560, kay=42),
        s5=dict(fw=900, fy=290, l1=104, l1_y=1200, l2=50, l2_y=1282, btn=(1330, 1450), bf=60)),
    "4x5": dict(W=1080, H=1350,
        s1=dict(fw=1000, fcy=543, big=190, big_y=1150, sub=46, sub_y=1222),
        s2=dict(kw=760, ky=140, big=180, big_y=1080, sub=46, sub_y=1160, kay=45),
        s3=dict(kh=600, ky=80, panel=(705, 1250), l1=86, ys=(795, 895, 985, 1085, 1170), lb=54),
        s4=dict(kw=760, kcy=520, big=112, big_y=950, kay=38),
        s5=dict(fw=960, fy=60, l1=88, l1_y=975, l2=46, l2_y=1050, btn=(1095, 1200), bf=56)),
}

def sahne1(t, D):
    W, H, s = D["W"], D["H"], D["s1"]
    z = Image.new("RGBA", (W, H), KREM + (255,))
    # Foto: %100 -> %102 (0–0,6), sonra %103'e kadar yavaş itme
    sc = lerp(1.0, 1.02, ease(t / 0.6)) if t < 0.6 else lerp(1.02, 1.03, (t - 0.6) / (T_S2 - 0.6))
    fw = s["fw"] * sc; fh = fw * FOTO_IM.height / FOTO_IM.width
    z.alpha_composite(FOTO_IM.resize((int(fw), int(fh)), Image.LANCZOS).convert("RGBA"),
                      (int(round(W / 2 - fw / 2)), int(round(s["fcy"] - fh / 2))))
    # "990 TL" + altın yıldız
    fb = F(SERIF, s["big"]); d = ImageDraw.Draw(z)
    tw = d.textlength("990 TL", font=fb)
    yb = int(s["big"] * 1.45); fy = F(SERIF, yb)
    sw = d.textlength("*", font=fy); bosluk = s["big"] * 0.04
    toplam = tw + bosluk + sw
    # yıldız silindikten sonra "990 TL" ortaya kayar (0,90–1,15)
    kay = ease((t - T_SIL_BIT) / 0.25) if t > T_SIL_BIT else 0.0
    x0 = lerp(TX - toplam / 2, TX - tw / 2, kay)
    yaz(z, [("990 TL", BORDO)], s["big"], s["big_y"], x0 + tw / 2)
    # yıldız: 0,15'te bir kez yanıp söner (büyüyüp parlar; ilk karede görünür)
    if t < T_SIL_BIT:
        nab = 1.0
        if 0.15 <= t <= 0.40: nab = 1 + 0.12 * (1 - abs((t - 0.275) / 0.125))
        ys = int(yb * nab); fys = F(SERIF, ys)
        st, _ = yazi_katman([("*", ALTIN)], ys)
        sx = x0 + tw + bosluk + sw / 2; sy = s["big_y"] + s["big"] * 0.12 + (ys - yb) * 0.6  # büyüme merkezden
        st = st.copy()
        if t >= T_SIL:  # silgi soldan sağa siler
            ilerl = min(1.0, (t - T_SIL) / (T_SIL_BIT - T_SIL - 0.04))
            kes = int(st.width * ilerl)
            a = st.getchannel("A"); ImageDraw.Draw(a).rectangle((0, 0, kes, st.height), fill=0); st.putalpha(a)
        z.alpha_composite(st, (int(round(sx - st.width / 2)), int(round(sy - yazi_katman([("*", ALTIN)], ys)[1]))))
        # silgi (çizim): yıldızın üstünden geçer
        if t >= T_SIL - 0.06:
            p = min(1.0, (t - (T_SIL - 0.06)) / (T_SIL_BIT - T_SIL + 0.02))
            ex = lerp(sx - sw * 0.9, sx + sw * 0.9, p)
            ey = s["big_y"] - s["big"] * 0.62 + 10 * (1 if int(t * 30) % 2 else -1)
            silgi(z, ex, ey, s["big"])
    elif t < 1.0:  # silgi yukarı-sağa çıkar, 1,0'da yok
        p = (t - T_SIL_BIT) / (1.0 - T_SIL_BIT)
        sx = lerp(TX - toplam / 2, TX - tw / 2, 0) + tw + bosluk + sw / 2
        silgi(z, sx + sw * 0.9 + 30 * p, s["big_y"] - s["big"] * 0.62 + 10, s["big"], alfa=1 - p)
    yaz(z, [("10'lu paket leblebi kurabiyesi", KOYU)], s["sub"], s["sub_y"], TX, yol=SANS, agirlik=b"SemiBold")
    return z

def silgi(z, cx, cy, boy, alfa=1.0):
    w, h = int(boy * 0.62), int(boy * 0.30)
    k = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(k)
    a = int(255 * alfa)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), 14, fill=(240, 170, 165, a), outline=KOYU + (a,), width=4)
    d.rounded_rectangle((20 + int(w * 0.55), 20, 20 + w, 20 + h), 14, fill=BORDO + (a,), outline=KOYU + (a,), width=4)
    k = k.rotate(-24, resample=Image.BICUBIC, expand=True)
    x = min(int(cx - k.width / 2), 960 - k.width)  # x 960 sınırı
    z.alpha_composite(k, (x, int(cy - k.height / 2)))

def sahne2(t, D):
    W, H, s = D["W"], D["H"], D["s2"]; u = (t - T_S2) / (T_S3 - T_S2)
    z = Image.new("RGBA", (W, H), KREM + (255,))
    kw = s["kw"]; x = (W - kw) / 2 - s["kay"] * ease(u)   # sola kayma <= %6
    kart(z, KIRP["S"], x, s["ky"], kw, kw, zoom=lerp(1.0, 1.03, u))
    yaz(z, [("990 TL", BORDO)], s["big"], s["big_y"], TX)
    yaz(z, [("10'lu paket leblebi kurabiyesi", KOYU)], s["sub"], s["sub_y"], TX, yol=SANS, agirlik=b"SemiBold")
    return z

def sahne3(t, D):
    W, H, s = D["W"], D["H"], D["s3"]; u = (t - T_S3) / (T_S4 - T_S3)
    z = Image.new("RGBA", (W, H), KREM + (255,))
    x0, y0, x1, y1 = KIRP["D"]
    if "kw" in s: kw = s["kw"]; kh = kw * (y1 - y0) / (x1 - x0)
    else: kh = s["kh"]; kw = kh * (x1 - x0) / (y1 - y0)
    # Perde YOK (GM denetimi): ürün kendi renkleriyle, yazılar ürünün altında ayrı bordo panelde
    kart(z, KIRP["D"], TX - kw / 2, s["ky"], kw, kh, zoom=lerp(1.0, 1.04, u))
    py0, py1 = s["panel"]
    ImageDraw.Draw(z).rounded_rectangle((60, py0, 960, py1), 28, fill=BORDO)
    ys, lb = s["ys"], s["lb"]
    satirlar = [(T_L1, [("Ne ödersin?", KREM)], s["l1"]),
                (T_L2, [("10 paket × 200 gr — ", KREM), ("990 TL", ALTIN)], lb),
                (T_L3, [("Kargo dahil", KREM)], lb),
                (T_L4, [("Kapıda +50 TL.", KREM)], lb),
                (T_L5, [("Bunu da baştan yazıyoruz.", KREM)], lb)]
    for (t0, parca, boy), y in zip(satirlar, ys):
        a, dy = giris(t, t0); yaz(z, parca, boy, y, TX, a, dy, maks_gen=840)
    return z

def sahne4(t, D):
    W, H, s = D["W"], D["H"], D["s4"]; u = (t - T_S4) / (T_S5 - T_S4)
    z = Image.new("RGBA", (W, H), KREM + (255,))
    x0, y0, x1, y1 = KIRP["U"]; kw = s["kw"]; kh = kw * (y1 - y0) / (x1 - x0)
    kart(z, KIRP["U"], (W - kw) / 2 + s["kay"] * ease(u), s["kcy"] - kh / 2, kw, kh, zoom=lerp(1.0, 1.02, u))  # sağa kayma
    a, dy = giris(t, T_L6); yaz(z, [("Ne yazıyorsa o.", BORDO)], s["big"], s["big_y"], TX, a, dy)
    return z

def sahne5(t, D):
    W, H, s = D["W"], D["H"], D["s5"]
    z = Image.new("RGBA", (W, H), BORDO + (255,))
    if "fw" in s: fw = s["fw"]; fh = fw * FOTO_IM.height / FOTO_IM.width
    else: fh = s["fh"]; fw = fh * FOTO_IM.width / FOTO_IM.height
    golge(z, int((W - fw) / 2), s["fy"], int(fw), int(fh), 26, 120)
    z.alpha_composite(yuvarla(FOTO_IM.resize((int(fw), int(fh)), Image.LANCZOS), 26), (int((W - fw) / 2), s["fy"]))
    yaz(z, [("10'lu paket ", KREM), ("990 TL", ALTIN)], s["l1"], s["l1_y"], TX)
    yaz(z, [("Kargo dahil · Kapıda ödeme +50 TL", KREM)], s["l2"], s["l2_y"], TX, yol=SANS, agirlik=b"SemiBold")
    fbt = F(SANS, s["bf"], b"Bold"); d = ImageDraw.Draw(z); bw = d.textlength("kurabiyes.com", font=fbt) + 120
    y0, y1 = s["btn"]
    d.rounded_rectangle((TX - bw / 2, y0, TX + bw / 2, y1), (y1 - y0) // 2, fill=KREM)
    d.text((TX, (y0 + y1) / 2), "kurabiyes.com", font=fbt, fill=BORDO, anchor="mm")
    return z

SAHNELER = [(0.0, sahne1), (T_S2, sahne2), (T_S3, sahne3), (T_S4, sahne4), (T_S5, sahne5)]
GECIS = 0.10  # kısa çapraz geçiş (sn)

def kare(t, D):
    i = max(k for k, (t0, _) in enumerate(SAHNELER) if t >= t0)
    im = SAHNELER[i][1](t, D)
    if i > 0 and t < SAHNELER[i][0] + GECIS:
        onceki = SAHNELER[i - 1][1](t, D); a = (t - SAHNELER[i][0]) / GECIS
        im = Image.blend(onceki, im, ease(a))
    return im.convert("RGB")

def render(ad):
    D = DUZEN[ad]; W, H = D["W"], D["H"]
    out = os.path.join(CIKTI, f"A_yildizsiz_{ad}_sessiz.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = int(round(SURE * FPS))
    for k in range(n):
        p.stdin.write(kare(k / FPS, D).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode: sys.exit("ffmpeg hata")
    print(out)

def zaman_tablosu():
    cumle = [("Yıldızı silelim.", 0, "990 TL* (silgi 0,56'da başlar)", 0.0),
             ("On paket, dokuz yüz doksan lira.", 2, "Sahne 2: 990 TL / 10'lu paket leblebi kurabiyesi", T_S2),
             ("Kargo dahil.", 8, "Kargo dahil", T_L3),
             ("Kapıda elli lira fazla.", 10, "Kapıda +50 TL.", T_L4),
             ("Bunu da baştan yazıyoruz.", 14, "Bunu da baştan yazıyoruz.", T_L5),
             ("Ne yazıyorsa o.", 18, "Ne yazıyorsa o.", T_L6)]
    for c, i, s, ts in cumle:
        print(f"{c:36s} ses {kelime(i):5.2f} | yazı {ts:5.2f} | fark {ts - kelime(i):+.2f} | {s}")
    print(f"Sessiz satırlar: 'Ne ödersin?' {T_L1:.2f} · '10 paket × 200 gr — 990 TL' {T_L2:.2f} · sahne4 kesme {T_S4:.2f} · son kart {T_S5:.2f}")

if __name__ == "__main__":
    sec = sys.argv[1] if len(sys.argv) > 1 else "hepsi"
    zaman_tablosu()
    for ad in (["9x16", "4x5"] if sec == "hepsi" else [sec]):
        render(ad)
