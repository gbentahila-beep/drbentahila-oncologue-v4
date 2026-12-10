"""Régénère les listes de pages de llms.txt à partir du sitemap.

  python3 scripts/seo/llms_txt.py

Tout ce qui précède « ## Pages principales » (présentation, informations
pratiques, parcours) est rédigé à la main et conservé tel quel, de même que la
liste « Pages principales ». Les autres sections sont reconstruites : chaque page
du sitemap absente des pages principales y figure une fois, rangée selon son
fil d'Ariane, avec sa meta description. Les pages arabes forment une section à part.
"""
import html
import json
import re

SITE = "https://drbentahila-oncologue.ma"
MARQUE = "## Pages principales"

# Rubrique du fil d'Ariane (2e élément) → section de llms.txt
SECTIONS = [
    ("Cancers : guides par localisation", {
        "Cancers", "Cancers traités", "Cancer du poumon", "Cancers digestifs", "Cancers ORL",
        "Cancers gynécologiques", "Cancers urologiques", "Tumeurs cérébrales", "Sarcomes", "Métastases"}),
    ("Traitements", {"Traitements"}),
    ("Symptômes, effets secondaires et vie pendant les traitements", {"Articles"}),
    ("Patients venant d'autres villes ou d'autres pays", {"Patients internationaux"}),
    ("Autres pages", {"(racine)"}),
]

# Pages carrefour placées à la racine du fil d'Ariane, rangées avec leur famille
RUBRIQUE_FORCEE = {"traitements-cancer-casablanca": "Traitements"}


def lire(slug):
    chemin = "index.html" if slug == "" else ("ar/index.html" if slug == "ar/" else f"{slug}.html")
    return open(chemin, encoding="utf-8").read()


def infos(slug):
    s = lire(slug)
    desc = re.search(r'<meta content="([^"]*)" name=description', s)
    desc = html.unescape(desc.group(1)) if desc else ""
    m = re.search(r'"BreadcrumbList".*?"itemListElement":(\[.*?\])\}', s)
    items = json.loads(m.group(1)) if m else []
    if items:
        nom = items[-1]["name"]
        rubrique = items[1]["name"] if len(items) > 2 else "(racine)"
    else:
        nom = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1)
        nom = re.sub(r"<[^>]+>", "", nom).strip()
        rubrique = "(racine)"
    return nom, desc, rubrique


def ligne(slug, nom, desc):
    return f"- [{nom}]({SITE}/{slug})" + (f" : {desc}" if desc else "")


def nom_unique(nom, rubrique, vus):
    """Deux pages au même nom (page cancer et sa version « patients internationaux ») :
    la seconde reçoit le nom de sa rubrique."""
    if nom in vus:
        nom = f"{nom} — {rubrique}"
    vus.add(nom)
    return nom


def main():
    texte = open("llms.txt", encoding="utf-8").read()
    debut = texte[:texte.index(MARQUE)]
    reste = texte[texte.index(MARQUE):]
    principales = re.findall(rf"^- \[([^\]]*)\]\({re.escape(SITE)}/([^)]*)\)", re.match(
        rf"{MARQUE}\n\n((?:- .*\n)+)", reste).group(1), re.M)
    deja = {slug for _, slug in principales}
    vus = {nom for nom, _ in principales}
    lignes_principales = [ligne(slug, nom, infos(slug)[1]) for nom, slug in principales]

    locs = re.findall(r"<loc>([^<]*)</loc>", open("sitemap.xml", encoding="utf-8").read())
    slugs = [u[len(SITE) + 1:] for u in locs]
    fr = [s for s in slugs if not s.startswith("ar/")]
    ar = [s for s in slugs if s.startswith("ar/")]

    # pages carrefour d'abord, pour que ce soit leur version qui garde le nom court
    fr_tries = sorted((s for s in fr if s not in deja), key=lambda s: infos(s)[2] == "Patients internationaux")
    par_slug = {}
    for slug in fr_tries:
        nom, desc, rubrique = infos(slug)
        rubrique = RUBRIQUE_FORCEE.get(slug, rubrique)
        par_slug[slug] = (ligne(slug, nom_unique(nom, rubrique, vus), desc), rubrique)

    par_section = {titre: [] for titre, _ in SECTIONS}
    for slug in fr:
        if slug not in par_slug:
            continue
        lig, rubrique = par_slug[slug]
        titre = next((t for t, rub in SECTIONS if rubrique in rub), "Autres pages")
        position = 0 if slug in RUBRIQUE_FORCEE else len(par_section[titre])
        par_section[titre].insert(position, lig)

    vus_ar = set()
    ar_tries = sorted(ar, key=lambda s: infos(s[3:])[2] == "Patients internationaux")
    lignes_ar = {}
    for slug in ar_tries:
        nom, desc, rubrique = infos(slug)
        lignes_ar[slug] = ligne(slug, nom_unique(nom, rubrique, vus_ar), desc)

    sortie = [debut, MARQUE, "\n\n", "\n".join(lignes_principales), "\n"]
    for titre, _ in SECTIONS:
        if par_section[titre]:
            sortie += ["\n## ", titre, "\n\n", "\n".join(par_section[titre]), "\n"]
    sortie += ["\n## Pages en arabe\n\n",
               "Chaque page française existe aussi en arabe, à la même adresse précédée de /ar/.\n\n"]
    sortie += ["\n".join(lignes_ar[s] for s in ar), "\n"]
    open("llms.txt", "w", encoding="utf-8").write("".join(sortie))
    print(f"llms.txt : {len(fr)} pages FR, {len(ar)} pages AR")


if __name__ == "__main__":
    main()
