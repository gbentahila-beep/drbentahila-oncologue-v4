"""1) Radiothérapie stéréotaxique (SBRT) : la photo du Dr Bentahila surveillant une séance de radiothérapie stéréotaxique
   devient l'image principale (avec légende), à la place de l'image générique.
2) « Radiothérapie ou chimiothérapie ? » : article, présent seulement dans le hub Guides patients ; retrait de sa carte
   dans le hub Traitements (demande de l'utilisateur, 30/11/2026)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

SITE = "https://drbentahila-oncologue.ma/"
A, N = "radiotherapie-stereotaxique-sbrt-casablanca", "dr-bentahila-seance-radiotherapie"
F = A + ".html"
s = lire(F)
s = remplacer(s, f'<source srcset="{A}.avif" type="image/avif"/><source srcset="{A}.webp" type="image/webp"/>'
                 '<img alt="Radiothérapie stéréotaxique SBRT à Casablanca par Dr Rita Bentahila" class="pg-img"',
              f'<source srcset="{N}.avif" type="image/avif"/><source srcset="{N}.webp" type="image/webp"/>'
              '<img alt="Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique depuis le poste de commande" '
              'class="pg-img" height="896" width="1200"')
s = remplacer(s, f'src="{A}.jpg"/></picture></figure>',
              f'src="{N}.jpg"/></picture><figcaption>Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique '
              "depuis le poste de commande.</figcaption></figure>")
s = remplacer(s, f"<meta content={SITE}{A}.webp name=twitter:image>", f"<meta content={SITE}{N}.jpg name=twitter:image>")
s = remplacer(s, f"<meta content={SITE}{A}.webp property=og:image>", f"<meta content={SITE}{N}.jpg property=og:image>")
s = remplacer(s, "<meta content=675 property=og:image:height>", "<meta content=896 property=og:image:height>")
s = remplacer(s, f'"primaryImageOfPage":{{"@type":"ImageObject","url":"{SITE}{A}.webp"}}',
              f'"primaryImageOfPage":{{"@type":"ImageObject","url":"{SITE}{N}.jpg"}}')
ecrire(F, s)

F = "traitements-cancer-casablanca.html"
s = lire(F)
s = remplacer(s, '<a class="subtype-card" href="radiotherapie-vs-chimiotherapie-casablanca"><span class="subtype-card-t">'
                 'Radiothérapie ou chimiothérapie ?</span><span class="subtype-card-d">Comprendre la différence entre les deux et '
                 'pourquoi on les associe.</span><span class="subtype-card-cta">En savoir plus</span></a>', "")
ecrire(F, s)
print("ok")
