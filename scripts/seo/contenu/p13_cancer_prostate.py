"""Étape 5 — page « Cancer de la prostate » (spécialité du Dr).
Titre/H1 validés ; rubrique « La radiothérapie de la prostate en pratique » (nombre de séances selon la technique,
préparation, radiothérapie après chirurgie — sujet de thèse du Dr, visible sur sa page parcours) ; lieu de la curiethérapie ; FAQ."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq  # noqa: E402

F = "cancer-prostate-casablanca.html"
s = lire(F)

ANCIEN_TITRE = "Cancer de la prostate à Casablanca : guide patient | Dr Bentahila"
NOUVEAU_TITRE = "Cancer de la prostate à Casablanca : traitements"
s = remplacer(s, f"<title>{ANCIEN_TITRE}</title>", f"<title>{NOUVEAU_TITRE}</title>")
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" property=og:title>', f'<meta content="{NOUVEAU_TITRE}" property=og:title>')
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" name=twitter:title>', f'<meta content="{NOUVEAU_TITRE}" name=twitter:title>')

ANCIEN_H1 = "Cancer de la prostate à Casablanca : guide patient et options de traitement"
NOUVEAU_H1 = "Cancer de la prostate à Casablanca : examens, traitements et suivi"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_H1}</h1>')
s = remplacer(s, f'"name":"{ANCIEN_H1}"', f'"name":"{NOUVEAU_H1}"')

s = description(s, "Cancer de la prostate à Casablanca : PSA, IRM, surveillance, chirurgie, radiothérapie, curiethérapie à haut débit. "
                   "Prise en charge CNSS, CNOPS.")

RADIO = (
    '<section class="blk"><h2 id="radiotherapie">La radiothérapie de la prostate en pratique</h2>'
    "<h3>Combien de séances ?</h3><ul>"
    '<li><strong>Radiothérapie externe</strong> : le plus souvent une séance par jour, du lundi au vendredi, pendant environ 4 à 8 '
    'semaines selon le schéma retenu (<a href="radiotherapie-externe-casablanca">en savoir plus</a>).</li>'
    '<li><strong>Radiothérapie stéréotaxique</strong> : 5 séances environ, pour certains cancers localisés '
    '(<a href="radiotherapie-stereotaxique-sbrt-casablanca">en savoir plus</a>).</li>'
    '<li><strong>Curiethérapie à haut débit</strong> : une ou deux séances, seule ou en complément de la radiothérapie externe '
    '(<a href="curietherapie-prostate-casablanca">en savoir plus</a>).</li></ul>'
    "<h3>La préparation</h3><p>Pour que la prostate reste à la même place à chaque séance, on vous demande d'avoir la vessie "
    "remplie (boire un peu d'eau avant) et le rectum vide. Une image de contrôle vérifie la position avant chaque irradiation.</p>"
    "<h3>Après une opération de la prostate</h3><p>Si le PSA remonte après la chirurgie, une radiothérapie dite « de rattrapage » "
    "permet souvent de contrôler la maladie ; elle est guidée par l'imagerie (IRM, TEP-scanner). Le Dr Bentahila a consacré sa thèse "
    'de médecine, à l\'Institut Curie, à ce sujet. Voir aussi <a href="radiotherapie-apres-chirurgie-casablanca">la radiothérapie '
    "après chirurgie</a>.</p></section>")
s = remplacer(s, '<section class="blk"><h2 id="quotidien">', RADIO + '<section class="blk"><h2 id="quotidien">')
s = remplacer(s, '<a href="#quotidien">Au quotidien</a>', '<a href="#radiotherapie">Radiothérapie en pratique</a><a href="#quotidien">Au quotidien</a>')

s = remplacer(s,
    "<li><strong>Lieux de consultation et de traitement :</strong> Hôpital Universitaire International Cheikh Khalifa (Casablanca) "
    "et Hôpital Général de Casablanca (Sidi Bernoussi).</li>",
    "<li><strong>Lieux de consultation et de traitement :</strong> Hôpital Universitaire International Cheikh Khalifa (Casablanca) "
    "et Hôpital Général de Casablanca (Sidi Bernoussi). La curiethérapie est réalisée à l'Hôpital Cheikh Khalifa, et dans une "
    "clinique partenaire pour les patients suivis à l'Hôpital Général.</li>")

s = faq(s, "faq", [
    ("Le cancer de la prostate est-il toujours grave ?",
     "Non. La plupart évoluent lentement et se guérissent très bien quand ils sont localisés. Certaines formes peu agressives sont simplement surveillées."),
    ("Qu'est-ce que la surveillance active ?",
     "Un suivi régulier par PSA, IRM et biopsies, sans traitement immédiat, pour les cancers peu agressifs. Un traitement est commencé seulement si le cancer évolue."),
    ("Chirurgie ou radiothérapie : que choisir ?",
     "Pour les cancers localisés, les deux ont des résultats comparables. Le choix dépend de votre âge, de votre santé, des effets secondaires possibles et de vos préférences, après une information complète."),
    ("Combien de séances de radiothérapie pour la prostate ?",
     "Cela dépend de la technique : environ 4 à 8 semaines de séances quotidiennes en radiothérapie externe, environ 5 séances en "
     "radiothérapie stéréotaxique, une ou deux séances en curiethérapie à haut débit."),
    ("Pourquoi une hormonothérapie avec la radiothérapie ?",
     "Pour les cancers de risque intermédiaire ou élevé, elle renforce l'efficacité de la radiothérapie. Sa durée va de quelques mois à quelques années."),
    ("Un PSA élevé veut-il dire que j'ai un cancer ?",
     "Non. Le PSA peut augmenter pour d'autres raisons (prostate plus volumineuse, infection). Une IRM et, si besoin, des biopsies permettent de conclure."),
    ("Comment fonctionne la prise en charge (CNSS, CNOPS, mutuelles) ?",
     "Pour la radiothérapie et la chimiothérapie, une demande d'accord préalable est envoyée à votre caisse (CNSS, qui gère l'AMO, CNOPS, FAR ou mutuelle privée) "
     "avant le début du traitement : une fois l'accord obtenu, vous n'avancez pas les frais et vous réglez seulement la part restant à votre charge. "
     "La reconnaissance en affection de longue durée (ALD), à demander à votre caisse, réduit fortement cette part : en général 5 % du tarif avec l'ALD, "
     "contre 30 % sans, selon les caisses. Certaines techniques ou certains médicaments peuvent rester en partie à votre charge : "
     "le secrétariat vous renseigne avant de commencer."),
])
ecrire(F, s)
print("ok", F)
