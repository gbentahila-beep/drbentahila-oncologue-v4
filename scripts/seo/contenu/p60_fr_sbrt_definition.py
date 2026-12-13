"""Étape 60 — page radiothérapie stéréotaxique : répondre à la recherche « sbrt » (définition).

Search Console (90 jours au 12/12/2026) : « sbrt » 41 impressions, position 17,5, 0 clic. La page employait le sigle
sans le définir en tête et sans le mettre dans un titre de section. Ajouts : titre, H1, chapeau et description qui
commencent par « SBRT » ; section « SBRT : définition et fonctionnement » (sens du sigle, SABR, radiochirurgie) avec un
tableau SBRT / radiothérapie classique ; réponse de FAQ plus complète et deux questions (radiochirurgie, radiothérapie
classique) ; lexique (SABR, radiochirurgie, gray). La page arabe suit par scripts/arabe/radiotherapie_stereotaxique_ar.py.

Usage : python3 scripts/seo/contenu/p60_fr_sbrt_definition.py, puis régénérer la page arabe.
"""
import re
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import description, ecrire, faq, lire, remplacer  # noqa: E402

F = "radiotherapie-stereotaxique-sbrt-casablanca.html"
SLUG = "radiotherapie-stereotaxique-sbrt-casablanca"
DATE = "2026-12-13"
NB = "\xa0"


def nb(h):
    """Espace insécable avant : ? ; ! dans le texte (hors balises), et dans « 2 Gy »."""
    h = re.sub(r"(?:^|>)[^<]*", lambda m: re.sub(r" ([:?;!])", NB + r"\1", m.group(0)), h)
    return re.sub(r"(\d) Gy", r"\1" + NB + "Gy", h)


TITRE_ANC = "Radiothérapie stéréotaxique (SBRT) à Casablanca | Dr Bentahila"
TITRE = "SBRT : radiothérapie stéréotaxique à Casablanca | Dr Bentahila"
H1_ANC = "Radiothérapie stéréotaxique (SBRT) à Casablanca : guide patient, indications et parcours"
H1 = "SBRT (radiothérapie stéréotaxique) à Casablanca : définition, indications et parcours"
DESC = ("SBRT (radiothérapie stéréotaxique) : définition, indications, séances et effets. Une dose très précise en 1 à 5 "
        "séances, à Casablanca. Dr Rita Bentahila.")
LEAD_ANC = ('<p class="pg-lead">Radiothérapie stéréotaxique (SBRT) à Casablanca : traitement très précis en quelques '
            'séances pour petites tumeurs et métastases.</p>')
LEAD = nb('<p class="pg-lead">La <strong>SBRT</strong>, ou radiothérapie stéréotaxique, délivre une dose élevée et très '
          "précise sur une petite tumeur ou une métastase, en 1 à 5 séances, en épargnant les tissus sains voisins.</p>")

P1_ANC = ("<p>La radiothérapie stéréotaxique (on parle aussi de SBRT pour le corps, et de radiochirurgie pour le cerveau) "
          "converge de nombreux faisceaux de rayons vers la tumeur, depuis différents angles. Au centre, la dose est très "
          "élevée ; autour, elle diminue très vite, ce qui protège les organes voisins.</p>")
P1 = nb("<p><strong>SBRT</strong> est l'abréviation anglaise de <em>Stereotactic Body Radiation Therapy</em> : la "
        "radiothérapie stéréotaxique du corps, appelée aussi SABR (<em>Stereotactic Ablative Radiotherapy</em>). Pour le "
        "cerveau, on parle de radiochirurgie (SRS), le plus souvent en une seule séance.</p>"
        "<p>Le principe est toujours le même : de nombreux faisceaux de rayons convergent vers la tumeur, depuis "
        "différents angles. Au centre, la dose est très élevée ; autour, elle diminue très vite, ce qui protège les "
        "organes voisins.</p>")
P2_FIN = "comme dans le poumon ou le foie, ce mouvement est pris en compte.</p>"
TABLEAU = nb(
    '<h3>SBRT ou radiothérapie classique : ce qui change</h3><div class="tbl-wrap"><table class="empile"><thead><tr>'
    "<th></th><th>Radiothérapie classique</th><th>SBRT</th></tr></thead><tbody>"
    '<tr><td data-label="">Dose par séance</td><td data-label="Radiothérapie classique">Environ 2 Gy</td>'
    '<td data-label="SBRT">Bien plus élevée, souvent entre 6 et 20 Gy</td></tr>'
    '<tr><td data-label="">Nombre de séances</td><td data-label="Radiothérapie classique">Souvent 15 à 35, sur 3 à 7 '
    'semaines</td><td data-label="SBRT">1 à 5, sur une à deux semaines</td></tr>'
    '<tr><td data-label="">Zone traitée</td><td data-label="Radiothérapie classique">La tumeur, et parfois les ganglions '
    'voisins</td><td data-label="SBRT">Une petite cible bien délimitée</td></tr>'
    "</tbody></table></div>"
    '<p>Pour comprendre ces chiffres : <a href="dose-radiotherapie-gray-seances">la dose en gray et le nombre de '
    "séances</a>.</p>")

