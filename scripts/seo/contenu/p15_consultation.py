"""Étape 5 — « Quand consulter » devient « Consultation d'oncologie à Casablanca » (URL inchangée, accord donné).
Ajouts : que fait un oncologue radiothérapeute (question Google « Quelle maladie soigne un oncologue ? »),
déroulement de la première consultation (rendez-vous, documents, compte rendu, pas d'avis à distance, lieux, jours)."""
import json
import re
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq  # noqa: E402

F = "quand-consulter-oncologue-casablanca.html"
s = lire(F)

A = "Quand consulter un oncologue à Casablanca ? | Dr Rita Bentahila"
N = "Consultation d'oncologie à Casablanca | Dr Bentahila"
s = remplacer(s, f"<title>{A}</title>", f"<title>{N}</title>")
s = remplacer(s, f'<meta content="{A}" property=og:title>', f'<meta content="{N}" property=og:title>')
s = remplacer(s, f'<meta content="{A}" name=twitter:title>', f'<meta content="{N}" name=twitter:title>')

ANCIEN_H1 = "Quand consulter un oncologue radiothérapeute à Casablanca ?"
NOUVEAU_H1 = "Consultation d'oncologie à Casablanca : quand consulter et comment se préparer"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_H1}</h1>')
s = remplacer(s, f'"name":"{ANCIEN_H1}"', f'"name":"{NOUVEAU_H1}"')

s = remplacer(s, '<a href="articles-cancer-casablanca">Articles</a> › Quand consulter un oncologue</nav>',
              '<a href="articles-cancer-casablanca">Articles</a> › Consultation d\'oncologie</nav>')
s = remplacer(s, '"name":"Quand consulter un oncologue"', '"name":"Consultation d\'oncologie"')

s = description(s, "Consultation d'oncologie à Casablanca : quand consulter un oncologue, déroulement de la première consultation, "
                   "documents à apporter, rendez-vous. Dr Bentahila.")

s = remplacer(s, '<source srcset="meilleur-oncologue-casablanca.avif" type="image/avif"/><source srcset="meilleur-oncologue-casablanca.avif" type="image/avif"/>',
              '<source srcset="meilleur-oncologue-casablanca.avif" type="image/avif"/>')
s = remplacer(s, 'alt="Quand consulter un oncologue" class="pg-img"',
              'alt="Consultation d\'oncologie à Casablanca avec le Dr Rita Bentahila" class="pg-img"')

ROLE = (
    '<section class="blk"><h2 id="oncologue">Que fait un oncologue radiothérapeute ?</h2>'
    "<p>Un oncologue, ou cancérologue, est le médecin spécialiste du cancer. Il établit le plan de traitement avec les autres "
    "médecins (chirurgien, spécialiste de l'organe) et vous suit pendant et après les traitements.</p>"
    "<p>L'<strong>oncologue radiothérapeute</strong>, comme le Dr Bentahila, traite les cancers par "
    '<a href="radiotherapie-cancer-casablanca">radiothérapie</a> et <a href="curietherapie-casablanca">curiethérapie</a>, et prescrit aussi '
    'les <a href="traitements-medicaux-cancer-casablanca">traitements médicaux</a> : chimiothérapie, immunothérapie, thérapies ciblées, '
    "hormonothérapie. Vous gardez ainsi le même médecin tout au long du parcours.</p></section>")
DEROULEMENT = (
    '<section class="blk"><h2 id="premiere">Comment se passe la première consultation ?</h2><ol>'
    "<li><strong>Le rendez-vous</strong> : par téléphone, WhatsApp ou formulaire. Le secrétariat vous propose une date et vous dit "
    "quels documents apporter.</li>"
    "<li><strong>La consultation</strong>, d'environ 30 minutes : le Dr Bentahila relit votre dossier et vos images, vous examine, "
    "puis vous explique la situation et les traitements possibles avec des mots simples.</li>"
    "<li><strong>Le plan</strong> : vous repartez en sachant ce qui va se passer (examens complémentaires, traitement, calendrier) ; "
    "un compte rendu est adressé à votre médecin.</li></ol>"
    "<p>Aucun avis médical n'est donné à distance, ni par téléphone ni par WhatsApp : un avis fiable demande de relire tout le "
    "dossier et de vous examiner. Si vous habitez une autre ville ou un autre pays, la consultation a lieu à Casablanca.</p>"
    "<p><strong>Où et quand ?</strong> À l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général de "
    'Casablanca (Sidi Bernoussi), du lundi au vendredi, sur rendez-vous. Voir <a href="contact">contact et accès</a>.</p></section>')
s = remplacer(s, '<section class="blk"><h2 id="qui">', ROLE + '<section class="blk"><h2 id="qui">')
s = remplacer(s, '<section class="blk"><h2 id="preparer">', DEROULEMENT + '<section class="blk"><h2 id="preparer">')
s = remplacer(s, '<a href="#qui">Qui consulter en premier ?</a>',
              '<a href="#oncologue">Que fait un oncologue radiothérapeute ?</a><a href="#qui">Qui consulter en premier ?</a>'
              '<a href="#premiere">La première consultation</a>')

s = faq(s, "faq", [
    ("Que soigne un oncologue ?",
     "Les cancers. L'oncologue établit le plan de traitement et le suit ; l'oncologue radiothérapeute réalise en plus la radiothérapie "
     "et la curiethérapie, et prescrit les traitements médicaux du cancer."),
    ("Faut-il une lettre de mon médecin pour consulter un oncologue ?",
     "Ce n'est pas obligatoire, mais elle est utile. Apportez surtout tous vos comptes rendus d'examens."),
    ("Consulter un oncologue veut-il dire que j'ai un cancer ?",
     "Non. La consultation permet aussi de clarifier une situation douteuse ou de donner un second avis."),
    ("Comment prendre rendez-vous ?",
     'Par téléphone ou WhatsApp au +212 7 82 42 68 08, ou par le <a href="contact">formulaire de contact</a>. Le secrétariat vous '
     "propose une date à l'Hôpital Cheikh Khalifa ou à l'Hôpital Général de Casablanca."),
    ("Quels documents apporter ?",
     "Comptes rendus d'imagerie, de biopsie, d'opération et prises de sang, les images si possible, et la liste de vos médicaments."),
    ("Combien de temps dure une première consultation ?",
     "Environ 30 minutes : le temps de relire le dossier, de vous examiner et de répondre à vos questions."),
    ("Puis-je venir accompagné ?",
     "Oui, c'est même conseillé : un proche peut vous aider à retenir les informations."),
])
ecrire(F, s)
print("ok", F)
