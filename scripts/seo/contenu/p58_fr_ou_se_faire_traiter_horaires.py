"""Étape 58 — FAQ française « Où se faire traiter » (pendant de p57) et horaires de consultation (9 h – 17 h).

1. Page française radiotherapie-ou-se-faire-traiter-casablanca : les deux questions ajoutées en arabe par p57
   (hôpital privé ou clinique, sans classement ni comparaison ; rendez-vous à l'Hôpital Cheikh Khalifa), aux mêmes
   places. Les deux FAQ ont désormais le même nombre de questions : l'écart est retiré de scripts/arabe/audit.py.
2. Horaires confirmés pour les deux hôpitaux : du lundi au vendredi, de 9 h à 17 h. Affichés sur l'accueil, le contact
   et le parcours (pages de la fiche complète), et ajoutés au médecin (Physician) des données structurées de ces
   pages, puisqu'ils sont désormais visibles. Les pages arabes suivent par scripts/arabe/{accueil,contact,a_propos}_ar.py.

Usage : python3 scripts/seo/contenu/p58_fr_ou_se_faire_traiter_horaires.py, régénérer les trois pages arabes (et la chaîne
p44, p47, p50, langue.py, llms_txt.py), puis relancer avec --arabe pour leur lastmod.
"""
import html
import json
import re
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, faq, lire, remplacer  # noqa: E402

