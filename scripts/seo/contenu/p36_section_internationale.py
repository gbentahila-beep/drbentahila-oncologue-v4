"""Section « Patients internationaux » clarifiée (demande du 30/11/2026 : les guides visaient tous les patients d'Afrique,
alors qu'un MRE peut y arriver).
Organisation : Patients internationaux (hub) › Marocains du monde (MRE) | Patients d'Afrique | Guide pratique du voyage |
guides par cancer (sein, prostate, digestifs). URL inchangées.
- Tous les fils d'Ariane passent par « Patients internationaux » (visible et données structurées).
- Guide du voyage et guides par cancer : rédigés pour tous les patients venant de l'étranger (MRE, Afrique, autres pays).
- La page « Patients d'Afrique » reste dédiée à l'Afrique et renvoie les MRE vers leur guide.
- Descriptions : « dossier à envoyer » remplacé (aucun avis à distance : le dossier est apporté en consultation).
Une page par appel : python3 p36_section_internationale.py page.html"""
import re
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq_reponse  # noqa: E402

SITE = "https://drbentahila-oncologue.ma/"
F = sys.argv[1]
s = lire(F)
AF = "Patients d'Afrique francophone"


def ariane(s, courant_ancien, courant_nouveau=None):
    """Accueil › Patients internationaux › <page> (visible + BreadcrumbList)."""
    cn = courant_nouveau or courant_ancien
    s = re.sub(r'<nav class="breadcrumb">.*?</nav>',
               f'<nav class="breadcrumb"><a href="index#hero">Accueil</a> › <a href="patients-internationaux">Patients '
               f'internationaux</a> › {cn}</nav>', s, count=1, flags=re.S)
    url = SITE + F[:-5]
    liste = ('"itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":"' + SITE + '#hero"},'
             '{"@type":"ListItem","position":2,"name":"Patients internationaux","item":"' + SITE + 'patients-internationaux"},'
             '{"@type":"ListItem","position":3,"name":"' + cn + '","item":"' + url + '"}]')
    s, n = re.subn(r'("@type":"BreadcrumbList","@id":"[^"]+","itemListElement":)\[.*?\]', lambda m: m.group(1) + liste[18:], s,
                   count=1, flags=re.S)
    assert n == 1
    return s


def titres(s, ancien, nouveau):
    s = remplacer(s, f"<title>{ancien}</title>", f"<title>{nouveau}</title>")
    for attr in ("property=og:title", "name=twitter:title"):
        s = remplacer(s, f'<meta content="{ancien}" {attr}>', f'<meta content="{nouveau}" {attr}>')
    return s


def h1(s, ancien, nouveau):
    s = remplacer(s, f'<h1 class="pg-h1">{ancien}</h1>', f'<h1 class="pg-h1">{nouveau}</h1>')
    return remplacer(s, f'"name":"{ancien}"', f'"name":"{nouveau}"')


EYEBROW = '<span class="eyebrow">Patients internationaux</span>'
MRE = '<a href="marocains-du-monde-cancer-casablanca">Marocains du monde (MRE)</a>'
AFR = '<a href="patients-africains-cancer-maroc">patients d\'Afrique</a>'

