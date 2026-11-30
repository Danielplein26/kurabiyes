# "Kahvehane Jürisi" satış reklamı setup'ı
# Kullanım: python kahvehane_setup.py K1.mp4 K2.mp4 K3.mp4 CIKTI_KLASORU [k1_bas k1_son k2_bas k2_son k3_bas k3_son]
# Akış: K1 (ilk 1,5 sn'de gerçek tepsi görüntüsü üstte, ses K1'den: J-cut) → K2 → K3 → son kart (gerçek 10'lu paket)
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
F_BOLD = "C:/Windows/Fonts/seguibl.ttf"
BORDO = (110, 22, 30); KREM = (250, 243, 230)
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = os.path.join(KOK, "ofis", "cekim", "flow", "satis-reklami")

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2500:]); sys.exit(1)

def bant(ad, metin, y, size, out):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(F_BOLD, size)
    tw = d.textlength(metin, font=f); x = (W - tw) / 2; pad = 26
    d.rounded_rectangle((x - pad, y - 14, x + tw + pad, y + size * 1.2 + 6), radius=22, fill=BORDO + (235,))
    d.text((x, y - size * 0.1), metin, font=f, fill=KREM)
    p = os.path.join(out, ad + ".png"); im.save(p); return p

def kes(src, a, b, out):
    run(["ffmpeg", "-y", "-ss", str(a), "-to", str(b), "-i", src, "-vf",
         f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},format=yuv420p",
         "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "aac", "-ar", "48000", "-ac", "2", out])

def main(k1, k2, k3, out, *zam):
    z = [float(x) for x in zam] if zam else [0, 8, 0, 8, 0, 8]
    out = os.path.abspath(out); t = os.path.join(out, "_tmp"); os.makedirs(t, exist_ok=True)
    s = [os.path.join(t, f"s{i}.mp4") for i in (1, 2, 3)]
    kes(k1, z[0], z[1], s[0]); kes(k2, z[2], z[3], s[1]); kes(k3, z[4], z[5], s[2])
    d1, d2, d3 = z[1] - z[0], z[3] - z[2], z[5] - z[4]

    # K1: ilk 1,5 sn gerçek tepsi (yavaş itme) üstte, ses K1'in kendi sesi
    tepsi = os.path.join(SR, "T1_tepsi_hero_9x16.jpg")
    b1 = bant("b1", "10'lu paket 990 TL · kargo dahil", 170, 60, t)
    b2 = bant("b2", "Kapıda ödeme +50 TL", 275, 60, t)
    b3 = bant("b3", "36'lı koli 2.345 TL", 170, 64, t)
    t1 = 1.5; T0 = d1 + d2  # K3 başlangıcı (toplam zaman çizelgesinde)
    list_txt = os.path.join(t, "list.txt")
    with open(list_txt, "w") as f:
        for p in s: f.write(f"file '{p.replace(os.sep, '/')}'\n")
    govde = os.path.join(t, "govde.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_txt, "-c", "copy", govde])
    fc = (f"[1:v]scale={W*2}:{H*2},zoompan=z='1.0+0.0025*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(t1*FPS)}:s={W}x{H}:fps={FPS},setsar=1[tp];"
          f"[0:v][tp]overlay=0:0:enable='lt(t,{t1})'[v0];"
          f"[v0][2:v]overlay=0:0:enable='between(t,3,10)'[v1];"
          f"[v1][3:v]overlay=0:0:enable='between(t,5,10)'[v2];"
          f"[v2][4:v]overlay=0:0:enable='between(t,{T0+0.3},{T0+d3})'[v]")
    tepsi2 = os.path.join(SR, "T3_tepsi_mobil_9x16.jpg"); c0, c1 = d1 - 1.25, d1  # "Bir tadına bak" sonrası gerçek tepsi yakın planı (tadım anı)
    fc = fc.replace("[v2][4:v]", f"[5:v]scale={W*2}:{H*2},zoompan=z='1.05+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int((c1-c0)*FPS)+2}:s={W}x{H}:fps={FPS},setsar=1,setpts=PTS+{c0}/TB[cw];[v2][cw]overlay=0:0:enable='between(t,{c0},{c1})':eof_action=pass[v2b];[v2b][4:v]")
    ana = os.path.join(t, "ana.mp4")
    run(["ffmpeg", "-y", "-i", govde, "-i", tepsi,
         "-loop", "1", "-i", b1, "-loop", "1", "-i", b2, "-loop", "1", "-i", b3, "-i", tepsi2,
         "-filter_complex", fc + f";[0:a]afade=t=out:st={d1+d2+d3-0.3}:d=0.3[a]", "-map", "[v]", "-map", "[a]", "-t", str(d1 + d2 + d3),
         "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-c:a", "aac", "-ar", "48000", "-ac", "2", ana])

    # son kart 3,5 sn, beyaz-krem fade-in, hafif zoom; altta K3 sesinin kuyruğu yok → sessiz + 'tak'
    kart = os.path.join(SR, "SON_kart_9x16.png")
    son = os.path.join(t, "son.mp4")
    run(["ffmpeg", "-y", "-i", kart, "-f", "lavfi", "-t", "3.5", "-i",
         "sine=f=180:d=0.08,afade=t=out:st=0.02:d=0.06,apad=whole_dur=3.5,volume=0.6",
         "-filter_complex", f"[0:v]scale={W*2}:{H*2},zoompan=z='1+0.0005*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(3.5*FPS)}:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p[v]",
         "-map", "[v]", "-map", "1:a", "-t", "3.5", "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-ar", "48000", "-ac", "2", son])

    l2 = os.path.join(t, "list2.txt")
    with open(l2, "w") as f:
        for p in (ana, son): f.write(f"file '{p.replace(os.sep, '/')}'\n")
    ham = os.path.join(t, "ham.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", l2, "-c", "copy", ham])
    final = os.path.join(out, "Kahvehane_Jurisi_9x16.mp4")
    run(["ffmpeg", "-y", "-i", ham, "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
         "-ar", "48000", "-movflags", "+faststart", final])
    print("OK", final)

if __name__ == "__main__":
    main(*sys.argv[1:])
