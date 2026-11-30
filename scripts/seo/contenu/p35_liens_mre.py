"""Les phrases « Vous vivez en Europe ou au Canada ? Voir … » pointent désormais vers la page dédiée aux Marocains du monde."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

for F in ("traitement-cancer-maroc.html", "patients-africains-cancer-maroc.html"):
    s = lire(F)
    s = remplacer(s, '<a href="patients-internationaux">patients internationaux et Marocains du monde</a>',
                  '<a href="marocains-du-monde-cancer-casablanca">Marocains du monde (MRE)</a>')
    ecrire(F, s)
    print("ok", F)
