"""Nouvelle page « Cancers gynécologiques : venir se faire traiter à Casablanca depuis l'étranger » (05/12/2026).
Elle complète la série sein / prostate / digestifs : la carte et les boutons « Cancers gynécologiques — patientes
africaines » renvoyaient jusqu'ici vers la page médicale générale, faute de page dédiée.
- page construite sur le modèle de cancers-digestifs-traitement-maroc-afrique (mêmes blocs, mêmes ancres) ;
- chaîne Précédent / Suivant : sein -> prostate -> gynécologiques -> digestifs -> stéréotaxie (libellés alignés) ;
- liens vers la nouvelle page : hub patients internationaux (grille « Guides selon votre cancer »), patients d'Afrique,
  sein (carte connexe), prostate et digestifs (Précédent / Suivant) ;
- sitemap.xml : nouvelle URL après la page prostate."""
import json
import re
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import bloc, chapo, ecrire, faq, lire, remplacer  # noqa: E402

SITE = "https://drbentahila-oncologue.ma"
MODELE = "cancers-digestifs-traitement-maroc-afrique"
SLUG = "cancers-gynecologiques-traitement-maroc-afrique"
DATE = "2026-12-05"
TITRE = "Cancers gynécologiques : se soigner à Casablanca depuis l'étranger"
H1 = "Cancers gynécologiques\xa0: venir se faire traiter à Casablanca depuis l'étranger"
DESC = ("Cancers gynécologiques : venir de l'étranger (Europe, Afrique) pour une radiothérapie ou une curiethérapie à "
        "Casablanca. Dossier, séjour, suivi.")
ALT = "Traitement des cancers gynécologiques à Casablanca par le Dr Rita Bentahila, pour les patientes venant de l'étranger"
IMG = "cancer-gynecologique-casablanca"


def nb(t):
    """Espaces insécables de la typographie française (texte visible seulement)."""
    return re.sub(r" ([?:;!])", "\xa0\\1", t)


s = lire(MODELE + ".html")
ANCIEN_TITRE = re.search(r"<title>(.*?)</title>", s).group(1)
ANCIENNE_DESC = re.search(r'<meta content="([^"]*)" name=description>', s).group(1)
ANCIEN_NOM = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))["@graph"][0]["name"]

# --- En-tête : adresse, titres, description, image
s = s.replace(f"{SITE}/{MODELE}", f"{SITE}/{SLUG}")
assert MODELE not in s.replace('href="cancers-digestifs-traitement-maroc-afrique"', "")
s = s.replace(ANCIEN_TITRE, TITRE)
s = s.replace(f'content="{ANCIENNE_DESC}"', f'content="{DESC}"')
s = s.replace(f"{SITE}/cancer-digestif-casablanca.jpg", f"{SITE}/{IMG}.jpg")

d_m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
d = json.loads(d_m.group(2))
for n in d["@graph"]:
    t = n.get("@type")
    if t == "MedicalWebPage":
        n.update(name=H1.replace("\xa0", " "), description=DESC, lastReviewed=DATE, dateModified=DATE)
    elif t == "BreadcrumbList":
        n["itemListElement"][2]["name"] = "Cancers gynécologiques"
    elif t == "MedicalCondition":
        n["name"] = "Cancers gynécologiques"
        n["associatedAnatomy"] = [{"@type": "AnatomicalStructure", "name": x}
                                  for x in ("Col de l'utérus", "Endomètre", "Ovaire", "Vulve", "Vagin")]
