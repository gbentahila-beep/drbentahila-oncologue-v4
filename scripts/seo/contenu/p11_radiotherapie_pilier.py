"""Étape 5 — page pilier « Radiothérapie » (cible « radiothérapie Casablanca ») : 508 mots -> page de référence.
Règles de prise en charge du Dr : accord préalable avant le début, pas d'avance de frais, ALD (5 % vs 30 %),
supplément uniquement pour l'IMRT/VMAT en radiothérapie externe, parfois remboursé par les mutuelles privées ou complémentaires.
Patients d'autres villes / de l'étranger : pas d'avis à distance, consultation à Casablanca."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq  # noqa: E402

F = "radiotherapie-cancer-casablanca.html"
s = lire(F)

ANCIEN_TITRE = "Radiothérapie du cancer à Casablanca | Dr Rita Bentahila"
NOUVEAU_TITRE = "Radiothérapie à Casablanca : techniques et déroulement"
s = remplacer(s, f"<title>{ANCIEN_TITRE}</title>", f"<title>{NOUVEAU_TITRE}</title>")
for attr in ("property=og:title", "name=twitter:title"):
    if f'<meta content="{ANCIEN_TITRE}" {attr}>' in s:
        s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" {attr}>', f'<meta content="{NOUVEAU_TITRE}" {attr}>')

ANCIEN_H1 = "Radiothérapie du cancer à Casablanca"
NOUVEAU_H1 = "Radiothérapie à Casablanca : techniques, déroulement et prise en charge"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_H1}</h1>')
s = remplacer(s, f'"name":"{ANCIEN_H1}"', f'"name":"{NOUVEAU_H1}"')

s = description(s, "Radiothérapie à Casablanca : techniques (externe, stéréotaxique, curiethérapie), pour quels cancers, déroulement, "
                   "prise en charge. Dr Rita Bentahila.")

CARTES_CURIE = (
    '<a class="subtype-card" href="curietherapie-gynecologique-casablanca"><span class="subtype-card-t">Curiethérapie gynécologique</span>'
    "<span class=\"subtype-card-d\">Pour les cancers du col de l'utérus et de l'endomètre, à haut débit.</span>"
    '<span class="subtype-card-cta">En savoir plus</span></a>'
    '<a class="subtype-card" href="curietherapie-prostate-casablanca"><span class="subtype-card-t">Curiethérapie de la prostate</span>'
    '<span class="subtype-card-d">Seule ou en complément de la radiothérapie externe, à haut débit.</span>'
    '<span class="subtype-card-cta">En savoir plus</span></a>')
s = remplacer(s,
    "<span class=\"subtype-card-d\">La source de rayons est placée au contact de la tumeur, notamment pour l'utérus et la prostate.</span>"
    '<span class="subtype-card-cta">En savoir plus</span></a></div>',
    "<span class=\"subtype-card-d\">La source de rayons est placée au contact de la tumeur, notamment pour l'utérus et la prostate.</span>"
    '<span class="subtype-card-cta">En savoir plus</span></a>' + CARTES_CURIE + "</div>")

NOUVEAUX_BLOCS = (
    '<section class="blk"><h2 id="cancers">Pour quels cancers ?</h2>'
    "<p>La radiothérapie est utilisée dans plus de la moitié des cancers : seule, après une opération pour réduire le risque de "
    "récidive, ou associée à une chimiothérapie. Le Dr Bentahila la propose notamment pour :</p><ul>"
    '<li>le <a href="cancer-sein-casablanca">cancer du sein</a>, le plus souvent après la chirurgie ;</li>'
    '<li>le <a href="cancer-prostate-casablanca">cancer de la prostate</a>, en radiothérapie externe, stéréotaxique ou en '
    '<a href="curietherapie-prostate-casablanca">curiethérapie</a> ;</li>'
    '<li>les <a href="cancers-gynecologiques-casablanca">cancers gynécologiques</a> : col de l\'utérus et endomètre, avec la '
    '<a href="curietherapie-gynecologique-casablanca">curiethérapie</a> ;</li>'
    '<li>les <a href="cancers-orl-casablanca">cancers ORL</a> (cavum, larynx, gorge, bouche) et le '
    '<a href="cancer-rectum-casablanca">cancer du rectum</a>, souvent avec une chimiothérapie ;</li>'
    '<li>le <a href="cancer-poumon-casablanca">cancer du poumon</a> ;</li>'
    '<li>les <a href="tumeurs-cerebrales-casablanca">tumeurs cérébrales</a> (glioblastome, méningiome…) ;</li>'
    '<li>les <a href="metastases-casablanca">métastases</a>, osseuses ou cérébrales, pour soulager ou contrôler la maladie.</li></ul></section>'
    '<section class="blk"><h2 id="parcours">Comment se déroule une radiothérapie ?</h2><ol>'
    "<li><strong>La consultation</strong> : le Dr Bentahila relit votre dossier, vous examine et vous explique le traitement, ses "
    "bénéfices et ses effets possibles.</li>"
    "<li><strong>L'accord préalable</strong> : une demande est envoyée à votre caisse avant le début du traitement.</li>"
    "<li><strong>Le scanner de préparation</strong> : il est fait dans la position du traitement, parfois avec un masque ou un "
    "coussin sur mesure.</li>"
    "<li><strong>Le plan de traitement</strong> : le médecin dessine la zone à traiter et les organes à protéger, puis le physicien "
    "calcule la dose. Cela demande en général une à deux semaines.</li>"
    "<li><strong>Les séances</strong> : du lundi au vendredi, quelques minutes d'irradiation, sans douleur, pendant quelques jours "
    "à plusieurs semaines selon le cancer. Une image de contrôle vérifie la position.</li>"
    "<li><strong>Le suivi</strong> : une consultation chaque semaine pendant le traitement, puis des consultations régulières après.</li></ol>"
    '<p>Pour le détail : <a href="radiotherapie-deroulement-seance-casablanca">le déroulement d\'une séance</a>.</p></section>'
    '<section class="blk"><h2 id="ou">Où se faire traiter à Casablanca ?</h2>'
    "<p>Le Dr Bentahila consulte et traite à l'<strong>Hôpital Universitaire International Cheikh Khalifa</strong> (Hay Hassani) et à "
    "l'<strong>Hôpital Général de Casablanca</strong> (Sidi Bernoussi). La curiethérapie est réalisée à l'Hôpital Cheikh Khalifa, et "
    "dans une clinique partenaire pour les patients suivis à l'Hôpital Général.</p>"
    "<p>Vous habitez une autre ville ou un autre pays ? La consultation a lieu à Casablanca : aucun avis n'est donné à distance, par "
    "téléphone ou par WhatsApp. Le secrétariat vous donne le rendez-vous et la liste des documents à apporter. Voir "
    '<a href="radiotherapie-ou-se-faire-traiter-casablanca">comment choisir où se faire traiter</a> et '
    '<a href="patients-internationaux">patients venant de l\'étranger</a>.</p></section>'
    '<section class="blk"><h2 id="prise-en-charge">La prise en charge</h2><ul>'
    "<li>Une <strong>demande d'accord préalable</strong> est envoyée à votre caisse (CNSS qui gère l'AMO, CNOPS, FAR ou mutuelle privée) "
    "avant le début du traitement : une fois l'accord obtenu, vous n'avancez pas les frais.</li>"
    "<li>La reconnaissance en <strong>affection de longue durée (ALD)</strong>, à demander à votre caisse, réduit fortement la part "
    "restant à votre charge : en général 5 % avec l'ALD, contre 30 % sans.</li>"
    "<li>En radiothérapie externe, les techniques <strong>IMRT et VMAT</strong> peuvent entraîner un supplément, parfois remboursé par "
    "les mutuelles privées ou complémentaires.</li></ul>"
    '<p>Voir <a href="radiotherapie-prix-maroc-casablanca">le coût de la radiothérapie au Maroc</a>.</p></section>')
s = remplacer(s, '<section class="blk"><h2 id="pratique">En pratique</h2>', NOUVEAUX_BLOCS + '<section class="blk"><h2 id="pratique">En pratique</h2>')
s = remplacer(s, '<a href="#pratique">En pratique</a>',
              '<a href="#cancers">Pour quels cancers ?</a><a href="#parcours">Déroulement</a><a href="#ou">Où se faire traiter</a>'
              '<a href="#prise-en-charge">Prise en charge</a><a href="#pratique">En pratique</a>')

s = faq(s, "faq", [
    ("La radiothérapie fait-elle mal ?",
     "Non. Les séances sont indolores et durent en général 15 à 30 minutes, installation comprise."),
    ("Combien de séances faut-il ?",
     "De quelques séances à plusieurs semaines, selon le cancer et la technique."),
    ("Combien de temps entre la consultation et la première séance ?",
     "En général une à trois semaines : le temps d'obtenir l'accord de votre caisse, de faire le scanner de préparation et de calculer le plan de traitement."),
    ("Suis-je radioactif après une séance ?",
     "Non, avec la radiothérapie externe. Vous pouvez être en contact avec vos proches."),
    ("Quelle différence entre radiothérapie externe et curiethérapie ?",
     "En radiothérapie externe, les rayons viennent d'un appareil à distance. En curiethérapie, la source est placée au contact de la tumeur."),
    ("Puis-je continuer à travailler ?",
     'Souvent oui, en adaptant votre rythme : les séances sont courtes. Voir <a href="travailler-pendant-radiotherapie-casablanca">travailler pendant une radiothérapie</a>.'),
    ("Est-elle prise en charge ?",
     "Oui, selon votre couverture (CNSS, CNOPS, FAR ou mutuelle privée), après accord préalable de votre caisse et sans avance de frais. "
     "La reconnaissance en ALD réduit le reste à charge. En radiothérapie externe, les techniques IMRT et VMAT peuvent entraîner un supplément, "
     'parfois remboursé par les mutuelles privées ou complémentaires. Voir <a href="radiotherapie-prix-maroc-casablanca">le coût de la radiothérapie</a>.'),
])
ecrire(F, s)
print("ok", F)
