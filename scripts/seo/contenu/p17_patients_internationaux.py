"""Étape 5 — hub « Patients internationaux » : 230 mots -> vrai guide (Marocains du monde : France, Belgique, Canada ;
Afrique). Règles : aucun avis à distance, consultation à Casablanca ; prise en charge sans parler du paiement de la
consultation ; données identiques aux guides voisins (durées, estimation écrite, attestation de rendez-vous)."""
import json
import re
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq  # noqa: E402

F = "patients-internationaux.html"
U = "https://drbentahila-oncologue.ma/patients-internationaux"
s = lire(F)

A = "Patients internationaux : se soigner à Casablanca | Dr Bentahila"
N = "Patients internationaux et MRE : cancer à Casablanca"
s = remplacer(s, f"<title>{A}</title>", f"<title>{N}</title>")
for attr in ("property=og:title", "name=twitter:title"):
    if f'<meta content="{A}" {attr}>' in s:
        s = remplacer(s, f'<meta content="{A}" {attr}>', f'<meta content="{N}" {attr}>')

ANCIEN_H1 = "Patients internationaux : se soigner du cancer à Casablanca"
NOUVEAU_H1 = "Patients internationaux et Marocains du monde : se soigner du cancer à Casablanca"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_H1}</h1>')
s = remplacer(s, f'"name":"{ANCIEN_H1}"', f'"name":"{NOUVEAU_H1}"')

s = description(s, "Vous vivez en France, en Belgique, au Canada ou en Afrique ? Consultation à Casablanca, durée du séjour, "
                   "documents, prise en charge et suivi au retour.")

MRE = (
    '<section class="blk"><h2 id="mre">Vous vivez en France, en Belgique ou au Canada ?</h2>'
    "<p>De nombreux Marocains résidant à l'étranger, et leurs proches, choisissent de consulter à Casablanca : pour être "
    "soignés près de leur famille, ou pour un deuxième avis sur un traitement déjà proposé.</p><ul>"
    '<li><strong>Un deuxième avis</strong> : apportez tout votre dossier. Le Dr Bentahila a été formée en France (Sorbonne '
    "Université, internat à l'Institut Gustave Roussy et à l'Institut Curie) : les comptes rendus rédigés en France, en Belgique "
    'ou au Canada, en français ou en anglais, sont lus directement. Voir <a href="second-avis-cancer-maroc">le deuxième avis</a>.</li>'
    "<li><strong>Un traitement au Maroc</strong> : une radiothérapie se fait sans interruption, du lundi au vendredi. Prévoyez "
    "toute la durée du traitement sur place ; elle vous est indiquée dès la consultation.</li>"
    "<li><strong>Le lien avec votre équipe</strong> : un compte rendu détaillé est remis pour le médecin qui vous suit dans votre "
    "pays, pour que les soins se poursuivent sans rupture.</li></ul>"
    "<p>Un symptôme vous inquiète ? N'attendez pas les vacances pour en parler : consultez d'abord votre médecin dans votre pays, "
    "et venez ensuite avec les résultats de vos examens.</p></section>")

PARCOURS = (
    '<section class="blk"><h2 id="parcours">Votre parcours, étape par étape</h2><ol>'
    '<li><strong>Le rendez-vous</strong> : par téléphone, WhatsApp ou <a href="contact">formulaire</a>. Le secrétariat vous '
    "propose une date et vous donne la liste des documents à apporter. Une attestation de rendez-vous peut vous être remise si "
    "l'ambassade du Maroc la demande pour votre visa.</li>"
    "<li><strong>Le dossier</strong> : comptes rendus de biopsie, d'opération et d'imagerie, les images elles-mêmes (CD ou clé "
    "USB), une prise de sang récente et la liste de vos médicaments.</li>"
    "<li><strong>La consultation à Casablanca</strong> : le Dr Bentahila relit votre dossier, vous examine et vous propose un "
    "plan de traitement, avec sa durée. Des examens complémentaires peuvent être demandés sur place.</li>"
    "<li><strong>Le traitement</strong>, à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) ou à l'Hôpital "
    "Général de Casablanca (Sidi Bernoussi).</li>"
    "<li><strong>Le retour</strong> : un compte rendu détaillé pour votre médecin et le calendrier des contrôles, qui peuvent "
    "souvent être faits dans votre pays.</li></ol>"
    "<p>Aucun avis médical n'est donné à distance, ni par téléphone ni par WhatsApp : un avis fiable demande de relire tout le "
    "dossier et de vous examiner. Les consultations se font en français, en arabe ou en anglais.</p></section>")

