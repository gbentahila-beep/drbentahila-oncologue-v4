"""Accueil : le menu du haut ne restait pas fixe (mobile et ordinateur). Cause : il était enfermé dans un bloc
<div id=fr-shell> (sans style ni script, présent seulement sur l'accueil) haut de 60 px ; un élément « sticky » ne sort
pas de son bloc parent. Le bloc est retiré : même structure que les autres pages (barre mobile, menu, tiroir)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "index.html"
s = lire(F)
s = remplacer(s, "<body><div id=fr-shell><div aria-label=\"Actions rapides mobile\" class=topbar-mobile>",
              "<body><div aria-label=\"Actions rapides mobile\" class=topbar-mobile>")
s = remplacer(s, "</div></aside></div><main id=contenu class=accueil>", "</div></aside><main id=contenu class=accueil>")
assert "fr-shell" not in s
ecrire(F, s)
print("ok", F)
