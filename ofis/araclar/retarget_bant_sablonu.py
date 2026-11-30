"""Retargeting statik reklam sablonu: bordo zemin, ustte buyuk baslik + alt metin,
ortada tam genislikte gercek urun fotografi bandi, altta fiyat satirlari + CTA butonu.

Kurallar: sadece images/ altindaki gercek fotograf (logo.webp / urun-36li-koli.webp YOK).
Foto sadece beyaz bosluktan kirpilir ve en-boy orani korunarak olceklenir; renk degismez.
Renkler index.html CSS degiskenlerinden: --maroon #7d1f2c, --maroon-dark #3a0f16,
--cream #f9f1e3, --gold #cda154, --gold-light #ecd9b3. Font: Poppins (Turkce tam).

Kullanim: retarget_bant(foto, cikti, W, H, baslik, alt, fiyatlar, vurgu_idx, rozet, cta,
                         ust_guvenli, alt_guvenli)
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

POP = "/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf"
DJV = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"  # Poppins'te '→' yok

MAROON = (0x7d, 0x1f, 0x2c)
MAROON_D = (0x3a, 0x0f, 0x16)
CREAM = (0xf9, 0xf1, 0xe3)
GOLD = (0xcd, 0xa1, 0x54)
GOLD_L = (0xec, 0xd9, 0xb3)


def _f(w, s):
    return ImageFont.truetype(POP % w, s)


def _bbox_icerik(img, esik=30, pad=6):
    a = np.asarray(img.convert("RGB")).astype(int)
    m = np.abs(a - 255).sum(axis=2) > esik
    ys, xs = np.where(m)
    return max(0, ys.min() - pad), min(img.height, ys.max() + pad + 1)


def _zemin(W, H):
    # dikey hafif gradyan: maroon -> maroon_dark (ust ve alt kenara dogru koyulasir)
    y = np.linspace(0, 1, H)[:, None]
    t = np.clip(np.abs(y - 0.45) * 1.25, 0, 1) ** 1.4
    c0, c1 = np.array(MAROON, float), np.array(MAROON_D, float)
    arr = c0 * (1 - t[..., None]) + c1 * t[..., None]
    arr = np.repeat(arr, W, axis=1)
    return Image.fromarray(arr.astype(np.uint8), "RGB")


def _metin_ortala(d, y, s, font, fill, W):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2, y), s, font=font, fill=fill)
    return w


def retarget_bant(foto, cikti, W=1080, H=1350, baslik="Bitti, değil mi?",
                  alt="Biliyoruz. Bu sefer yılbaşına yetecek kadar al.",
                  fiyatlar=("10'lu Paket 990 TL · paket başı 99 TL",
                            "36'lı Koli 2.345 TL · paket başı ~65 TL"),
                  vurgu_idx=1, rozet="Kargo dahil", cta=("Stok yap", "kurabiyes.com"),
                  ust_guvenli=60, alt_guvenli=60, kenar=60,
                  baslik_px=104, alt_px=36, fiyat_px=36, cta_px=40, bosluk=None,
                  pill_pad=30, cta_pad=44, satir_ara=12):
    canvas = _zemin(W, H)
    d = ImageDraw.Draw(canvas)
    fb, fa = _f("Bold", baslik_px), _f("Medium", alt_px)
    fp, fpb = _f("Medium", fiyat_px), _f("Bold", fiyat_px)
    fc, fr = _f("Bold", cta_px), _f("Bold", 30)
    fok = ImageFont.truetype(DJV, cta_px)

    # foto bandi
    src = Image.open(foto).convert("RGB")
    y0, y1 = _bbox_icerik(src)
    src = src.crop((0, y0, src.width, y1))
    olcek = W / src.width
    bh = round(src.height * olcek)
    band = src.resize((W, bh), Image.LANCZOS)

    # dikey yerlesim: baslik, alt, band, fiyatlar, cta -> esit bosluk
    asc_b = fb.getbbox(baslik)  # (x0,y0,x1,y1) ofsetleri
    h_bas = asc_b[3] - asc_b[1]
    h_alt = fa.getbbox(alt)[3] - fa.getbbox(alt)[1]
    pill_h = fiyat_px + pill_pad
    h_fiy = pill_h * len(fiyatlar) + satir_ara * (len(fiyatlar) - 1)
    cta_h = cta_px + cta_pad
    blok = h_bas + h_alt + bh + h_fiy + cta_h
    serbest = (H - ust_guvenli - alt_guvenli) - blok
    if bosluk is None:
        bosluk = serbest / 6  # ust + 4 ara + alt
    assert serbest >= 4 * 12, f"sigmiyor: serbest={serbest}"
    ara = (serbest - 2 * bosluk) / 4 if serbest > 6 * 12 else 12
    y = ust_guvenli + bosluk
    rapor = {}

    # baslik
    w = d.textlength(baslik, font=fb)
    assert w <= W - 2 * kenar, f"baslik tasiyor {w}"
    d.text(((W - w) / 2, y - asc_b[1]), baslik, font=fb, fill=CREAM)
    rapor["baslik"] = (y, y + h_bas, w)
    y += h_bas + ara * 0.55
    # alt
    ab = fa.getbbox(alt)
    w = d.textlength(alt, font=fa)
    assert w <= W - 2 * kenar, f"alt tasiyor {w}"
    d.text(((W - w) / 2, y - ab[1]), alt, font=fa, fill=GOLD_L)
    rapor["alt"] = (y, y + h_alt, w)
    y += h_alt + ara * 1.45 - ara * 0.55 + ara * 0.55
    # band + altin cizgiler
    by = round(y)
    canvas.paste(band, (0, by))
    d.rectangle((0, by - 6, W, by - 1), fill=GOLD)
    d.rectangle((0, by + bh, W, by + bh + 5), fill=GOLD)
    rapor["band"] = (by, by + bh)
    # rozet: bandin sol ust beyaz kosesinde (urun icerigine degmez)
    if rozet:
        rw = d.textlength(rozet, font=fr) + 44
        rh = 52
        rx, ry = kenar, by + 22
        d.rounded_rectangle((rx, ry, rx + rw, ry + rh), radius=rh // 2, fill=MAROON)
        rb = fr.getbbox(rozet)
        d.text((rx + 22, ry + (rh - (rb[3] - rb[1])) / 2 - rb[1]), rozet, font=fr, fill=CREAM)
        rapor["rozet"] = (rx, ry, rx + rw, ry + rh)
    y = by + bh + ara
    # fiyat satirlari
    for i, s in enumerate(fiyatlar):
        font = fpb if i == vurgu_idx else fp
        w = d.textlength(s, font=font)
        bb = font.getbbox(s)
        th = bb[3] - bb[1]
        if i == vurgu_idx:
            pw = w + 56
            assert pw <= W - 2 * kenar + 40, f"vurgu tasiyor {pw}"
            d.rounded_rectangle(((W - pw) / 2, y, (W + pw) / 2, y + pill_h), radius=pill_h // 2,
                                fill=GOLD)
            col = MAROON_D
        else:
            assert w <= W - 2 * kenar, f"fiyat tasiyor {w}"
            col = CREAM
        d.text(((W - w) / 2, y + (pill_h - th) / 2 - bb[1]), s, font=font, fill=col)
        rapor[f"fiyat{i}"] = (y, y + pill_h, w)
        y += pill_h + satir_ara
    y += ara - satir_ara
    # CTA butonu
    s1, s2 = cta
    ok = " → "
    w1, wo, w2 = d.textlength(s1, font=fc), d.textlength(ok, font=fok), d.textlength(s2, font=fc)
    tw = w1 + wo + w2
    bw = tw + 90
    bx0 = (W - bw) / 2
    # golge
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle((bx0 + 4, y + 8, bx0 + bw + 4, y + cta_h + 8),
                                         radius=cta_h // 2, fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    canvas.paste(Image.new("RGB", (W, H), (20, 5, 8)), (0, 0), sh)
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle((bx0, y, bx0 + bw, y + cta_h), radius=cta_h // 2, fill=CREAM)
    cb = fc.getbbox(s1 + s2)
    ty = y + (cta_h - (cb[3] - cb[1])) / 2 - cb[1]
    x = (W - tw) / 2
    d.text((x, ty), s1, font=fc, fill=MAROON)
    ob = fok.getbbox("→")
    # oku Poppins x-yuksekliginin ortasina hizala
    xb = fc.getbbox("x")
    ymid = ty + (xb[1] + xb[3]) / 2
    d.text((x + w1, ymid - (ob[1] + ob[3]) / 2), ok, font=fok, fill=MAROON)
    d.text((x + w1 + wo, ty), s2, font=fc, fill=MAROON)
    rapor["cta"] = (y, y + cta_h, bw)
    canvas.save(cikti, "JPEG", quality=92, subsampling=0, optimize=True)
    return rapor


if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    foto = "/home/claude/kurabiyes/images/galeri-5.webp"
    print("feed", retarget_bant(foto, f"{out}/A_feed_1080x1350.jpg", 1080, 1350,
                                ust_guvenli=60, alt_guvenli=60, baslik_px=96, alt_px=32,
                                fiyat_px=33, cta_px=36, pill_pad=20, cta_pad=34, satir_ara=6,
                                bosluk=0))
    print("story", retarget_bant(foto, f"{out}/A_story_1080x1920.jpg", 1080, 1920,
                                 ust_guvenli=250, alt_guvenli=340, baslik_px=112))
