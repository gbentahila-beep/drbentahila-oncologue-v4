"""Étape 56 — page « Consultation d'oncologie » (FR) : section « Comment trouver le meilleur oncologue à Casablanca ? ».

Search Console (90 jours au 12/12/2026) : « meilleur oncologue casablanca » ≈ 140 impressions, 0 clic ; c'est cette page
qui sort (position 10,6) alors que le mot « meilleur » n'apparaît pas dans son texte.
Choix éditorial (déontologie médicale) : la page ne dit pas que le Dr Bentahila est « la meilleure » ; elle répond à la
question du patient avec des critères objectifs pour choisir son oncologue, sans comparaison avec d'autres médecins.
Ajouts : la section (après « Qui consulter en premier ? »), le sommaire, le titre (« oncologue à Casablanca »), la
description, dateModified, « Mis à jour » et lastmod du sitemap.
La version arabe suit par scripts/arabe/quand_consulter_oncologue_ar.py (paire T de la section), puis p44, p47, p50
et langue.py.

Usage : python3 scripts/seo/contenu/p56_choisir_oncologue.py
"""
import re
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import description, ecrire, lire, remplacer  # noqa: E402

F = "quand-consulter-oncologue-casablanca.html"
SLUG = "quand-consulter-oncologue-casablanca"
DATE = "2026-12-13"
NB = " "

# Texte en espaces simples : il sert aussi de clé à la paire T du script arabe (moteur.page normalise les insécables).
SECTION = (
    '<section class="blk"><h2 id="choisir">Comment trouver le meilleur oncologue à Casablanca ?</h2>'
    "<p>Il n'existe pas de classement officiel des oncologues. Le meilleur oncologue pour vous est celui qui connaît bien "
    "votre type de cancer, travaille en lien avec vos autres médecins et prend le temps de vous expliquer. Quelques "
    "repères pour choisir :</p>"
    "<ul>"
    "<li><strong>La bonne spécialité</strong> : selon votre cancer et son traitement, vous serez suivi par un oncologue "
    "médical, un oncologue radiothérapeute ou un chirurgien spécialisé. Ces médecins travaillent ensemble.</li>"
    "<li><strong>Le travail en équipe</strong> : votre plan de traitement est décidé avec votre chirurgien et les autres "
    "médecins qui vous suivent, pas par un médecin seul.</li>"
    "<li><strong>Un centre bien équipé</strong> : pour la radiothérapie, des techniques précises (IMRT, VMAT, "
    '<a href="radiotherapie-igrt-casablanca">radiothérapie guidée par l\'image</a>) protègent mieux les organes '
    "voisins.</li>"
    "<li><strong>Un rendez-vous sans long délai</strong> : quand un cancer est suspecté ou confirmé, la première "
    "consultation ne doit pas attendre des semaines.</li>"
    "<li><strong>Des explications claires</strong> : vous devez comprendre votre maladie, le traitement proposé, ses "
    "effets secondaires et son calendrier, et pouvoir poser vos questions.</li>"
    "<li><strong>La prise en charge</strong> : renseignez-vous sur le remboursement par votre organisme (CNSS, CNOPS, "
    "FAR, mutuelle ou assurance privée).</li>"
    "<li><strong>Le second avis</strong> : un bon oncologue accepte que vous demandiez un "
    '<a href="second-avis-cancer-maroc">second avis</a>.</li>'
    "</ul>"
    "<p>Méfiez-vous des promesses de guérison garantie et des traitements miracles proposés en dehors d'un suivi "
    "médical.</p></section>"
)
TOC = '<a href="#choisir">Comment trouver le meilleur oncologue à Casablanca ?</a>'


def nb(h):
    """Typographie française : espace insécable avant : ? ; ! (texte seulement, pas dans les balises)."""
    return re.sub(r"(?:^|>)[^<]*", lambda m: re.sub(r" ([:?;!])", NB + r"\1", m.group(0)), h)


s = lire(F)

# 1. Section, après « Qui consulter en premier ? »
s = remplacer(s, '<section class="blk"><h2 id="premiere">', nb(SECTION) + '<section class="blk"><h2 id="premiere">')

# 2. Sommaire
s = remplacer(s, f'<a href="#qui">Qui consulter en premier{NB}?</a>',
              f'<a href="#qui">Qui consulter en premier{NB}?</a>' + nb(TOC))

# 3. Titre (titre, og:title, twitter:title : identiques sur cette page) et description
s = remplacer(s, "Consultation d'oncologie à Casablanca | Dr Bentahila", "Oncologue à Casablanca : quand consulter | Dr Bentahila",
              n=3)
s = description(s, "Quand consulter un oncologue à Casablanca, comment trouver le meilleur oncologue pour votre cancer, "
                   "la première consultation et les documents à apporter.")

# 4. Dates
s = remplacer(s, "Mis à jour en novembre 2026", "Mis à jour en décembre 2026")
s, n = re.subn(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{DATE}"', s)
assert n == 1, "dateModified"
ecrire(F, s)

sm = lire("sitemap.xml")
for chemin in (SLUG, "ar/" + SLUG):  # la page arabe est régénérée ensuite avec la même date
    sm, n = re.subn(r"(<loc>https://drbentahila-oncologue\.ma/" + chemin + r"</loc>\s*<lastmod>)\d{4}-\d{2}-\d{2}",
                    r"\g<1>" + DATE, sm)
    assert n == 1, "lastmod " + chemin
ecrire("sitemap.xml", sm)
print("ok", F)
