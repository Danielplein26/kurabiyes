# V2 "POV: Tabaksın" setup: Flow klipleri (K1, K2) + gerçek fotoğraflar (K3 tepsi, K4 10'lu paket)
# Kullanım: python v2_flow_setup.py K1.mp4 K2.mp4 CIKTI_KLASORU
# Ürün görselleri yapay zekâya verilmez; K3/K4 ffmpeg ile gerçek fotoğraftan.
import os, subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
F_BOLD = "C:/Windows/Fonts/seguibl.ttf"
F_SEMI = "C:/Windows/Fonts/segoeuib.ttf"
BORDO = (90, 26, 26); KREM = (250, 243, 230)
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def font(p, s): return ImageFont.truetype(p, s)

def png(ad, ogeler, out):
    """ogeler: list of dict(text, y, size, kind: 'band'|'balon_sol'|'balon_sag'|'sayac'|'duz', fontp)"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for o in ogeler:
        f = font(o.get("fontp", F_BOLD), o["size"])
        lines = o["text"].split("\n"); lh = int(o["size"] * 1.25)
        tw = max(d.textlength(l, font=f) for l in lines); th = lh * len(lines)
        k = o["kind"]; pad = 28
        if k == "band" or k == "duz":
            x = (W - tw) / 2
        elif k == "balon_sol":
            x = 80
        elif k == "balon_sag":
            x = W - 80 - tw
        elif k == "sayac":
            x = W - 110 - tw
        y = o["y"]
        if k != "duz":
            d.rounded_rectangle((x - pad, y - pad * 0.6, x + tw + pad, y + th + pad * 0.6), radius=34,
                                fill=KREM + (245,), outline=BORDO + (255,), width=4)
        for i, l in enumerate(lines):
            lw = d.textlength(l, font=f)
            lx = x + (tw - lw) / 2 if k in ("band", "duz") else x
            d.text((lx, y + i * lh - o["size"] * 0.12), l, font=f, fill=o.get("color", BORDO))
    p = os.path.join(out, ad + ".png"); im.save(p); return p

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2500:]); sys.exit(1)

def segment(src_args, vf_base, overlays, dur, out_path, audio_src=True):
    """overlays: list of (png, t0, t1)"""
    cmd = ["ffmpeg", "-y"] + src_args
    for p, _, _ in overlays: cmd += ["-loop", "1", "-t", str(dur), "-i", p]
    n_in = 1 + len(overlays)
    if not audio_src:
        cmd += ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo"]
    fc = f"[0:v]{vf_base},fps={FPS},format=yuv420p[v0]"; last = "v0"
    for i, (p, a, b) in enumerate(overlays, 1):
        fc += f";[{last}][{i}:v]overlay=0:0:enable='between(t,{a},{b})'[v{i}]"; last = f"v{i}"
    amap = "0:a" if audio_src else f"{n_in}:a"
    cmd += ["-filter_complex", fc, "-map", f"[{last}]", "-map", amap, "-t", str(dur),
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-ar", "48000", "-ac", "2", out_path]
    run(cmd)

def has_audio(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", p],
                       capture_output=True, text=True)
    return bool(json.loads(r.stdout or "{}").get("streams"))

def main(k1, k2, out):
    out = os.path.abspath(out); os.makedirs(out, exist_ok=True); t = os.path.join(out, "_tmp"); os.makedirs(t, exist_ok=True)
    fit = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1"

    # K1 0–7,0
    hook = png("hook", [dict(text="POV: Tabaksın", y=820, size=104, kind="band")], t)
    b1 = png("b1", [dict(text="— Zahmet etmeyin.", y=1080, size=72, kind="balon_sag", fontp=F_SEMI)], t)
    b2 = png("b2", [dict(text="— Ne zahmeti!", y=1080, size=72, kind="balon_sol", fontp=F_SEMI)], t)
    b3 = png("b3", [dict(text="— Valla tokum.", y=1080, size=72, kind="balon_sol", fontp=F_SEMI)], t)
    b4 = png("b4", [dict(text="— Bir tane al bari.", y=1080, size=72, kind="balon_sol", fontp=F_SEMI)], t)
    a1 = has_audio(k1)
    # K1 kareleri: 0-1,3 kadın iter · 1,3-3,3 adam reddeder · 3,7-6 kadın güler/iter · 6,3-8 adam eli göğsünde
    segment(["-i", k1], fit, [(hook, 0, 1.6), (b1, 1.0, 3.6), (b2, 3.6, 6.2), (b3, 6.2, 7.2), (b4, 7.2, 8.0)],
            8.0, os.path.join(t, "s1.mp4"), a1)

    # K2 0–6,0 : sayaç 1 → 2 → (üçüncüsü); 2-4 sn adam kameraya suçlu bakar, 4,5+ kadın kalkar
    c1 = png("c1", [dict(text="1", y=200, size=110, kind="sayac")], t)
    c2 = png("c2", [dict(text="2", y=200, size=110, kind="sayac")], t)
    c3 = png("c3", [dict(text="(üçüncüsü)", y=200, size=80, kind="sayac")], t)
    pl = png("pl", [dict(text="Üçüncüden sonra\nsayan yok.", y=1420, size=78, kind="band")], t)
    a2 = has_audio(k2)
    segment(["-i", k2], fit, [(c1, 0.2, 1.3), (c2, 1.3, 2.4), (c3, 2.4, 6.0), (pl, 3.0, 6.0)],
            6.0, os.path.join(t, "s2.mp4"), a2)

    # K3 3,0 sn: gerçek tepsi, yavaş zoom
    tepsi = os.path.join(KOK, "images", "hero-mobil.webp")
    from PIL import ImageFilter
    im = Image.open(tepsi).convert("RGB")
    bgk = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))  # bulanık dolgu
    fh = int(im.height * W / im.width); bgk.paste(im.resize((W, fh), Image.LANCZOS), (0, (H - fh) // 2 + 120))
    tj = os.path.join(t, "tepsi.png"); bgk.save(tj)
    tx3 = png("t3", [dict(text="Türkiye'de “bir tane”\nhiçbir zaman\nbir tane değildir.", y=200, size=78, kind="band")], t)
    zoom3 = (f"scale={W*2}:{H*2},"
             f"zoompan=z='1+0.0008*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={3*FPS}:s={W}x{H}:fps={FPS},setsar=1,fade=t=out:st=2.6:d=0.4:color=white")
    segment(["-loop", "1", "-t", "3", "-i", tj], zoom3, [(tx3, 0.2, 3.0)], 3.0, os.path.join(t, "s3.mp4"), False)

    # K4 4,5 sn: krem zemin + gerçek 10'lu paket, yavaş zoom
    pk = Image.open(os.path.join(KOK, "images", "urun-10lu-paket.webp")).convert("RGB")
    bg = Image.new("RGB", (W, H), (255, 255, 255)); pw = 980; ph = int(pk.height * pw / pk.width)
    bg.paste(pk.resize((pw, ph), Image.LANCZOS), ((W - pw) // 2, 440))
    kj = os.path.join(t, "paket.png"); bg.save(kj)
    tx4 = png("t4", [dict(text="Misafir eksik olmaz,\nkurabiye eksik olmasın.", y=250, size=80, kind="duz"),
                     dict(text="Kurabiye's leblebi kurabiyesi\n10'lu paket 990 TL · kargo dahil\nkurabiyes.com",
                          y=1300, size=60, kind="duz", fontp=F_SEMI)], t)
    zoom4 = (f"scale={W*2}:{H*2},zoompan=z='1+0.0004*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(4.5*FPS)}:s={W}x{H}:fps={FPS},setsar=1,fade=t=in:st=0:d=0.3:color=white")
    segment(["-loop", "1", "-t", "4.5", "-i", kj], zoom4, [(tx4, 0.0, 4.5)], 4.5, os.path.join(t, "s4.mp4"), False)

    # K2 sesine sayaç tıkları (0,2 · 1,3 · 2,4 sn) + hafif ortam yükseltme
    s2 = os.path.join(t, "s2.mp4"); s2b = os.path.join(t, "s2b.mp4")
    tik = "sine=f=1800:d=0.05,afade=t=out:st=0.01:d=0.04,volume=0.5"
    run(["ffmpeg", "-y", "-i", s2, "-f", "lavfi", "-i", tik, "-f", "lavfi", "-i", tik, "-f", "lavfi", "-i", tik,
         "-filter_complex", "[0:a]volume=4[a0];[1:a]adelay=200|200[t1];[2:a]adelay=1300|1300[t2];[3:a]adelay=2400|2400[t3];"
         "[a0][t1][t2][t3]amix=inputs=4:duration=first:normalize=0[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-ar", "48000", "-ac", "2", s2b])
    os.replace(s2b, s2)

    lst = os.path.join(t, "list.txt")
    with open(lst, "w") as f:
        for s in ("s1", "s2", "s3", "s4"): f.write(f"file '{os.path.join(t, s + '.mp4').replace(os.sep, '/')}'\n")
    final = os.path.join(out, "V2_pov_tabaksin_9x16.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-c:a", "aac", "-af", "loudnorm=I=-16:TP=-1.5", "-movflags", "+faststart", final])
    print("OK", final)

if __name__ == "__main__":
    main(*sys.argv[1:4])
