"""Photo fournie : le Dr Bentahila surveille une séance de radiothérapie depuis le poste de commande.
Placée en image principale de « Radiothérapie : déroulement d'une séance » (à la place d'une photo générique d'appareil).
Corrige aussi : twitter:image (pointait vers cancer-du-sein-maroc.jpg), dimensions og:image (1200x630 déclarées pour 800x600),
source avif en double."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "radiotherapie-deroulement-seance-casablanca.html"
A, N = "deroulement-seance-radiotherapie-casablanca", "dr-bentahila-seance-radiotherapie"
SITE = "https://drbentahila-oncologue.ma/"
s = lire(F)
s = remplacer(s, f'<source srcset="{A}.avif" type="image/avif"/><source srcset="{A}.avif" type="image/avif"/>'
                 f'<source srcset="{A}.webp" type="image/webp"/><img alt="Déroulement d\'une séance de radiothérapie" class="pg-img"',
              f'<source srcset="{N}.avif" type="image/avif"/><source srcset="{N}.webp" type="image/webp"/>'
              '<img alt="Le Dr Rita Bentahila surveille une séance de radiothérapie depuis le poste de commande" class="pg-img" '
              'height="896" width="1200"')
s = remplacer(s, f'src="{A}.jpg"/></picture></figure>',
              f'src="{N}.jpg"/></picture><figcaption>Le Dr Rita Bentahila surveille une séance depuis le poste de commande.'
              '</figcaption></figure>')
s = remplacer(s, f"<meta content={SITE}{A}.jpg property=og:image>", f"<meta content={SITE}{N}.jpg property=og:image>")
s = remplacer(s, "<meta content=1200 property=og:image:width>", "<meta content=1200 property=og:image:width>")
s = remplacer(s, "<meta content=630 property=og:image:height>", "<meta content=896 property=og:image:height>")
s = remplacer(s, f"<meta content={SITE}cancer-du-sein-maroc.jpg name=twitter:image>", f"<meta content={SITE}{N}.jpg name=twitter:image>")
s = remplacer(s, f'"primaryImageOfPage":{{"@type":"ImageObject","url":"{SITE}{A}.jpg"}}',
              f'"primaryImageOfPage":{{"@type":"ImageObject","url":"{SITE}{N}.jpg"}}')
assert A not in s
ecrire(F, s)
print("ok", F)
