"""Correction des balises de partage (Open Graph / Twitter), invisibles sur la page (accord de l'utilisateur, 30/11/2026) :
- og:image:width / og:image:height = dimensions réelles du fichier (au lieu de 1200x630 partout) ;
- twitter:image = og:image (31 pages pointaient vers cancer-du-sein-maroc.jpg) ;
- og:image en .avif remplacé par le .jpg du même nom (avif non lu par Facebook / WhatsApp).
Une page par appel : python3 p20_images_partage.py page.html"""
import os
import re
import sys
from PIL import Image

SITE = "https://drbentahila-oncologue.ma/"
F = sys.argv[1]
s = open(F, encoding="utf-8").read()
avant = s
m = re.search(r'<meta content="?([^" >]+)"? property="?og:image"?>', s)
assert m, F
url = m.group(1)
if url.endswith(".avif") and os.path.exists(url[len(SITE):-5] + ".jpg"):
    nouv = url[:-5] + ".jpg"
    s = s.replace(m.group(0), m.group(0).replace(url, nouv), 1)
    url = nouv
fichier = url[len(SITE):]
larg, haut = Image.open(fichier).size
for prop, val in (("width", larg), ("height", haut)):
    s, n = re.subn(r'(<meta content="?)\d+("? property="?og:image:' + prop + r'"?>)', rf"\g<1>{val}\g<2>", s, count=1)
    assert n == 1, (F, prop)
t = re.search(r'<meta content="?([^" >]+)"? name="?twitter:image"?>', s)
if t and t.group(1) != url:
    s = s.replace(t.group(0), t.group(0).replace(t.group(1), url), 1)
# Seules les balises <meta> de l'en-tête changent.
i, j = avant.find("</head>"), s.find("</head>")
assert avant[i:] == s[j:], "le corps de la page a changé : " + F
open(F, "w", encoding="utf-8").write(s)
print(f"{F} : {fichier} {larg}x{haut}" + (" (modifiée)" if s != avant else " (déjà correcte)"))