FAQ_Q1 = "<span class=q><span class=nw>Qu'est-ce</span> que la SBRT\xa0?</span>"
FAQ_R1 = ("La SBRT (Stereotactic Body Radiation Therapy) est une radiothérapie stéréotaxique : une dose élevée et très "
          "précise sur une petite tumeur ou une métastase, en 1 à 5 séances, sans incision ni hospitalisation.")
FAQ_RADIOCHIR = ("Quelle différence entre la SBRT et la radiochirurgie ?",
                 "C'est la même technique de haute précision. On parle de SBRT pour le corps (poumon, foie, rein, "
                 "prostate, os, colonne) et de radiochirurgie (SRS) pour le cerveau, le plus souvent en une seule "
                 "séance.")
FAQ_CLASSIQUE = ("Quelle différence avec une radiothérapie classique ?",
                 "La radiothérapie classique délivre une petite dose, environ 2 Gy, à chaque séance, souvent pendant 3 "
                 "à 7 semaines. La SBRT délivre une dose bien plus élevée par séance sur une petite cible, en 1 à 5 "
                 "séances.")
LEXIQUE_FIN = ("<dt><dfn>Oligométastases</dfn></dt><dd>Petit nombre de métastases (≤ 5) accessibles à un traitement "
               "local</dd>")
LEXIQUE_AJOUT = nb("<dt><dfn>SABR</dfn></dt><dd>Stereotactic Ablative Radiotherapy — autre nom de la SBRT</dd>"
                   "<dt><dfn>Radiochirurgie (SRS)</dfn></dt><dd>Radiothérapie stéréotaxique du cerveau, le plus souvent "
                   "en une seule séance</dd>"
                   "<dt><dfn>Gray (Gy)</dfn></dt><dd>Unité de mesure de la dose de rayons reçue</dd>")

s = lire(F)
# titre, H1 (et nom de la page dans les données structurées), chapeau, description
s = remplacer(s, f"<title>{TITRE_ANC}</title>", f"<title>{TITRE}</title>")
s = remplacer(s, f'content="{TITRE_ANC}"', f'content="{TITRE}"', n=2)  # og:title, twitter:title
h1_anc = H1_ANC.replace(" :", NB + ":")
s = remplacer(s, f'<h1 class="pg-h1">{h1_anc}</h1>', f'<h1 class="pg-h1">{H1.replace(" :", NB + ":")}</h1>')
s = remplacer(s, f'"name":"{H1_ANC}"', f'"name":"{H1}"')  # données structurées : espaces simples
s = remplacer(s, nb(LEAD_ANC), LEAD)
s = description(s, DESC)

# section définition
s = remplacer(s, '<h2 id="comment">Comment fonctionne la radiothérapie stéréotaxique</h2>',
              nb('<h2 id="comment">SBRT : définition et fonctionnement</h2>'))
s = remplacer(s, '<a href="#comment">Comment ça marche</a>', '<a href="#comment">Définition</a>')
s = remplacer(s, nb(P1_ANC), P1)
s = remplacer(s, P2_FIN, P2_FIN + TABLEAU)

# FAQ
m = re.search(r'<h2 id="faq">.*?<div class="faq-mini"><div class="acc-list">(.*?)</div></div>', s, re.S)
paires = re.findall(r'<details class="acc-it"(?: open="")?><summary>(.*?)</summary><div class="acc-body">(.*?)</div>'
                    r'</details>', m.group(1), re.S)
assert len(paires) == 6 and paires[0][0] == FAQ_Q1, paires[0]
paires[0] = (FAQ_Q1, nb(FAQ_R1))
paires[1:1] = [tuple(nb(x) for x in FAQ_RADIOCHIR), tuple(nb(x) for x in FAQ_CLASSIQUE)]
s = faq(s, "faq", paires)

# lexique
s = remplacer(s, nb(LEXIQUE_FIN), nb(LEXIQUE_FIN) + LEXIQUE_AJOUT)

# dates
s = remplacer(s, "Mis à jour en novembre 2026", "Mis à jour en décembre 2026")
s, n = re.subn(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{DATE}"', s)
assert n == 1, "dateModified"
ecrire(F, s)

sm = lire("sitemap.xml")
for slug in (SLUG, "ar/" + SLUG):
    sm, n = re.subn(r"(<loc>https://drbentahila-oncologue\.ma/" + re.escape(slug) + r"</loc>\s*<lastmod>)"
                    r"\d{4}-\d{2}-\d{2}", r"\g<1>" + DATE, sm)
    assert n == 1, slug
ecrire("sitemap.xml", sm)
print("ok", F)
