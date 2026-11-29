"""Étape 5 — page « Cancer du cavum » (gain rapide n° 3).
Les patients cherchent « cavum » (et « tumeur du cavum », « rhinopharynx ») : le mot passe en tête du H1 et des intertitres.
Ajout : symptômes à surveiller et « une inflammation du cavum est-elle un cancer ? »."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq  # noqa: E402

F = "cancer-nasopharynx-casablanca.html"
s = lire(F)

ANCIEN_H1 = "Cancer du nasopharynx (cavum) à Casablanca : guide patient et options de traitement"
NOUVEAU_H1 = "Cancer du cavum (nasopharynx) à Casablanca : symptômes et traitements"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_H1}</h1>')
s = remplacer(s, f'"name":"{ANCIEN_H1}"', f'"name":"{NOUVEAU_H1}"')

s = description(s, "Cancer du cavum (nasopharynx, rhinopharynx) à Casablanca : symptômes, examens, radiothérapie, "
                   "chimiothérapie, prise en charge CNSS et CNOPS. Dr Bentahila.")

s = remplacer(s, '<h2 id="comprendre">Comprendre le cancer du nasopharynx (cavum)</h2>',
              '<h2 id="comprendre">Comprendre le cancer du cavum (nasopharynx)</h2>')
s = remplacer(s, "Le nasopharynx, aussi appelé <strong>cavum</strong>, est la partie située en arrière du nez, au-dessus du palais.",
              "Le <strong>cavum</strong>, aussi appelé nasopharynx ou rhinopharynx, est la partie située en arrière du nez, au-dessus du palais. "
              "On parle indifféremment de cancer ou de tumeur du cavum.")

SIGNES_ANCIEN = ("<h3>Les signes</h3><p>Souvent un <strong>ganglion dans le cou</strong>, qui ne fait pas mal. "
                 "Mais aussi une oreille bouchée d'un seul côté, un nez bouché ou qui saigne, des maux de tête ou une vision double.</p>")
SIGNES_NOUVEAU = ("<h3>Les symptômes du cancer du cavum</h3><p>Souvent un <strong>ganglion dans le cou</strong>, qui ne fait pas mal "
                  '(voir <a href="ganglion-gonfle-cancer-casablanca">ganglion gonflé : quand consulter</a>). '
                  "Mais aussi une oreille bouchée ou qui bourdonne d'un seul côté, un nez bouché ou qui saigne, des maux de tête ou une vision double.</p>"
                  "<p>Ces signes sont le plus souvent dus à une simple inflammation du nez et de la gorge. Ils doivent faire consulter un ORL "
                  "<strong>s'ils durent plus de trois semaines</strong>, surtout s'ils ne touchent qu'un seul côté : l'ORL examine le cavum "
                  "avec une petite caméra, en consultation.</p>")
s = remplacer(s, SIGNES_ANCIEN, SIGNES_NOUVEAU)

s = faq(s, "faq", [
    ("Quels sont les premiers signes du cancer du cavum ?",
     "Souvent un ganglion dans le cou qui ne fait pas mal. Aussi : oreille bouchée d'un côté, nez bouché ou qui saigne, maux de tête. Ces signes doivent faire consulter un ORL."),
    ("Une inflammation du cavum est-elle un cancer ?",
     "Non, le plus souvent. L'inflammation du cavum (rhinopharyngite) est très fréquente et sans gravité. Un signe qui dure plus de trois semaines, "
     "surtout d'un seul côté (oreille bouchée, nez qui saigne, ganglion du cou), doit en revanche faire consulter un ORL."),
    ("Pourquoi ce cancer est-il plus fréquent au Maroc ?",
     "Il est plus fréquent au Maghreb et en Asie, en lien avec le virus Epstein-Barr, des facteurs génétiques et certaines habitudes alimentaires."),
    ("Faut-il opérer ?",
     "Rarement. La zone est difficile d'accès et le cancer répond bien à la radiothérapie, qui est le traitement principal."),
    ("Combien de temps dure le traitement ?",
     "La radiothérapie dure environ 7 semaines, du lundi au vendredi. Une chimiothérapie est souvent associée, parfois commencée avant la radiothérapie."),
    ("Les chances de guérison sont-elles bonnes ?",
     "Oui, surtout quand le cancer est découvert tôt. Ce cancer est particulièrement sensible à la radiothérapie."),
    ("Comment fonctionne la prise en charge (CNSS, CNOPS, mutuelles) ?",
     "Pour la radiothérapie et la chimiothérapie, une demande d'accord préalable est envoyée à votre caisse (CNSS, qui gère l'AMO, CNOPS, FAR ou mutuelle privée) "
     "avant le début du traitement : une fois l'accord obtenu, vous n'avancez pas les frais et vous réglez seulement la part restant à votre charge. "
     "La reconnaissance en affection de longue durée (ALD), à demander à votre caisse, réduit fortement cette part : en général 5 % du tarif avec l'ALD, "
     "contre 30 % sans, selon les caisses. Certaines techniques ou certains médicaments peuvent rester en partie à votre charge : "
     "le secrétariat vous renseigne avant de commencer."),
])
ecrire(F, s)
print("ok", F)
