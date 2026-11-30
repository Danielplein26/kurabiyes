"""Instagram 4:5 urun sablonu: beyaz fon, ustte baslik, altta fiyat rozeti, en altta site.
Kullanim: ig_urun_sablonu(foto, cikti, baslik_satirlari, rozet, ...)
Sadece gercek urun fotografi kullanilir; foto kirpilmaz/boyanmaz, sadece olceklenir."""
from PIL import Image, ImageDraw, ImageFont
import numpy as np

FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf"

def _font(w, s): return ImageFont.truetype(FONT % w, s)

def ig_urun_sablonu(foto, cikti, baslik_satirlari, rozet, site="kurabiyes.com",
                    olcek=0.86, baslik_px=64, rozet_px=36, renk_baslik=(90, 26, 26),
                    renk_rozet=(70, 48, 40), W=1080, H=1350,
                    ust=135, alt=1147):
    src = Image.open(foto).convert("RGB")
    a = np.asarray(src).astype(int)
    mask = (np.abs(a - 255).sum(axis=2) > 24)
    ys, xs = np.where(mask)
    y0, y1 = ys.min(), ys.max()
    sw, sh = int(src.width * olcek), int(src.height * olcek)
    src = src.resize((sw, sh), Image.LANCZOS)
    cy0, cy1 = int(y0 * olcek), int(y1 * olcek)
    canvas = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(canvas)
    fb = _font("Bold", baslik_px); lh = int(baslik_px * 1.22)
    bas_son = ust + lh * len(baslik_satirlari)
    # alt blok yuksekligi: rozet + site
    fr = _font("Medium", rozet_px); fs = _font("Regular", 28)
    rh = rozet_px + 36; blok = rh + 18 + 28 + 10
    # foto icerigi baslik ile alt blok arasinda ortalanir
    bos_ust, bos_alt = bas_son + 20, alt - blok - 20
    icerik_h = cy1 - cy0
    ty = bos_ust + (bos_alt - bos_ust - icerik_h) // 2
    canvas.paste(src, ((W - sw) // 2, ty - cy0))
    # baslik (foto yapistirildiktan sonra cizilir; foto beyaz alani yaziyi ortmesin)
    fb = _font("Bold", baslik_px); lh = int(baslik_px * 1.22)
    y = ust
    for s in baslik_satirlari:
        w = d.textlength(s, font=fb)
        d.text(((W - w) / 2, y), s, font=fb, fill=renk_baslik); y += lh
    # rozet
    ry = ty + icerik_h + 28
    tw = d.textlength(rozet, font=fr); pw = int(tw + 80)
    d.rounded_rectangle(((W - pw) // 2, ry, (W + pw) // 2, ry + rh), radius=rh // 2,
                        fill=(250, 240, 224), outline=(232, 214, 186), width=2)
    d.text(((W - tw) / 2, ry + (rh - rozet_px) / 2 - 6), rozet, font=fr, fill=renk_rozet)
    sw2 = d.textlength(site, font=fs)
    d.text(((W - sw2) / 2, ry + rh + 16), site, font=fs, fill=(130, 130, 130))
    canvas.save(cikti, "JPEG", quality=90, subsampling=0, optimize=True)
    return dict(baslik_alt=bas_son, foto_icerik=(ty, ty + icerik_h), rozet=(ry, ry + rh),
                site_alt=ry + rh + 16 + 34)

if __name__ == "__main__":
    print(ig_urun_sablonu(
        "/home/claude/kurabiyes/images/katalog-kare/p10.jpg",
        "/tmp/claude-0/-home-claude-kurabiyes/5c02af95-fafa-502a-8ccb-d91407ddfecb/scratchpad/ig-hediye-listesi.jpg",
        ["Hediye listende", "10 isim mi var?"],
        "10'lu Paket · 990 TL · kargo dahil"))
