"""Pages légales (05/12/2026, avant traduction arabe) :
- « médecin spécialiste en oncologie-radiothérapeute » -> « en oncologie-radiothérapie » (la spécialité, pas le titre) ;
- confidentialité : le bloc « échange préparatoire / évaluer votre dossier avant consultation » contredisait la règle
  affichée partout sur le site (aucun avis à distance) : il décrit désormais les documents médicaux remis pour la
  consultation et la prise en charge ;
- date « Dernière mise à jour » des deux pages modifiées, et dateModified des données structurées."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, lire, remplacer  # noqa: E402

f = "mentions-legales.html"
s = lire(f)
s = remplacer(s, "oncologie-radiothérapeute", "oncologie-radiothérapie", n=2)
s = remplacer(s, "Dernière mise à jour\xa0: 19 mai 2026.", "Dernière mise à jour\xa0: 5 décembre 2026.")
ecrire(f, s)

f = "politique-confidentialite.html"
s = lire(f)
s = remplacer(s, "oncologie-radiothérapeute", "oncologie-radiothérapie")
s = remplacer(s, "<h3>2. Données médicales transmises lors d'un échange préparatoire</h3>",
              "<h3>2. Données médicales remises pour la consultation</h3>")
s = remplacer(s, "évaluer votre dossier avant consultation", "préparer la consultation et assurer votre prise en charge")
s = remplacer(s, "Dernière mise à jour\xa0: 29 novembre 2026.", "Dernière mise à jour\xa0: 5 décembre 2026.")
ecrire(f, s)
print("ok")
