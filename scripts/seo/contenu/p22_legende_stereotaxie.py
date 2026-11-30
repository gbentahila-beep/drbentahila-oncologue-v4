"""Précision de l'utilisateur : sur la photo, le Dr surveille une séance de radiothérapie STÉRÉOTAXIQUE
(elle ne surveille pas elle-même les séances classiques). Légende et texte alternatif corrigés."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "radiotherapie-deroulement-seance-casablanca.html"
s = lire(F)
s = remplacer(s, 'alt="Le Dr Rita Bentahila surveille une séance de radiothérapie depuis le poste de commande"',
              'alt="Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique depuis le poste de commande"')
s = remplacer(s, "<figcaption>Le Dr Rita Bentahila surveille une séance depuis le poste de commande.</figcaption>",
              "<figcaption>Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique depuis le poste de commande."
              "</figcaption>")
ecrire(F, s)
print("ok", F)