s = s[:d_m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[d_m.end(2):]

# --- Haut de page
s = remplacer(s, "› Cancers digestifs</nav>", "› Cancers gynécologiques</nav>")
s = re.sub(r'<h1 class="pg-h1">.*?</h1>', f'<h1 class="pg-h1">{H1}</h1>', s, count=1)
s = chapo(s, nb(
    "Des patientes vivant à l'étranger, Marocaines du monde installées en Europe ou au Canada, ou patientes venant de "
    "toute l'Afrique, viennent à Casablanca pour le traitement d'un cancer du <strong>col de l'utérus</strong>, de "
    "l'<strong>endomètre</strong>, de l'<strong>ovaire</strong>, de la <strong>vulve</strong> ou du <strong>vagin</strong>. "
    "Selon le cas, il s'agit d'une radiothérapie, souvent associée à une chimiothérapie, d'une "
    "<strong>curiethérapie</strong> ou d'un traitement médical. La consultation a lieu à Casablanca : venez avec votre "
    "dossier médical complet. Selon votre situation, voir aussi le guide <a "
    "href=\"marocains-du-monde-cancer-casablanca\">Marocains du monde (MRE)</a> ou celui des <a "
    "href=\"patients-africains-cancer-maroc\">patients d'Afrique</a>."))
s = s.replace("Mis à jour en novembre 2026", "Mis à jour en décembre 2026")
s = re.sub(r'<figure class="pg-head-fig"><picture>.*?</picture></figure>',
           f'<figure class="pg-head-fig"><picture><source srcset="{IMG}.avif" type="image/avif"/><source '
           f'srcset="{IMG}.webp" type="image/webp"/><img alt="{ALT}" class="pg-img" decoding="async" '
           f'fetchpriority="high" height="400" loading="eager" src="{IMG}.jpg" width="600"/></picture></figure>', s, count=1)

# --- Blocs (page adressée aux patientes : accords au féminin)
s = remplacer(s, "à Casablanca, après vous avoir examiné.</p>", "à Casablanca, après vous avoir examinée.</p>")
m = re.search(r'<section class="blk"><h2 id="dossier">.*?</h2><ul>.*?</ul>', s, re.S)
s = s[:m.start()] + '<section class="blk"><h2 id="dossier">Les documents à apporter à la consultation</h2><ul>' + "".join(
    f"<li>{nb(x)}</li>" for x in (
        "le compte rendu de la biopsie (anatomopathologie) et, si vous avez été opérée, le compte rendu d'opération ;",
        "l'IRM du bassin et, s'ils ont été faits, le scanner ou le TEP-scanner, avec les images ;",
        "le compte rendu de l'examen gynécologique et, pour l'ovaire, le dosage du CA 125 ;",
        "une prise de sang récente, vos autres maladies et médicaments.")) + "</ul>" + s[m.end():]

LIGNES = [
    ("Avis et examens complémentaires", "Quelques jours"),
    ("Radiothérapie associée à une chimiothérapie, puis curiethérapie (col de l'utérus)", "En général sept à huit semaines"),
    ("Radiothérapie du bassin après l'opération (endomètre)", "Environ cinq semaines"),
    ("Curiethérapie vaginale seule (endomètre)", "Une à trois semaines"),
    ("Chimiothérapie (ovaire notamment)", "Plusieurs mois : parfois en alternance avec votre pays"),
]
TABLE = ('<div class="tbl-wrap"><table class="empile"><thead><tr><th>Traitement</th><th>Durée habituelle sur place</th>'
         "</tr></thead><tbody>" + "".join(
             f'<tr><td data-label="Traitement">{a}</td><td data-label="Durée habituelle sur place">{nb(b)}</td></tr>'
             for a, b in LIGNES) + "</tbody></table></div>")
s = bloc(s, "duree", TABLE + "<p>" + nb(
    "Pour le col de l'utérus, la radiothérapie et la curiethérapie doivent s'enchaîner sans interruption : le traitement "
    "est planifié dès le début et mieux vaut prévoir de rester à Casablanca jusqu'à la fin. La curiethérapie se fait sans "
    "hospitalisation.") + "</p>")
s = bloc(s, "retour", "<p>" + nb(
    "Au retour, vous recevez un compte rendu détaillé pour votre médecin et votre gynécologue. Les examens de contrôle "
    "(examen gynécologique, IRM ou scanner, prise de sang) peuvent souvent être faits dans votre pays. Après une "
    "curiethérapie, l'usage de dilatateurs vaginaux est souvent conseillé : les explications vous sont données avant le "
    "départ.") + "</p>")
s = bloc(s, "medical", "<p>" + nb(
    "Les symptômes, les examens et les traitements sont expliqués en détail sur la page <a "
    "href=\"cancers-gynecologiques-casablanca\">cancers gynécologiques</a> ; le déroulement des séances est décrit sur "
    "la page <a href=\"curietherapie-gynecologique-casablanca\">curiethérapie gynécologique</a>.") + "</p>")
s = remplacer(s,
    "réalise la radiothérapie, prescrit la chimiothérapie et les autres traitements médicaux, et organise le suivi avec "
    "votre gastro-entérologue et votre chirurgien.",
    "réalise la radiothérapie et la curiethérapie gynécologique, prescrit la chimiothérapie et les autres traitements "
    "médicaux, et organise le suivi avec votre gynécologue.")

s = faq(s, "faq", [
    (nb("Quels cancers gynécologiques peuvent être traités à Casablanca ?"),
     "Les cancers du col de l'utérus, de l'endomètre, de l'ovaire, de la vulve et du vagin, selon le traitement proposé."),
    (nb("<span class=q>Combien de temps <span class=nw>faut-il</span> rester ?</span>"),
     nb("En général sept à huit semaines pour un cancer du col traité par radiothérapie, chimiothérapie et curiethérapie ; "
        "une à trois semaines pour une curiethérapie seule de l'endomètre.")),
    (nb("<span class=q><span class=nw>Peut-on</span> faire la radiothérapie dans mon pays et la curiethérapie à "
        "Casablanca ?</span>"),
     nb("Parfois, si les dates s'enchaînent sans retard : l'ensemble du traitement doit idéalement être terminé en sept "
        "à huit semaines. Cela se discute lors de la consultation.")),
    (nb("Quels documents apporter ?"),
     "Les comptes rendus de biopsie, d'opération et d'imagerie avec les images, en particulier l'IRM du bassin."),
    (nb("<span class=q>Le suivi <span class=nw>peut-il</span> se faire dans mon pays ?</span>"),
     "Oui, le plus souvent, avec un compte rendu pour votre médecin."),
])

# --- Précédent / Suivant et articles connexes
s = remplacer(s, '<a class="pnb" href="cancers-gynecologiques-casablanca">',
              '<a class="pnb" href="cancer-prostate-radiotherapie-maroc-afrique">')
s = remplacer(s, "Cancers gynéco — patientes africaines</div>", "Cancer de la prostate — venir de l'étranger</div>")
s = remplacer(s, '<a class="pnb pnb-r" href="radiotherapie-stereotaxique-sbrt-casablanca">',
              '<a class="pnb pnb-r" href="cancers-digestifs-traitement-maroc-afrique">')
s = remplacer(s, "SBRT métastases — patients africains</div>", "Cancers digestifs — venir de l'étranger</div>")


def carte(href, label, titre):
    return (f'<a class="rel-card" href="{href}"><span class="rel-card-label">{label}</span>'
            f'<span class="rel-card-title">{titre}</span></a>')


m = re.search(r'<div class="related-grid">.*?</div></section>', s, re.S)
s = s[:m.start()] + '<div class="related-grid">' + "".join([
    carte("patients-internationaux", "Hub", "Patients internationaux"),
    carte("traitement-cancer-maroc", "Guide", "Venir se soigner au Maroc — pratique"),
    carte("cancers-gynecologiques-casablanca", "Hub", "Cancers gynécologiques — guide patient"),
    carte("cancer-col-uterus-casablanca", "Cancer", "Cancer du col de l'utérus"),
    carte("cancer-endometre-casablanca", "Cancer", "Cancer de l'endomètre"),
    carte("cancer-ovaire-casablanca", "Cancer", "Cancer de l'ovaire"),
    carte("curietherapie-gynecologique-casablanca", "Technique", "Curiethérapie gynécologique"),
    carte("traitement-cancer-sein-maroc-patientes-afrique", "Cancer", "Cancer du sein — venir de l'étranger"),
]) + "</div></section>" + s[m.end():]

corps = s[s.index("</h1>"):s.index('<div class="pnrow">')]
corps = re.sub(r'href="?[^" >]*', "", corps)
for reste in ("digestif", "rectum", "côlon", "gastro", "chirurgien"):
    assert reste not in corps, reste
ecrire(SLUG + ".html", s)
print("ok", SLUG)

# --- Liens vers la nouvelle page
NOUVEAU = f'href="{SLUG}"'
LIB = "Cancers gynécologiques — venir de l'étranger"

f = "cancer-prostate-radiotherapie-maroc-afrique.html"
t = lire(f)
t = remplacer(t, '<a class="pnb pnb-r" href="cancers-gynecologiques-casablanca"><div><span class="pnl">Suivant</span>'
                 "Cancers gynécologiques",
              f'<a class="pnb pnb-r" {NOUVEAU}><div><span class="pnl">Suivant</span>{LIB}')
ecrire(f, t)

f = "cancers-digestifs-traitement-maroc-afrique.html"
t = lire(f)
t = remplacer(t, '<a class="pnb" href="cancers-gynecologiques-casablanca">', f'<a class="pnb" {NOUVEAU}>')
t = remplacer(t, "Cancers gynéco — patientes africaines</div>", f"{LIB}</div>")
t = remplacer(t, "SBRT métastases — patients africains</div>", "Radiothérapie stéréotaxique</div>")
assert NOUVEAU in t
ecrire(f, t)

f = "traitement-cancer-sein-maroc-patientes-afrique.html"
t = lire(f)
t = remplacer(t, '<a class="rel-card" href="cancers-gynecologiques-casablanca"><span class="rel-card-label">Cancer</span>'
                 '<span class="rel-card-title">Cancers gynécologiques</span>',
              f'<a class="rel-card" {NOUVEAU}><span class="rel-card-label">Cancer</span>'
              f'<span class="rel-card-title">{LIB}</span>')
t = remplacer(t, "Cancer de la prostate — patients africains</div>", "Cancer de la prostate — venir de l'étranger</div>")
ecrire(f, t)

f = "patients-africains-cancer-maroc.html"
t = lire(f)
t = remplacer(t, '<a class="subtype-card" href="cancers-gynecologiques-casablanca"><span class="subtype-card-t">Cancers '
                 "gynécologiques</span><span class=\"subtype-card-d\">Col de l'utérus, endomètre, ovaire\xa0: radiothérapie "
                 "et curiethérapie.</span>",
              f'<a class="subtype-card" {NOUVEAU}><span class="subtype-card-t">Cancers gynécologiques</span>'
              "<span class=\"subtype-card-d\">Col de l'utérus, endomètre, ovaire\xa0: venir de l'étranger pour une "
              "radiothérapie ou une curiethérapie.</span>")
t = remplacer(t, '<a class="rel-card" href="cancers-gynecologiques-casablanca"><span class="rel-card-label">Cancer</span>'
                 '<span class="rel-card-title">Cancers gynécologiques</span>',
              f'<a class="rel-card" {NOUVEAU}><span class="rel-card-label">Cancer</span>'
              f'<span class="rel-card-title">{LIB}</span>')
ecrire(f, t)

f = "patients-internationaux.html"
t = lire(f)
GYN = ('<a class="subtype-card" href="cancers-gynecologiques-casablanca"> <span class="subtype-card-t">Cancers gynécologiques'
       "</span> <span class=\"subtype-card-d\">Col de l'utérus, endomètre, ovaire\xa0: radiothérapie et curiethérapie.</span> "
       '<span class="subtype-card-cta">En savoir plus</span> </a>')
t = remplacer(t, GYN, "")
DIG = '<a class="subtype-card" href="cancers-digestifs-traitement-maroc-afrique">'
t = remplacer(t, DIG,
              f'<a class="subtype-card" {NOUVEAU}> <span class="subtype-card-t">Cancers gynécologiques</span> '
              "<span class=\"subtype-card-d\">Col de l'utérus, endomètre, ovaire\xa0: radiothérapie et curiethérapie."
              '</span> <span class="subtype-card-cta">Lire le guide</span> </a>' + DIG)
ecrire(f, t)

# --- Sitemap
f = "sitemap.xml"
t = lire(f)
if f"{SITE}/{SLUG}<" not in t:
    i = t.index(f"<loc>{SITE}/cancers-digestifs-traitement-maroc-afrique</loc>")
    i = t.rindex("  <url>", 0, i)
    t = t[:i] + (f"  <url>\n    <loc>{SITE}/{SLUG}</loc>\n    <lastmod>{DATE}</lastmod>\n"
                 "    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n"
                 f'    <xhtml:link rel="alternate" hreflang="fr" href="{SITE}/{SLUG}"/>\n'
                 f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{SLUG}"/>\n  </url>\n') + t[i:]
    open(f, "w", encoding="utf-8").write(t)
print("ok liens et sitemap")
