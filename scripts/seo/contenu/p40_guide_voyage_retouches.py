"""Guide pratique du voyage : chapô aligné (le guide « Afrique » ne couvre que l'Afrique) ; espace insécable avant « : » dans
le H1 (le « : » passait seul en début de ligne)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "traitement-cancer-maroc.html"
s = lire(F)
s = remplacer(s, "ou <a href=\"patients-africains-cancer-maroc\">patients d'Afrique</a> et d'autres pays.</p>",
              "ou <a href=\"patients-africains-cancer-maroc\">patients d'Afrique</a>.</p>")
s = remplacer(s, '<h1 class="pg-h1">Venir se faire soigner d\'un cancer au Maroc : guide pratique</h1>',
              '<h1 class="pg-h1">Venir se faire soigner d\'un cancer au Maroc : guide pratique</h1>')
ecrire(F, s)
print("ok", F)
