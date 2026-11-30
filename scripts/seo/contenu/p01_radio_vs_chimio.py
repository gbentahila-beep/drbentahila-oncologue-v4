"""Étape 5 — page « Radiothérapie ou chimiothérapie » (gain rapide n° 1).
Titre/H1 orientés vers la requête réelle, réponse directe « pourquoi l'une plutôt que l'autre », délai entre les deux."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq  # noqa: E402

F = "radiotherapie-vs-chimiotherapie-casablanca.html"
s = lire(F)

ANCIEN_TITRE = "Différence entre radiothérapie et chimiothérapie | Dr Rita Bentahila"
NOUVEAU_TITRE = "Radiothérapie ou chimiothérapie : quelle différence ?"
s = remplacer(s, f"<title>{ANCIEN_TITRE}</title>", f"<title>{NOUVEAU_TITRE}</title>")
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" property=og:title>', f'<meta content="{NOUVEAU_TITRE}" property=og:title>')
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" name=twitter:title>', f'<meta content="{NOUVEAU_TITRE}" name=twitter:title>')

ANCIEN_H1 = "Différence entre radiothérapie et chimiothérapie"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_TITRE}</h1>')
s = remplacer(s, f'"name":"{ANCIEN_H1}"', f'"name":"{NOUVEAU_TITRE}"')

s = description(s, "Radiothérapie ou chimiothérapie : l'une traite une zone précise, l'autre tout le corps. "
                   "Pourquoi l'une plutôt que l'autre, quand les associer, effets.")

s = remplacer(s, "La radiothérapie utilise des rayons dirigés sur une zone précise du corps.",
              "La radiothérapie utilise des rayons (« les rayons », comme disent souvent les patients) dirigés sur une zone précise du corps.")

POURQUOI = (
    '<section class="blk"><h2 id="pourquoi">Pourquoi la radiothérapie plutôt que la chimiothérapie, ou l\'inverse ?</h2>'
    "<p>Le médecin ne choisit pas « le traitement le plus fort », mais celui qui agit là où se trouve la maladie. "
    "La radiothérapie est préférée dans ces situations :</p><ul>"
    "<li><strong>Le cancer est limité à une zone.</strong> Les rayons traitent cette zone avec précision sans exposer le reste du corps : "
    'par exemple un <a href="cancer-prostate-casablanca">cancer de la prostate</a> localisé, ou après l\'ablation d\'une tumeur du sein.</li>'
    "<li><strong>Le type de cancer y est particulièrement sensible.</strong> C'est le cas de nombreux cancers ORL et du "
    '<a href="cancer-col-uterus-casablanca">cancer du col de l\'utérus</a>, souvent traités par rayons, parfois associés à une chimiothérapie.</li>'
    "<li><strong>Un organe peut être préservé.</strong> Pour certains cancers du larynx ou du rectum, la radiothérapie, souvent associée "
    "à la chimiothérapie, permet parfois d'éviter ou de réduire une chirurgie lourde.</li>"
    "<li><strong>Un symptôme doit être soulagé vite.</strong> Une douleur liée à une métastase osseuse est souvent calmée en quelques séances.</li></ul>"
    "<p>À l'inverse, la <strong>chimiothérapie</strong> est préférée quand des cellules cancéreuses peuvent se trouver ailleurs dans le corps : "
    "elle agit partout, là où les rayons ne vont pas. Votre état général, vos autres maladies et vos souhaits comptent aussi : "
    "le choix vous est expliqué en consultation.</p></section>")
s = remplacer(s, '<section class="blk"><h2 id="ensemble">', POURQUOI + '<section class="blk"><h2 id="ensemble">')
s = remplacer(s, '<a href="#quand">Quand propose-t-on l\'une, l\'autre ou les deux ?</a>',
              '<a href="#quand">Quand propose-t-on l\'une, l\'autre ou les deux ?</a>'
              '<a href="#pourquoi">Pourquoi l\'une plutôt que l\'autre ?</a>')

s = faq(s, "faq", [
    ("Quelle est la différence entre radiothérapie et chimiothérapie ?",
     "La radiothérapie est un traitement local : des rayons sont dirigés sur une zone précise. La chimiothérapie est un traitement général : des médicaments circulent dans tout le corps."),
    ("Pourquoi choisir la radiothérapie plutôt que la chimiothérapie ?",
     "Parce que le cancer est limité à une zone, qu'il est sensible aux rayons, qu'un organe peut être préservé ou qu'un symptôme doit être soulagé vite. Quand la maladie peut être présente ailleurs dans le corps, c'est la chimiothérapie qui est préférée."),
    ("Laquelle est la plus efficace ?",
     "Aucune n'est « meilleure » que l'autre : elles n'ont pas le même rôle. Le traitement proposé dépend du type de cancer et de son étendue, et les deux sont souvent associées."),
    ("Peut-on faire les deux en même temps ?",
     "Oui, c'est fréquent dans certains cancers. La chimiothérapie renforce l'effet des rayons, mais les effets secondaires sont plus marqués et demandent un suivi rapproché."),
    ("Combien de temps entre la chimiothérapie et la radiothérapie ?",
     "Quand les deux traitements se suivent, on laisse en général quelques semaines entre la dernière cure de chimiothérapie et le début des rayons, le temps que le corps récupère ; le délai exact dépend du cancer. Quand ils sont donnés en même temps, il n'y a pas de délai."),
    ("La radiothérapie fait-elle tomber les cheveux comme la chimiothérapie ?",
     "Non, sauf si la tête est traitée. La chimiothérapie, elle, fait souvent tomber les cheveux, selon les médicaments utilisés."),
    ("Combien de temps durent ces traitements ?",
     "La radiothérapie dure de quelques jours à quelques semaines. La chimiothérapie dure souvent quelques mois. Le calendrier vous est expliqué avant de commencer."),
    ("Sont-ils pris en charge au Maroc ?",
     "Oui, selon votre couverture, après accord préalable de votre caisse et sans avance de frais ; la reconnaissance en ALD réduit le reste à charge. "
     "Certains médicaments, comme l'immunothérapie, ne sont pas couverts. Voir les pages sur la "
     '<a href="radiotherapie-prix-maroc-casablanca">prise en charge de la radiothérapie</a> et de la '
     '<a href="prix-chimiotherapie-casablanca-maroc">chimiothérapie</a>.'),
])
ecrire(F, s)
print("ok", F)