if F == "traitement-cancer-maroc.html":
    s = ariane(s, "Guide pratique", "Guide pratique du voyage")
    s = remplacer(s, f'<span class="eyebrow">{AF}</span>', EYEBROW)
    s = remplacer(s, "Pour les étapes du parcours médical, voir <a href=\"patients-africains-cancer-maroc\">patients d'Afrique "
                     "francophone</a>. Vous vivez en Europe ou au Canada ? Voir <a href=\"marocains-du-monde-cancer-casablanca\">"
                     "Marocains du monde (MRE)</a>.</p>",
                  f"Il s'adresse à tous les patients qui viennent de l'étranger. Pour les étapes du parcours, voir le guide qui "
                  f"vous correspond : {MRE} ou {AFR} et d'autres pays.</p>")
    s = remplacer(s, 'alt="Guide pratique pour venir se faire soigner d\'un cancer au Maroc — Casablanca, Dr Rita Bentahila, '
                     'patients d\'Afrique francophone"',
                  'alt="Guide pratique pour venir se faire soigner d\'un cancer à Casablanca depuis l\'étranger"')
    s = remplacer(s, "Beaucoup de pays d'Afrique francophone sont dispensés de visa pour un court séjour, d'autres non. Vérifiez "
                     "auprès de l'ambassade du Maroc dans votre pays.",
                  "Les Marocains n'ont pas besoin de visa. Pour les autres nationalités, cela dépend : beaucoup de pays "
                  "d'Europe et d'Afrique francophone en sont dispensés pour un court séjour, d'autres non. Vérifiez auprès de "
                  "l'ambassade du Maroc dans votre pays.")
    s = remplacer(s, "Casablanca est reliée par des vols directs à la plupart des capitales d'Afrique de l'Ouest et centrale.",
                  "Casablanca est reliée par des vols directs à de nombreuses villes d'Europe et à la plupart des capitales "
                  "d'Afrique de l'Ouest et centrale.")
    s = remplacer(s, "Le Maroc est le plus souvent à l'heure GMT+1, avec peu ou pas de décalage avec l'Afrique de l'Ouest.",
                  "Le Maroc est le plus souvent à l'heure GMT+1 : peu ou pas de décalage avec l'Afrique de l'Ouest et avec "
                  "l'Europe de l'Ouest.")
    s = faq_reponse(s, "Faut-il un visa ?",
                    "Pas pour les Marocains. Pour les autres nationalités, cela dépend : vérifiez auprès de l'ambassade du "
                    "Maroc ; une attestation de rendez-vous peut être fournie.")
elif F == "patients-africains-cancer-maroc.html":
    s = ariane(s, AF)
    s = remplacer(s, '<span class="eyebrow">Patients Afrique francophone</span>', f'<span class="eyebrow">{AF}</span>')
    s = remplacer(s, "Au retour, un compte rendu détaillé est remis pour votre médecin.</p><div class=\"article-meta\">",
                  f"Au retour, un compte rendu détaillé est remis pour votre médecin. Vous êtes Marocain et vivez en Europe ou "
                  f"au Canada ? Voir le guide {MRE}.</p><div class=\"article-meta\">")
    s = description(s, "Patients d'Afrique : se faire soigner du cancer à Casablanca. Dossier à apporter, durée du séjour, "
                       "visa, logement et suivi au retour. Dr Rita Bentahila.")
