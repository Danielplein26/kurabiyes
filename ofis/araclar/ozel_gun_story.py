"""Ozel gun / dini gun STORY sablonlari (1080x1920, sRGB JPEG).
Sadece gercek fotograf kullanilir; foto olceklenir/kirpilir, renk tonu hafif aksamlastirilir,
urun sekli bozulmaz. Dekor (kandil, yildiz, kemer cizgisi) Pillow ile vektorel cizilir.
Guvenli alan: ust 250 px, alt 300 px bos (IG story arayuzu).

Kullanim:
    from ozel_gun_story import story_kemer, story_tam, story_daire
    story_kemer(foto, cikti, ana_satirlar, alt_satirlar, imza="Kurabiye's")
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
import math, random

W, H = 1080, 1920
UST_GUVENLI, ALT_GUVENLI = 250, 300
GF = "/usr/share/fonts/truetype/google-fonts/"
LACI_UST = (9, 16, 38)
LACI_ALT = (20, 32, 66)
ALTIN = (226, 186, 112)
ALTIN_ACIK = (246, 222, 170)
KREM = (246, 236, 216)


def lora(px, agirlik=b"Regular", italik=False):
    f = ImageFont.truetype(GF + ("Lora-Italic-Variable.ttf" if italik else "Lora-Variable.ttf"), px)
    f.set_variation_by_name((agirlik.replace(b"Regular", b"Italic") if italik and agirlik == b"Regular"
                             else (agirlik + b" Italic" if italik else agirlik)))
    return f


def poppins(px, w="Light"):
    return ImageFont.truetype(GF + f"Poppins-{w}.ttf", px)


def gradyan(w, h, c1, c2):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(c1)[None, None, :] * (1 - t) + np.array(c2)[None, None, :] * t
    return Image.fromarray(np.repeat(a, w, axis=1).astype(np.uint8), "RGB")


def aksam_tonu(img, karart=0.82, sicak=1.06):
    """Gunduz fotografini aksam/kandil isigina yaklastirir: hafif karartma + sicak ton + vinyet."""
    img = ImageEnhance.Brightness(img).enhance(karart)
    a = np.asarray(img).astype(float)
    a[..., 0] *= sicak; a[..., 2] *= 0.90
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    v = np.clip(1 - 0.38 * np.clip(r - 0.45, 0, None) ** 1.4, 0.45, 1)
    a *= v[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def kapla(img, w, h, odak=(0.5, 0.5), kes_ust=0):
    """Kaplayarak kirp. kes_ust: kaynak fotografin ustunden atilacak oran (arka plan/depo gorunmesin)."""
    if kes_ust:
        img = img.crop((0, int(img.height * kes_ust), img.width, img.height))
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = int((img.width - w) * odak[0]); y = int((img.height - h) * odak[1])
    return img.crop((x, y, x + w, y + h))


def yildizlar(d, alan, adet, seed=10, renk=ALTIN_ACIK, olcek=1):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = alan
    for _ in range(adet):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        r = rnd.choice([1, 1, 1.5, 2]) * olcek
        al = rnd.randint(60, 170)
        d.ellipse((x - r, y - r, x + r, y + r), fill=renk + (al,))


def parilti(d, cx, cy, r, renk=ALTIN_ACIK, al=220):
    """Ince dort koseli yildiz (abartisiz)."""
    k = r * 0.18
    pts = [(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k),
           (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)]
    d.polygon(pts, fill=renk + (al,))


def kandil_ciz(katman, cx, ust_y, olcek=1.0, S=4):
    """Asili kandil (ince altin cizgi): zincir + kase + alev + hale. katman RGBA, supersample S."""
    w, h = katman.size
    big = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    c = lambda v: v * S
    o = olcek
    lw = max(1, int(2.2 * o * S))
    # zincir: tepe noktasindan uc ip kaseye iner
    tepe = (cx, ust_y)
    kase_y = ust_y + 300 * o
    kw = 92 * o
    for dx in (-kw * 0.95, kw * 0.95):
        d.line([(c(tepe[0]), c(tepe[1] + 150 * o)), (c(cx + dx), c(kase_y - 6 * o))], fill=ALTIN + (230,), width=lw)
    d.line([(c(cx), c(0)), (c(cx), c(tepe[1] + 140 * o))], fill=ALTIN + (230,), width=lw)
    # zincirdeki kucuk halka/top
    for yy, rr in ((ust_y + 120 * o, 7 * o), (ust_y + 150 * o, 10 * o)):
        d.ellipse((c(cx - rr), c(yy - rr), c(cx + rr), c(yy + rr)), outline=ALTIN + (240,), width=lw)
    # kase (yarim elips) + dudak
    d.chord((c(cx - kw), c(kase_y - 60 * o), c(cx + kw), c(kase_y + 60 * o)), 0, 180, outline=ALTIN + (255,), width=lw)
    d.line([(c(cx - kw - 10 * o), c(kase_y)), (c(cx + kw + 10 * o), c(kase_y))], fill=ALTIN + (255,), width=lw)
    # kase deseni: ince yay
    d.arc((c(cx - kw * 0.7), c(kase_y - 30 * o), c(cx + kw * 0.7), c(kase_y + 36 * o)), 20, 160, fill=ALTIN + (170,), width=max(1, lw // 2))
    # alt damla + puskul
    d.line([(c(cx), c(kase_y + 60 * o)), (c(cx), c(kase_y + 92 * o))], fill=ALTIN + (220,), width=lw)
    r = 8 * o
    d.ellipse((c(cx - r), c(kase_y + 92 * o), c(cx + r), c(kase_y + 92 * o + 2 * r)), fill=ALTIN + (230,))
    small = big.resize((w, h), Image.LANCZOS)
    # hale (alev isigi)
    hale = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hale)
    fy = kase_y - 22 * o
    for rr, al in ((150, 26), (100, 40), (60, 70), (30, 110)):
        rr *= o
        hd.ellipse((cx - rr, fy - rr, cx + rr, fy + rr), fill=(255, 196, 110, al))
    hale = hale.filter(ImageFilter.GaussianBlur(28 * o))
    # alev
    al_l = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    ad = ImageDraw.Draw(al_l)
    fh, fw = 46 * o, 13 * o
    pts = []
    for i in range(61):
        t = i / 60 * 2 * math.pi
        # damla: alt yuvarlak, ust sivri
        xx = cx + fw * 1.6 * math.sin(t) * ((1 - math.cos(t)) / 2) ** 0.8
        yy = fy - math.cos(t) * (fh * 0.62 if math.cos(t) > 0 else fh * 0.38)
        pts.append((c(xx), c(yy)))
    ad.polygon(pts, fill=(255, 214, 140, 255))
    al_l = al_l.resize((w, h), Image.LANCZOS)
    katman.alpha_composite(hale)
    katman.alpha_composite(small)
    katman.alpha_composite(al_l)


def yazi_orta(d, y, metin, font, renk, W=W, golge=None, img=None):
    w = d.textlength(metin, font=font)
    x = (W - w) / 2
    d.text((x, y), metin, font=font, fill=renk)
    return x, w


def golgeli_yazi(img, satirlar, y, font, renk, aralik, golge_al=150, blur=10):
    """Fotograf ustundeki yazi icin yumusak golge (kontrast)."""
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    yy = y
    for s in satirlar:
        w = gd.textlength(s, font=font)
        gd.text(((img.width - w) / 2, yy + 3), s, font=font, fill=(0, 0, 0, golge_al))
        yy += aralik
    g = g.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(g)
    d = ImageDraw.Draw(img)
    yy = y
    for s in satirlar:
        w = d.textlength(s, font=font)
        d.text(((img.width - w) / 2, yy), s, font=font, fill=renk)
        yy += aralik
    return yy


def ince_ayrac(d, cx, y, gen=150, renk=ALTIN):
    d.line([(cx - gen, y), (cx - 14, y)], fill=renk + (200,), width=2)
    d.line([(cx + 14, y), (cx + gen, y)], fill=renk + (200,), width=2)
    parilti(d, cx, y, 9, renk, 230)


def kaydet(img, cikti):
    img.convert("RGB").save(cikti, "JPEG", quality=93, subsampling=0, optimize=True)


def sivri_kemer(x0, x1, omuz_y, alt_y, oran=0.82, n=70):
    """Sivri (Osmanli) kemer: iki daire yayi; oran = yaricap / genislik."""
    r = (x1 - x0) * oran; cx = (x0 + x1) / 2
    ta = math.acos((cx - x0 - r) / r)
    pts = [(x0 + r + r * math.cos(math.pi - (math.pi - ta) * i / n), omuz_y - r * math.sin(math.pi - (math.pi - ta) * i / n)) for i in range(n + 1)]
    pts += [(x1 - r + r * math.cos(math.pi - ta - (math.pi - ta) * i / n), omuz_y - r * math.sin(math.pi - ta - (math.pi - ta) * i / n)) for i in range(1, n + 1)]
    return pts + [(x1, alt_y), (x0, alt_y)]


def kemer_tepe(x0, x1, omuz_y, oran=0.82):
    r = (x1 - x0) * oran; cx = (x0 + x1) / 2
    return omuz_y - math.sqrt(r * r - (cx - x0 - r) ** 2)


# ---------------- KONSEPT A: kemer pencere ----------------
def story_kemer(foto, cikti, ana, alt, imza="Kurabiye's", odak=(0.5, 0.5), kes_ust=0.17):
    img = gradyan(W, H, LACI_UST, LACI_ALT).convert("RGBA")
    deko = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(deko)
    yildizlar(dd, (40, 60, W - 40, 900), 70, seed=3)
    img.alpha_composite(deko)
    # sivri kemer (Osmanli pencere) maskesi
    kx0, kx1, ky_ust, ky_alt = 190, 890, 330, 1060
    kw = kx1 - kx0; omuz = ky_ust + (ky_ust - kemer_tepe(kx0, kx1, ky_ust)) 
    S = 4
    m = Image.new("L", (W * S, H * S), 0); md = ImageDraw.Draw(m)
    def kemer_noktalari(pad=0):
        return sivri_kemer(kx0 - pad, kx1 + pad, omuz, ky_alt + pad)
    pts = kemer_noktalari()
    md.polygon([(x * S, y * S) for x, y in pts], fill=255)
    m = m.resize((W, H), Image.LANCZOS)
    f = aksam_tonu(kapla(Image.open(foto).convert("RGB"), kw, ky_alt - ky_ust + 20, odak, kes_ust))
    tam = Image.new("RGBA", (W, H), (0, 0, 0, 0)); tam.paste(f, (kx0, ky_ust - 10))
    # kemer etrafina sicak hale
    hale = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(hale).polygon(kemer_noktalari(10), fill=(255, 190, 110, 70))
    img.alpha_composite(hale.filter(ImageFilter.GaussianBlur(40)))
    img.paste(tam, (0, 0), m)
    # altin cerceve (ince cift cizgi)
    cer = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); cd = ImageDraw.Draw(cer)
    for pad, al, lw in ((14, 255, 3), (26, 130, 2)):
        p = kemer_noktalari(pad)
        cd.line([(x * S, y * S) for x, y in p + [p[0]]], fill=ALTIN + (al,), width=lw * S, joint="curve")
    img.alpha_composite(cer.resize((W, H), Image.LANCZOS))
    # kandil kemerin ici ustunde degil, kemerin tepesinin ustunde asili
    # yazilar
    d = ImageDraw.Draw(img)
    fa = lora(84, b"Medium"); fi = lora(42, italik=True)
    y = 1135
    y = golgeli_yazi(img, ana, y, fa, KREM, 100, golge_al=0)
    ince_ayrac(ImageDraw.Draw(img), W // 2, y + 26)
    y = golgeli_yazi(img, alt, y + 66, fi, ALTIN_ACIK, 58, golge_al=0)
    d = ImageDraw.Draw(img)
    fs = lora(34, b"SemiBold")
    yazi_orta(d, H - ALT_GUVENLI - 50, imza, fs, ALTIN)
    # tepe: kucuk hilal yerine ince parilti
    parilti(ImageDraw.Draw(img), W // 2, ky_ust - 70, 16, ALTIN_ACIK, 235)
    kaydet(img, cikti)


# ---------------- KONSEPT B: tam ekran foto + gece gradyani + asili kandil ----------------
def story_tam(foto, cikti, ana, alt, imza="Kurabiye's", odak=(0.5, 1.0), kandil_y=70, yazi_y=600):
    fh = 1180
    f = kapla(Image.open(foto).convert("RGB"), W, fh, odak).filter(ImageFilter.UnsharpMask(2, 60, 2))
    f = aksam_tonu(f, karart=0.86)
    img = gradyan(W, H, LACI_UST, LACI_ALT).convert("RGBA")
    deko = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(deko)
    yildizlar(dd, (30, 40, W - 30, 560), 60, seed=7)
    yildizlar(dd, (30, 560, 150, 760), 4, seed=8); yildizlar(dd, (930, 560, W - 30, 760), 4, seed=9)
    img.alpha_composite(deko)
    # foto alttan yukari laciverte erir
    alpha = np.ones((fh, W)) * 255
    ramp = 520
    alpha[:ramp] = (np.linspace(0, 1, ramp) ** 2.3 * 255)[:, None]
    fr = f.convert("RGBA"); fr.putalpha(Image.fromarray(alpha.astype(np.uint8)))
    img.alpha_composite(fr, (0, H - fh))
    # alt kenar koyulasmasi (imza kontrasti)
    alt_g = np.zeros((H, W), np.uint8); bas = H - 520
    alt_g[bas:] = (np.linspace(0, 1, H - bas) ** 1.3 * 190)[:, None].astype(np.uint8)
    koyu = Image.new("RGBA", (W, H), LACI_UST + (0,)); koyu.putalpha(Image.fromarray(alt_g))
    img.alpha_composite(koyu)
    kandil_ciz(img, W // 2, kandil_y, olcek=0.9)
    fa = lora(86, b"Medium"); fi = lora(42, italik=True)
    y = yazi_y
    y = golgeli_yazi(img, ana, y, fa, KREM, 102, golge_al=120)
    ince_ayrac(ImageDraw.Draw(img), W // 2, y + 26)
    y = golgeli_yazi(img, alt, y + 66, fi, ALTIN_ACIK, 58, golge_al=140)
    # imza: alt metnin altinda, lacivert alanda (kontrast icin foto uzerine koyma)
    golgeli_yazi(img, [imza], y + 44, lora(40, b"SemiBold"), ALTIN_ACIK, 44, golge_al=200, blur=8)
    kaydet(img, cikti)


# ---------------- KONSEPT C: daire (dolunay) cerceve ----------------
def story_daire(foto, cikti, ana, alt, imza="Kurabiye's", odak=(0.45, 0.62), kes_ust=0.2):
    img = gradyan(W, H, LACI_UST, LACI_ALT).convert("RGBA")
    deko = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(deko)
    yildizlar(dd, (30, 40, W - 30, H - 40), 110, seed=11)
    img.alpha_composite(deko)
    R = 300; cx, cy = W // 2, 700
    hale = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(hale).ellipse((cx - R - 30, cy - R - 30, cx + R + 30, cy + R + 30), fill=(255, 190, 110, 90))
    img.alpha_composite(hale.filter(ImageFilter.GaussianBlur(50)))
    f = aksam_tonu(kapla(Image.open(foto).convert("RGB"), 2 * R, 2 * R, odak, kes_ust), karart=0.9)
    S = 4
    m = Image.new("L", (2 * R * S, 2 * R * S), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R * S, 2 * R * S), fill=255)
    m = m.resize((2 * R, 2 * R), Image.LANCZOS)
    img.paste(f, (cx - R, cy - R), m)
    cer = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); cd = ImageDraw.Draw(cer)
    for pad, al, lw in ((14, 255, 3), (28, 120, 2)):
        rr = R + pad
        cd.ellipse(((cx - rr) * S, (cy - rr) * S, (cx + rr) * S, (cy + rr) * S), outline=ALTIN + (al,), width=lw * S)
    img.alpha_composite(cer.resize((W, H), Image.LANCZOS))
    fa = lora(84, b"Medium"); fi = lora(42, italik=True)
    y = cy + R + 90
    y = golgeli_yazi(img, ana, y, fa, KREM, 100, golge_al=0)
    ince_ayrac(ImageDraw.Draw(img), W // 2, y + 26)
    y = golgeli_yazi(img, alt, y + 66, fi, ALTIN_ACIK, 58, golge_al=0)
    yazi_orta(ImageDraw.Draw(img), max(H - ALT_GUVENLI - 50, y + 40), imza, lora(34, b"SemiBold"), ALTIN)
    kandil_ciz(img, W // 2, 0, olcek=0.55)
    kaydet(img, cikti)
