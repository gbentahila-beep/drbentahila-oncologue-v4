"""Hub « Patients internationaux » restructuré (demande du 30/11/2026 : le hub mélangeait MRE et patients d'Afrique).
- Chapô : dit à qui s'adresse la page (MRE et familles ; patients d'autres pays, notamment d'Afrique).
- La section MRE devient la page dédiée « Marocains du monde » ; à sa place, « Quel guide pour vous ? » oriente vers :
  MRE / patients d'Afrique et d'autres pays / guide pratique du voyage.
- Tronc commun conservé tel quel : parcours, durée du séjour, prise en charge.
- Ancienne grille « Guides pour les patients venant de l'étranger » scindée : « Venir d'Afrique : guides selon votre
  cancer » (sein, prostate, digestifs) et « À lire aussi » (deuxième avis, cancers gynécologiques, stéréotaxie).
- FAQ : questions générales (la question propre aux MRE est sur leur page)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, faq, fin_element  # noqa: E402

F = "patients-internationaux.html"
s = lire(F)


def carte(href, titre, desc, cta="Lire le guide"):
    return (f'<a class="subtype-card" href="{href}"> <span class="subtype-card-t">{titre}</span> '
            f'<span class="subtype-card-d">{desc}</span> <span class="subtype-card-cta">{cta}</span> </a>')


# Chapô
s = remplacer(s,
    "<p class=\"pg-lead\">Des patients venant d'autres pays, notamment d'Afrique francophone, viennent à Casablanca pour un avis ou "
    "un traitement du cancer. La première consultation a lieu <strong>à Casablanca</strong> : venez avec votre dossier médical "
    "complet. Au retour, un compte rendu détaillé est remis pour votre médecin.</p>",
    "<p class=\"pg-lead\">Cette page s'adresse à deux publics : les <strong>Marocains du monde (MRE)</strong> et leurs familles, et "
    "les <strong>patients d'autres pays</strong>, notamment d'Afrique francophone, qui viennent à Casablanca pour un avis ou un "
    "traitement du cancer. Choisissez le guide qui vous correspond ; le parcours, la durée du séjour et la prise en charge, "
    "communs à tous, sont détaillés plus bas.</p>")

# Section MRE -> orientation
i = s.find('<section class="blk"><h2 id="mre">')
assert i > 0
j = fin_element(s, i, "section")
ORIENTATION = (
    '<section class="blk"><h2 id="guides">Quel guide pour vous ?</h2><div class="subtype-grid" '
    'style="grid-template-columns:repeat(auto-fit,minmax(210px,1fr))">'
    + carte("marocains-du-monde-cancer-casablanca", "Marocains du monde (MRE)",
            "Vous vivez en France, en Belgique, en Espagne, au Canada… ou vous organisez les soins d'un parent au Maroc.")
    + carte("patients-africains-cancer-maroc", "Patients d'Afrique et d'autres pays",
            "Vous venez du Sénégal, de Côte d'Ivoire, du Cameroun ou d'ailleurs : les étapes, du rendez-vous au retour.")
    + carte("traitement-cancer-maroc", "Guide pratique du voyage",
            "Visa, documents, logement, accompagnant : pour tous les patients qui viennent de l'étranger.")
    + "</div></section>")
s = s[:i] + ORIENTATION + s[j:]

# Ancienne grille -> deux sections
i = s.find('<section class="blk"><h2 class="cp-section-title" id="guides-pour-les-patients-venant-de-l-etr">')
assert i > 0
j = fin_element(s, i, "section")
GRILLES = (
    '<section class="blk"><h2 id="afrique">Venir d\'Afrique : guides selon votre cancer</h2><div class="subtype-grid">'
    + carte("traitement-cancer-sein-maroc-patientes-afrique", "Cancer du sein",
            "Venir de l'étranger pour une radiothérapie ou un traitement médical du sein.")
    + carte("cancer-prostate-radiotherapie-maroc-afrique", "Cancer de la prostate",
            "Radiothérapie et curiethérapie de la prostate pour les patients venant de l'étranger.")
    + carte("cancers-digestifs-traitement-maroc-afrique", "Cancers digestifs",
            "Rectum, œsophage, estomac, côlon : organiser son traitement à Casablanca.")
    + "</div></section>"
    '<section class="blk"><h2 id="a-lire">À lire aussi</h2><div class="subtype-grid">'
    + carte("second-avis-cancer-maroc", "Deuxième avis", "Faire relire son dossier avant de décider d'un traitement.",
            "En savoir plus")
    + carte("cancers-gynecologiques-casablanca", "Cancers gynécologiques",
            "Col de l'utérus, endomètre, ovaire : radiothérapie et curiethérapie.", "En savoir plus")
    + carte("radiotherapie-stereotaxique-sbrt-casablanca", "Radiothérapie stéréotaxique",
            "Quelques séances très précises, pour un séjour court.", "En savoir plus")
    + "</div></section>")
s = s[:i] + GRILLES + s[j:]

# Sommaire
s = remplacer(s,
    '<nav aria-label="Sur cette page"><a href="#mre">France, Belgique, Canada</a><a href="#parcours">Votre parcours</a>'
    '<a href="#duree">Durée du séjour</a><a href="#prise-en-charge">Prise en charge</a>'
    "<a href=\"#guides-pour-les-patients-venant-de-l-etr\">Guides pour les patients venant de l'étranger</a>"
    '<a href="#faq">Questions fréquentes</a></nav>',
    '<nav aria-label="Sur cette page"><a href="#guides">Quel guide pour vous ?</a><a href="#parcours">Votre parcours</a>'
    '<a href="#duree">Durée du séjour</a><a href="#prise-en-charge">Prise en charge</a>'
    "<a href=\"#afrique\">Venir d'Afrique</a><a href=\"#a-lire\">À lire aussi</a>"
    '<a href="#faq">Questions fréquentes</a></nav>')

s = faq(s, "faq", [
    ("Je vis à l'étranger : puis-je consulter à Casablanca ?",
     "Oui, que vous soyez Marocain du monde ou patient d'un autre pays. La première consultation a lieu à Casablanca, avec votre "
     "dossier complet ; un compte rendu est remis pour le médecin qui vous suit dans votre pays."),
    ("Puis-je envoyer mon dossier par WhatsApp pour avoir un avis ?",
     "Non. Aucun avis médical n'est donné à distance, ni par téléphone ni par WhatsApp. Le secrétariat vous donne un rendez-vous "
     "à Casablanca et la liste des documents à apporter."),
    ("Faut-il un visa pour venir se soigner au Maroc ?",
     "Cela dépend de votre nationalité : vérifiez auprès de l'ambassade du Maroc dans votre pays. Une attestation de rendez-vous "
     "peut vous être remise si l'ambassade la demande."),
    ("Mon assurance étrangère prend-elle en charge les soins au Maroc ?",
     "Cela dépend de votre caisse ou de votre assurance : renseignez-vous avant le départ. Une estimation écrite vous est remise "
     "avant le début du traitement."),
    ("Le suivi peut-il se faire dans mon pays ?",
     "Oui, le plus souvent. Un compte rendu détaillé est remis pour votre médecin, et les examens de contrôle peuvent souvent être "
     "faits dans votre pays."),
    ("En quelle langue se passent les consultations ?",
     "En français, en arabe ou en anglais."),
])
ecrire(F, s)
print("ok", F)
