#!/usr/bin/env python3
"""katalog.xml üretir (Google/Meta ürün akışı, RSS 2.0 + g: alanları).
Fiyat TEK KAYNAK: index.html EMBEDDED_SITE_DATA. Açıklama/görsel/link: katalog.csv.
Üçlü paket reklam akışına girmez (1 Ara 2026 kararı: tek başına zarar ediyor).
Kullanım: python3 ofis/araclar/katalog_xml.py  (depo kökünden)
"""
import csv, json
from xml.sax.saxutils import escape

HARIC = {"uclu-paket"}

def site_urunleri():
    s = open("index.html", encoding="utf-8").read()
    j = s.index("{", s.index("const EMBEDDED_SITE_DATA"))
    d = 0
    for k in range(j, len(s)):
        if s[k] == "{": d += 1
        elif s[k] == "}":
            d -= 1
            if d == 0: break
    return {p["id"]: p for p in json.loads(s[j:k + 1])["products"]}

def tl(x):
    return f"{float(x):.2f} TRY"

site = site_urunleri()
items = []
for r in csv.DictReader(open("katalog.csv", encoding="utf-8")):
    pid = r["id"]
    if pid in HARIC or pid not in site:
        continue
    p = site[pid]
    if p.get("oldPrice"):
        price, sale = tl(p["oldPrice"]), tl(p["price"])
    else:
        price, sale = tl(p["price"]), ""
    f = {
        "g:id": pid, "g:title": r["title"], "g:description": r["description"],
        "g:link": r["link"], "g:image_link": r["image_link"],
        "g:availability": r["availability"], "g:condition": r["condition"],
        "g:price": price, "g:brand": r["brand"], "g:product_type": r["product_type"],
        "g:google_product_category": "Food, Beverages & Tobacco > Food Items > Bakery > Cookies"
            if "Kurabiye" in r["product_type"] else "Food, Beverages & Tobacco > Food Items > Candy & Chocolate",
    }
    if sale:
        f["g:sale_price"] = sale
    items.append("    <item>\n" + "".join(f"      <{k}>{escape(v)}</{k}>\n" for k, v in f.items()) + "    </item>\n")

xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
       '<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0">\n  <channel>\n'
       "    <title>Kurabiye's</title>\n    <link>https://kurabiyes.com/</link>\n"
       "    <description>Kurabiye's ürün kataloğu</description>\n"
       + "".join(items) + "  </channel>\n</rss>\n")
open("katalog.xml", "w", encoding="utf-8").write(xml)
print(len(items), "ürün yazıldı")
