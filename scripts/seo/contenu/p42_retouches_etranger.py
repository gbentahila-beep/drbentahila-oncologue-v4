"""Retouches des pages « venir de l'étranger » (05/12/2026, avant traduction arabe) :
- sein : page adressée aux patientes, « après vous avoir examiné » -> « examinée » ;
- prostate : carte « Cancer prostate — guide patient » -> « Cancer de la prostate — guide patient » ;
- MRE : formation « Paris et Lausanne » complétée par Bordeaux (Institut Bergonié), comme sur la page À propos ;
  étiquette de carte « Avis » -> « Service », comme sur les autres pages."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, lire, remplacer  # noqa: E402

f = "traitement-cancer-sein-maroc-patientes-afrique.html"
s = lire(f)
s = remplacer(s, "à Casablanca, après vous avoir examiné.</p>", "à Casablanca, après vous avoir examinée.</p>")
ecrire(f, s)

f = "cancer-prostate-radiotherapie-maroc-afrique.html"
s = lire(f)
s = remplacer(s, ">Cancer prostate — guide patient<", ">Cancer de la prostate — guide patient<")
ecrire(f, s)

f = "marocains-du-monde-cancer-casablanca.html"
s = lire(f)
s = remplacer(s, "Formée à Paris et à Lausanne,", "Formée à Paris, à Bordeaux et à Lausanne,")
s = remplacer(s, '<span class="rel-card-label">Avis</span><span class="rel-card-title">Deuxième avis</span>',
              '<span class="rel-card-label">Service</span><span class="rel-card-title">Deuxième avis</span>')
ecrire(f, s)
print("ok")

# Pages modifiées le 05/12 : date visible alignée sur la date des données structurées
for f in ("traitement-cancer-sein-maroc-patientes-afrique.html", "cancer-prostate-radiotherapie-maroc-afrique.html",
          "cancers-digestifs-traitement-maroc-afrique.html", "patients-africains-cancer-maroc.html",
          "marocains-du-monde-cancer-casablanca.html"):
    s = lire(f)
    s = s.replace("Mis à jour en novembre 2026", "Mis à jour en décembre 2026")
    ecrire(f, s)
print("dates ok")

# MRE : libellé du sommaire aligné sur le titre du bloc (« Se traiter » -> « Se faire traiter »)
f = "marocains-du-monde-cancer-casablanca.html"
s = lire(f)
s = s.replace('<a href="#traitement">Se traiter au Maroc</a>', '<a href="#traitement">Se faire traiter au Maroc</a>')
ecrire(f, s)
