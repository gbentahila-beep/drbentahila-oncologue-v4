"""Section internationale : étiquettes de liens alignées sur la nouvelle organisation.
- « Cancer du sein — patientes africaines » / « Cancer prostate — patients africains » -> « … — venir de l'étranger » ;
- carte « Hub : Patients d'Afrique francophone » -> « Hub : Patients internationaux » (le vrai hub) ;
- hub : « Venir d'Afrique : guides selon votre cancer » -> « Guides selon votre cancer » (ces guides valent pour tous).
Une page par appel."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = sys.argv[1]
s = lire(F)
n0 = s
s = s.replace("Cancer du sein — patientes africaines", "Cancer du sein — venir de l'étranger")
s = s.replace("Cancer prostate — patients africains", "Cancer de la prostate — venir de l'étranger")
s = s.replace('<a class="rel-card" href="patients-africains-cancer-maroc"><span class="rel-card-label">Hub</span>'
              '<span class="rel-card-title">Patients d\'Afrique francophone</span></a>',
              '<a class="rel-card" href="patients-internationaux"><span class="rel-card-label">Hub</span>'
              '<span class="rel-card-title">Patients internationaux</span></a>')
if F == "patients-internationaux.html":
    s = remplacer(s, '<h2 id="afrique">Venir d\'Afrique : guides selon votre cancer</h2>', '<h2 id="cancers">Guides selon votre cancer</h2>')
    s = remplacer(s, '<a href="#afrique">Venir d\'Afrique</a>', '<a href="#cancers">Guides selon votre cancer</a>')
assert s != n0, "rien à changer : " + F
ecrire(F, s)
print("ok", F)