DATE = "2026-12-13"
NB = "\xa0"
H = f"de 9{NB}h à 17{NB}h"          # dans une phrase
H_COURT = f"9{NB}h{NB}–{NB}17{NB}h"  # dans un encadré
HORAIRES = {"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "09:00", "closes": "17:00"}


def nb(h):
    """Espace insécable avant : ? ; ! dans le texte (hors balises)."""
    return re.sub(r"(?:^|>)[^<]*", lambda m: re.sub(r" ([:?;!])", NB + r"\1", m.group(0)), h)


def dates(s, slug, maj_texte=True):
    s, n = re.subn(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{DATE}"', s)
    assert n == 1, "dateModified"
    if maj_texte and "Mis à jour en novembre 2026" in s:
        s = remplacer(s, "Mis à jour en novembre 2026", "Mis à jour en décembre 2026")
    return s


def horaires_jsonld(s):
    def maj(m):
        d = json.loads(m.group(2))
        trouve = 0
        for n in d.get("@graph", []):
            if n.get("@type") == "Physician":
                assert "openingHoursSpecification" not in n
                cles = list(n.items())
                k = [c for c, _ in cles].index("areaServed") + 1
                n.clear()
                n.update(cles[:k] + [("openingHoursSpecification", HORAIRES)] + cles[k:])
                trouve += 1
        assert trouve == 1, "Physician"
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m.group(3)
    s, n = re.subn(r'(<script type="?application/ld\+json"?>)(.*?)(</script>)', maj, s, flags=re.S)
    assert n == 1, "JSON-LD"
    return s

# Pages arabes régénérées ensuite (DATE 2026-12-13 dans les trois scripts) : leur lastmod suit.
if "--arabe" in sys.argv:  # après régénération des trois pages arabes
    sm = lire("sitemap.xml")
    for slug in ["ar/", "ar/contact", "ar/a-propos-casablanca"]:
        sm, n = re.subn(r"(<loc>https://drbentahila-oncologue\.ma/" + re.escape(slug) + r"</loc>\s*<lastmod>)"
                        r"\d{4}-\d{2}-\d{2}", r"\g<1>" + DATE, sm)
        assert n == 1, slug
    ecrire("sitemap.xml", sm)
    sys.exit()

sitemap_slugs = []

# 1. FAQ « Où se faire traiter »
F = "radiotherapie-ou-se-faire-traiter-casablanca.html"
HOPITAL_PRIVE = (
    '<span class=q>Quel est le meilleur hôpital privé ou la meilleure clinique pour traiter un cancer à '
    'Casablanca ?</span>',
    "Il n'existe pas de classement officiel des hôpitaux et des cliniques. Choisissez l'établissement qui réunit un "
    "oncologue expérimenté dans votre type de cancer, des techniques de radiothérapie modernes (IMRT, VMAT, IGRT), un "
    "parcours coordonné, une convention avec votre caisse et un accès facile depuis chez vous. Le Dr Rita Bentahila "
    "consulte dans deux établissements à Casablanca : l'Hôpital Universitaire International Cheikh Khalifa Ibn Zaid "
    "(Hay Hassani) et l'Hôpital Général de Casablanca (Sidi Bernoussi).",
)
RENDEZ_VOUS = (
    "<span class=q>Comment prendre rendez-vous avec le Dr Bentahila à l'Hôpital Cheikh Khalifa ?</span>",
    "Appelez le secrétariat par téléphone ou WhatsApp au <span class=nw>+212 7 82 42 68 08</span>, ou faites une "
    "demande en ligne avec le "
    "<a href=contact>formulaire de contact</a>. Le secrétariat vous propose une date à l'Hôpital Universitaire "
    "International Cheikh Khalifa Ibn Zaid (Hay Hassani), du lundi au vendredi, de 9 h à 17 h. Vous pouvez aussi "
    "consulter à l'Hôpital Général de Casablanca (Sidi Bernoussi) s'il est plus proche de chez vous.",
)
s = lire(F)
m = re.search(r'<h2 id="faq">.*?<div class="faq-mini"><div class="acc-list">(.*?)</div></div>', s, re.S)
assert m, "FAQ"
paires = re.findall(r'<details class="acc-it"(?: open="")?><summary>(.*?)</summary><div class="acc-body">(.*?)</div>'
                    r'</details>', m.group(1), re.S)
assert len(paires) == 5, len(paires)


def sans_balises(q):
    return html.unescape(re.sub(r"<[^>]+>", "", q)).replace(NB, " ")


i = [sans_balises(q) for q, _ in paires].index("Comment choisir son centre d'oncologie à Casablanca ?")
paires.insert(i + 1, tuple(nb(x).replace("9 h", f"9{NB}h").replace("17 h", f"17{NB}h") for x in HOPITAL_PRIVE))
j = [sans_balises(q) for q, _ in paires].index("Où consulte le Dr Rita Bentahila ?")
paires.insert(j + 1, tuple(nb(x).replace("9 h", f"9{NB}h").replace("17 h", f"17{NB}h") for x in RENDEZ_VOUS))
s = faq(s, "faq", paires)
ecrire(F, dates(s, F))
sitemap_slugs.append("radiotherapie-ou-se-faire-traiter-casablanca")

a = lire("scripts/arabe/audit.py")
a = remplacer(a, 'FAQ_EN_PLUS = {"ganglion-gonfle-cancer-casablanca": 2,\n'
                 '               "radiotherapie-ou-se-faire-traiter-casablanca": 2}  # recherches locales en arabe (p57)',
              'FAQ_EN_PLUS = {"ganglion-gonfle-cancer-casablanca": 2}')
ecrire("scripts/arabe/audit.py", a)

# 2. Horaires : accueil
s = lire("index.html")
s = remplacer(s, "Consultations du <strong>lundi au vendredi</strong>, sur rendez-vous.",
              f"Consultations du <strong>lundi au vendredi</strong>, {H}, sur rendez-vous.")
s = remplacer(s, "(Sidi Bernoussi), du lundi au vendredi, sur rendez-vous.",
              f"(Sidi Bernoussi), du lundi au vendredi, {H}, sur rendez-vous.", n=2)  # page + FAQ JSON-LD
ecrire("index.html", horaires_jsonld(dates(s, "index.html")))
sitemap_slugs.append("")

# contact
s = lire("contact.html")
s = remplacer(s, "vous reçoit du <strong>lundi au vendredi</strong>, sur rendez-vous.",
              f"vous reçoit du <strong>lundi au vendredi</strong>, {H}, sur rendez-vous.")
s = remplacer(s, "<span><strong>Lun – Ven</strong> · Sur rendez-vous</span>",
              f"<span><strong>Lun – Ven · {H_COURT}</strong> · Sur rendez-vous</span>", n=2)
s = remplacer(s, "<span><strong>Lundi au vendredi</strong><br>Consultation sur rendez-vous</span>",
              f"<span><strong>Lundi au vendredi, {H_COURT}</strong><br>Consultation sur rendez-vous</span>")
ecrire("contact.html", horaires_jsonld(dates(s, "contact.html")))
sitemap_slugs.append("contact")

# parcours
s = lire("a-propos-casablanca.html")
s = remplacer(s, "<small>Du lundi au vendredi, à Casablanca.</small>",
              f"<small>Du lundi au vendredi, {H}, à Casablanca.</small>")
s = remplacer(s, "(Sidi Bernoussi), du lundi au vendredi, sur rendez-vous au",
              f"(Sidi Bernoussi), du lundi au vendredi, {H}, sur rendez-vous au", n=2)  # page + FAQ JSON-LD
ecrire("a-propos-casablanca.html", horaires_jsonld(dates(s, "a-propos-casablanca.html")))
sitemap_slugs.append("a-propos-casablanca")

# llms.txt (en-tête rédigé à la main)
t = lire("llms.txt")
t = remplacer(t, "- Rendez-vous : du lundi au vendredi, sur rendez-vous,",
              "- Rendez-vous : du lundi au vendredi, de 9 h à 17 h, sur rendez-vous,")
ecrire("llms.txt", t)

sm = lire("sitemap.xml")
for slug in sitemap_slugs:
    sm, n = re.subn(r"(<loc>https://drbentahila-oncologue\.ma/" + re.escape(slug) + r"</loc>\s*<lastmod>)"
                    r"\d{4}-\d{2}-\d{2}", r"\g<1>" + DATE, sm)
    assert n == 1, slug
ecrire("sitemap.xml", sm)
print("ok")