DUREE = (
    '<section class="blk"><h2 id="duree">Combien de temps prévoir sur place ?</h2><div class="tbl-wrap"><table class="empile">'
    "<thead><tr><th>Situation</th><th>Durée habituelle sur place</th></tr></thead><tbody>"
    '<tr><td data-label="Situation">Consultation et avis, avec examens complémentaires</td>'
    '<td data-label="Durée habituelle sur place">Quelques jours</td></tr>'
    '<tr><td data-label="Situation">Radiothérapie seule</td><td data-label="Durée habituelle sur place">D\'une à six semaines '
    "selon le cancer</td></tr>"
    '<tr><td data-label="Situation">Radiothérapie associée à une chimiothérapie</td>'
    '<td data-label="Durée habituelle sur place">Souvent six à huit semaines</td></tr>'
    '<tr><td data-label="Situation">Radiothérapie stéréotaxique</td><td data-label="Durée habituelle sur place">Une à deux '
    "semaines</td></tr>"
    '<tr><td data-label="Situation">Chimiothérapie</td><td data-label="Durée habituelle sur place">Selon le protocole : parfois '
    "une partie des cures peut se faire dans votre pays</td></tr></tbody></table></div>"
    '<p>Visa, logement, accompagnant : tout est détaillé dans le <a href="traitement-cancer-maroc">guide pratique du '
    "voyage</a>.</p></section>")

PEC = (
    '<section class="blk"><h2 id="prise-en-charge">Prise en charge et assurance</h2><ul>'
    "<li><strong>Vous êtes affilié à une caisse marocaine</strong> (CNSS qui gère l'AMO, CNOPS, FAR ou mutuelle privée) : pour "
    "la radiothérapie et la chimiothérapie, une demande d'accord préalable est envoyée à votre caisse avant le début du "
    "traitement, comme pour tout patient. La reconnaissance en affection de longue durée (ALD) réduit la part restant à votre "
    'charge. Voir <a href="radiotherapie-prix-maroc-casablanca">le coût de la radiothérapie</a>.</li>'
    "<li><strong>Vous êtes assuré à l'étranger</strong> : demandez à votre caisse ou à votre assurance, avant le départ, si elle "
    "prend en charge des soins programmés au Maroc et quels documents elle exige. Une estimation écrite vous est remise avant le "
    "début du traitement.</li></ul></section>")

FAQ_SEC = ('<section class="blk"><h2 id="faq">Questions fréquentes des patients venant de l\'étranger</h2>'
           '<div class="faq-mini"><div class="acc-list"></div></div></section>')

# Le guide d'abord, puis la liste des guides existante (conservée telle quelle), puis la FAQ.
s = remplacer(s, '<section class="blk"><h2 class="cp-section-title" id="guides-pour-les-patients-venant-de-l-etr">',
              MRE + PARCOURS + DUREE + PEC + '<section class="blk"><h2 class="cp-section-title" id="guides-pour-les-patients-venant-de-l-etr">')
s = remplacer(s, '<span class="subtype-card-cta">Lire le guide</span> </a></div></section></div></div></main>',
              '<span class="subtype-card-cta">Lire le guide</span> </a></div></section>' + FAQ_SEC + '</div></div></main>')
s = remplacer(s, '<nav aria-label="Sur cette page"><a href="#guides-pour-les-patients-venant-de-l-etr">',
              '<nav aria-label="Sur cette page"><a href="#mre">France, Belgique, Canada</a><a href="#parcours">Votre parcours</a>'
              '<a href="#duree">Durée du séjour</a><a href="#prise-en-charge">Prise en charge</a>'
              '<a href="#guides-pour-les-patients-venant-de-l-etr">')
s = remplacer(s, "Guides pour les patients venant de l'étranger</a></nav>",
              "Guides pour les patients venant de l'étranger</a><a href=\"#faq\">Questions fréquentes</a></nav>")


# Nœud FAQPage ajouté au graphe (vide), rempli ensuite par faq() à l'identique du visible.
def ajout_faq(m):
    d = json.loads(m.group(2))
    assert not any(n.get("@type") == "FAQPage" for n in d["@graph"])
    i = next(k for k, n in enumerate(d["@graph"]) if n.get("@type") == "BreadcrumbList")
    d["@graph"].insert(i + 1, {"@type": "FAQPage", "@id": U + "#faq", "inLanguage": "fr-MA", "mainEntity": []})
    return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>"


s, n = re.subn(r'(<script[^>]*type="?application/ld\+json"?[^>]*>)(.*?)</script>', ajout_faq, s, flags=re.S)
assert n == 1

s = faq(s, "faq", [
    ("Je vis en France : puis-je me faire soigner à Casablanca ?",
     "Oui. La première consultation a lieu à Casablanca, avec votre dossier complet : le Dr Bentahila vous propose un plan de "
     "traitement et sa durée. Un compte rendu est remis pour le médecin qui vous suit en France."),
    ("Puis-je envoyer mon dossier par WhatsApp pour avoir un avis ?",
     "Non. Aucun avis médical n'est donné à distance, ni par téléphone ni par WhatsApp. Le secrétariat vous donne un rendez-vous "
     "à Casablanca et la liste des documents à apporter."),
    ("Peut-on faire une radiothérapie pendant les vacances au Maroc ?",
     "Seulement si toute la durée du traitement tient dans votre séjour : une radiothérapie se fait sans interruption, d'une à "
     "deux semaines pour une stéréotaxie à plusieurs semaines pour une radiothérapie classique. La durée exacte est indiquée en "
     "consultation."),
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