else:
    CANCERS = {
        "traitement-cancer-sein-maroc-patientes-afrique.html": dict(
            court="Cancer du sein", titre_a="Cancer du sein : se soigner à Casablanca depuis l'Afrique",
            titre_n="Cancer du sein : se soigner à Casablanca depuis l'étranger",
            h1_a="Cancer du sein : venir se faire traiter à Casablanca depuis l'Afrique",
            h1_n="Cancer du sein : venir se faire traiter à Casablanca depuis l'étranger",
            lead_a="Des patientes du Sénégal, de Côte d'Ivoire, du Cameroun, du Mali, du Gabon et d'autres pays d'Afrique "
                   "viennent à Casablanca",
            lead_n="Des patientes vivant à l'étranger, Marocaines du monde installées en Europe ou au Canada, ou patientes du "
                   "Sénégal, de Côte d'Ivoire, du Cameroun et d'autres pays d'Afrique, viennent à Casablanca",
            alt_a="Traitement du cancer du sein à Casablanca par Dr Rita Bentahila — patientes d'Afrique francophone (Sénégal, "
                  "Côte d'Ivoire, Cameroun, Mali, Gabon)",
            alt_n="Traitement du cancer du sein à Casablanca par le Dr Rita Bentahila, pour les patientes venant de l'étranger",
            desc="Cancer du sein : venir de l'étranger (Europe, Afrique) pour un traitement à Casablanca. Dossier à apporter, "
                 "durée du séjour, suivi au retour."),
        "cancer-prostate-radiotherapie-maroc-afrique.html": dict(
            court="Cancer de la prostate", titre_a="Cancer de la prostate : se soigner à Casablanca depuis l'Afrique",
            titre_n="Cancer de la prostate : se soigner à Casablanca depuis l'étranger",
            h1_a="Cancer de la prostate : venir se faire traiter à Casablanca depuis l'Afrique",
            h1_n="Cancer de la prostate : venir se faire traiter à Casablanca depuis l'étranger",
            lead_a="Des patients du Sénégal, de Côte d'Ivoire, du Cameroun, du Mali, du Gabon et d'autres pays d'Afrique "
                   "viennent à Casablanca",
            lead_n="Des patients vivant à l'étranger, Marocains du monde installés en Europe ou au Canada, ou patients du "
                   "Sénégal, de Côte d'Ivoire, du Cameroun et d'autres pays d'Afrique, viennent à Casablanca",
            alt_a="Traitement du cancer de la prostate à Casablanca par Dr Rita Bentahila — patients d'Afrique francophone "
                  "(Dakar, Abidjan, Yaoundé, Bamako, Libreville)",
            alt_n="Traitement du cancer de la prostate à Casablanca par le Dr Rita Bentahila, pour les patients venant de "
                  "l'étranger",
            desc="Cancer de la prostate : venir de l'étranger (Europe, Afrique) pour une radiothérapie à Casablanca. Dossier à "
                 "apporter, durée du séjour, suivi."),
        "cancers-digestifs-traitement-maroc-afrique.html": dict(
            court="Cancers digestifs", titre_a="Cancers digestifs : se soigner à Casablanca depuis l'Afrique",
            titre_n="Cancers digestifs : se soigner à Casablanca depuis l'étranger",
            h1_a="Cancers digestifs : venir se faire traiter à Casablanca depuis l'Afrique",
            h1_n="Cancers digestifs : venir se faire traiter à Casablanca depuis l'étranger",
            lead_a="Des patients de toute l'Afrique viennent à Casablanca",
            lead_n="Des patients vivant à l'étranger, Marocains du monde installés en Europe ou au Canada, ou patients venant "
                   "de toute l'Afrique, viennent à Casablanca",
            alt_a="Traitement des cancers digestifs à Casablanca par Dr Rita Bentahila — patients d'Afrique francophone (Dakar, "
                  "Abidjan, Yaoundé, Bamako, Libreville)",
            alt_n="Traitement des cancers digestifs à Casablanca par le Dr Rita Bentahila, pour les patients venant de "
                  "l'étranger",
            desc="Cancers digestifs : venir de l'étranger (Europe, Afrique) pour un traitement à Casablanca : rectum, "
                 "œsophage, estomac, côlon, foie. Dossier, séjour, suivi."),
    }
    c = CANCERS[F]
    s = ariane(s, c["court"])
    s = remplacer(s, f'<span class="eyebrow">{AF}</span>', EYEBROW)
    s = titres(s, c["titre_a"], c["titre_n"])
    s = h1(s, c["h1_a"], c["h1_n"])
    s = remplacer(s, f'<p class="pg-lead">{c["lead_a"]}', f'<p class="pg-lead">{c["lead_n"]}')
    s = remplacer(s, f'alt="{c["alt_a"]}"', f'alt="{c["alt_n"]}"')
    assert len(c["desc"]) <= 160, len(c["desc"])
    s = description(s, c["desc"])
    # Orientation, en fin de chapô
    i = s.find('<p class="pg-lead">')
    j = s.find("</p>", i)
    s = s[:j] + f" Selon votre situation, voir aussi le guide {MRE} ou celui des {AFR}." + s[j:]

assert "Dossier à envoyer" not in s and "Envoi du dossier" not in s
ecrire(F, s)
print("ok", F)
