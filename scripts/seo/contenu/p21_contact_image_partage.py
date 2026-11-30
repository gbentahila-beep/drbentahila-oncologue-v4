"""Page contact : l'image de partage était la photo du cancer du sein, sans dimensions ni image X.
Remplacée par le portrait du Dr (même image que l'accueil et que les données structurées de la page)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "contact.html"
s = lire(F)
s = remplacer(s, "<meta content=https://drbentahila-oncologue.ma/cancer-du-sein-maroc.jpg property=og:image>",
              "<meta content=https://drbentahila-oncologue.ma/dr-rita-bentahila.jpg property=og:image>"
              "<meta content=900 property=og:image:width><meta content=1200 property=og:image:height>"
              '<meta content="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca" property=og:image:alt>')
s = remplacer(s, "<meta content=summary_large_image name=twitter:card>",
              "<meta content=summary_large_image name=twitter:card>"
              "<meta content=https://drbentahila-oncologue.ma/dr-rita-bentahila.jpg name=twitter:image>")
s = remplacer(s, '"primaryImageOfPage":{"@type":"ImageObject","url":"https://drbentahila-oncologue.ma/cancer-du-sein-maroc.jpg"}',
              '"primaryImageOfPage":{"@type":"ImageObject","url":"https://drbentahila-oncologue.ma/dr-rita-bentahila.jpg"}')
ecrire(F, s)
print("ok", F)
