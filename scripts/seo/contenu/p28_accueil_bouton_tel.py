"""Accueil : le numéro de téléphone, en texte nu à côté des boutons « Prendre rendez-vous » et « WhatsApp », devient un
bouton à contour (classe existante btn-o), même hauteur et même forme que les deux autres."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "index.html"
s = lire(F)
s = remplacer(s, "<a class=h-tel href=tel:+212782426808>", '<a class="btn btn-o" href=tel:+212782426808>')
ecrire(F, s)
print("ok", F)
