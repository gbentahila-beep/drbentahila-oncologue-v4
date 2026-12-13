"""Étape 63 — relecture de p62 (toux persistante).

La réponse « Ma toux persiste malgré les traitements » disait « consultez » à quelqu'un qui a déjà été traité :
« reparlez-en à votre médecin ». Page et FAQ des données structurées. La page arabe suit par
scripts/arabe/toux_persistante_ar.py (même correction, et titre arabe « … أو الليلي » comme le H1).

Usage : python3 scripts/seo/contenu/p63_fr_toux_relecture.py, puis régénérer la page arabe.
"""
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, lire, remplacer  # noqa: E402

F = "toux-persistante-cancer-casablanca.html"
s = lire(F)
s = remplacer(s, "Si elle dépasse 3 semaines sans s'améliorer, consultez pour en chercher la cause",
              "Si elle dépasse 3 semaines sans s'améliorer, reparlez-en à votre médecin pour en chercher la cause",
              n=2)  # page + données structurées
ecrire(F, s)
print("ok", F)
