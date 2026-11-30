from PIL import Image, ImageDraw, ImageFont, ImageFilter
import re, json
html=open("index.html",encoding="utf-8").read()
m=re.search(r'const EMBEDDED_SITE_DATA\s*=\s*(\{.*?\});\s*\n',html,re.S)
d=json.loads(m.group(1)); pr={p["id"]:p["price"] for p in d["products"]}
p10,p36,p5=pr["p10"],pr["p36"],pr["p5"]
print("p5",p5,"p10",p10,"p36",p36,"p10/10",p10/10,"p36/36",round(p36/36,2),"10lu avantaj",2*p5-p10,"36 avantaj",p5/5*36-p36)
print("kapida",re.search(r'KAPIDA_ODEME\s*=\s*\{[^}]*\}',html).group(0),re.search(r'MIN_SEPET\s*=\s*\d+',html).group(0))
fmt=lambda v: f"{v:,.0f}".replace(",",".")
W,H=1080,1920; KREM=(246,239,226); BORDO=(110,24,32); KOYU=(50,30,20)
bg=Image.new("RGB",(W,H),KREM)
p=Image.open("images/urun-10lu-paket.webp").convert("RGB")
pw=720; ph=int(p.size[1]*pw/p.size[0]); pp=p.resize((pw,ph),Image.LANCZOS)
mask=pp.convert("L").point(lambda v: 0 if v>243 else 255).filter(ImageFilter.GaussianBlur(2))
bg.paste(pp,((W-pw)//2,540),mask)
dr=ImageDraw.Draw(bg); F=lambda s,b=True: ImageFont.truetype("C:/Windows/Fonts/"+("seguibl.ttf" if b else "segoeuib.ttf"),s)
def c(t,y,f,col=KOYU):
    w=dr.textlength(t,font=f); dr.text(((W-w)/2,y),t,font=f,fill=col)
c(f"10'lu paket {fmt(p10)} TL",270,F(84),BORDO)
c(f"paket başı {fmt(p10/10)} TL  ·  36'lı koli {fmt(p36)} TL",385,F(44,False))
c("Kargo dahil · Kapıda ödeme +50 TL",455,F(50))
c("Kurabiye's",1135,F(84),BORDO)
c("kurabiyes.com",1250,F(58),KOYU)
c("Eskişehir leblebi kurabiyesi · 1986'dan beri aynı tarif",1335,F(37,False))
bg.save("ofis/cekim/flow/satis-reklami/SON_kart_9x16.png")
